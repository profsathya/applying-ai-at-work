"""Release contracts for the two entry points to the same CIS 502 project."""
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from xml.etree import ElementTree as ET
import zipfile

from canvas_sync.completion import completion_requirement_for
from canvas_sync.hosted_html import discover_artifact_files, render_hosted_files
from canvas_sync.schema import parse_frontmatter


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "course2/manifests/production.json"


class TestedFramePath(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = {}
        for path in discover_artifact_files(MANIFEST):
            fm, body = parse_frontmatter(path)
            if fm["type"] != "module_header":
                cls.items[fm["slug"]] = (path, fm, body)

    def test_one_file_per_grade_and_no_review_booking_lock(self):
        graded, progress, reflections = [], [], []
        for slug, (_, fm, _) in self.items.items():
            if fm["type"] != "assignment" or not fm["publish"]:
                continue
            self.assertEqual(fm["allowed_extensions"], ["docx"], slug)
            self.assertEqual(completion_requirement_for(fm, "assignment"), {"type": "must_submit"}, slug)
            self.assertEqual(fm["grading_type"], "pass_fail", slug)
            if fm["points"]:
                self.assertFalse(fm.get("omit_from_final_grade"), slug)
                self.assertEqual(fm["points"], 50)
                graded.append((fm["week"], slug))
            else:
                self.assertTrue(fm["omit_from_final_grade"], slug)
                (reflections if slug.endswith("-reflection") else progress).append(fm["week"])
        self.assertEqual(sorted(graded), [
            (2, "problem-frame-tested"), (3, "options-and-direction"),
            (6, "heres-my-first-version"), (8, "what-i-changed-and-why"),
            (10, "the-story-and-the-reflection"),
        ])
        self.assertEqual(sorted(progress), [1, 4, 5, 7])
        self.assertEqual(sorted(reflections), [2, 4, 6, 8])
        _, review, body = self.items["schedule-a-15-minute-check-in"]
        self.assertIsNone(completion_requirement_for(review, "page"))
        for text in ("written feedback", "Week 2", "Week 4", "request another reviewer"):
            self.assertIn(text, body)

    def test_learner_path_does_not_require_a_501_upload_or_send_the_frame_to_ai(self):
        _, fm, body = self.items["problem-frame-tested"]
        config = fm["guided_assignment"]
        self.assertFalse(config.get("feedback_endpoint"))
        self.assertEqual([task["id"] for task in config["tasks"]],
                         ["cost", "gap", "assumption", "baseline", "requirements"])
        self.assertTrue(all(task["feedback_enabled"] is False for task in config["tasks"]))
        for text in ("restart brief", "Readiness Report", "No baseline yet?", "two to four needs"):
            self.assertIn(text, body)
        _, _, first_version = self.items["heres-my-first-version"]
        self.assertIn("week 4 plan", first_version)
        self.assertIn("rough test", first_version)

    def test_active_maps_skip_the_archived_upload_even_on_partial_render(self):
        slug = "first-draft-of-the-plan"
        path, archived, _ = self.items[slug]
        self.assertEqual(archived["artifact_id"], "cis502-first-draft-of-the-plan")
        self.assertFalse(archived["publish"])
        self.assertIsNone(completion_requirement_for(archived, "assignment"))
        files = [path, self.items["problem-frame-tested"][0], self.items["options-and-direction"][0]]
        with tempfile.TemporaryDirectory() as tmp:
            render_hosted_files(MANIFEST, Path(tmp), files)
            root = Path(tmp) / "deanza/course2"
            progress = json.loads((root / "progress-map.json").read_text())
            self.assertEqual(progress["canvasCourseId"], 286)
            self.assertNotIn(slug, [entry["slug"] for entry in progress["items"]])
            second = [entry["slug"] for entry in progress["items"] if entry["sprint"] == 2]
            self.assertEqual(second, ["compare-ways-to-close-the-gap", "options-and-direction",
                                      "plan-a-version-you-can-try", "challenge-the-plan",
                                      "draft-solution-design", "sprint-2-reflection"])
            for name in ("home.html", "index.html", "sprint-2.html"):
                self.assertNotIn(slug, (root / name).read_text())
            old = (root / f"assignments/{slug}.html").read_text()
            self.assertIn("nothing to turn in", old)
            self.assertNotIn("walk-download", old)
            frame = (root / "assignments/problem-frame-tested.html").read_text()
            self.assertIn("AI feedback is off", frame)
            self.assertNotIn("root.WalkthroughDocx.build = function", frame)
            options = (root / "assignments/options-and-direction.html").read_text()
            self.assertIn("root.WalkthroughDocx.build = function", options)

    @unittest.skipUnless(shutil.which("node"), "Node required for Word exporter")
    def test_options_docx_describes_both_paths_without_changing_feedback_keys(self):
        config = self.items["options-and-direction"][1]["guided_assignment"]
        js = """
            for (const file of ['walkthrough-tables', 'walkthrough-docx', 'walkthrough-docx-labels']) {
              require(process.argv[1] + '/' + file + '.js');
            }
            const config = JSON.parse(require('fs').readFileSync(0, 'utf8'));
            const t = config.tasks[0], row = t.rows.find(r => r.id === 'requirement');
            const answers = {'options.requirement.one':'From my restart brief',
                             'options.requirement.two':'From my earlier frame'};
            (async () => {
              const doc = WalkthroughDocx.build({title:'Options',tasks:config.tasks}, answers);
              const raw = WalkthroughTables.rowResponse(t, row, answers);
              if (!raw.includes('Which 501 requirement it serves')) process.exit(1);
              process.stdout.write(Buffer.from(await doc.arrayBuffer()));
            })();
        """
        result = subprocess.run(["node", "-e", js, str(ROOT / "canvas_sync/assets")],
                                input=json.dumps(config).encode(), capture_output=True, check=True)
        with zipfile.ZipFile(io.BytesIO(result.stdout)) as doc:
            text = " ".join(ET.fromstring(doc.read("word/document.xml")).itertext())
        for part in ("Requirement fit (501 Section 4a or restart brief item 3)",
                     "From 501 Section 4a or restart brief item 3",
                     "From my restart brief", "From my earlier frame"):
            self.assertIn(part, text)
        self.assertNotIn("Which 501 requirement it serves", text)
