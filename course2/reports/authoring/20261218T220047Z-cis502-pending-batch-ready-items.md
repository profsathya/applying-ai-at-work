# CIS 502: pending batch, Ready items

Content editor batch (Dec 18) from the "12/18 Pending changes (one batch)" tab. Only items marked Ready are included. The week 2 1:1 review (Tested problem frame and Schedule a 15-minute check-in) is Waiting on the scheduling link and timing. Renaming the bridge modules and the Restart brief to match "502 onramp" is still To decide.

## Changes

- Assignment renamed from "Problem frame, tested" to "Tested problem frame" (title "Tested problem frame Canvas Walkthrough"). artifact_id cis502-problem-frame-tested and slug problem-frame-tested are unchanged, so links keep working. Updated 22 mentions: Sprints 0, 1, 2 and 5, the catch-up Check what you know page, course2/homepage.yaml, course2/README.md and tests/test_cis502_pathways.py. Options and direction's Requirement fit cell also said "your tested Problem Frame"; it now says "your Tested problem frame". The row label "Which 501 requirement it serves" is unchanged.
- Where I'm starting, My problem row: asks what goal solving the problem serves, from Part 1 of the problem frame in Integrated Problem Document Section 1b or the Problem frame section of the Restart brief. The row has no separate display question, so its cell text covers both the page and the Word export. The pickup example now gives a goal. The criterion starts "Restate your problem and the goal it serves" and the final check reads "I restated my problem and its goal."
- Tested problem frame, Step 5: asks "Is it still the same goal? If your check changed it, say how." The step criterion adds "and whether the goal is still the same", and the pickup example now states the goal.
- Sprint 1 group labels are "Completed CIS 501?" and "Took the 502 onramp?" on Check your starting point (opening bullets and Turn your direction into a check), Where I'm starting (Step 1) and Tested problem frame (opening bullets, Step 6 and the week 2 review). The onramp bullet on Tested problem frame now reads "Bring all five sections of your Restart brief" so it still names the document. "Restart brief" is kept as the document name.
- walkthrough-guidance.json: the Where I'm starting rule and the My problem check now include the goal.
- AI feedback row fixture regenerated. Only the Where I'm starting My problem request and the Options and direction Requirement fit request changed.
- tests/test_cis502_winter_route.py and tests/test_cis502_pathways.py now look for "Took the 502 onramp?" instead of "Got Ready for Sprint 1?".

## Notes

- The supplied goal wording said "Part 1 of your Problem Frame (IPD Section 1b)". Learner pages never use "IPD", so it reads "Part 1 of your problem frame in Integrated Problem Document Section 1b", matching the other Section 1b pointers.
- Where I'm starting's intro paragraph has no group label, so only Step 1 changed there.
- The shared submit box text from canvas_sync/walkthrough.py is unchanged.

## Checks

schema --all PASS; link_audit --all 0 errors; unittest 408 OK (1 skipped); services/course-ai npm test 25 pass. Rendered Sprints 1 and 2 with preview_module.py. Playwright screenshots of Check your starting point, Where I'm starting, Tested problem frame and Options and direction at 1280px and 390px: no horizontal overflow, all new wording present, no old labels or old assignment name left. A final search for "Problem frame, tested" outside course2/reports finds nothing. AI feedback and Canvas submission were not exercised.
