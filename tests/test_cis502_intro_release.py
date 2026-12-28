"""Insert CIS 502 introductions without republishing existing assignments."""
from hashlib import sha256
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import yaml

from canvas_sync.canvas_client import CanvasClient
from canvas_sync.item_sequence import source_sequences
from canvas_sync.publish_changed import publish_manifest
from canvas_sync.schema import parse_frontmatter
from canvas_sync.state import empty_state_from_manifest, state_path_for_manifest


ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "course2"
MANIFEST = COURSE / "manifests/production.json"
SPRINTS = (3, 4, 5)


class IntroReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        home = yaml.safe_load((COURSE / "homepage.yaml").read_text(encoding="utf-8"))
        cls.rows = {}
        for n in SPRINTS:
            module = next(m for m in home["modules"] if m["sprint"] == n)
            slugs = [i["slug"] for g in module["groups"] for i in g["items"]]
            paths = (COURSE / f"sprints/sprint-{n}").glob("*.md")
            by_slug = {p.stem: (p, *parse_frontmatter(p)) for p in paths}
            cls.rows[n] = [by_slug[slug] for slug in slugs]

    def test_header_is_not_a_module_item_and_existing_slots_stay_put(self):
        for n, rows in self.rows.items():
            with self.subTest(sprint=n):
                paths = (COURSE / f"sprints/sprint-{n}").glob("*.md")
                items = [(p, parse_frontmatter(p)[0]) for p in paths]
                sequence = source_sequences(items)
                self.assertEqual(len(sequence), len(rows))
                _, intro, body = rows[0]
                self.assertTrue(intro["slug"].startswith("introduction-"))
                self.assertEqual((intro["type"], intro["completion_requirement"]), ("page", "must_view"))
                self.assertIn(f"(artifact:{rows[1][1]['artifact_id']})", body)
                # Before the insertion these readings and assignments already occupied slots 2 onward.
                for position, (_, fm, _) in enumerate(rows, 1):
                    self.assertEqual(fm["position"], position, fm["slug"])
                    self.assertTrue(fm["learner_labels"])
                    self.assertEqual(sequence[fm["artifact_id"]], (position, len(rows)))

    def test_first_release_creates_only_pages_and_module_items(self):
        state = empty_state_from_manifest(json.loads(MANIFEST.read_text(encoding="utf-8")))
        client = Mock(spec_set=CanvasClient)
        modules, live, pages, selected = [], {}, {}, set()
        for n, rows in self.rows.items():
            modules.append({"id": n, "name": rows[0][1]["module"], "published": True})
            live[n] = []
            for position, (path, fm, _) in enumerate(rows, 1):
                local = path.relative_to(ROOT).as_posix()
                selected.add(local)
                if position == 1:
                    continue  # No recorded identity yet for the new page.
                item_id = n * 100 + position
                live[n].append({"id": item_id, "position": position * 10,
                                "type": fm["type"].title(), "published": True})
                # Reconstruct the previous slot independently of the candidate frontmatter.
                prior = path.read_bytes().replace(b"\nposition: %d\n" % fm["position"],
                                                 b"\nposition: %d\n" % position, 1)
                state["artifacts"][fm["artifact_id"]] = {
                    "artifact_id": fm["artifact_id"], "local_path": local,
                    "canvas_type": fm["type"], "canvas_id": item_id, "content_hash": sha256(prior).hexdigest(),
                    "canvas_module_id": n, "canvas_module_item_id": item_id, "position": position,
                }

        def create_page(payload):
            key = f"intro-{len(pages)}"
            pages[key] = dict(payload, page_id=1000 + len(pages), url=key)
            return pages[key]

        def add_item(module_id, **kwargs):
            self.assertEqual(kwargs["content_type"], "Page")
            self.assertEqual(kwargs["position"], 1)
            self.assertEqual(kwargs["completion_requirement"], {"type": "must_view"})
            self.assertIn(kwargs["page_url"], pages)
            item = {"id": module_id * 100 + 1, "position": 1, "type": "Page", "published": True}
            live[module_id].insert(0, item)
            return item

        client.list_modules.return_value = modules
        client.list_module_items.side_effect = live.__getitem__
        client.create_page.side_effect = create_page
        client.get_page.side_effect = pages.__getitem__
        client.add_module_item.side_effect = add_item
        with tempfile.TemporaryDirectory() as tmp, patch.object(CanvasClient, "from_env", return_value=client):
            state_dir = Path(tmp) / "state"
            path = state_path_for_manifest(MANIFEST, state_dir)
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps(state), encoding="utf-8")
            result = publish_manifest(MANIFEST, state_dir, dry_run=False, check_drift=True,
                                      require_state=True, only_files=selected, hosted_output_dir=Path(tmp) / "site")
            saved = json.loads(path.read_text(encoding="utf-8"))["artifacts"]
        self.assertEqual(result["failed"], [])
        self.assertEqual(result["drifted"], [])
        self.assertEqual(len(result["changed"]), 3)
        self.assertCountEqual([row["artifact_id"] for row in result["published"]],
                              [rows[0][1]["artifact_id"] for rows in self.rows.values()])
        self.assertEqual(client.create_page.call_count, 3)
        self.assertEqual(client.add_module_item.call_count, 3)
        client.update_assignment.assert_not_called()
        allowed = {"list_modules", "list_module_items", "create_page", "get_page", "add_module_item"}
        self.assertEqual({call[0] for call in client.method_calls} - allowed, set())
        for key, entry in state["artifacts"].items():
            self.assertEqual(saved[key], entry)
        for n, rows in self.rows.items():
            expected = [n * 100 + i for i in range(1, len(rows) + 1)]
            self.assertEqual(result["verified_order"][str(n)], expected)
