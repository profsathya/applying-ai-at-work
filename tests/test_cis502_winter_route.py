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
WEEK1 = ("501-bridge-find-a-problem", "501-bridge-listen-to-stakeholders", "501-bridge-revise-your-frame")
WEEK2 = ("501-bridge-test-baseline", "501-bridge-define-requirements", "501-bridge-readiness-review")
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

    def test_two_modules_enter_before_sprint_one_without_a_new_lock_or_grade(self):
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
            for _, fm in pages:
                self.assertEqual(fm["type"], "page")
                self.assertEqual(fm.get("submission_type", "none"), "none")
                self.assertIn(fm["completion_requirement"], ("none", "must_view") if number == 0 else ("none",))
                self.assertFalse({"due", "due_at", "unlock_at", "lock_at", "points"} & fm.keys())
        for _, fm, _ in self.items.values():
            self.assertFalse({"prerequisite_modules", "module_unlock_at", "require_sequential_progress"} & fm.keys())
        for n, title in enumerate(WEEK_TITLES, 1):
            header = self.items[f"501-bridge-week-{n}"][1]
            self.assertEqual(header["title"], title)
            self.assertEqual(header["module"], title)
            self.assertEqual(header["type"], "module_header")

    def test_returning_and_newcomer_reviews_remain_distinct(self):
        route = self.items["your-path-through-cis-502"][2]
        for phrase in ("recorded Pass in both courses", "Passing CIS 502 alone", "Skip both catch-up modules",
                       "Ready for Sprint 1", "6–8 hours of active work", "self-paced", "Jan 18–31",
                       "Feb 1–7", "Feb 8–14", "Mar 15–26", "March 26, 2027"):
            self.assertIn(phrase, route)
        returning, newcomer = route.split("### I’ve passed CIS 501")[1].split(
            "### I haven’t passed CIS 501 and I’m staying in 502")
        self.assertIn("artifact:cis502-return-to-your-problem", returning)
        self.assertNotIn("artifact:cis502-501-bridge", returning)
        self.assertLess(newcomer.index("artifact:cis502-501-bridge-find-a-problem"),
                        newcomer.index("artifact:cis502-501-bridge-test-baseline"))
        self.assertNotIn("artifact:cis502-501-bridge-readiness-review", newcomer)
        kickoff = self.items["prepare-for-your-kickoff"][2]
        self.assertIn("kickoff is optional", kickoff)
        self.assertIn("nothing to upload", kickoff)
        self.assertIn("written feedback", kickoff)
        review = self.items[WEEK2[-1]][2]
        for phrase in ("Canvas **Inbox**", "only the person", "Don’t send it to a group",
                       "or attach a redacted copy", "Revise", "Ready for Sprint 1", "same thread",
                       "before the reviewer clears you", "backup reviewer"):
            self.assertIn(phrase, review)
        wait, ready = review.split("## Once you're cleared")
        self.assertNotIn("artifact:cis502-return-to-your-problem", wait)
        self.assertIn("artifact:cis502-return-to-your-problem", ready)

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
        slugs = (*SPRINT0, *WEEK1, *WEEK2, "return-to-your-problem")
        fake_ids = {slug: 80000+i for i, slug in enumerate(slugs)}
        st = {"artifacts": {self.items[slug][1]["artifact_id"]: {
            "canvas_type": "page", "canvas_module_item_id": fake_ids[slug], "canvas_page_url": slug
        } for slug in slugs}}
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            render_hosted_files(MANIFEST, out, [self.items[s][0] for s in slugs], state=st)
            folder = out / "deanza/course2"
            page = {s: Page(folder / "activities" / (s + ".html")) for s in slugs}
            home = Page(folder / "home.html")

            def assert_native(source, dest):
                link = next(a for a in source.links if a.get("data-canvas-href", "").endswith(
                    "/modules/items/" + str(fake_ids[dest])))
                self.assertEqual(link["data-canvas-target"], "_top")
                self.assertTrue(urlsplit(link["href"]).path.endswith(dest + ".html"))
            assert_native(home, SPRINT0[0])
            assert_native(page[SPRINT0[1]], "return-to-your-problem")
            assert_native(page[SPRINT0[1]], WEEK1[0])
            assert_native(page[WEEK2[-1]], "return-to-your-problem")

            html = (folder / "home.html").read_text()
            self.assertLess(html.index(WEEK_TITLES[0]), html.index(WEEK_TITLES[1]))
            self.assertLess(html.index(WEEK_TITLES[1]), html.index("Sprint 1 · Choose a direction"))
            for a,b in ((SPRINT0[0], SPRINT0[1]), (SPRINT0[1], SPRINT0[2]),
                        (WEEK1[0], WEEK1[1]), (WEEK1[1], WEEK1[2]), (WEEK1[2], WEEK2[0]),
                        (WEEK2[0], WEEK2[1]), (WEEK2[1], WEEK2[2])):
                self.assertIn("data-native-canvas-navigation", (folder / "activities" / (a+".html")).read_text())
                self.assertTrue(any(l.get("href")==b+".html" and "back-link" in l.get("class","")
                                    for l in page[a].links))
            self.assertIn("restart-brief-template", page[WEEK2[-1]].ids)
            self.assertIn("review-checklist", page[WEEK2[-1]].ids)
            for slug in (*WEEK1, *WEEK2):
                body = (folder / "activities" / (slug + ".html")).read_text()
                self.assertNotIn("<textarea", body)
                self.assertNotIn("walkthrough-feedback", body)
                self.assertNotIn("<form", body)
                for asset in page[slug].media:
                    self.assertTrue((folder / "activities" / asset["src"]).is_file(), asset)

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
