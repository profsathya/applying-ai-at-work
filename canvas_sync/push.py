"""
Push one MD artifact to canvas.

Reads the MD file, extracts frontmatter, checks deployment state for an
existing canvas_id, then either creates or updates the artifact via the Canvas
API. By default this keeps legacy manifest-backed state. In GitOps mode,
--state-dir writes mutable Canvas IDs and publish hashes outside the content
branch.

Usage:
  python canvas_sync/push.py --file <md_path> --manifest <manifest_path>

Exit codes:
  0 = success (prints JSON to stdout with canvas_id, canvas_module_id, action)
  1 = hard failure
  2 = validation failure
  3 = canvas API error
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Local imports
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from canvas_sync.canvas_client import CanvasClient, CanvasError, resolve_or_create_module
from canvas_sync.completion import (
    completion_requirement_for,
    completion_requirement_state_value,
)
from canvas_sync.instance_guard import check_env_matches_instance, check_instance_ready
from canvas_sync.module_controls import module_control_payload, verify_module_controls
from canvas_sync.hosted_html import (
    artifact_hosted_info,
    discover_artifact_files as discover_hosted_artifact_files,
    iframe_shell,
    render_hosted_artifact,
    render_published_hosted_files as render_hosted_files,
    markdown_body_to_html,
)
from canvas_sync.schema import parse_frontmatter, validate_artifact
from canvas_sync.state import (
    CanvasStateStore,
    artifact_entry_key,
    canvas_fingerprint,
    content_hash,
    course_dir_for_manifest,
    derive_artifact_id,
    entry_for_push,
    fetch_canvas_state,
    utc_now,
)


md_body_to_canvas_html = markdown_body_to_html


def validate_artifact_manifest_pair(md_path: Path, manifest_path: Path) -> None:
    course_dir = course_dir_for_manifest(manifest_path)
    sprint_dir = course_dir / "sprints"
    try:
        md_path.relative_to(sprint_dir)
    except ValueError as exc:
        raise ValueError(
            f"Artifact {md_path} must live under {sprint_dir} for manifest {manifest_path}"
        ) from exc


CANVAS_SUBMISSION_TYPE_MAP = {
    "text_entry": "online_text_entry",
    "file_upload": "online_upload",
    "online_quiz": "online_quiz",
    "discussion_topic": "discussion_topic",
    "none": "none",
    "on_paper": "on_paper",
    "media_recording": "media_recording",
    "online_url": "online_url",
    "external_tool": "external_tool",
}


def delivery_mode_for(frontmatter: dict) -> str:
    return frontmatter.get("delivery_mode", "canvas_native")


def is_ai_activity_delivery(frontmatter: dict) -> bool:
    return delivery_mode_for(frontmatter) == "ai_activity"


def canvas_type_for(frontmatter: dict) -> str:
    if is_ai_activity_delivery(frontmatter):
        return "assignment"
    if (delivery_mode_for(frontmatter) == "guided_assignment" and frontmatter.get("type") == "quiz"
            and frontmatter.get("guided_assignment", {}).get("feedback_protocol") == "brainstorm-list-v1"):
        # Some existing hosted AI activities were authored as quizzes but
        # deliberately delivered as Canvas assignments. Keep the source type
        # immutable when converting their hosted presentation to guided work.
        return "assignment"
    return frontmatter["type"]


def frontmatter_for_canvas_push(frontmatter: dict) -> dict:
    if not is_ai_activity_delivery(frontmatter):
        return frontmatter
    canvas_frontmatter = dict(frontmatter)
    canvas_frontmatter["submission_type"] = "file_upload"
    return canvas_frontmatter


def guard_canvas_type_migration(
    *,
    rel_path: str,
    existing: dict,
    canvas_artifact_type: str,
    source_type: str,
    delivery_mode: str,
) -> None:
    existing_canvas_type = existing.get("canvas_type")
    if not existing_canvas_type or existing_canvas_type == canvas_artifact_type:
        return

    raise ValueError(
        f"{rel_path}: existing Canvas state is {existing_canvas_type!r}, but this artifact now "
        f"publishes as {canvas_artifact_type!r} (source type {source_type!r}, delivery mode "
        f"{delivery_mode!r}). Use the remove-canvas workflow to dry-run and confirm removal of "
        "the existing Canvas object, then publish again so Canvas can create the new assignment shell."
    )


RUBRIC_WARNING = (
    "rubric changes are not auto-published - apply the rubric in Canvas "
    "manually, then acknowledge with canvas_sync/ack_rubric.py "
    "(see README-BUILDER.md, Rubric changes)"
)

MODULE_MOVE_WARNING = (
    "module change detected but the canvas module item id is unknown - "
    "move the item in Canvas manually"
)

# Sentinel content hash marking a provisional state entry: identity was saved
# right after Canvas creation, but the publish did not complete. Never matches
# a real sha256 of file content, so the artifact stays detected as changed.
PROVISIONAL_CONTENT_HASH = "0" * 64


def canvas_payload_hash(
    canvas_fm: dict,
    canvas_artifact_type: str,
    completion_requirement: dict | None,
    *,
    hosted_url: str | None = None,
) -> str:
    """Fingerprint of everything a publish would send to or place in Canvas.

    Covers title, points, publish state, due date (a removed due changes the
    hash), submission type (mapped, so ai_activity file_upload is included),
    module name, position, completion requirement, and the hosted iframe URL
    the body shell points at. The content-only fast path may skip a Canvas
    write only when the stored hash from the previous publish matches exactly;
    a missing stored hash always falls back to writing.
    """
    submission_type = canvas_fm.get("submission_type", "text_entry")
    payload = {
        "canvas_type": canvas_artifact_type,
        "title": canvas_fm.get("title"),
        "points": canvas_fm.get("points"),
        "publish": canvas_fm.get("publish", True),
        "due": canvas_fm.get("due"),
        "submission_type": CANVAS_SUBMISSION_TYPE_MAP.get(submission_type, submission_type),
        "module": canvas_fm.get("module"),
        "position": canvas_fm.get("position"),
        "completion_requirement": completion_requirement_state_value(completion_requirement),
        "hosted_url": hosted_url,
        **{key: canvas_fm[key] for key in ("quiz_type", "allowed_attempts", "grading_type", "omit_from_final_grade") if key in canvas_fm},
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def rubric_fingerprint(fm: dict) -> str:
    """Fingerprint of the rubric frontmatter (hash of null when absent)."""
    canonical = json.dumps(fm.get("rubric"), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def rubric_warnings(fm: dict, existing: dict) -> list[str]:
    """Warn when rubric frontmatter changed: push.py does not publish rubrics.

    A stored rubric_hash that differs means the rubric changed since the last
    publish; an artifact carrying a rubric with no stored hash cannot be
    verified, so it warns once (the hash is recorded by this publish).
    """
    stored = existing.get("rubric_hash")
    current = rubric_fingerprint(fm)
    if stored is not None:
        return [RUBRIC_WARNING] if stored != current else []
    return [RUBRIC_WARNING] if fm.get("rubric") is not None else []


def canvas_payload_matches_live(
    *,
    md_path: Path,
    manifest_path: Path,
    manifest: dict,
    canvas_fm: dict,
    canvas_artifact_type: str,
    existing: dict,
    live_state: dict,
    completion_requirement: dict | None,
) -> bool:
    """True when publishing would leave the Canvas object unchanged.

    For hosted courses the Canvas body is only the iframe shell, so a
    body-text-only edit keeps the whole Canvas payload identical: same shell,
    same title, same points, same published flag, same due date, same module
    completion requirement. In that case the Canvas API write can be skipped
    and the hosted page alone carries the change.
    """
    # Imported here, not at module level: hydrate_state pulls in
    # inspect_canvas, which imports back from this module.
    from canvas_sync.hydrate_state import hosted_canvas_drift

    if hosted_canvas_drift(md_path, manifest_path, manifest, live_state, canvas_artifact_type):
        return False
    if live_state.get("published") != canvas_fm.get("publish", True):
        return False
    if canvas_fm.get("due"):
        live_due = live_state.get("due_at")
        if live_state.get("assignment"):
            live_due = live_state["assignment"].get("due_at", live_due)
        if live_due != canvas_fm["due"]:
            return False
    if completion_requirement_state_value(completion_requirement) != existing.get(
        "completion_requirement"
    ):
        return False
    if canvas_artifact_type == "assignment":
        submission_type = canvas_fm.get("submission_type", "text_entry")
        expected_submission = CANVAS_SUBMISSION_TYPE_MAP.get(submission_type, submission_type)
        if list(live_state.get("submission_types") or []) != [expected_submission]:
            return False
    return True


def push_assignment(client: CanvasClient, fm: dict, html: str, existing_id: int | None) -> dict:
    submission_type = fm.get("submission_type", "text_entry")
    canvas_submission_type = CANVAS_SUBMISSION_TYPE_MAP.get(submission_type, submission_type)
    payload = {
        "name": fm["title"],
        "description": html,
        "points_possible": fm.get("points"),
        "submission_types": [canvas_submission_type],
        "published": fm.get("publish", True),
        # Always explicit: a removed frontmatter due must CLEAR the Canvas due
        # date (due_at null), not silently keep the old one.
        "due_at": fm.get("due"),
        **{key: fm[key] for key in ("grading_type", "omit_from_final_grade", "allowed_extensions") if key in fm},
    }

    if existing_id:
        return client.update_assignment(existing_id, payload)
    return client.create_assignment(payload)


def push_page(client: CanvasClient, fm: dict, html: str, existing_url: str | None) -> dict:
    payload = {
        "title": fm["title"],
        "body": html,
        "published": fm.get("publish", True),
    }
    if existing_url:
        return client.update_page(existing_url, payload)
    return client.create_page(payload)


def push_discussion(client: CanvasClient, fm: dict, html: str, existing_id: int | None) -> dict:
    payload = {
        "title": fm["title"],
        "message": html,
        "discussion_type": "threaded",
        "published": fm.get("publish", True),
    }
    if fm.get("points") is not None:
        payload["assignment"] = {
            "points_possible": fm["points"],
            "due_at": fm.get("due"),
            **{key: fm[key] for key in ("grading_type", "omit_from_final_grade", "allowed_extensions") if key in fm},
        }
    if existing_id:
        return client.update_discussion(existing_id, payload)
    return client.create_discussion(payload)


def push_quiz(client: CanvasClient, fm: dict, html: str, existing_id: int | None, *, on_created=None) -> dict:
    payload = {
        "title": fm["title"],
        "description": html,
        "quiz_type": fm.get("quiz_type", "assignment"),
        **({"allowed_attempts": fm["allowed_attempts"]} if "allowed_attempts" in fm else {}),
        "points_possible": fm.get("points"),
        "due_at": fm.get("due"),
        "notify_of_update": False,
    }

    existing_questions = client.list_quiz_questions(existing_id) if existing_id else []
    from canvas_sync.drift import comparable_questions
    questions_unchanged = bool(existing_id) and comparable_questions(
        fm.get("questions", []), canvas=False
    ) == comparable_questions(existing_questions, canvas=True)
    if existing_id and not questions_unchanged:
        attempts = client._request("GET", f"quizzes/{existing_id}/submissions")
        if attempts.get("quiz_submissions"):
            raise ValueError("Quiz has attempts; refusing to replace questions and disturb history")
    if existing_id:
        result = client.update_quiz(existing_id, payload)
    else:
        # A published quiz is a snapshot of its questions. Build the draft
        # first, then publish only after every question was accepted.
        result = client.create_quiz({**payload, "published": False})
        if on_created:
            on_created(result["id"], None)

    quiz_id = result["id"]

    if questions_unchanged:
        return client.update_quiz(quiz_id, {"published": fm.get("publish", True), "notify_of_update": False})

    # Wipe existing questions only when content changed and no attempts exist.
    if existing_id:
        for q in existing_questions:
            client.delete_quiz_question(quiz_id, q["id"])

    question_type_map = {
        "multiple_choice": "multiple_choice_question",
        "true_false": "true_false_question",
        "short_answer": "short_answer_question",
        "essay": "essay_question",
    }

    for q in fm.get("questions", []):
        q_type = q.get("type", "short_answer")
        canvas_q_type = question_type_map.get(q_type, q_type)
        question_payload = {
            "question_name": q.get("prompt", "")[:50],
            "question_text": q.get("prompt", ""),
            "question_type": canvas_q_type,
            "points_possible": q.get("points", 1),
        }
        if q_type in ("multiple_choice", "true_false", "short_answer"):
            question_payload["answers"] = [
                {"answer_text": a["text"], "answer_weight": 100 if a.get("correct") else 0}
                for a in q.get("answers", [])
            ]
        client.add_quiz_question(quiz_id, question_payload)

    return client.update_quiz(
        quiz_id,
        {"published": fm.get("publish", True), "notify_of_update": False},
    )


def enforce_module_order(client, desired):
    """Order selected existing items in their current slots; preserve other items."""
    by_module = {}
    for entry, position in desired:
        if entry.get("canvas_module_item_id") and entry.get("canvas_module_id"):
            by_module.setdefault(int(entry["canvas_module_id"]), []).append((position, int(entry["canvas_module_item_id"])))
    verified = {}
    for module_id, rows in by_module.items():
        wanted = [item_id for _, item_id in sorted(rows)]
        live = sorted(client.list_module_items(module_id), key=lambda x: x["position"])
        ids = [x["id"] for x in live]
        if not set(wanted).issubset(ids):
            raise ValueError(f"Module {module_id}: expected item missing; no items recreated")
        selected = set(wanted)
        iterator = iter(wanted)
        target = [next(iterator) if item_id in selected else item_id for item_id in ids]
        if ids != target:
            # Canvas may return sparse positions. Prepending in reverse order
            # avoids assuming positions are dense array offsets.
            for item_id in reversed(target):
                client.update_module_item(module_id, item_id, {"position": 1})
        readback = [x["id"] for x in sorted(client.list_module_items(module_id), key=lambda x: x["position"])]
        if readback != target:
            raise ValueError(f"Module {module_id}: order verification failed")
        verified[str(module_id)] = readback
    return verified


def walkthrough_position(client, source_artifact_id, artifacts, *, module_name, current_item_id=None, current_content_id=None):
    """Resolve a new walk-through's live source anchor before any Canvas write."""
    matches = [entry for key, entry in artifacts.items()
               if key == source_artifact_id or entry.get('artifact_id') == source_artifact_id]
    if len(matches) != 1:
        raise ValueError(f'Walk-through source {source_artifact_id!r} must resolve to one deployment entry')
    source = matches[0]
    module_id, anchor_id = source.get('canvas_module_id'), source.get('canvas_module_item_id')
    if not module_id:
        raise ValueError(f'Walk-through source {source_artifact_id!r} lacks a Canvas module in deployment state')
    module = next((item for item in client.list_modules() if int(item['id']) == int(module_id)), None)
    if not module or module.get('name') != module_name:
        raise ValueError(f'Walk-through source {source_artifact_id!r} is not in the requested live module')
    ordered = sorted(client.list_module_items(int(module_id)), key=lambda item: item['position'])
    original_ids = [int(item['id']) for item in ordered]
    anchor_id = int(anchor_id) if anchor_id is not None else None
    if anchor_id not in original_ids:
        # A released walkthrough remains independently placed after its original
        # is removed from Modules. Never infer identity from a title, recreate
        # the original placement, or move an existing walkthrough back silently.
        if not current_item_id or not current_content_id or source.get('canvas_type') != 'assignment':
            raise ValueError('Missing source anchor requires an existing assignment walkthrough')
        original = client._request('GET', f"assignments/{source['canvas_id']}")
        if original.get('id') != source['canvas_id']:
            raise ValueError('Retained original assignment identity could not be verified')
        placements = []
        for candidate_module in client.list_modules():
            candidate_id = int(candidate_module['id'])
            candidates = ordered if candidate_id == int(module_id) else client.list_module_items(candidate_id)
            for item in candidates:
                if item.get('type') == 'Assignment' and item.get('content_id') == current_content_id:
                    placements.append((candidate_id, item))
                if item.get('type') == 'Assignment' and item.get('content_id') == source['canvas_id']:
                    raise ValueError('Original assignment still has a placement; reconcile its source anchor')
        if len(placements) != 1:
            raise ValueError('Released walkthrough placement is missing or ambiguous')
        placed_module, placed_item = placements[0]
        if placed_module != int(module_id) or int(placed_item['id']) != int(current_item_id):
            raise ValueError('Released walkthrough has moved; reconcile deployment state before publishing')
        return int(module_id), None, int(placed_item['position']), original_ids
    current_item_id = int(current_item_id) if current_item_id is not None else None
    without_new = [item_id for item_id in original_ids if item_id != current_item_id]
    # Canvas positions can be sparse (for example 2, 3, 4 after a deletion).
    # Use its live position rather than an offset into the returned array.
    anchor = next(item for item in ordered if int(item['id']) == anchor_id)
    position = int(anchor['position']) + 1
    if current_item_id in original_ids and original_ids.index(current_item_id) < original_ids.index(anchor_id):
        position -= 1  # Moving the existing item first removes its earlier slot.
    return int(module_id), anchor_id, position, without_new


