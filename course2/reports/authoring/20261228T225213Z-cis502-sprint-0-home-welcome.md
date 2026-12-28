# CIS 502 Sprint 0 Welcome and the first Sprint 1 link

Revision for review against `main` at `9f289cb0` (including #356). This is the agents’ editorial assessment. No human approval of the resulting text or participant testing was observed. No deployment was performed.

## Scope and decisions

The December 18 course decisions and two planning sheets were read as design context. This is a targeted adaptation. On Home, the missing `introduction-choose-a-direction` slug fell into the renderer’s final “Additional items” group. The homepage maintainer put it first in the existing sequence. The new description tells participants what the introduction helps them prepare before they check their evidence. The existing module goals, practice, evidence and presentation already support that sequence. No new visual or prompt was needed.

Welcome names Pass and Needs resubmission, gives the next action after feedback and keeps required progress updates and reflections separate from the five graded files. It makes no promise about what Canvas displays. Keep the current two-week catch-up route and private human decision. A separate agreement on how the starting document fits the single-file check-in is still needed. No changes to assignments, scoring, access rules or shared code.

Read-only context included `AGENTS.md`, both builder and repository READMEs, `docs/AUTHORING.md`, `docs/AUTHORING_PRESENTATION.md`, the archived `sprint-12/introduction-find-the-problem-worth-solving-v2.md` example, `course2/README.md`, `course2/review/501-bridge/release-checklist.md`, the Sprint 0 and bridge routes, Sprint 1 introduction, starting check and walkthrough, and the prior [Student View record](20261209T203434Z-cis502-walkthrough-revision.md). Reviewed grouping and submission behavior in `canvas_sync/hosted_html.py` and `canvas_sync/walkthrough.py`.

## Verification

- The homepage maintainer reported passing homepage and full schemas. The coordinating agent ran `python canvas_sync/schema.py` with `--homepage course2/homepage.yaml`, `--artifact course2/sprints/sprint-0/welcome-to-cis-502.md` and `--all`. All passed. `python canvas_sync/link_audit.py --all` checked 219 artifacts and 145 links with zero errors. `python -m py_compile canvas_sync/*.py` and `git diff --check` passed.
- Both regressions failed against the old content. `python -m unittest discover` passed 409 tests on #356 at `16518be6` and 409 on its preview `f22ba32a`. The new main has the identical tree. This revision passed 410 before #356 landed and 411 on the refreshed base.
- Ran `python canvas_sync/preview_module.py --manifest course2/manifests/production.json --sprint 0 --state-dir .canvas-state --output "$AFTER" --baseline "$BEFORE" --check-browser --playwright-module "$PLAYWRIGHT_MODULE" --browser-executable "$BROWSER_EXECUTABLE"` with a pre-edit baseline, state at `e58375d0` and local Chromium. The later state `ccad7748` reproduced the same 74 course files. Six pages passed desktop, mobile and enlarged-text checks. Inspected the screenshots. Compared 12 hosted files at `profsathya/Common-Curriculum@dd165a3e` against main by blob ID, all matched. Only the Welcome HTML and three course indexes changed among 74 local outputs. All seven other cards and all 152 CIS 501 preview files matched.
- In an offline browser at 1440 and 390 px, the expanded card showed Introduction once, then Check your starting point, the check-in, Tested problem frame and Reflection. Exercised both routes with #356, including all five handoffs, simulated Next, skipped kickoff, no reply, Revise, Ready and eight local Word exports with draft restoration. No messages or submissions. The sandbox required sign-in, so current Student View, grade display, routing and delivery are unverified.
- The historical check/cross and Complete/Incomplete display, remaining assignment copy and 50-point pass/fail configuration need separate review. A dry run with `python canvas_sync/publish_changed.py --manifest course2/manifests/production.json --state-dir "$STATE" --require-state --dry-run --only-files --file course2/sprints/sprint-0/welcome-to-cis-502.md` selected only Welcome. Simulating an already visible item skipped the shared indexes under `canvas_sync/publish_changed.py`. Verify Home after any authorized release.

## Authoring references

Under `.agents/skills/`, the coordinator consulted `writing-to-teach/SKILL.md` revision 5, `writing-learning-goals/SKILL.md` revision 2, `writing-assignments/SKILL.md` revision 4 and `reviewing-course-text/SKILL.md` revision 6. The homepage maintainer consulted the same teaching, goals and review revisions. Additional references by SHA-256 follow.

| Reference | SHA-256 |
| --- | --- |
| `maintain-homepage/SKILL.md` (homepage maintainer) | `69667d75625fd82ece0872206d867b5e38ac9520a1ad858190114b8f972a65e7` |
| `inspect-canvas/SKILL.md` (guidance only) | `87abe2d3c73d3c7ee313d75574b5d74c6891e5cfff4f8edf02a9a652e9e45404` |
| `reviewing-course-text/references/review-record.md` | `3db21621b6d48db06a73b9eb063b150c017797b3839e426ce916e53dc91b9b0e` |

## Reviewed outputs

| Path | SHA-256 |
| --- | --- |
| `course2/homepage.yaml` | `cf50e47a4b45633aa57bb31d7d5e47a903bb05fe612b502161a7be4945fdee17` |
| `course2/sprints/sprint-0/welcome-to-cis-502.md` | `7e0f6eca79ca4134b7daf8b69baf91c555d85cf35df93044d4600942794e7be4` |
| `tests/test_cis502_pathways.py` | `ca40a813268ac6cf7a5de8d69225edd1bbe3c3df1fe60bbc62a91d462555d552` |
