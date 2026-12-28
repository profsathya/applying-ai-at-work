# CIS 502 · Introductions for Sprints 3–5

These are three new reading drafts for instructor review. The editorial assessment is the builder agent’s. No human approval of this copy or participant testing was observed.

## Evidence and choices

At `9f289cb08d171ad0f73ef99a4ca73ee535d1fd24` each module already had a header but lacked an introductory reading. I followed the 18 December course-wide decisions, the team sprint planning and grading sheets, and the existing activities for actual names, sequence and criteria. I couldn’t locate the separate Sprint 2 review draft. The checked-in Sprint 1 introduction and the CIS 501 examples supplied the page structure. These are original summaries of the work, with no document conversion.

- Read-only references included `AGENTS.md`, `docs/AUTHORING.md`, `docs/AUTHORING_PRESENTATION.md`, the archived Sprint 12 introduction and `course1/sprints/sprint-{8,9,14,15,16}/introduction-*.md`.
- Within `course2/` I checked `design/{README,outcomes,structure}.md`, `manifests/production.json`, the homepage, Sprint 0 welcome and check-in pages, Sprint 1’s introduction and Sam example, Sprint 2’s plan challenge and draft design, and the Sprint 3–5 headers, readings and walkthroughs. Current directions take precedence over earlier plans.

| Sprint | What the introduction prepares someone to do |
| --- | --- |
| 3 | Use the week 4 prediction to try a first version. The week 6 route explains how to report a private rehearsal while waiting for permission and what remains due by week 8. |
| 4 | Check what a person did separately from the outcome. A dated real use from Sprint 3 can justify keeping or revising a design. An unsuccessful use counts. Label an untested change as proposed. |
| 5 | Choose two or three pieces of evidence, draft privately, optionally seek feedback in week 9, then submit the story or restricted recording link, index and independent reflection in one week 10 DOCX. |

The pages follow Sprint 1’s `must_view` pattern. Each starts the existing homepage group and links directly to the first reading. Only `position` changed in the 13 existing items. Sam illustrates the difference between a claim and evidence without inventing a course result. The routes preserve required, optional and graded distinctions without points. Full chats stay private. Video is deferred until the text and recordings are final.

## Validation

The three authors reported individual artifact schema and route checks. The homepage maintainer reported homepage and full schema validation, plus the order of all 16 items. I ran the following on the integrated draft.

- `.venv/bin/python canvas_sync/schema.py` with `--artifact` for each introduction, `--homepage course2/homepage.yaml` and `--all` passed. `canvas_sync/link_audit.py --all` found 0 errors in 148 links across 222 artifacts. `-m py_compile canvas_sync/*.py`, `-m unittest discover -v` with Playwright and Chromium enabled (409 passed), `git diff --check` and offline `render_hosted_files` for both enabled manifests passed.
- Local `resolve_targets`, `changed_artifacts` and a full mapped course render confirmed only course2, three new pages, 13 position shifts, matching prior source hashes, and the same order in the homepage and progress map. The `canvas-state` refresh to `ccad7748` changed none of the target mappings.
- For N = 3, 4, 5 I ran `canvas_sync/preview_module.py --manifest course2/manifests/production.json --sprint N --output OUT --state-dir .canvas-state --baseline BEFORE --check-browser --playwright-module MODULE --browser-executable CHROMIUM`. All three commands exited 1. All nine readings passed, including each new introduction. Comparing `browser-results.json` by artifact ID with the original modules gave identical errors on the seven existing walkthroughs. Five leads omit the literal “This Canvas Walkthrough” and two reflection headings differ from the generic heading expected in `canvas_sync/module_preview_walkthrough.cjs`. The checker restored all 49 shared fields. I left the shared checker and renderer unchanged.
- In a separate offline Chromium run, 38 of 38 scenarios passed. I inspected the 1280 and 390 px previews and checked reflow at 320 px with enlarged text. Tests followed the homepage, keyboard link, first reading and return route, and checked mapped iframe navigation against locally served responses. All 49 sample answers survived reload and Word export at each width, verified in 14 DOCX files.
- The sandbox required sign-in. Native module order, completion and Next still need verification after the normal protected release. No Canvas writes or publication were part of this review.

## Local skills

The coordinating agent and page authors used `.agents/skills/writing-to-teach/SKILL.md` revision 5, `.agents/skills/writing-learning-goals/SKILL.md` revision 2, `.agents/skills/writing-assignments/SKILL.md` revision 4 and `.agents/skills/reviewing-course-text/SKILL.md` revision 6. Homepage review used the teaching, goals and review skills.