def push_artifact(
    md_path: Path,
    manifest_path: Path,
    state_dir: Path | None = None,
    hosted_output_dir: Path | None = None,
    *,
    render_course: bool = True,
    convert_concept_page: bool = False,
) -> dict:
    repo_root = Path.cwd().resolve()
    md_path = md_path.resolve()
    manifest_path = manifest_path.resolve()
    validate_artifact_manifest_pair(md_path, manifest_path)

    # Validate first
    errors = validate_artifact(md_path)
    if errors:
        raise ValueError(f"Validation failed: {errors}")

    fm, body = parse_frontmatter(md_path)
    html = md_body_to_canvas_html(body)
    rel_path = str(md_path.relative_to(repo_root))
    artifact_id = fm.get("artifact_id") or derive_artifact_id(rel_path)
    artifact_type = fm["type"]
    delivery_mode = delivery_mode_for(fm)
    canvas_artifact_type = canvas_type_for(fm)
    canvas_fm = frontmatter_for_canvas_push(fm)
    completion_requirement = completion_requirement_for(fm, canvas_artifact_type)

    store = CanvasStateStore(manifest_path=manifest_path, repo_root=repo_root, state_dir=state_dir)
    with store.locked() as (manifest, deployment_state, state_path):
        manifest_course_id = manifest.get("instance", {}).get("course_id") or 0
        if not manifest_course_id:
            raise ValueError(
                f"{manifest_path}: manifest instance.course_id is required and must be greater than zero"
            )
        course_id = int(manifest_course_id)

        # Guardrail: refuse to run when the environment's CANVAS_API_URL points
        # at a different Canvas instance than the selected profile. No-op when
        # they match (the current CTI/production case), so behavior is
        # unchanged there. Prevents pointing one institution's token/URL at
        # another institution's profile (the silent 401).
        check_instance_ready(manifest, manifest_label=str(manifest_path))
        check_env_matches_instance(manifest, manifest_label=str(manifest_path))

        if store.external and not state_path.exists() and manifest.get("artifacts"):
            raise ValueError("External state is missing for a legacy-mapped course; bootstrap its state before pushing")

        client = CanvasClient.from_env(course_id=course_id)

        # Look up existing canvas entry for this file
        artifacts = deployment_state.setdefault("artifacts", {})
        state_key = artifact_entry_key(fm, rel_path, external_state=store.external)
        existing = artifacts.get(state_key, {})
        if convert_concept_page and existing.get('canvas_type') == 'assignment' and artifact_type == 'page':
            from canvas_sync.concept_page_conversion import convert_empty_assignment
            if hosted_output_dir is None:
                raise ValueError('Concept-page conversion requires hosted-output-dir')
            info = artifact_hosted_info(md_path, manifest_path, manifest, fm)
            if not info['enabled']:
                raise ValueError('Concept-page conversion requires hosted HTML')
            render_hosted_artifact(md_path, manifest_path, hosted_output_dir,
                                   manifest=manifest, state=deployment_state)

            def save_conversion(entry):
                artifacts[state_key] = entry
                store.save(deployment_state, state_path)

            existing = convert_empty_assignment(client, fm, existing,
                iframe_shell(info['hosted_url'], fm['title']), save_conversion)
        existing_id = existing.get("canvas_id")
        existing_page_url = existing.get("canvas_page_url")
        walkthrough_order = None
        if fm.get('walkthrough_after'):
            source_module, source_item, adjacent_position, prior_order = walkthrough_position(
                client, fm['walkthrough_after'], artifacts, module_name=fm['module'],
                current_item_id=existing.get('canvas_module_item_id'), current_content_id=existing_id)
            fm = {**fm, 'position': adjacent_position}
            canvas_fm = frontmatter_for_canvas_push(fm)
            walkthrough_order = (source_module, source_item, prior_order)
        guard_canvas_type_migration(
            rel_path=rel_path,
            existing=existing,
            canvas_artifact_type=canvas_artifact_type,
            source_type=artifact_type,
            delivery_mode=delivery_mode,
        )

        hosted_info = artifact_hosted_info(md_path, manifest_path, manifest, fm)
        if is_ai_activity_delivery(fm) and not hosted_info["enabled"]:
            raise ValueError(f"{rel_path}: delivery_mode ai_activity requires hosted_html.enabled")
        if fm.get('guided_assignment', {}).get('presentation') == 'walkthrough' and not hosted_info['enabled']:
            raise ValueError(f'{rel_path}: walk-through requires hosted_html.enabled')
        if hosted_info["enabled"] and artifact_type != "module_header":
            html = iframe_shell(hosted_info["hosted_url"], fm["title"])

        action = "updated" if (existing_id or existing_page_url) else "created"

        new_payload_hash = canvas_payload_hash(
            canvas_fm,
            canvas_artifact_type,
            completion_requirement,
            hosted_url=hosted_info["hosted_url"] if hosted_info["enabled"] else None,
        )
        new_rubric_hash = rubric_fingerprint(fm)
        rubric_changed = bool(rubric_warnings(fm, existing))
        warnings = [RUBRIC_WARNING] if rubric_changed else []

        # Content-only fast path: when the hosted iframe design means the
        # Canvas-side payload is identical (only hosted body text changed),
        # regenerate the hosted HTML and record state without any Canvas API
        # write. The stored canvas_payload_hash must match the newly computed
        # one exactly, so ANY payload-affecting frontmatter change (title,
        # points, publish, due including removal, submission type, module,
        # position, completion requirement) falls back to a real Canvas write;
        # a missing stored hash also falls back. Quizzes are excluded because
        # their native questions are not covered by the comparison. Requires
        # hosted_output_dir so the change always lands somewhere.
        if (
            action == "updated"
            and not walkthrough_order
            and hosted_output_dir is not None
            and hosted_info["enabled"]
            and artifact_type != "module_header"
            and canvas_artifact_type != "quiz"
            and existing.get("canvas_payload_hash") == new_payload_hash
        ):
            live_state = fetch_canvas_state(client, existing)
            if live_state is not None and canvas_payload_matches_live(
                md_path=md_path,
                manifest_path=manifest_path,
                manifest=manifest,
                canvas_fm=canvas_fm,
                canvas_artifact_type=canvas_artifact_type,
                existing=existing,
                live_state=live_state,
                completion_requirement=completion_requirement,
            ):
                pushed_at = utc_now()
                entry = dict(existing)
                entry["content_hash"] = content_hash(md_path)
                entry["last_pushed"] = pushed_at
                entry["hosted_path"] = hosted_info["hosted_path"]
                entry["hosted_url"] = hosted_info["hosted_url"]
                entry["canvas_payload_hash"] = new_payload_hash
                if not rubric_changed:
                    # An unpushed rubric change keeps the OLD stored hash (or
                    # none), so the warning repeats every run until the
                    # maintainer applies it in Canvas and acknowledges via
                    # canvas_sync/ack_rubric.py.
                    entry["rubric_hash"] = new_rubric_hash
                if fm.get("position") is not None:
                    entry["position"] = fm["position"]
                if store.external:
                    entry["artifact_id"] = artifact_id
                    entry["local_path"] = rel_path
                    if os.environ.get("GITHUB_SHA"):
                        entry["source_commit"] = os.environ["GITHUB_SHA"]
                    fingerprint = canvas_fingerprint(live_state, canvas_artifact_type)
                    if fingerprint:
                        entry["canvas_fingerprint"] = fingerprint
                artifacts[state_key] = entry
                if render_course:
                    rendered = render_hosted_files(
                        manifest_path, hosted_output_dir,
                        discover_hosted_artifact_files(manifest_path),
                        manifest=manifest, state=deployment_state,
                    )
                    hosted_result = next(row for row in rendered["rendered"]
                                         if Path(row["file"]).resolve() == md_path.resolve())
                else:
                    hosted_result = render_hosted_artifact(
                        md_path, manifest_path, hosted_output_dir,
                        manifest=manifest, state=deployment_state,
                    )
                entry["hosted_hash"] = hosted_result["hosted_hash"]
                entry["hosted_last_rendered"] = pushed_at
                deployment_state["last_sync"] = pushed_at
                store.save(deployment_state, state_path)
                fast_result = {
                    "action": "content_update",
                    "note": "content update - live via hosted page",
                    "file": rel_path,
                    "artifact_id": artifact_id,
                    "canvas_id": existing.get("canvas_id"),
                    "canvas_module_id": existing.get("canvas_module_id"),
                    "state_path": str(state_path),
                    "hosted_url": entry.get("hosted_url"),
                }
                if warnings:
                    fast_result["warnings"] = warnings
                return fast_result

        def save_created_identity(canvas_id, canvas_page_url):
            # Checkpoint identity before module placement, rendering, or quiz questions.
            provisional = entry_for_push(
                artifact_id=artifact_id,
                rel_path=rel_path,
                artifact_type=canvas_artifact_type,
                canvas_id=canvas_id,
                canvas_page_url=canvas_page_url,
                canvas_module_id=existing.get("canvas_module_id"),
                hash_value=PROVISIONAL_CONTENT_HASH,
                pushed_at=utc_now(),
                source_commit=os.environ.get("GITHUB_SHA"),
                source_type=artifact_type,
                delivery_mode=delivery_mode,
                external_state=store.external,
            )
            artifacts[state_key] = provisional
            store.save(deployment_state, state_path)

        if canvas_artifact_type == "assignment":
            result = push_assignment(client, canvas_fm, html, existing_id)
            canvas_id = result["id"]
            canvas_page_url = None
        elif canvas_artifact_type == "page":
            result = push_page(client, canvas_fm, html, existing_page_url)
            canvas_id = result.get("page_id")
            canvas_page_url = result.get("url")
        elif canvas_artifact_type == "discussion":
            result = push_discussion(client, canvas_fm, html, existing_id)
            canvas_id = result["id"]
            canvas_page_url = None
        elif canvas_artifact_type == "quiz":
            result = push_quiz(client, canvas_fm, html, existing_id, on_created=save_created_identity)
            canvas_id = result["id"]
            canvas_page_url = None
        elif canvas_artifact_type == "module_header":
            canvas_id = None
            canvas_page_url = None
            result = {}
        else:
            raise ValueError(f"Unknown artifact type: {canvas_artifact_type}")

        if action == "created" and (canvas_id or canvas_page_url) and canvas_artifact_type != "quiz":
            save_created_identity(canvas_id, canvas_page_url)

        # Resolve module and add to it if not already present
        module_id = resolve_or_create_module(
            client,
            fm["module"],
            publish=fm.get("publish", True),
        )

        # Module-level progression, prerequisites and release dates are owned by the header.
        if canvas_artifact_type == "module_header" and any(key in fm for key in ("require_sequential_progress", "module_unlock_at", "prerequisite_modules")):
            modules = client.list_modules() if "prerequisite_modules" in fm else []
            controls = module_control_payload(fm, artifacts, modules, module_id)
            if controls:
                updated_module = client.update_module(module_id, controls)
                verify_module_controls(updated_module, controls)

        canvas_module_item_id = existing.get("canvas_module_item_id")
        # A provisional entry (identity saved right after creation, publish
        # never completed) means module placement may not have happened: a
        # retry runs as "updated" but must still add the object to its module.
        provisional_retry = (
            action == "updated"
            and existing.get("content_hash") == PROVISIONAL_CONTENT_HASH
            and not canvas_module_item_id
        )
        module_move_blocked = False
        if canvas_artifact_type != "module_header" and (action == "created" or provisional_retry):
            content_type_map = {
                "assignment": "Assignment",
                "page": "Page",
                "discussion": "Discussion",
                "quiz": "Quiz",
            }
            module_item = client.add_module_item(
                module_id,
                title=fm["title"],
                content_type=content_type_map[canvas_artifact_type],
                content_id=canvas_id if canvas_artifact_type != "page" else None,
                page_url=canvas_page_url if canvas_artifact_type == "page" else None,
                position=fm.get("position"),
                completion_requirement=completion_requirement,
            )
            canvas_module_item_id = module_item.get("id")
        elif canvas_artifact_type != "module_header":
            # Apply module and position changes to the EXISTING module item
            # FIRST: the completion update below addresses the module the item
            # lives in, so the move must have happened before it. A failure
            # here propagates, so state keeps the old, true location and the
            # item reports failed.
            current_module_id = existing.get("canvas_module_id")
            needs_move = (
                current_module_id is not None and int(module_id) != int(current_module_id)
            )
            if canvas_module_item_id:
                live_item = client._request("GET", f"modules/{current_module_id or module_id}/items/{canvas_module_item_id}")
                stored_position = live_item.get("position")
                needs_reposition = (
                    fm.get("position") is not None
                    and fm.get("position") != existing.get("position")
                    and fm.get("position") != stored_position
                )
                if needs_move or needs_reposition:
                    move_payload = {}
                    if needs_move:
                        move_payload["module_id"] = module_id
                    if fm.get("position") is not None:
                        move_payload["position"] = fm["position"]
                    client.update_module_item(
                        int(current_module_id) if current_module_id else int(module_id),
                        int(canvas_module_item_id),
                        move_payload,
                    )
            elif needs_move:
                # The item's module item id is unknown (legacy state), so it
                # cannot be moved through the API. Keep state at the old, true
                # location and tell the maintainer.
                module_move_blocked = True
                warnings.append(MODULE_MOVE_WARNING)

            # After any move, the item lives under module_id, so the
            # completion update addresses the module it is actually in.
            if (
                canvas_module_item_id
                and completion_requirement
                and (
                    existing.get("completion_requirement")
                    != completion_requirement_state_value(completion_requirement)
                    or completion_requirement.get("type") == "min_score"
                )
            ):
                client.update_module_item(
                    module_id,
                    int(canvas_module_item_id),
                    {"completion_requirement": completion_requirement},
                )
            elif (
                canvas_module_item_id
                and not completion_requirement
                and existing.get("completion_requirement")
            ):
                if fm.get('completion_requires_published') and fm.get('publish') is False:
                    updated_item = client.update_module_item(module_id, int(canvas_module_item_id),
                                                             {"completion_requirement": {}})
                    if updated_item.get('completion_requirement'):
                        raise ValueError(f'{rel_path}: Canvas did not clear the unpublished item requirement')
                else:
                    raise ValueError(
                        f"{rel_path}: completion_requirement none cannot safely clear an existing Canvas "
                        "module completion requirement through the artifact push path"
                    )

        # Record successful module placement into the provisional entry right
        # away, so a failure in the remaining steps leaves a retry that knows
        # the object is already placed (no duplicate module item).
        provisional_entry = artifacts.get(state_key) or {}
        if (
            provisional_entry.get("content_hash") == PROVISIONAL_CONTENT_HASH
            and canvas_module_item_id is not None
            and provisional_entry.get("canvas_module_item_id") != canvas_module_item_id
        ):
            provisional_entry["canvas_module_id"] = module_id
            provisional_entry["canvas_module_item_id"] = canvas_module_item_id
            artifacts[state_key] = provisional_entry
            store.save(deployment_state, state_path)

        if walkthrough_order and canvas_module_item_id:
            source_module, source_item, prior_order = walkthrough_order
            if int(module_id) != source_module:
                raise ValueError(f'{rel_path}: walk-through landed in the wrong Canvas module')
            live_ids = [int(item['id']) for item in sorted(client.list_module_items(module_id), key=lambda item: item['position'])]
            new_item_id = int(canvas_module_item_id)
            expected = list(prior_order)
            if source_item is not None:
                expected.insert(expected.index(source_item) + 1, new_item_id)
            if live_ids != expected:
                raise ValueError(f'{rel_path}: Canvas did not preserve source-adjacent module order')

        if fm.get('walkthrough_after') and canvas_module_item_id:
            client.update_module_item(module_id, int(canvas_module_item_id),
                                      {'published': bool(fm.get('publish', True))})
            live_item = client._request('GET', f'modules/{module_id}/items/{canvas_module_item_id}')
            if live_item.get('published') is not bool(fm.get('publish', True)):
                raise ValueError(f'{rel_path}: Canvas did not confirm walk-through module item visibility')

        pushed_at = utc_now()
        # State records where the item ACTUALLY lives: when a module change
        # could not be applied (unknown module item id), keep the old module.
        recorded_module_id = (
            existing.get("canvas_module_id") if module_move_blocked else module_id
        )
        entry = entry_for_push(
            artifact_id=artifact_id,
            rel_path=rel_path,
            artifact_type=canvas_artifact_type,
            canvas_id=canvas_id,
            canvas_page_url=canvas_page_url,
            canvas_module_id=recorded_module_id,
            canvas_module_item_id=canvas_module_item_id,
            hash_value=content_hash(md_path),
            pushed_at=pushed_at,
            source_commit=os.environ.get("GITHUB_SHA"),
            hosted_path=hosted_info["hosted_path"] if hosted_info["enabled"] else None,
            hosted_url=hosted_info["hosted_url"] if hosted_info["enabled"] else None,
            completion_requirement=completion_requirement_state_value(completion_requirement),
            source_type=artifact_type,
            delivery_mode=delivery_mode,
            external_state=store.external,
        )
        entry["canvas_payload_hash"] = new_payload_hash
        if existing.get('retired_assignment'):
            entry['retired_assignment'] = existing['retired_assignment']
        if rubric_changed:
            # Keep the old stored hash (or none) so the warning repeats until
            # the maintainer acknowledges via canvas_sync/ack_rubric.py.
            if existing.get("rubric_hash") is not None:
                entry["rubric_hash"] = existing["rubric_hash"]
        else:
            entry["rubric_hash"] = new_rubric_hash
        if fm.get("position") is not None:
            entry["position"] = fm["position"]
        artifacts[state_key] = entry
        if hosted_info["enabled"] and artifact_type != "module_header" and hosted_output_dir:
            if render_course:
                rendered = render_hosted_files(
                    manifest_path, hosted_output_dir,
                    discover_hosted_artifact_files(manifest_path),
                    manifest=manifest, state=deployment_state,
                )
                hosted_result = next(row for row in rendered["rendered"]
                                     if Path(row["file"]).resolve() == md_path.resolve())
            else:
                hosted_result = render_hosted_artifact(
                    md_path, manifest_path, hosted_output_dir,
                    manifest=manifest, state=deployment_state,
                )
            entry["hosted_hash"] = hosted_result["hosted_hash"]
            entry["hosted_last_rendered"] = pushed_at

        if store.external:
            live_state = fetch_canvas_state(client, entry)
            fingerprint = canvas_fingerprint(live_state, canvas_artifact_type)
            if fingerprint:
                entry["canvas_fingerprint"] = fingerprint

        artifacts[state_key] = entry
        deployment_state["last_sync"] = pushed_at
        store.save(deployment_state, state_path)

        push_result = {
            "action": action,
            "file": rel_path,
            "artifact_id": artifact_id,
            "canvas_id": canvas_id,
            "canvas_module_id": module_id,
            "state_path": str(state_path),
            "hosted_url": entry.get("hosted_url"),
        }
        if warnings:
            push_result["warnings"] = warnings
        return push_result


def main() -> int:
    load_dotenv()

    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument('--convert-concept-page', action='store_true',
                        help='Recoverably replace an empty concept assignment with its configured practice page.')
    parser.add_argument(
        "--state-dir",
        type=Path,
        help="External deployment-state checkout, for example a canvas-state branch worktree.",
    )
    parser.add_argument(
        "--hosted-output-dir",
        type=Path,
        help="Common Curriculum checkout root for rendering hosted HTML before saving state.",
    )
    args = parser.parse_args()

    try:
        result = push_artifact(
            args.file,
            args.manifest,
            state_dir=args.state_dir,
            hosted_output_dir=args.hosted_output_dir,
            convert_concept_page=args.convert_concept_page,
        )
        print(json.dumps(result, indent=2))
        return 0
    except ValueError as e:
        print(f"VALIDATION ERROR: {e}", file=sys.stderr)
        return 2
    except CanvasError as e:
        print(f"CANVAS ERROR: {e}", file=sys.stderr)
        return 3
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
