# CIS 502 Sprint 1: clarity edits for 501 completers

Content editor review (Dec 18) of Sprint 1 from the point of view of a learner who passed CIS 501. Ten approved wording edits so that learner never gets stuck. Wording was supplied by the editor and applied exactly.

## Changes

- Check your starting point: the Passed CIS 501 bullet applies whatever Readiness Report verdict the learner wrote and says which gap to pick if they named several. The catch-up bullet now starts "Took the 501 catch-up modules? Got Ready for Sprint 1?" (tests look for "Got Ready for Sprint 1?"). The opening of "Turn your direction into a check" splits already-checked and not-yet-checked into two bullets and says a check made during CIS 501 counts.
- Where I'm starting: the Baseline row (display question and cell text) accepts one dated recent occurrence when nothing was counted, with a matching sentence in the guidance example. The Date row says to use the date of the check, even if it was during CIS 501. A line after "Save the file" says written answers are enough and images and links are optional.
- Problem frame, tested: the same images-and-links line after "Turn in this walkthrough only". "If you switch problems, use evidence about the new one." Step 2 points first to Part 5 of Section 1b, then the It could line, then the Restart brief, and asks for the result, not the tool. A new paragraph says Steps 3, 4 and 5 build on Where I'm starting. The leftover "If this box loads an earlier draft" sentence is gone. The week 2 review is now marked Required, names Canvas Inbox and written or 15-minute options, says Sprint 2 can start while the review is pending, and sits above the upload video.
- AI feedback row fixture regenerated. Only the Date and Baseline requests changed.

## Not changed

- The shared submit box text "Put any required evidence, including images or instructor-accessible links, inside this document." comes from canvas_sync/walkthrough.py and is shared with other walkthroughs, so it is left for the maintainer. The new "images and links are optional" lines work around it.
- course2/homepage.yaml still matches these pages. Its Sprint 1 prereq still says "the Restart brief your instructor cleared", although earlier edits replaced "cleared" with "Ready for Sprint 1". Reported, not edited.

## Checks

schema --all PASS; link_audit --all 0 errors; unittest 408 OK (1 skipped); services/course-ai npm test 25 pass. `npm ci` cannot run there because the service has no package-lock.json (it has no dependencies).

Rendered with preview_module.py (course2, sprint 1) before and after. The --check-browser run reports "Walk-through context is missing" for both walkthroughs and a heading mismatch on the Sprint 1 reflection. The same failures happen on unchanged main, so the checker is out of date, not these edits. Manual Playwright screenshots of all three pages at 1280px and 390px: no horizontal overflow, the new text appears where intended, the review block sits above the upload video, and the Baseline guidance example is present in the collapsed example panel. AI feedback and Canvas submission were not exercised.
