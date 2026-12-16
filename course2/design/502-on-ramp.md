---
purpose: Work order for the CIS 502 on-ramp (the module shown only to students who enter 502 without 501) and for the Sprint 1 pages that move out of Jeremy's two-week bridge; written for the agents that build the course, so every page has a source, a destination, keep and cut lists, fixed text, mechanics stated as facts, do-not lines, and done-when checks
status: v0.3 work order, 16 December 2026 (Leslie with Claude). Pinned to course2 as of commit 1fbcf2a (16 December, "add the two catch-up Word submission checkpoints"). Shape agreed with Leslie 16 December; merge of our skeleton with the content of Jeremy's bridge proposed for the 9:30 check-in. v0.2 (one module, pass or no pass) 16 December; v0.1 (two modules, 50 points) 15 December.
depends_on: course1/sprints/sprint-14 (first-frames-walk-through.md, dojo-lab-test-widen-choose.md, problem-frame.md); course1/dojo/dojo-labs.txt; course1/design/sprint-1-self-checks.md (v0.4.1); course1/design/self-check-guide.md; course2/design/502-build-brief.md (PR #320) for voice, exemplar moves, and 501 grading findings; course2/sprints/sprint-6 and sprint-7 (Jeremy's bridge, commits 35da316, c1ddc8b, 1fbcf2a)
---

# CIS 502 on-ramp: work order

## 0. Read this first

This document replaces the two-week "If you didn't take 501, start here" route in `course2/sprints/sprint-6` and `sprint-7` with one module, and moves three of that route's teaching pages into Sprint 1 for every student. It is written for whoever or whatever builds the pages. Where it fixes text, paste the text. Where it says "do not," the agent does not, even where the result looks incomplete. Where it is silent, follow `course2/design/502-build-brief.md` sections 3 (exemplar moves), 6 (501 grading findings as constraints), and 7 (voice), and otherwise the 501 source page.

Why one module and not two: the on-ramp's only job is to produce a Problem Frame a person has read and passed. Testing the frame (a person, what exists, the riskiest assumption, a baseline) is Sprint 1 week 2 of the main course, for everyone, and already has its graded item there ("Problem frame, tested"). Putting the testing in the on-ramp too made newcomers do it twice. The teaching pages Jeremy's bridge wrote for that testing are good and the main course lacks them, so they move to Sprint 1.

The student's path, both kinds:

| | Took 501 | Did not take 501 |
|---|---|---|
| Sprint 0 | As built. | As built. |
| On-ramp module | Not shown (Assign To). | Four items, ending in a Problem Frame, pass or no pass. Sprint 1 is locked until it passes. No set length. |
| Sprint 1 | As built, plus the three moved teaching pages, plus the paste-your-frame task on the week 2 walkthrough. | Same pages. |
| Sprints 2 to 5 | As built. | Same. |

## 1. The on-ramp module

**Module header.** Title: `On-ramp: frame a problem before you start (if you did not take 501)`. Position: between `Sprint 0 · Get set up` and `Sprint 1 · Choose a direction`. Visibility: Assign To students without a recorded 501 Pass; if Assign To cannot be set from the repo, the module is published to everyone and the header's first sentence says who it is for and that 501 completers skip it. Prerequisite: `Sprint 1 · Choose a direction` requires completion of this module, where completion is a pass on item 1.4; if Canvas cannot express that from the repo, the staff rule is that a newcomer's Sprint 1 submissions are not scored until item 1.4 has passed, and the header and item 1.1 say so.

Header text (fixed): "If you passed CIS 501, skip this module. If you did not, start here. You need a problem to work on before 502 can start, and this module ends with a Problem Frame that one of us reads and passes. It takes as long as it takes. The ten-week clock does not wait: every week here is a week off your build, which is one more reason to take 501 first if you can. Nothing in this module changes the certificate: you still need the full CIS 501 later."

### 1.1 Start here (page)

- **Source:** new, short. Lift the three concept paragraphs from `course1/sprints/sprint-9/introduction-synthesize-and-show-readiness-v2.md`, section "Sprint 5 Concepts" (requirement not solution; confirmed and inferred; your verdict), trimmed to the first two.
- **Destination:** `course2/sprints/sprint-6/on-ramp-start-here.md`, artifact_id `cis502-on-ramp-start-here`, type page, first item in the module.
- **Keep:** the two lifted paragraphs with their examples, in the 501 wording.
- **Add, fixed text, as a section titled "Words this course uses":**
  - "A problem says who does not know, cannot do, or has to redo what. 'Keeping track takes time' is a cost. 'Each course posts deadlines in a different place, so I miss some' is a problem."
  - "A requirement says what any solution must do, not which one. 'We need a shared tracker' is a solution. 'Everyone knows within a day when an account changes hands' is a requirement."
  - "Confirmed means you saw it, read it in a record, or heard it from the person it is about. Inferred means you believe it but have not checked. Most of what you know at the start is inferred, and saying so is a strength."
  - "Risk means how likely it is that the answer you least want is the true one. Not how bad it would be. Ask 'how likely?' not 'how serious?'"
- **Add, fixed text, last paragraph:** "What this module produces: one Problem Frame, which you hand in at the end. One of us reads it and replies pass or revise, with a comment. When it passes, Sprint 1 opens. In Sprint 1 you will pick one thing to check about this problem first."
- **Do not:** add a readiness verdict, a direction choice, a restart brief, or any note the student keeps privately. Do not add AI feedback.
- **Done when:** the page is the module's first item, carries the four "Words" lines verbatim, and links to item 1.2.

### 1.2 First frames (Canvas walkthrough, 0 points, required)

- **Source:** `course1/sprints/sprint-14/first-frames-walk-through.md`. Reuse its task structure, per-card criteria, export, and body text.
- **Destination:** `course2/sprints/sprint-6/on-ramp-first-frames.md`, artifact_id `cis502-on-ramp-first-frames`, type assignment, `guided_assignment.presentation: walkthrough`, `submission_type: file_upload`, `allowed_extensions: [docx]`, `points: 0`, `grading_type: pass_fail`, `completion_requirement: must_submit`, `export_filename: cis502-on-ramp-first-frames.docx`. Second item in the module.
- **Keep:** the seven-part frame table per frame; the per-card criteria as in 501 for Parts 2, 3a and 3b, 4, 5, and 6; the body's "Example and guidance" with its sample frame; the standing instruction pattern.
- **Cut:** the Part 3c row from every frame table (it is filled in Sprint 1 week 2 here, not Sprint 2); frames 4 and 5; the points on the final-check lines (this item is a check-in); the sentence about 50 points and 35 passing.
- **Change:** "at least three frames" becomes "two or three frames" everywhere it appears, including the gate.
- **Add, first task, kind response, id `find-your-problems`, prompt "Find your problems," fixed text in its instruction section:** "Before you frame anything, list five or six snags from the last two weeks: at work, at home, or in your community. What did you redo, wait for, or not know? One line each. Then mark the two or three where someone pays a cost: time, money, a mistake, or stress. Those are the ones you frame below. A snag nobody pays for is a complaint, not a problem." Sample (fixed): "Reopened two sealed pickup bags to add a missing item; the customer waited. Texted the next shift about returns and they called me after I left. Spent twenty minutes finding last month's invoice. Waited two days for a reply on a shift swap." Mark the first two as framed, with one line each on why.
- **Add, fixed, to the opening paragraph:** "Write without AI first. You will take these frames to your Dojo in the next item."
- **Final check (fixed, no points):**
  - "You submitted two or three frames, and every part of each one is filled in or says, 'I do not know yet.'"
  - "In each frame, Part 2 says what is going wrong and who it is going wrong for, in one or two sentences."
  - "In each frame, Part 5 describes what it would look like if the problem in Part 2 were solved, without saying how to solve it."
  - "In each frame, Part 3a names everyone who feels this problem, and Part 3b says what it costs each of them: time, money, mistakes, or stress."
  - "In each frame, Part 4 says how people deal with this problem now and where that stops working."
  - "In each frame, Part 6 lists at least four assumptions, and each one says which part of the frame it comes from and who could tell you whether it is true."
- **Standing instruction (fixed):** "Required, not graded. Submit two or three complete frames together as one Word file. You will choose between them in the Dojo Lab."
- **Example:** the course's running example (the shop worker packing pickup orders, as of 1fbcf2a). Do not introduce another.
- **Do not:** add AI feedback (`feedback_endpoint` omitted; `feedback_omission_reason`: "No AI on this page by design: the frames are the student's own first view, as in 501."). Do not add a "problem now" field, a readiness question, or a restart brief. Do not shorten the per-card criteria.
- **Done when:** two frame tables with no 3c row, the find-your-problems task first, the six final-check lines verbatim, 0 points, Word export.

### 1.3 Dojo Lab: test, widen, choose (Dojo Lab page, 0 points, required)

- **Source:** `course1/sprints/sprint-14/dojo-lab-test-widen-choose.md` and its brief in `course1/dojo/dojo-labs.txt`.
- **Destination:** `course2/sprints/sprint-6/on-ramp-dojo-lab-test-widen-choose.md`, artifact_id `cis502-on-ramp-dojo-lab-test-widen-choose`, same type and frontmatter shape as the 501 page (transcript task `dojo-transcript`, points 0, must_submit). Third item.
- **Keep:** the three-part page (conversation, transcript, update) and the body text. The brief, verbatim, in the 502 Dojo's course document under this title; the renderer fills Part 2.
- **Change:** "your Dojo" references point at the 502 Dojo and its setup page `cis502-set-up-your-502-dojo`. "First frames" links point at item 1.2. In Part 3, the update goes into the Problem Frame (item 1.4), not into a First frames resubmission. Add one sentence to the brief's close round: "Ask the learner to name a backup problem and say why the chosen one comes first."
- **Do not:** rewrite the brief, shorten the rounds, remove the 3Cs section, or add a readiness verdict.
- **Done when:** the page renders with the three parts, the transcript task, and a link to item 1.4; the brief is in the 502 course document.

### 1.4 Problem Frame (Canvas walkthrough, pass or no pass, required, gates Sprint 1)

- **Source:** `course1/sprints/sprint-14/problem-frame.md` (a reading-presentation guided assignment with three steps and open criteria). Convert to the walkthrough shape the rest of 502 uses, keeping the three steps as three response tasks.
- **Destination:** `course2/sprints/sprint-6/on-ramp-problem-frame.md`, artifact_id `cis502-on-ramp-problem-frame`, type assignment, walkthrough, file_upload docx, `points: 0`, `grading_type: pass_fail`, `completion_requirement: must_submit`, `export_filename: cis502-on-ramp-problem-frame.docx`. Fourth and last item.
- **Keep:** the three steps and their body text: Step 1, which problem you selected and why (the four questions, including the runner-up); Step 2, your Problem Frame pasted whole, all seven parts, 3c blank; Step 3, what moved, what moved it, and one Dojo suggestion you rejected and why.
- **Cut:** the points on every line; the sentence about 50 points and 35 passing; the "No pasted frame in Step 2 is not a pass" sentence (replaced below).
- **Per-task criteria and final check (fixed, no points; these are also the pass standard):**
  1. "Your answer to Step 1, which problem you selected and why, answers all four questions and includes your runner-up."
  2. "In Step 2, your Problem Frame is pasted whole, all seven parts in your own words, with 3c left blank."
  3. "Part 2 of your frame says what is going wrong and who it is going wrong for: someone who does not know, cannot do, or has to redo something. Not a task, a wish, a solution, or a complaint."
  4. "In Step 3, you explain what changed in your Problem Frame as a result of your Dojo conversation and what convinced you. If you didn't change anything, you explain why."
  5. "The problem is one you can work on in this course: someone pays a cost you have seen or heard about, you can reach that person, and there is a routine you could safely try changing by week 8."
- **Standing instruction (fixed):** "Required. Pass or no pass, no points. Submit all three responses as one Word file. One of us reads it and replies pass, or revise with what to change. Sprint 1 opens when it passes. No pasted frame in Step 2 does not pass."
- **Add, fixed, after the standing instruction:** "If you get 'revise,' update the same file and submit it again. After two tries, book a 15-minute check-in from the scheduling page; that is the moment to decide between this problem, your backup, and taking CIS 501 first."
- **Example:** the course's running example. The sample frame in Step 2 is that worker's frame; do not invent a new one.
- **Do not:** add AI feedback. Do not add a readiness verdict, a direction, a baseline, requirements, a stakeholder conversation, or an Inbox step. Do not rewrite the five lines into "I" statements. Do not add points.
- **Done when:** three response tasks, the five lines verbatim in the final check and mirrored in the per-task criteria, the standing instruction verbatim, 0 points, pass_fail, Word export, and the Sprint 1 module lists this item as its prerequisite (or the staff rule from section 1 is stated on the page).

### Staff: reading the Problem Frames

A person reads every frame as it comes in. Five lines on a two-page frame is a ten-minute read. The team sets a rota so frames arriving in the same fortnight do not land on one reader. Pass when all five lines hold; read for meaning. The comment uses one of two shapes, adapted from Jeremy's bridge:

- Revise: "Your frame names [who] and what it costs them. Line [n] is not there yet: [what is missing, in the line's words]. [One sentence on what to add or change.] Update this file and submit it again."
- Pass: "This frame is ready to work on. [One sentence on its strongest part.] Carry [one open question] into Sprint 1; the week 2 check will ask about it."

An AI first pass may draft the comment against the five lines; it does not decide the pass.

## 2. Pages that move from the bridge into Sprint 1

These three pages from Jeremy's bridge are teaching pages for what the week 2 graded item asks every student for, and the main course has no teaching pages for it. Move them; do not rewrite them beyond the changes listed.

| Bridge page (source, artifact_id) | Destination in `Sprint 1 · Choose a direction` | Changes |
|---|---|---|
| `sprint-6/501-bridge-listen-to-stakeholders.md`, `cis502-501-bridge-listen-to-stakeholders` | `sprint-1/listen-where-the-problem-happens.md`, `cis502-listen-where-the-problem-happens`, after `return-to-your-problem`, before `where-im-starting` | Remove "Write section 2: People and constraints" heading and the restart brief references; the notes go in the project log. Remove the 501 video clip's "the clip refers to Sprint Three of 501" sentence; keep the clip. Change the closing Next to `cis502-where-im-starting`. |
| `sprint-7/501-bridge-test-baseline.md`, `cis502-501-bridge-test-baseline` | `sprint-1/test-an-assumption-and-measure-your-starting-point.md`, `cis502-test-an-assumption-and-measure-your-starting-point`, after `where-im-starting`, before `problem-frame-tested` | Remove restart brief references; "Add to your brief" becomes "Add to your project log." Keep the three sections (pick a check that could change your mind; set a baseline; go look at what people already use). Add, fixed, to the first section: "Riskiest means most likely to be false, not most serious if false." Change the closing Next to the requirements page below. |
| `sprint-7/501-bridge-define-requirements.md`, `cis502-501-bridge-define-requirements` | `sprint-1/decide-what-needs-to-change.md`, `cis502-decide-what-needs-to-change`, after the test page, before `problem-frame-tested` | Keep "Write requirements without picking a fix" and its three steps and example. Cut the section "Decide what you know enough to carry forward" (the readiness verdict and direction; the direction is on `return-to-your-problem`, the verdict is the week 2 check-in's). Change the closing Next to `cis502-problem-frame-tested`. |

Sprint 1 module order after the move: `return-to-your-problem`, `listen-where-the-problem-happens`, `where-im-starting`, `test-an-assumption-and-measure-your-starting-point`, `decide-what-needs-to-change`, `problem-frame-tested`, `sprint-1-reflection`.

### 2.1 Change to `problem-frame-tested` (the week 2 graded walkthrough)

- Add a first task, kind response, id `your-frame`, prompt "Your Problem Frame, brought up to date," instruction (fixed): "Paste your Problem Frame, all seven parts, with the changes this week's checks made. Took 501? Paste the frame from your Integrated Problem Document, updated. Came through the on-ramp? Paste the frame that passed, updated. The grader reads a frame, not five answers." Criteria (fixed): "The frame is pasted whole and shows what this week changed, or says why nothing did."
- Add, fixed, to `return-to-your-problem` after the first paragraph, a list titled "Five ways to check something": "Read up. Look at what already exists. Talk to someone. Watch and measure. Try something small. If you took 501 you chose one of these in your Readiness Report; do it this week. If you did not, pick the one that fits your riskiest guess and do that."
- Do not change the item's points, grading type, filename, or its other tasks.

## 3. Retire

Unpublish, do not delete (IDs preserved, per the bridge's own release checklist):

- Module headers `cis502-501-bridge-week-1` and `cis502-501-bridge-week-2` and their modules.
- `cis502-501-bridge-find-a-problem` (its find-your-problems idea now lives in item 1.2's first task; its two-frame drafting is item 1.2).
- `cis502-501-bridge-revise-your-frame` (its content is Sprint 1 week 2).
- `cis502-501-bridge-draft-problem-frame` and `cis502-501-bridge-tested-problem-frame` (replaced by items 1.2 and 1.4 and the main course's week 2 item).
- `cis502-501-bridge-readiness-review` (the Inbox review; replaced by the pass on item 1.4 and the comment).
- The restart brief template in `cis502-prepare-for-your-kickoff` and every reference to "restart brief" across Sprints 0 to 2 (`welcome-to-cis-502`, `your-path-through-cis-502`, `return-to-your-problem`, `where-im-starting`, `problem-frame-tested`, `compare-ways-to-close-the-gap`, `options-and-direction`). Replace each reference with "your Problem Frame" or "the on-ramp," whichever fits the sentence.
- The earlier `course2/review/catch-up` practices, already noted as not part of the route.

Update `course2/README.md` "Two ways into Sprint 1" and `homepage.yaml` to match sections 1 to 3.

## 4. Done when (whole work order)

1. The on-ramp module sits between Sprint 0 and Sprint 1 with items 1.1 to 1.4 in order, and no other items.
2. Items 1.2 and 1.4 are Word-upload walkthroughs at 0 points, pass_fail; item 1.3 is a Dojo Lab page with a transcript task; item 1.1 is a page.
3. The five pass lines appear on item 1.4 verbatim; the six final-check lines appear on item 1.2 verbatim; the four "Words this course uses" lines appear on item 1.1 verbatim.
4. No page in the module mentions a restart brief, an Inbox review, a readiness verdict, a direction, a baseline, or requirements.
5. Sprint 1 lists the three moved pages in the stated order and `problem-frame-tested` has the `your-frame` task first.
6. "Restart brief" appears nowhere in Sprints 0 to 2.
7. The bridge modules and pages are unpublished with IDs intact.
8. `python canvas_sync/schema.py --all`, `python canvas_sync/link_audit.py --all`, and the unit suite pass.
9. One running example across the module and Sprint 1.

## 5. Open for the team, not for the builder

1. Who is on the reading rota for on-ramp frames.
2. Whether Canvas can express the Sprint 1 prerequisite and the Assign To from the repo, or whether both are a manual Canvas step on release (the bridge's release checklist says the publisher cannot set either).
3. Whether the Sprint 1 week 2 check-in is enough for a newcomer whose frame passed but is thin, or whether a newcomer gets a kickoff check-in after the on-ramp as well.
