"""Render only the two unpublished CIS 502 practices using the standard hosted template.

This build writes local files only. It neither calls Canvas nor deploys a site.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import re
import shutil
from tempfile import TemporaryDirectory
from pathlib import Path
from urllib.parse import urlsplit

from canvas_sync.hosted_html import (
    _artifact_link_targets,
    artifact_hosted_info,
    discover_artifact_files,
    iframe_shell,
    render_hosted_artifact,
    with_context,
)
from canvas_sync.publish_targets import resolve_artifact_files, resolve_targets
from canvas_sync.schema import parse_frontmatter, validate_artifact

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parents[2]
MANIFEST = ROOT / "course2/manifests/production.json"
MODULE = "Build your restart brief"
CTI = "https://cti-courses.instructure.com"
PAGES = (("frame-the-problem", "Frame the problem", 18112),
         ("check-what-you-know", "Check what you know", 18113))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_binding(client):
    """Read-only check for an already authorized course 286 client. No auto-binding."""
    require(client.course_id == 286 and client.base_url.rstrip("/") == CTI,
            "Wrong Canvas instance or course")
    modules = [m for m in client.list_modules() if m.get("name") == MODULE]
    require(len(modules) == 1 and modules[0].get("published") is False,
            "Expected exactly one unpublished module")
    module = modules[0]
    items = sorted(client.list_module_items(module["id"]), key=lambda p: p["position"])
    require([p["id"] for p in items] == [item for _, _, item in PAGES],
            "Expected these two existing module items in order; no writes")
    result = {}
    for (slug, title, item_id), item in zip(PAGES, items, strict=True):
        require(item.get("type") == "Page" and item.get("title") == title
                and item.get("page_url") == slug and item.get("published") is False
                and not item.get("completion_requirement"), "Module item mismatch")
        page = client.get_page(slug)
        require(page.get("url") == slug and page.get("title") == title
                and page.get("published") is False and int(page.get("page_id", 0)) > 0,
                "Canvas page mismatch")
        result[slug] = {"canvas_page_id": page["page_id"], "canvas_module_id": module["id"],
                        "canvas_module_item_id": item_id, "published": False,
                        "canvas_body_sha256": sha256(page["body"].encode()).hexdigest()}
    return result


def render(out: Path, base_url: str, state_path: Path | None = None, *, pages: bool = False):
    host = urlsplit(base_url)
    require(host.scheme in {"http", "https"} and bool(host.hostname) and not host.username
            and not host.password and not host.query and not host.fragment, "Invalid preview URL")
    if pages:
        require(base_url.rstrip("/") == "https://profsathya.github.io/Common-Curriculum/deanza",
                "This release is limited to the approved CIS 502 Pages origin")
    else:
        require(not host.hostname.endswith(".github.io") and host.hostname != "github.io"
                and not host.hostname.endswith(".pages.dev"), "Use --pages to render for the approved production origin")
    loopback = host.hostname in {"localhost", "127.0.0.1", "::1"}
    require(host.scheme == "https" or loopback, "Use HTTPS for non-loopback preview")
    out = out.resolve()
    require(ROOT not in out.parents and ROOT != out, "Choose a private local folder outside the repo")
    require(not out.exists() or not any(out.iterdir()), "Choose an empty output folder")
    manifest = json.loads(MANIFEST.read_text())
    require(manifest["instance"]["course_id"] == 286
            and manifest["instance"]["base_url"].rstrip("/") == CTI, "Expected CTI 286")
    state = json.loads(state_path.read_text()) if state_path else None
    if state:
        require(state["instance"]["course_id"] == 286
                and state["instance"]["base_url"].rstrip("/") == CTI, "Wrong state")
    targets = _artifact_link_targets(MANIFEST, manifest, state)
    shared_back = manifest["hosted_html"]["base_url"].rstrip("/") + "/course2/sprint-0.html?context=web"
    manifest["hosted_html"]["base_url"] = base_url.rstrip("/")
    manifest["hosted_html"]["path_prefix"] = "deanza" if pages else "draft"
    paths = [SOURCE / "sprints/sprint-0" / (s + ".md") for s, _, _ in PAGES]
    rels = [p.relative_to(ROOT).as_posix() for p in paths]
    require(not resolve_artifact_files(ROOT, rels) and not resolve_targets(ROOT, rels),
            "Private draft entered production discovery")
    for path, (slug, title, _) in zip(paths, PAGES, strict=True):
        f, _ = parse_frontmatter(path)
        require(f["type"] == "page" and f["slug"] == slug and f["title"] == title
                and f["module"] == MODULE and f["publish"] is False
                and f["submission_type"] == "none" and f["completion_requirement"] == "none",
                "Unexpected private practice metadata")
        info = artifact_hosted_info(path, MANIFEST, manifest, f)
        # A copied course must never bounce readers into the two hidden CTI items.
        targets[f["artifact_id"]] = {"web": with_context(info["hosted_url"], "web")}
    # Keep the private Markdown out of release discovery. Validate a temporary
    # course-shaped copy so the standard validator sees every normal link target.
    out.parent.mkdir(parents=True, exist_ok=True)
    report = []
    with TemporaryDirectory(prefix="cis502-validation-", dir=out.parent) as tmp:
        stage = Path(tmp) / "course2"
        manifest_path = stage / "manifests/production.json"
        manifest_path.parent.mkdir(parents=True)
        manifest_path.write_text(json.dumps(manifest))
        for file in discover_artifact_files(MANIFEST):
            dest = stage / file.relative_to(MANIFEST.parents[1])
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, dest)
        for p in paths:
            dest = stage / p.relative_to(SOURCE)
            require(not dest.exists(), "Private source collides with ordinary artifact")
            shutil.copyfile(p, dest)
        shells = out / "Canvas iframe shells"
        shells.mkdir(parents=True)
        for p, (slug, title, item) in zip(paths, PAGES, strict=True):
            copied = stage / p.relative_to(SOURCE)
            errors = validate_artifact(copied)
            require(not errors, str(errors))
            result = render_hosted_artifact(copied, manifest_path, out, manifest=manifest,
                                            state=state, artifact_links=targets)
            output = Path(result["output_path"])
            # Standalone context should return to the existing course index,
            # not a generated draft index. Canvas already hides this link.
            contents, n = re.subn(r'(<a class="back-link" href=")[^"]+(")',
                                  lambda m: m[1] + shared_back + m[2],
                                  output.read_text())
            require(n == 1, "Unexpected standard Back to Module markup")
            require("cti-courses.instructure.com" not in contents and "/courses/286/" not in contents,
                    "Practice links must stay portable; use sibling HTML for reading pages")
            output.write_text(contents)
            body = iframe_shell(result["hosted_url"], title)
            require(body.count("<iframe") == 1 and body.count("</iframe>") == 1, "Unexpected Canvas shell")
            (shells / (slug + ".html")).write_text(body + "\n")
            report.append({"source": p.relative_to(ROOT).as_posix(), "canvas_page_url": slug,
                           "canvas_module_item_id": item, "published": False,
                           "output": output.relative_to(out).as_posix(),
                           "iframe_src": with_context(result["hosted_url"], "canvas"),
                           "sha256": sha256(output.read_bytes()).hexdigest()})
    (out / "review.json").write_text(json.dumps({"planned_only": True, "canvas_writes": 0,
                                                "automatic_publish_targets": [], "pages": report},
                                               indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--base-url", default="http://127.0.0.1:8765/draft")
    parser.add_argument("--state", type=Path, help="Optional read-only snapshot of course 286 deployment state")
    parser.add_argument("--pages", action="store_true", help="Render locally for the approved Pages origin")
    args = parser.parse_args()
    render(args.output, args.base_url, args.state, pages=args.pages)


if __name__ == "__main__":
    main()
