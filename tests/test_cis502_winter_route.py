"""The two private brief pages are public reading resources, not extra gradebook rows."""
from __future__ import annotations

from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from urllib.parse import urlsplit

import yaml

from canvas_sync.hosted_html import render_hosted_files
from canvas_sync.publish_targets import resolve_artifact_files, resolve_targets
from canvas_sync.schema import parse_frontmatter


ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "course2"
MANIFEST = COURSE / "manifests/production.json"
SPRINT = COURSE / "sprints/sprint-0"
PRACTICE = COURSE / "review/catch-up"
PAGES = ("frame-the-problem", "check-what-you-know")
ORDER = ["welcome-to-cis-502", "your-path-through-cis-502", "set-up-your-502-dojo",
         "prepare-for-your-kickoff", "schedule-a-15-minute-check-in", "personalize-your-ai-coach"]


class Anchors(HTMLParser):
    def __init__(self, path: Path):
        super().__init__()
        self.hrefs = []
        self.ids = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, items):
        attrs = dict(items)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href") and "back-link" not in attrs.get("class", ""):
            self.hrefs.append(attrs["href"])


class WinterRoute(TestCase):
    def test_setup_then_choice_without_a_new_lock_or_grade(self):
        pages = sorted((fm["position"], fm) for md in SPRINT.glob("*.md")
                       if (fm := parse_frontmatter(md)[0])["type"] == "page")
        self.assertEqual([fm["slug"] for _, fm in pages], ORDER)
        self.assertEqual([pos for pos, _ in pages], list(range(2, 8)))
        home = yaml.safe_load((COURSE / "homepage.yaml").read_text())
        self.assertEqual([row["slug"] for group in home["modules"][0]["groups"]
                          for row in group["items"]], ORDER)
        for _, fm in pages:
            self.assertEqual(fm.get("submission_type", "none"), "none")
            self.assertIn(fm["completion_requirement"], ("none", "must_view"))
            self.assertFalse({"due", "due_at", "unlock_at", "lock_at", "points"} & fm.keys())
        body = parse_frontmatter(SPRINT / "your-path-through-cis-502.md")[1]
        for phrase in ("recorded Pass in both courses", "Passing CIS 502 alone",
                       "skip the catch-up work", "before Sprint 1", "two weeks of extra work",
                       "self-paced", "Jan 18–31", "Feb 1–7", "Feb 8–14", "Mar 15–26",
                       "Joining late?", "March 26, 2027"):
            self.assertIn(phrase, body)
        kickoff = parse_frontmatter(SPRINT / "prepare-for-your-kickoff.md")[1]
        self.assertLess(len(kickoff.split()), 200)
        self.assertIn("kickoff is optional", kickoff)
        self.assertIn("nothing to upload", kickoff)
        self.assertIn("written feedback", kickoff)
        self.assertNotIn("Worked restart brief", kickoff)

    def test_portable_route_does_not_depend_on_hidden_canvas_items(self):
        drafts = [(PRACTICE / "sprints/sprint-0" / (slug + ".md")).relative_to(ROOT).as_posix()
                  for slug in PAGES]
        self.assertFalse(resolve_targets(ROOT, drafts))
        self.assertFalse(resolve_artifact_files(ROOT, drafts))
        spec = importlib.util.spec_from_file_location("render_502_practices",
                                                     PRACTICE / "render_hosted_practices.py")
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        with TemporaryDirectory() as folder:
            out = Path(folder)
            bridge, ordinary = out / "bridge", out / "course"
            builder.render(bridge, "https://profsathya.github.io/Common-Curriculum/deanza", pages=True)
            result = json.loads((bridge / "review.json").read_text())
            self.assertEqual(result["canvas_writes"], 0)
            self.assertEqual([r["canvas_module_item_id"] for r in result["pages"]], [18112, 18113])
            for row in result["pages"]:
                self.assertFalse(row["published"])
                shell = (bridge / "Canvas iframe shells" / (row["canvas_page_url"] + ".html")).read_text()
                self.assertEqual(shell.count("<iframe "), 1)
                self.assertIn(row["iframe_src"], shell)
            render_hosted_files(MANIFEST, ordinary, [SPRINT / (slug + ".md") for slug in ORDER],
                                include_indexes=False)
            files = {slug + ".html": base / "deanza/course2/activities" / (slug + ".html")
                     for base, slugs in ((ordinary, ORDER), (bridge, PAGES)) for slug in slugs}
            pages = {key: Anchors(value) for key, value in files.items()}
            for key, page in pages.items():
                self.assertNotIn("cti-courses.instructure.com", files[key].read_text())
                for href in page.hrefs:
                    target = urlsplit(href)
                    if target.path.startswith("assets/"):
                        continue
                    self.assertFalse(target.netloc, (key, href))
                    destination = target.path or key
                    self.assertIn(destination, pages, (key, href))
                    if target.fragment:
                        self.assertIn(target.fragment, pages[destination].ids, (key, href))
            self.assertIn("restart-brief-template", pages["prepare-for-your-kickoff.html"].ids)
            self.assertIn("restart-brief-template", pages["frame-the-problem.html"].ids)
            self.assertIn("readiness", pages["check-what-you-know.html"].ids)
