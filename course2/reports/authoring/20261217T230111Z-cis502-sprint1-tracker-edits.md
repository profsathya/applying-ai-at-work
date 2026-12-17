# CIS 502 Sprint 1: tracker edits (plus two shared lines across CIS 502)

## Target and status

Course 2 (CIS 502), Sprint 1: Check your starting point, Where I'm starting, Problem frame, tested and Sprint 1 Reflection. Shared wording also changed on six later CIS 502 walkthroughs (Sprints 2 to 4). Revision requested by Melisa Villafuerte Mendoza from her Sprint 1 review tracker ("Planned edits (PR tracker)" in the CIS 502 Sprint 1 review doc). The editorial assessment is the agent's. Human approval is the PR merge.

Rows 14, 15, 17 and 18 of the tracker were already live through #336 and were not touched.

## Sources and files reviewed

- Tracker and before-and-after table (Google Doc, read-only context).
- Target files above, plus neighbors read for consistency: `sprint-0/welcome-to-cis-502.md` (video block), `sprint-6/501-bridge-*` and the Restart brief walkthrough (section names), `course2/homepage.yaml`.
- Renderer behavior read in `canvas_sync/walkthrough.py`, `hosted_html.py` and `schema.py` (feedback_availability, after_submit_section, artifact links, video blocks).

## Skills consulted

- `.agents/skills/writing-assignments/SKILL.md` (local_revision 4)
- `.agents/skills/reviewing-course-text/SKILL.md` (local_revision 6)
- `.agents/skills/writing-to-teach/SKILL.md` (local_revision 5)

## Decisions and alignment

- Catch-up path: removed "Missing files or starting over after 501?", "Still waiting or asked to revise?" and the matching "starting over" and "during catch-up" lines, because participants in 502 are assumed to be caught up. Kept the 501 and Restart brief paths.
- Where I'm starting: new first table row "My problem" so participants restate the problem before reporting the check. Step title, opening line, direction question ("and why"), decision prompt and criteria now tie the check back to the direction chosen at the end of CIS 501. Checklist gains "I restated my problem." The Word export note now says the date is in the second row.
- Links to other course pages are kept. `artifact:` links are rebuilt for each deployment, so they only break with a plain Canvas course copy. The only links removed are the three pointers to the Welcome-page video, now replaced by the embedded video.
- The 36-second submission video now plays on each Sprint 1 assignment after the submit steps (a new "Watch how to submit" section on Where I'm starting and the reflection; the top of the week 2 review section on Problem frame, tested). The video and captions are copied unchanged from `sprint-0/assets` into `sprint-1/assets`, because video paths must stay inside the artifact's own `assets/` folder.
- AI feedback line: every CIS 502 walkthrough that showed the default "if you want" sentence now sets `feedback_availability` to "Then, if you would like additional help, select Get AI feedback..." (Where I'm starting, Options and direction, Draft solution design, Here's my first version, First trial update, Revision update, What I changed and why). The renderer default in `canvas_sync/` is unchanged, so other courses are unaffected.
- "Required" sentence: Where I'm starting names Problem frame, tested as what builds on it. Draft solution design and First trial update now say the check-in is required because the next steps in the course build on it.
- Problem frame, tested: the Restart brief path now names all five brief sections.

## Observed validation

- `.venv/bin/python canvas_sync/schema.py --artifact` on the four Sprint 1 files and `--all`: PASS.
- Sprints 1 to 4 rendered with `preview_module.py`; the old "if you want" sentence appears on no rendered page and the new sentence on all seven walkthroughs.
- `canvas_sync/preview_module.py --sprint 1` rendered before and after; `--check-browser` reports the same errors before and after the edits ("Walk-through context is missing" on the two walkthroughs; a heading-name expectation on the reflection), so they are pre-existing checker findings, not caused by this change.
- Desktop screenshots of the rendered Check your starting point, Where I'm starting and Problem frame, tested pages were inspected. Mobile was not inspected by eye.

## Reviewed output fingerprints

| Path | SHA-256 |
|---|---|
| course2/sprints/sprint-1/problem-frame-tested.md | 16b3912b77777367298b33d75242b1d8ef258e521df63aebd64ad6c8f6670b3a |
| course2/sprints/sprint-1/return-to-your-problem.md | e043d1e2cc7f9e5ef42dc2f289b32c78ff9db0bd973bdaa07ceaca18a35a458d |
| course2/sprints/sprint-1/sprint-1-reflection.md | 57df343e47e4f2208218035ff8a6ec8aa49b0614ddc054989342facd1f242826 |
| course2/sprints/sprint-1/where-im-starting.md | 1dd6809b0868716229c431280e17cb19d2f0f979de65b55aed10191256882219 |
| course2/sprints/sprint-2/draft-solution-design.md | 14f33d52e0c0a1b2e3eeed3ab3afb36c11d095c984f3179fd20b359fb0d02c7a |
| course2/sprints/sprint-2/options-and-direction.md | f5a0a0bb0224a2994d6909563ef3f6090ca372ed079190f42a04dfddeb699d86 |
| course2/sprints/sprint-3/heres-my-first-version.md | 4fa60f3645190e2bb12cefa91e9807ae5437f2fa3c64e64c0dfa4e7ddd6a7b59 |
| course2/sprints/sprint-3/own-your-progress-first-trial-update.md | 5aa7126d8482707f8a3bafd496f1b1df68f37eac9311a0e048917a30e854e4d7 |
| course2/sprints/sprint-4/revision-update.md | f5ccbafc1e1cda249111368db4084dc4865cdfd42511e31f428ffb85e3baaab7 |
| course2/sprints/sprint-4/what-i-changed-and-why.md | 1a832bc564e1edaf1e8468bf208d548d5efe6f5018f8e13f1a3147bd7d81f2de |
| course2/sprints/sprint-1/assets/submit-a-canvas-walkthrough.mp4 | 6c4159c3e35ba3af75188a85d75741a5ff8180dcb9ea30a333240742e4f7914d |
| course2/sprints/sprint-1/assets/submit-a-canvas-walkthrough.vtt | dec959392d7eea33e1b71f849782a3b6070c5eb0785d3d95ac0f802d0a98787d |
