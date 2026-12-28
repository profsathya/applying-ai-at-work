"""Release contracts for the two entry points to the same CIS 502 project."""
from copy import deepcopy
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
from canvas_sync.schema import parse_frontmatter, validate_guided_assignment
from canvas_sync.walkthrough import render_walkthrough_body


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
        graded, progress, reflections, bridge = [], [], [], []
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
                if fm["sprint"] in (6, 7):
                    bridge.append((fm["week"], slug))
                else:
                    (reflections if slug.endswith("-reflection") else progress).append(fm["week"])
        self.assertEqual(sorted(graded), [
            (2, "problem-frame-tested"), (3, "options-and-direction"),
            (6, "heres-my-first-version"), (8, "what-i-changed-and-why"),
            (10, "the-story-and-the-reflection"),
        ])
        self.assertEqual(sorted(progress), [1, 4, 5, 7])
        self.assertEqual(sorted(reflections), [2, 4, 6, 8])
        self.assertEqual(sorted(bridge), [
            (1, "501-bridge-draft-problem-frame"),
            (2, "501-bridge-tested-problem-frame"),
        ])
        _, review, body = self.items["schedule-a-15-minute-check-in"]
        self.assertIsNone(completion_requirement_for(review, "page"))
        for text in ("written feedback", "Week 2", "Week 4", "request another reviewer"):
            self.assertIn(text, body)

    def test_learner_path_does_not_require_a_501_upload_or_send_the_frame_to_ai(self):
        _, fm, body = self.items["problem-frame-tested"]
        config = fm["guided_assignment"]
        self.assertFalse(config.get("feedback_endpoint"))
        self.assertEqual([task["id"] for task in config["tasks"]],
                         ["cost", "gap", "assumption", "baseline", "requirements", "requirement-table", "dojo-test", "next-check"])
        self.assertEqual(config["tasks"][4]["kind"], "response")  # Preserve the existing saved answer key.
        self.assertEqual(config["tasks"][5]["kind"], "table")
        self.assertEqual(len(config["tasks"][5]["rows"]), 4)
        self.assertTrue(all(task["feedback_enabled"] is False for task in config["tasks"]))
        for text in ("Restart brief", "Readiness Report", "No baseline yet?", "two to four requirements"):
            self.assertIn(text, body)
        _, _, first_version = self.items["heres-my-first-version"]
        self.assertIn("week 4 plan", first_version)
        self.assertIn("rough test", first_version)

    def test_reflections_use_five_existing_questions_without_ai_or_an_extra_file(self):
        questions = [
            "What stuck with you, and what was hard?",
            "Did AI help you do something you couldn’t have done on your own?",
            "What did you bring that AI couldn’t?",
            "What did you notice about how you work?",
            "How did the pace and workload feel this sprint?",
        ]
        for sprint in range(1, 5):
            slug = f"sprint-{sprint}-reflection"
            _, fm, body = self.items[slug]
            with self.subTest(slug=slug):
                self.assertEqual(fm["artifact_id"], f"cis502-{slug}")
                self.assertEqual(fm["title"], f"Sprint {sprint} Reflection")
                self.assertEqual(fm["delivery_mode"], "guided_assignment")
                config = fm["guided_assignment"]
                self.assertTrue(config["independent_reflection"])
                self.assertTrue(config["standalone"])
                self.assertTrue(config["stacked_tables"])
                self.assertEqual(config["export_filename"], f"cis502-s{sprint}-reflection.docx")
                self.assertFalse(config.get("feedback_endpoint"))
                task, = config["tasks"]
                self.assertFalse(task["feedback_enabled"])
                prompts = [row["cells"][0]["text"].splitlines()[0] for row in task["rows"]]
                self.assertEqual(prompts, questions)
                html = render_walkthrough_body(fm, "", {})
                self.assertEqual(html.count('data-walk-answer="'), 5)
                self.assertEqual(html.count('id="walk-download"'), 1)
                self.assertNotIn('data-walk-feedback="', html)
                self.assertNotIn("Your instructor marks Complete", html)
                self.assertNotIn("Put any required evidence", html)
                self.assertIn("How to complete this reflection", html)
                self.assertNotIn("Canvas Walkthrough", html)
                for phrase in ("without AI", "File Upload", "Submit Assignment", "including your own"):
                    self.assertIn(phrase, html)
                # Sprint 1 plays the submission video on the page; later reflections link to it.
                self.assertTrue("submit-a-canvas-walkthrough.mp4" in body
                                or "artifact:cis502-welcome-to-cis-502" in body)
                self.assertIn("Sprint 5", body)
        _, _, guide = self.items["pick-the-story-evidence"]
        self.assertIn("Your Sprint 1–4 reflections and project log", guide)
        self.assertIn("Don’t upload those files again", guide)
        _, _, final = self.items["the-story-and-the-reflection"]
        self.assertIn("Read your Sprint 1–4 reflections", final)
        self.assertIn("don’t need to upload those notes again", final)

    def test_independent_reflections_reject_ai_or_non_word_configuration(self):
        _, fm, _ = self.items["sprint-1-reflection"]
        self.assertEqual(validate_guided_assignment("reflection", fm), [])
        for bad in ({"feedback_endpoint": "https://example.invalid/.netlify/functions/walkthrough-feedback"},
                    {"submission_format": "pdf_from_document"}, {"presentation": "reading"}):
            changed = deepcopy(fm)
            changed["guided_assignment"].update(bad)
            errors = validate_guided_assignment("reflection", changed)
            self.assertTrue(any("independent_reflection" in error for error in errors), bad)

        for target in ("task", "row"):
            changed = deepcopy(fm)
            task = changed["guided_assignment"]["tasks"][0]
            item = task if target == "task" else task["rows"][0]
            item["feedback_enabled"] = True
            errors = validate_guided_assignment("reflection", changed)
            self.assertTrue(any("independent_reflection" in error for error in errors), target)

    def test_readiness_gap_and_direction_lead_to_the_same_week_one_check(self):
        for slug, phrases in [
            ("prepare-for-your-kickoff", ("Part 4: What I still need to learn", "Part 5: My direction", "Restart brief")),
            ("return-to-your-problem", ("Readiness Report Parts 4 and 5", "Readiness and next check", "Took the 502 onramp?")),
        ]:
            for phrase in phrases:
                self.assertIn(phrase, self.items[slug][2])
        for slug in ["where-im-starting", "problem-frame-tested"]:
            self.assertIn("submit-a-canvas-walkthrough.mp4", self.items[slug][2])
        welcome = self.items["welcome-to-cis-502"][2]
        self.assertIn("submit-a-canvas-walkthrough.mp4", welcome)
        self.assertIn("Leave your name out", welcome)

    def test_welcome_explains_the_five_graded_files_without_point_values(self):
        welcome = self.items["welcome-to-cis-502"][2]
        self.assertIn("**Pass**", welcome)
        self.assertIn("**Needs resubmission**", welcome)
        self.assertIn("2, 3, 6, 8 and 10", welcome)
        self.assertNotRegex(welcome, r"\*\*(?:Complete|Incomplete)\*\*|\b\d+ points?\b")

    def test_sprint_one_card_follows_the_published_module_order(self):
        ordered = sorted((fm["position"], slug) for slug, (_, fm, _) in self.items.items()
                         if fm["sprint"] == 1 and fm["publish"])
        slugs = [slug for _, slug in ordered]
        self.assertEqual(slugs[:2], ["introduction-choose-a-direction", "return-to-your-problem"])
        with tempfile.TemporaryDirectory() as tmp:
            render_hosted_files(MANIFEST, Path(tmp), [])
            root = Path(tmp) / "deanza/course2"
            for name in ("home.html", "index.html", "sprint-1.html"):
                with self.subTest(page=name):
                    page = (root / name).read_text()
                    links = [f'/{slug}.html?context=web"' for slug in slugs]
                    for link in links:
                        self.assertEqual(page.count(link), 1, link)
                    self.assertEqual(sorted(links, key=page.index), links)
            self.assertNotIn("Additional items", (root / "sprint-1.html").read_text())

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
        for part in ("Requirement fit",
                     "Which need from Tested problem frame does each option meet, and which does it strain?",
                     "From my restart brief", "From my earlier frame"):
            self.assertIn(part, text)
        self.assertNotIn("Which 501 requirement it serves", text)
