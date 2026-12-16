#!/usr/bin/env python3
"""Build a portable, read-only CIS 502 draft review; no Canvas or Pages I/O."""

from __future__ import annotations

import argparse
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from canvas_sync.hosted_html import discover_artifact_files, render_hosted_files  # noqa: E402
from canvas_sync.schema import parse_frontmatter  # noqa: E402

MANIFEST = ROOT / "course2/manifests/production.json"
MOCK = "https://cis502-preview.invalid"
COURSE = "courses/286"


def write(root: Path, path: str, html: str) -> None:
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(html, encoding="utf-8")


def link(href: str, label: str, *, aria: str = "") -> str:
    attrs = f' aria-label="{escape(aria, quote=True)}"' if aria else ""
    return f'<a href="{escape(href, quote=True)}"{attrs}>{escape(label)}</a>'


def shell(title: str, body: str, *, frame: str | None = None, next_url: str = "", prev_url: str = "") -> str:
    frame_html = f'<iframe title="{escape(title, quote=True)}" src="{escape(frame, quote=True)}"></iframe>' if frame else ""
    nav = " ".join(link(f"{MOCK}/{COURSE}/{path}", text) for path, text in (
        ("home.html", "Home"), ("modules.html", "Modules"), ("review/request.html", "Submission comments demonstration")))
    footer = ('<nav aria-label="Module item navigation">'
              + (link(prev_url, "← Previous", aria="Previous Module Item") if prev_url else "")
              + (link(next_url, "Next →", aria="Next Module Item") if next_url else "")
              + '</nav>') if next_url or prev_url else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · CIS 502</title>
