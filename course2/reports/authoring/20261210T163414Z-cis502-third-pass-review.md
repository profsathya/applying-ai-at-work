# CIS 502 third pass: instructional and technical review

## Target and status

Revision of the live [CTI course 286](https://cti-courses.instructure.com/courses/286) (CIS 502, unpublished) against the CIS 501 reference course 180, including assignment 7166. The editorial judgments are the agents'. Jeremy Shaw authorized the in-place revision and approved the merge of PR #307 in chat ("proceed"). Nobody else reviewed the resulting text. No participant usability study was conducted.

## Sources

- Leslie's "Proposed arc (Leslie)" tab (tracker gid 40), including the context beneath the sprint rows and all 24 comment threads, read through Jeremy's signed-in work account in the browser. The comment decisions were checked against the revised course. The connected Drive account could not open the tracker, the "Feedback on Leslie's Proposed Arc" document, or the student-journey handoff document. The 501 Sprint 5 handoff and grading-precedent documents were read through Drive.
- The prior handoff: `course2/progress.md`, the two earlier records in this folder, and the instructor source-to-course map in Canvas. The map names the staff grading workbook.
- The CIS 501 approved examples: `course1/sprints/sprint-12`, `sprint-16/stakeholder-conversation-canvas-walkthrough.md` (assignment 7166), `stakeholder-map-canvas-walkthrough.md` and `sprint-17/name-the-gap-canvas-walkthrough.md`, plus the hosted 501 pages.

## Ownership

| Scope | Author | Independent reviewer |
|---|---|---|
| Sprints 0-1 | Sprint 0-1 author agent | Sprints 0-2 reviewer agent |
| Sprints 2-3 | Sprint 2-3 author agent | Both reviewer agents (hand-offs) |
| Sprints 4-5 | Sprint 4-5 author agent | Sprints 3-5 reviewer agent |
| AI guidance, renderer intro, Leslie alignment, release and live verification | Lead | Reviewer agents (guidance fit) |

## Decisions

- The completion rule was already documented: Complete when each essential task has the required evidence; otherwise Incomplete, with the revision named in a written comment. Learners now see the same wording in every assignment.
- Leslie's sequence, the zero-weight check-ins, the nine assignment IDs, DOCX-only upload and Complete/Incomplete display are unchanged.
- One running record is now named everywhere: the "project log".
- Pointers to earlier work name a visible "Step N, row ..." rather than hidden section titles.
- Export files are named `cis502-sN-<title>.docx`, and each export begins with a grader-orienting prefix.
- The fictional handoff-card storyline is now one consistent timeline. The rehearsal fixes the "call back" wording, the first real use shows 1 of 2 leads reading the card, and the result of moving the card to the cover appears first in week 8.
- Sprint 4 now requires a real use after Sprint 3, or an explanation of why none happened. That keeps the minimum of one full round that Melisa proposed in comment B10.
- The Sprint 5 reflection uses Leslie's prompts: what changed and what is still open, what the stakeholder said, steering with AI, the tradeoff, where the ideas came from, and what's next. The learner writes it; AI feedback may only ask for clearer evidence of the learner's judgment.
- Compound fields became one-question rows with examples and traps to avoid, the pattern from 501. Reviewers then trimmed the added length: the options short-name row was removed and the design version table was cut from 6 rows to 4.
- Video was out of scope. The Sprint 5 "record your story" video uses a different measure and says "front of the binder" rather than "cover". The page carries a short note, and the video needs re-recording if that note should go.

## Observed validation

- Locally, on each commit: `canvas_sync/schema.py --all` passed, `python -m unittest discover` ran 380 tests OK with 1 skip, `link_audit.py --all` found 0 errors, and course-ai `npm test` passed 10 of 10. The `validate` check also passed on PR #307.
- Release: the [Publish Canvas run](https://github.com/profsathya/applying-ai-at-work/actions/runs/48590284829) succeeded and published 26 changed items. The hosted output is Common Curriculum commit `0a53b5e`.
- Live, hosted walkthroughs: on all nine walkthrough pages, the lead entered synthetic work, requested AI feedback on one row, revised that row and reloaded. Drafts and revisions persisted. The exported DOCX was captured in the page and opened as a package: every XML part parsed, the filename was correct, the Title and Heading1 styles were present, the tables kept their meaningful labels, and the revision was in the file. AI feedback answered each submitted response specifically and did not grade or rewrite it. These replies came from the previously deployed guidance, because the Netlify deploy of the new guidance was blocked by the network allowlist.
- Live, Canvas inspection: the course title was confirmed, and the course is still unpublished. The edit forms of all nine assignments show online upload only, `docx` as the only allowed extension, and "Display grade as Complete/Incomplete". The five main assignments are worth 50 points. The four check-ins are worth 0 points and are excluded from the final grade.
- Live, Student View: the lead followed all 22 module items in order, and each embeds the correct hosted page. A PDF was rejected with "This file type is not allowed. Accepted file types are: docx". A DOCX was accepted on The story and the reflection (7246) and on the Where I'm starting check-in (7239). Staff marked 7246 Incomplete and 7239 Complete in SpeedGrader, each with a comment. The learner's Grades page showed only a check or a cross, with no numeric or "out of" column. Submission Details showed "Grade: Incomplete" and the comment, with no rubric. The Test Student was then reset.
- Not verified:
  - Recording a partial score in the staff workbook. The workbook has C1-C4, "Internal /50" and manual-mark columns. Writing a synthetic row was declined pending the owner's approval.
  - The deployed guidance replies. They await the Netlify deploy.
  - Mobile layout inside the Canvas iframe. Hosted pages were compared at 390 px: the 502 options table scrolls inside its wrapper, with the same sideways hint as the 501 stakeholder tables.

## Reviewed output fingerprints

| Path | SHA-256 |
|---|---|
| `canvas_sync/walkthrough.py` | `969b01e01c639a37b480d2ec4d89e4ed6b19da190c5931517493653637c5536e` |
| `course2/homepage.yaml` | `331cc2602a3fc455159608485f0cfed9095e895428acfd7b339cbb3445e40f6e` |
| `course2/sprints/sprint-0/assets/restart-brief.txt` | `e6882e7d4b7decda98d5092cdd9eef38dce3d8d89b7296516e14f3036f98865a` |
| `course2/sprints/sprint-0/prepare-for-your-kickoff.md` | `a854434c327f845c6e7ec33b0f2d6a2989c75d5cf4419d63b5092873c5e975ab` |
| `course2/sprints/sprint-0/set-up-your-502-dojo.md` | `006e60d1a11f15e6ee2e705386e732f9fd048798e0ed525a96fd9108fa21fd0f` |
| `course2/sprints/sprint-0/welcome-to-cis-502.md` | `b71e1aa88f356a8d1c0e6c9de787f0f413bde0450486fb3fa478ed1550663bf6` |
| `course2/sprints/sprint-1/compare-ways-to-close-the-gap.md` | `114f2a95eee1021f0494914c0ef473b06b7aa5727b7af706603637d1d85c6ba1` |
| `course2/sprints/sprint-1/options-and-direction.md` | `9280039ddd5ed85e28b840261157c4f7bbbc54f0576d2ca8eabc6616c408de00` |
| `course2/sprints/sprint-1/return-to-your-problem.md` | `a51f66336b03e6a48ecc1cff120c1ed1723e83b34b857a590daa3cf2d3091eb3` |
| `course2/sprints/sprint-1/where-im-starting.md` | `0c04046c4d8635774fd91ae1f68710725ca2618f52930cec1dc314f5a5e3cd13` |
| `course2/sprints/sprint-2/challenge-the-plan.md` | `eaec379ae73df75056fed416798d9f6b196cb3dfdecee6137a3d7072438c6344` |
| `course2/sprints/sprint-2/draft-solution-design.md` | `ae68fb6151b9bc2f6890aaacbf32109a1bf2bb12be98247c6e5b77fb409c843e` |
| `course2/sprints/sprint-2/first-draft-of-the-plan.md` | `2f65c7edb6a5304eb00cdfa06a2e0cb18222e32d7d6d917c5458da875ff84ff1` |
| `course2/sprints/sprint-2/plan-a-version-you-can-try.md` | `07d3f9a2f20c4748764c67cab02fa83183c49a554c9ebfdc74f324c4621ca85d` |
| `course2/sprints/sprint-2/plan-and-challenge-the-first-version.md` | `281899b8e8651840c2a048009643d027ccfb1cd167e56f0789cd88b63ec1eae3` |
| `course2/sprints/sprint-3/follow-the-first-real-use.md` | `d7593a44cef7947654227d896af8217ac129aeec3e6d02e99f78d5648f05e18d` |
| `course2/sprints/sprint-3/get-ready-for-the-first-trial.md` | `b33a398288bbaac97a04a6665ae9af626bdd5a319cc57c41b4740d346070cfef` |
| `course2/sprints/sprint-3/heres-my-first-version.md` | `4e11dd65521114dc71af48ca880cd526ad0ec8e67d62d7f7d607e11932310233` |
| `course2/sprints/sprint-3/own-your-progress-first-trial-update.md` | `fbbf7378d3c86e4296eb476125e56c9b2784390fbf75c80ed7b52a321e2cc318` |
| `course2/sprints/sprint-3/try-the-first-version.md` | `4de605f34714aa5d77144507e010f57228db1fccf445a3a08f406516ec4520c3` |
| `course2/sprints/sprint-4/change-the-solution-using-evidence.md` | `49ccbdb80045623da346657cc5bed7ce03cdc260c09ca580dbf86566fdaab7b2` |
| `course2/sprints/sprint-4/choose-the-next-change.md` | `9f068a9dc8235df69bc3914640b7a92649ef9974047dff36cc04c6d1843e4ada` |
| `course2/sprints/sprint-4/compare-the-trial-with-your-plan.md` | `e0a7379cc40c3a19d6404671fdfb03d27533baca385647f0861b42bfcc359b51` |
| `course2/sprints/sprint-4/revision-update.md` | `c862912f8777293eac6011307536a42a4740f6091c6f6fbbab97bfadc87259db` |
| `course2/sprints/sprint-4/what-i-changed-and-why.md` | `c6721b7d3ffdb2b295a092dfd342182a7ca031a6eb952fa849d5329b238378ef` |
| `course2/sprints/sprint-5/pick-the-story-evidence.md` | `3beaf6954f4306100870a8dc935a9e719035f49b82012edd6d3e0909ac1b795b` |
| `course2/sprints/sprint-5/share-your-story.md` | `e18c6db19eae270b02112e2be4ceb2ee4167b8f95209ed0068d31dedae0d6169` |
| `course2/sprints/sprint-5/tell-the-story-and-reflect.md` | `0ed920e3e017882c5a0a381ede6e7045544ecb173ab30d6cc31d972adaaba40e` |
| `course2/sprints/sprint-5/the-story-and-the-reflection.md` | `f7b3938304ee55e856a1ca69525deb49d8e2e3b814be4d55c275b516634d6bdc` |
| `services/course-ai/netlify/functions/walkthrough-guidance.json` | `7eca05718bb984d3a217021a0a8aa63acd4a81ea0337c265d1e7c9b788975352` |
