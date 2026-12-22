"""Keep the two-week CIS 502 entry route scoped, navigable and non-graded."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from urllib.parse import urlsplit

import json
import yaml

from canvas_sync.hosted_html import discover_artifact_files, render_hosted_files
from canvas_sync.publish_targets import resolve_artifact_files, resolve_targets
from canvas_sync.schema import parse_frontmatter

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "course2"
MANIFEST = COURSE / "manifests/production.json"
PRACTICE = COURSE / "review/catch-up"
SPRINT0 = ("welcome-to-cis-502", "your-path-through-cis-502", "set-up-your-502-dojo",
           "prepare-for-your-kickoff", "schedule-a-15-minute-check-in", "personalize-your-ai-coach")
WEEK1 = ("501-bridge-find-a-problem", "501-bridge-listen-to-stakeholders", "501-bridge-revise-your-frame",
         "501-bridge-draft-problem-frame")
WEEK2 = ("501-bridge-test-baseline", "501-bridge-define-requirements", "501-bridge-readiness-review",
         "501-bridge-tested-problem-frame")
INTRO = "introduction-choose-a-direction"
CHECK = "return-to-your-problem"
HANDOFFS = (SPRINT0[1], SPRINT0[2], SPRINT0[3], SPRINT0[5], WEEK2[2])
WEEK_TITLES = ("If you didn’t take 501, start here · Week 1: Frame a real problem",
               "If you didn’t take 501, start here · Week 2: Test your frame")
RETIRED = ("frame-the-problem", "check-what-you-know")
MEDIA = (
    (6, 14, "sprint-1-welcome-v2"),
    (6, 15, "sprint-3-welcome-v2"),
    (7, 16, "sprint-2-welcome-v2"),
    (7, 8, "sprint-4-welcome-v2"),
)


class Page(HTMLParser):
    def __init__(self, path: Path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.media = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs)
        if tag in {"source", "track"} and attrs.get("src"):
            self.media.append(attrs)


class WinterRoute(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = discover_artifact_files(MANIFEST)
        cls.items = {}
        for path in cls.files:
            fm, body = parse_frontmatter(path)
            cls.items[fm["slug"]] = (path, fm, body)

    def test_only_two_newcomer_modules_have_order_and_no_new_counting_grade(self):
        self.assertEqual(json.loads(MANIFEST.read_text())["instance"]["course_id"], 286)
        home = yaml.safe_load((COURSE / "homepage.yaml").read_text())
        order = [m["sprint"] for m in sorted(home["modules"], key=lambda m: m.get("order", m["sprint"]))]
        self.assertEqual(order, [0, 6, 7, 1, 2, 3, 4, 5])
        for number, expected in ((0, SPRINT0), (6, WEEK1), (7, WEEK2)):
            module = next(m for m in home["modules"] if m["sprint"] == number)
            rows = [row["slug"] for group in module["groups"] for row in group["items"]]
            self.assertEqual(rows, list(expected))
            pages = sorted((fm["position"], fm) for _, fm, _ in self.items.values()
                           if fm["sprint"] == number and fm["type"] != "module_header")
            self.assertEqual([fm["slug"] for _, fm in pages], list(expected))
            self.assertEqual([pos for pos, _ in pages], list(range(2, len(expected)+2)))
            for pos, fm in pages:
                self.assertFalse({"due", "due_at", "unlock_at", "lock_at"} & fm.keys())
                if number in (6, 7) and pos == 5:
                    self.assertEqual(fm["type"], "assignment")
                    self.assertEqual(fm["submission_type"], "file_upload")
                    self.assertEqual(fm["allowed_extensions"], ["docx"])
                    self.assertEqual(fm["completion_requirement"], "must_submit")
                    self.assertEqual(fm["points"], 0)
                    self.assertEqual(fm["grading_type"], "pass_fail")
                    self.assertTrue(fm["omit_from_final_grade"])
                    guide = fm["guided_assignment"]
                    self.assertTrue(guide["standalone"])
                    self.assertEqual(guide["presentation"], "walkthrough")
                    self.assertEqual(guide["export_filename"], "cis502-restart-brief.docx")
                    self.assertTrue(all(t["feedback_enabled"] is False for t in guide["tasks"]))
                else:
                    self.assertEqual(fm["type"], "page")
                    self.assertEqual(fm.get("submission_type", "none"), "none")
                    self.assertIn(fm["completion_requirement"], ("none", "must_view") if number == 0 else ("must_view",))
                    self.assertNotIn("points", fm)
        for _, fm, _ in self.items.values():
            if fm["slug"] not in {"501-bridge-week-1", "501-bridge-week-2"}:
                self.assertFalse({"prerequisite_modules", "module_unlock_at", "require_sequential_progress"} & fm.keys())
        for n, title in enumerate(WEEK_TITLES, 1):
            header = self.items[f"501-bridge-week-{n}"][1]
            self.assertEqual(header["title"], title)
            self.assertEqual(header["module"], title)
            self.assertEqual(header["type"], "module_header")
            self.assertTrue(header["require_sequential_progress"])
            self.assertEqual(header.get("prerequisite_modules", []), [] if n == 1 else ["cis502-501-bridge-week-1"])
            self.assertNotIn("module_unlock_at", header)
        counting = [fm for _, fm, _ in self.items.values() if fm["type"] == "assignment"
                    and fm.get("publish", True) and fm.get("points", 0) and not fm.get("omit_from_final_grade")]
        self.assertEqual(len(counting), 5)

    def test_returning_and_newcomer_reviews_remain_distinct(self):
        route = self.items["your-path-through-cis-502"][2]
        for phrase in ("recorded Pass in both courses", "Passing CIS 502 alone", "Skip both catch-up modules",
                       "Ready for Sprint 1", "6–8 hours of active work", "self-paced", "Jan 18–31",
                       "Feb 1–7", "Feb 8–14", "Mar 15–26", "March 26, 2027"):
            self.assertIn(phrase, route)
        returning, newcomer = route.split("### I’ve passed CIS 501")[1].split(
            "### I haven’t passed CIS 501 and I’m staying in 502")
        self.assertIn(f"artifact:cis502-{INTRO}", returning)
        self.assertNotIn(f"artifact:cis502-{INTRO}", newcomer)
        self.assertNotIn("artifact:cis502-501-bridge", returning)
        self.assertLess(newcomer.index("artifact:cis502-501-bridge-find-a-problem"),
                        newcomer.index("artifact:cis502-501-bridge-test-baseline"))
        self.assertNotIn("artifact:cis502-501-bridge-readiness-review", newcomer)
        kickoff = self.items["prepare-for-your-kickoff"][2]
        self.assertEqual(self.items["prepare-for-your-kickoff"][1]["completion_requirement"], "must_view")
        self.assertIn("kickoff is optional", kickoff)
        self.assertIn("nothing to upload", kickoff)
        self.assertIn("written feedback", kickoff)
        review = self.items[WEEK2[2]][2]
        for phrase in ("**submission comments**", "Don’t send a second copy in Inbox",
                       "Revise", "Ready for Sprint 1", "not a decision", "backup reviewer"):
            self.assertIn(phrase, review)
        self.assertIn(f"artifact:cis502-{INTRO}", review.partition("Once cleared,")[2])
        draft = self.items[WEEK1[-1]][2]
        self.assertIn("this same document", draft)
        self.assertIn("as soon as you submit", draft)
        tested = self.items[WEEK2[-1]][2]
        self.assertIn("one updated Word document", tested)
        self.assertIn("it doesn’t clear your frame", tested)
        self.assertIn("update the same file and resubmit here", tested)
        self.assertIn("before you use it in the shared project", tested)
        self.assertIn("Took the 502 onramp?", self.items[CHECK][2])

    def test_both_routes_enter_sprint_one_at_the_introduction(self):
        # Canvas supplies Next from the published module order.
        pages = sorted((fm["position"], fm["slug"]) for _, fm, _ in self.items.values()
                       if fm["sprint"] == 1 and fm["type"] != "module_header" and fm["publish"])
        self.assertEqual(pages[:2], [(2, INTRO), (3, CHECK)])
        intro = self.items[INTRO][1]
        self.assertEqual(intro["completion_requirement"], "must_view")
        for slug in HANDOFFS:
            with self.subTest(slug=slug):
                body = self.items[slug][2]
                self.assertEqual(body.count(f"[{intro['title']}](artifact:{intro['artifact_id']})"), 1)
                self.assertNotIn(f"artifact:cis502-{CHECK}", body)

    def test_bridge_teaches_both_candidate_frames_and_a_real_current_practice(self):
        lesson = self.items[WEEK1[0]][2]
        self.assertLess(lesson.index("Draft two seven-part frames"), lesson.index("Test, widen, then choose"))
        for phrase in ("Write without AI first", "For **each** frame", "Save both first drafts", "safe way to investigate"):
            self.assertIn(phrase, lesson)
        measurement = self.items[WEEK2[0]][2]
        for phrase in ("most likely to be wrong", "Go look at what people already use", "Record where and when", "full revised frame"):
            self.assertIn(phrase, measurement)
        self.assertIn("what fixing the gap would ask", self.items[WEEK2[1]][2])

    def test_scope_excludes_the_unmapped_legacy_practices(self):
        drafts = [str((PRACTICE / "sprints/sprint-0" / (slug + ".md")).relative_to(ROOT)) for slug in RETIRED]
        self.assertFalse(resolve_targets(ROOT, drafts))
        self.assertFalse(resolve_artifact_files(ROOT, drafts))
        selected = [p.relative_to(ROOT).as_posix() for p in self.files]
        self.assertEqual(resolve_targets(ROOT, selected), ["course2/manifests/production.json"])
        self.assertFalse(set(RETIRED) & self.items.keys())
        for _, _, body in self.items.values():
            for slug in RETIRED:
                self.assertNotIn(f"{slug}.html", body)

    def test_native_routes_render_from_state_and_keep_work_private(self):
        # Deterministic fixture IDs only. The real release must resolve them from Canvas.
        slugs = (*SPRINT0, *WEEK1, *WEEK2, INTRO, CHECK)
        fake_ids = {slug: 80000+i for i, slug in enumerate(slugs)}
        st = {"artifacts": {self.items[slug][1]["artifact_id"]: {
            "canvas_type": self.items[slug][1]["type"], "canvas_module_item_id": fake_ids[slug], "canvas_page_url": slug
        } for slug in slugs}}
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            render_hosted_files(MANIFEST, out, [self.items[s][0] for s in slugs], state=st)
            folder = out / "deanza/course2"
            section = lambda s: "assignments" if self.items[s][1]["type"] == "assignment" else "activities"
            page = {s: Page(folder / section(s) / (s + ".html")) for s in slugs}
            home = Page(folder / "home.html")

            def assert_native(source, dest):
                native = f"https://cti-courses.instructure.com/courses/286/modules/items/{fake_ids[dest]}"
                link = next((a for a in source.links if a.get("data-canvas-href") == native), None)
                self.assertIsNotNone(link, f"Missing native link to {dest}")
                self.assertEqual(link["data-canvas-target"], "_top")
                fallback = urlsplit(link["href"])
                self.assertTrue(fallback.path.endswith(f"{section(dest)}/{dest}.html"))
                self.assertEqual(fallback.query, "context=web")
            assert_native(home, SPRINT0[0])
            for slug in HANDOFFS:
                with self.subTest(slug=slug):
                    assert_native(page[slug], INTRO)
                    if slug in SPRINT0:
                        assert_native(page[slug], WEEK1[0])
            assert_native(page[WEEK1[2]], WEEK1[-1])
            assert_native(page[WEEK2[2]], WEEK2[-1])
            assert_native(home, WEEK1[-1])
            assert_native(home, WEEK2[-1])

            html = (folder / "home.html").read_text()
            self.assertLess(html.index(WEEK_TITLES[0]), html.index(WEEK_TITLES[1]))
            self.assertLess(html.index(WEEK_TITLES[1]), html.index("Sprint 1 · Choose a direction"))
            for a,b in ((SPRINT0[0], SPRINT0[1]), (SPRINT0[1], SPRINT0[2]),
                        (WEEK1[0], WEEK1[1]), (WEEK1[1], WEEK1[2]),
                        (WEEK2[0], WEEK2[1]), (WEEK2[1], WEEK2[2])):
                self.assertIn("data-native-canvas-navigation", (folder / "activities" / (a+".html")).read_text())
                self.assertTrue(any(l.get("href")==b+".html" and "back-link" in l.get("class","")
                                    for l in page[a].links))
            self.assertIn("restart-brief-template", page[WEEK2[2]].ids)
            self.assertIn("review-checklist", page[WEEK2[2]].ids)
            for slug in (*WEEK1[:3], *WEEK2[:3]):
                body = (folder / "activities" / (slug + ".html")).read_text()
                self.assertNotIn("<textarea", body)
                self.assertNotIn("walkthrough-feedback", body)
                self.assertNotIn("<form", body)
                for asset in page[slug].media:
                    self.assertTrue((folder / "activities" / asset["src"]).is_file(), asset)
            for slug in (WEEK1[-1], WEEK2[-1]):
                body = (folder / "assignments" / (slug + ".html")).read_text()
                self.assertIn("Download as Word document", body)
                self.assertIn("cis502-restart-brief.docx", body)
                self.assertIn("Start Assignment", body)
                self.assertIn("Submit Assignment", body)

    def test_videos_preserve_cis501_captions_and_add_a_clearance_example(self):
        for new, old, name in MEDIA:
            for ext in (".mp4", ".vtt"):
                source = ROOT / f"course1/sprints/sprint-{old}/assets/sprint-intro" / (name+ext)
                new_path = COURSE / f"sprints/sprint-{new}/assets" / (name+ext)
                self.assertEqual(new_path.read_bytes(), source.read_bytes())
        video = COURSE / "sprints/sprint-7/assets/readiness-example.mp4"
        self.assertGreater(video.stat().st_size, 20_000)
        vtt = video.with_suffix(".vtt").read_text()
        self.assertTrue(vtt.startswith("WEBVTT\n"))
        self.assertIn("Ready for Sprint 1", vtt)