| Workflow or reference | SHA-256 |
| --- | --- |
| `.agents/skills/add-artifact/SKILL.md` | `cd588807a2880d5074207e2c1c0f164a0ab0dcb18478ec381c2d7691d967b4c9` |
| `.agents/skills/canvas-author/SKILL.md` | `b7f5842af40f231255d8ce4b2bac78e4086fe0f70308a277b2199fde3cd59ca0` |
| `.agents/skills/maintain-homepage/SKILL.md` | `69667d75625fd82ece0872206d867b5e38ac9520a1ad858190114b8f972a65e7` |
| `.agents/skills/inspect-canvas/SKILL.md` | `87abe2d3c73d3c7ee313d75574b5d74c6891e5cfff4f8edf02a9a652e9e45404` |
| `.agents/skills/reviewing-course-text/references/review-record.md` | `3db21621b6d48db06a73b9eb063b150c017797b3839e426ce916e53dc91b9b0e` |

## Reviewed outputs

| Path | SHA-256 |
| --- | --- |
| `course2/homepage.yaml` | `17d14cd36388d3b9c664b8e4894c991b259fd7a4b09d7e306a986596cc4b9500` |
| `course2/sprints/sprint-3/follow-the-first-real-use.md` | `41b1739d6c1f6dfa51d102ba3254afd78dccc1f1a2c9764e383dc9a05352e76f` |
| `course2/sprints/sprint-3/get-ready-for-the-first-trial.md` | `d6398cea10b06c3256c9076e5a044226956f86d015b3bfaf788c9aafb21ddbab` |
| `course2/sprints/sprint-3/heres-my-first-version.md` | `8279e87175c639d1cc6ff82478fdca48897b7b5b129467cf1db52fba766a0e45` |
| `course2/sprints/sprint-3/introduction-try-the-first-version.md` | `2d6ee4777cae3bd918b87f71c6acc6b19a67c806dd1539cf21a6af8c5d9e87e7` |
| `course2/sprints/sprint-3/own-your-progress-first-trial-update.md` | `37f9ec971aa3447b25243fcc564bfefe4763d4cf10f139ade920b95e71812518` |
| `course2/sprints/sprint-3/sprint-3-reflection.md` | `c82243a45d496c78efc8bf2a7499eb2dc34487ef2bb7cb5a8fbf7ede2975b31e` |
| `course2/sprints/sprint-4/choose-the-next-change.md` | `9932c0fc8bd08fa24a550c437ee5ab7c6846e3ca9e1bf13d13993da6a2b90976` |
| `course2/sprints/sprint-4/compare-the-trial-with-your-plan.md` | `cca501a76d2280b68998dd9f3950e6e49f6298b50912f59da5b5a57e3f078c29` |
| `course2/sprints/sprint-4/introduction-change-the-solution-using-evidence.md` | `9f9d3e2d27eac99b4380c46016dd7a6a74586fc5e8d0d033746270524434065c` |
| `course2/sprints/sprint-4/revision-update.md` | `d68b309dfc3079b888fc57152d80a9b95672c60809891e0bea406b90a7707449` |
| `course2/sprints/sprint-4/sprint-4-reflection.md` | `459352582449d055eda6a30df6f1db4a5867c4ea3611181bf1cc189f871cf96d` |
| `course2/sprints/sprint-4/what-i-changed-and-why.md` | `8d90a6b25bd14548e2f9db65487c03ff478eaa212b1e5b0c664ec4c2ea3ec4ef` |
| `course2/sprints/sprint-5/introduction-tell-the-story-and-reflect.md` | `995b4eea7c51e961d9a5696220af5bd74e2cae5c48eae4fafa6fea799b68f27c` |
| `course2/sprints/sprint-5/pick-the-story-evidence.md` | `65dcd0f5c9e46a8b389d33fd5d94f964612423299b2f676f1f298fb53e19159d` |
| `course2/sprints/sprint-5/share-your-story.md` | `aa27c30477ac0a40e8b6bcac8790ca253ce1219b8a543371c23c67f149b04ad7` |
| `course2/sprints/sprint-5/the-story-and-the-reflection.md` | `483cdb7271ad51c252a04fa2aa1bf7b4dad7d24972e667b3ae18a05ed7ee445a` |