<style>
* {{ box-sizing:border-box; }}
body {{ color:#21364a;font:1rem/1.55 system-ui,sans-serif;margin:0; }}
header {{ background:#edf4f8; padding:.8rem max(1rem,calc((100% - 62rem)/2)); }}
main {{ max-width:64rem; margin:auto; padding:1rem; }}
a {{ color:#14619d; }}
nav a {{ display:inline-block;margin:.35rem .8rem .35rem 0; }}
iframe {{ display:block;width:100%;min-height:900px;border:1px solid #c4d0db; }}
.notice {{ font-size:.9rem; color:#364f65; }}
li {{ margin:.4rem 0; }}
section {{ margin:1.2rem 0;padding:.65rem 1rem;border:1px solid #c4d0db;border-radius:.4rem; }}
h1 {{ margin:.2rem 0 .7rem; font-size:1.65rem; }}
</style></head><body><header>
<nav aria-label="Demo course navigation">{nav}</nav>
<p class="notice">Draft rehearsal · simulated Canvas shell and submission comments · no sign-in, submissions or messages</p>
</header><main><h1>{escape(title)}</h1>{body}{frame_html}{footer}</main></body></html>'''


def localize(root: Path, item_to_path: dict[str, str]) -> None:
    """Replace only the mock origin on authored links, leaving released source untouched."""
    pattern = re.compile(re.escape(MOCK) + r'[^"\'<>\s)]*')
    csp = ('<meta http-equiv="Content-Security-Policy" content="connect-src \'none\'; '
           "form-action 'none'; object-src 'none'\">")
    for page in sorted(root.rglob("*.html")):
        def sub(match):
            url = urlsplit(match.group(0))
            target = item_to_path.get(url.path, url.path.lstrip("/"))
            rel = posixpath.relpath(target, page.parent.relative_to(root).as_posix())
            return rel + ("?" + url.query if url.query else "") + ("#" + url.fragment if url.fragment else "")
        source = pattern.sub(sub, page.read_text())
        page.write_text(re.sub(r"(<head[^>]*>)", lambda m: m[1]+csp, source, count=1), encoding="utf-8")


def build(output: Path) -> None:
    output = output.resolve()
    if output.is_relative_to(ROOT) or (output.exists() and any(output.iterdir())):
        raise ValueError("Choose a new output directory outside the source checkout")
    manifest = json.loads(MANIFEST.read_text())
    assert manifest["instance"]["course_id"] == 286
    manifest["instance"]["base_url"] = MOCK
    manifest["hosted_html"]["base_url"] = MOCK + "/deanza"
    fm_by_sprint = defaultdict(list)
    fm_by_id = {}
    files = []
    for path in discover_artifact_files(MANIFEST):
        fm, _body = parse_frontmatter(path)
        if fm["type"] != "module_header" and fm.get("publish", True):
            files.append(path)
            fm_by_sprint[fm["sprint"]].append(fm)
            fm_by_id[fm["artifact_id"]] = fm
    configs = yaml.safe_load((ROOT/"course2/homepage.yaml").read_text())["modules"]
    by_module = [(m["title"], sorted(fm_by_sprint[m["sprint"]], key=lambda f: f["position"]))
                 for m in sorted(configs, key=lambda m: m.get("order", m["sprint"]))]
    sequence = [fm for _title, group in by_module for fm in group]
    fake = {fm["artifact_id"]: 88000+i for i, fm in enumerate(sequence, 1)}
    artifact_types = {"page": "activities", "assignment": "assignments",
                      "discussion": "discussions", "quiz": "quizzes"}
    state = {"artifacts": {aid: {"canvas_type": fm_by_id[aid]["type"], "canvas_module_item_id": n}
                           for aid, n in fake.items()}}
    render_hosted_files(MANIFEST, output, files, manifest=manifest, state=state)
    mappings = {f"/{COURSE}/modules/items/{n}": f"{COURSE}/modules/items/{n}.html" for n in fake.values()}

    def artifact_url(fm):
        return f"{MOCK}/{COURSE}/modules/items/{fake[fm['artifact_id']]}"

    def preview_url(path):
        return f"{MOCK}/{COURSE}/{path}"

    homepage = f"{MOCK}/deanza/course2/home.html?context=canvas"
    write(output, "START-HERE.html", shell("CIS 502 draft preview", """
<p>Review the build in a simulated Canvas layout, from Home through the native module list. This is not the live Canvas course.</p>
<ul>
<li>For returning learners, select Home, then Welcome, and use Next to find the direct start in Sprint 1.</li>
<li>For newcomers, use both catch-up weeks, then try the fictional revision and clearance in the submission comments demonstration.</li>
</ul>
<p>Nothing you enter here is a course submission. Use invented examples only. The preview makes no Canvas writes.</p>"""
        + link(preview_url("home.html"), "Open course Home")))
    write(output, f"{COURSE}/home.html", shell("Course Home", "", frame=homepage))
    mod_html = '<p>Newcomers use the two catch-up modules. Returning learners go straight to Sprint 1 after setup.</p>'
    for title, items in by_module:
        rows = "".join(f'<li>{link(artifact_url(fm), fm["title"])}</li>' for fm in items)
        mod_html += f'<section><h2>{escape(title)}</h2><ol>{rows}</ol></section>'
    write(output, f"{COURSE}/modules.html", shell("Modules", mod_html))
    for i, fm in enumerate(sequence):
        rendered = f"{MOCK}/deanza/course2/{artifact_types[fm['type']]}/{fm['slug']}.html?context=canvas"
        write(output, mappings[urlsplit(artifact_url(fm)).path], shell(
            fm["title"], "", frame=rendered, next_url=artifact_url(sequence[i+1]) if i<len(sequence)-1 else "",
            prev_url=artifact_url(sequence[i-1]) if i else ""))

    review = fm_by_id["cis502-501-bridge-tested-problem-frame"]
    write(output, f"{COURSE}/review/request.html", shell("Simulated submission comments · request pending", """
<p>These fictional assignment comments demonstrate the review. No real assignment will be submitted.</p>
<p><strong>Learner:</strong> I uploaded the revised Restart brief. I wrote that some work-order slips have no next owner but didn’t include the date or starting measure.</p>
<p>Wait for a reviewer’s decision before starting Sprint 1.</p>"""
        + link(preview_url("review/revise.html"), "Open example reviewer reply")))
    write(output, f"{COURSE}/review/revise.html", shell("Simulated submission comments · Revise", """
<p><strong>Reviewer:</strong> Revise Evidence and baseline. Describe when you checked which open orders lacked an owner, and what the check can’t show.</p>
<p>Update the same Word file and resubmit. Don’t use the brief in your Sprint 1 project yet.</p>"""
        + link(preview_url("review/ready.html"), "Open example revision and clearance")))
    write(output, f"{COURSE}/review/ready.html", shell("Simulated submission comments · Ready for Sprint 1", """
<p><strong>Learner:</strong> I checked eight open orders at two quiet handoffs and two had no next owner. Both led to follow-up questions. I can’t tell from this what happens on busy shifts.</p>
<p><strong>Reviewer:</strong> Ready for Sprint 1. Reuse your dated baseline and keep a busy handoff as your next check.</p>"""
        + link(artifact_url(review), "Return to Tested and revised problem frame")))
    localize(output, mappings)
    (output / "README.txt").write_text(
        "CIS 502 | Two-week 501 catch-up draft\n"
        "Extract the complete folder, then open START-HERE.html in Chrome or another browser.\n"
        "Use Home, Modules and the submission comments demonstration in the preview. No login is needed.\n"
        "This is a simulated course review. It does not connect to Canvas or register submissions.\n"
        "If your browser limits videos or captions in local files, serve this directory over localhost.\n"
        "From this directory: python3 -m http.server 8000 --bind 127.0.0.1\n"
        "Then open http://127.0.0.1:8000/START-HERE.html. Stop the server when done.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.output)
    print(f"Open {args.output.resolve() / 'START-HERE.html'}")
