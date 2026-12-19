# CIS 502: clarity edits for the 501 catch-up route

Content editor review (Dec 18) of both 501 catch-up modules and Sprint 1 from the point of view of a learner who did not take CIS 501. Approved wording edits so that learner can move through catch-up Weeks 1 and 2 and into Sprint 1 without getting stuck. Wording was supplied by the editor and applied exactly. Follows PR #347.

## Changes

- Seven-part frame labels now match everywhere: goal, problem, who and cost, what happens today, what fixed would look like, assumptions and open questions. Updated in the Find a problem example (both sample frames), the Draft problem frame instructions and the Get your readiness review Restart brief list.
- Find a problem defines **assumption** and **baseline**. Define requirements defines **stakeholder notes**.
- Listen where the problem happens: a learner working in their own household or group doesn't need formal approval, but asks the people involved first.
- Draft problem frame and Tested and revised problem frame: "Your written answers are enough. Don’t add screenshots or links."
- Tested and revised problem frame: says Week 1 answers won't appear and to copy them into Steps 1–3; Evidence and baseline asks what people already use; Requirements asks for confirmed or inferred and how to tell a need is met; Readiness starts with the verdict.
- Sprint 1: a catch-up Week 2 check counts if it still fits, and a reviewer's condition gets checked first (Check your starting point, Where I'm starting). Where I'm starting's Date and occasion rows and first paragraph name the Restart brief path. Problem frame, tested Step 2 points to the brief's Problem frame section, Step 6 tells brief users to copy their requirements, and the week 2 review is described as new and separate from the readiness review.
- AI feedback row fixture regenerated. Only the Date and occasion ("What you did this week") requests changed.

## Not changed

- The shared submit box text "Put any required evidence, including images or instructor-accessible links, inside this document." comes from canvas_sync/walkthrough.py. On both catch-up assignments it now contradicts "Don’t add screenshots or links." Left for the maintainer.
- No reviewer reply timeframe was added to the readiness review. Pending a decision from the content lead.
- course2/homepage.yaml still matches these pages. Its Sprint 1 prereq still says "the Restart brief your instructor cleared" (reported in the previous record). Not edited.

## Checks

schema --all PASS; link_audit --all 0 errors; unittest 408 OK (1 skipped); services/course-ai npm test 25 pass. `npm ci` cannot run there because the service has no package-lock.json (it has no dependencies).

Rendered Sprints 6, 7 and 1 with preview_module.py --check-browser. Reading pages pass. All four walkthroughs fail with "Walk-through context is missing" (and the Sprint 1 reflection with a heading mismatch); the same failures happen on unchanged main, so the checker is out of date. Manual Playwright screenshots of all nine pages at 1280px and 390px: no horizontal overflow, every new sentence present, the catch-up walkthrough shows Steps 1 to 5 as the new "Steps 1–3" and "Steps 4 and 5" wording expects. AI feedback and Canvas submission were not exercised.
