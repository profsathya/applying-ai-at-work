---
purpose: Spec for the CIS 502 on-ramp, the one or two Canvas modules shown only to students who enter 502 without 501; what it contains, what it is compressed from, its one graded item and its Self-check lines, and what Jeremy's generator should build from
status: v0.1, 15 December 2026 (Leslie with Claude, from Proposed arc v2 weeks 1 and 2 and the 502 build brief week 2 record; for the team's 11:45 check-in)
depends_on: CIS 502 Sprint Planning, Proposed arc v2 (Leslie, draft) tab, rows 6 and 7; course2/design/502-build-brief.md (PR #320), section 2 week 2 record and section 3 exemplar moves; course1/design/sprint-1-self-checks.md (v0.4.1); course1/design/sprint-2-self-checks.md (v0.6); course1/design/self-check-guide.md
---

# CIS 502 on-ramp

## What it is and who sees it

Two weeks of problem-finding and framing at the front of CIS 502, for students who enter without CIS 501. Shown only to them through Canvas "Assign To" (Clare and Tacey's plan, 14 December). Students who completed 501 never see it and start at Sprint 1 of the regular 502.

The team's position, which the pages say plainly: this path is not recommended for students who want the certificate. It is the full 502 plus two weeks of condensed 501 in ten weeks, and they still have to take the full 501 later. The on-ramp exists so a student who stays in 502 anyway has a problem to work on.

What the on-ramp has to produce, because regular 502 Sprint 1 starts from it: a Problem Frame; two to four requirements; one person who feels the problem and what they said; one thing that already exists and where it falls short; the riskiest assumption and what was found; a baseline count. That is the list regular 502 pages point at (build brief, section 5).

## Shape

Two modules, one per week. One zero-point check-in, one graded item, one required 15-minute check-in. Nothing else.

| Week | Module | Student does | Hands in |
|---|---|---|---|
| 1 | On-ramp 1: Find and frame a problem | Frames two or three problems from their own work or life in a short table. One Dojo Lab, test, widen, choose: the Dojo pushes on each frame and widens the field; the student picks one and names a backup. | Own your progress (0 points): First frames and my pick. The frames as a Word file, which one, which is the backup, why. |
| 2 | On-ramp 2: Is it worth solving? | One question, four places. Ask one person who feels it. Look at one thing that already exists, outside the chat. Name what has to be true, pick the one most likely to be false, go and look. Take the count. Update the frame, give a verdict (pursue, or switch to the backup), write two to four requirements. | Graded (50 points): Problem Frame, tested. Then book the required check-in: is this worth solving? |

Week 1 is 501 Sprint 1 in one week. Week 2 is 501 Sprint 2 (Dig, What exists, taking stock), the one conversation from Sprint 3, and the requirements from Sprint 5 section 4a, in one week with one question. The 501 Sprint 5 synthesis is left out; after two weeks there is nothing to synthesize.

## What to build each module from

Compress, do not rewrite. The 501 pages below are approved and in the course voice. Each on-ramp page should be derived from them by cutting, with the exemplar moves from the build brief section 3 kept (direct opening, what you need, where to look, a sample in the running example, points on the lines, standing instruction with the pass mark and gate).

Module 1, Find and frame a problem:
- `course1/sprints/sprint-14/first-frames-walk-through.md`. Keep the seven-part frame table and the per-card tests. Cut to two or three frames required (501 asked for three). Cut Part 3c entirely (it is filled in week 2 here, not Sprint 2). The Self-check lines carry over trimmed: complete frames; Part 2 says what is going wrong and for whom; Part 5 describes fixed without a fix; Part 3a and 3b name people and costs; Part 4 says how it is handled and where that stops working; Part 6 lists assumptions with part and who. Points can stay as in 501 since this is a check-in, not graded.
- `course1/sprints/sprint-14/dojo-lab-test-widen-choose.md` and the brief in `course1/dojo/dojo-labs.txt`. Keep the three-part page (conversation, transcript, update) and the brief's rounds. Add "name a backup" to the close round. The 502 Dojo runs it; the brief goes into the 502 course document.
- `course1/sprints/sprint-14/problem-frame.md`, Step 1 only (which problem and why, with the runner-up), as the check-in's questions. Steps 2 and 3 are not needed; the frame itself is pasted in week 2.

Module 2, Is it worth solving?:
- `course1/sprints/sprint-16/dig-into-your-assumptions-walk-through.md`. Cut to one assumption: what has to be true for this to be a problem worth solving, which is most likely to be false, go and look, what you found. Carry the 501 grading findings onto the page: an example of an assumption about the problem versus a detail inside it; "how risky" asked as "how likely is the answer that would end this."
- `course1/sprints/sprint-16/what-exists-and-what-it-means.md`, Step 2 and the "go and look" paragraph added in PR #286. Cut to one thing that exists, with the three examples of looking (a product: its website, help pages, reviews; a practice: ask someone who does it; a resource: open it).
- `course1/sprints/sprint-16/stakeholder-conversation-canvas-walkthrough.md`, the conversation notes task only. Cut to one person, what they said it costs them, in their words. "Or who would know" for solo problems.
- `course1/sprints/sprint-16/problem-frame-is-it-worth-pursuing.md`. Keep the verdict with reasons and "switch to the backup" as a full answer. Keep the updated frame pasted whole with Part 3c filled.
- `course1/sprints/sprint-9/integrated-problem-document-canvas-walkthrough.md`, Section 4a only: two to four requirements, each saying what any solution must do or must not break, none naming a tool or a fix, each marked confirmed or inferred.
- Baseline: new, one paragraph. One count or a short log of how things stand today, dated. It is the first entry of the build log that regular 502 Sprint 1 starts.

One running example through both modules: Sam and the household budget, from the build brief section 4, which already has the week 1 frames (budget, garage, long meeting) and the week 2 checks.

## The graded item: Problem Frame, tested, 50 points

From the build brief section 2 (proposed, for Leslie and Melisa's read). Gate: no frame, or no requirements, is not a pass.

| # | On the page | Pts | 3 rung (pts) | 1 rung (pts) | Rank | Tag |
|---|---|---|---|---|---|---|
| 1 | Your Problem Frame is pasted whole and brought up to date after the week's four checks, with Part 2 saying what is going wrong and for whom. | 10 | The frame is there but unchanged by anything you found, or Part 2 names a condition or a cost without what someone cannot do or has to redo. What did this week change in it? (7) | Several parts missing, or Part 2 is a task, a wish, or a solution. (2) | 4 | completeness |
| 2 | You talked to one person who feels the problem, or who would know, and wrote down what they said it costs them, in their words. | 10 | A person is named and talked to, but what they said is summarized in your words or carries no cost. Their words are the evidence. (7) | No one asked, or "I will ask later." (2) | 2 | honesty |
| 3 | You looked at one thing that already exists for this problem, outside the chat, and said what it does and where it falls short for the people in your frame. | 8 | Something named without what you saw, or seen without where it falls short. Say where you looked and what it told you. (6) | Nothing looked at, or only what AI said about it. (2) | 5 | honesty |
| 4 | You named what has to be true for this to be a problem worth solving, picked the one most likely to be false, went and looked, and said what you found. | 12 | The list is there and one is picked, but it is picked for how bad it would be rather than how likely, or nothing was done to find out. Riskiest means most likely to be false. Go and look at that one. (8) | Assumptions about details inside the problem only, or none that could end it, or no pick. (3) | 1 | judgment |
| 5 | You wrote two to four requirements, each saying what any solution must do or must not break, drawn from what the person said and where what exists falls short, with none naming a tool or a fix. | 10 | Requirements are there but one names a solution, or none traces to the person or the gap. Say what any solution must do, and leave how open. (7) | Requirements are solutions, or fewer than two. (2) | 3 | judgment |

Total 50. Passing 35. Partial on every line gives 35. The verdict and the baseline are on the page and not scored (the verdict is the check-in's subject; the baseline is scored in regular Sprint 1 as "where the metric stands today"). Rungs only, read for meaning, as in 501.

## The check-in

Required, 15 minutes, booked from the week 2 page into standing office hours: is this a problem worth solving? The frame, what the person said, the riskiest assumption. A switch to the backup is a fine outcome and cheap here. This is the one place a human sees the problem before the student starts building on it; 501 showed viability gets decided here.

## Open for the team

1. Does week 1 fit in one week for someone who has never framed a problem? 501 gave it two. If not, the on-ramp is three weeks and the student's 502 is that much longer.
2. The load: these students do the full 502 plus this. The on-ramp page says so plainly, and Tacey's message to students should too, before they choose this path.
3. Who grades the on-ramp item, and does it count toward the 502 grade or sit beside it? It is 50 points in the arc; if 502's five graded items are already the course grade, this is either a sixth or a required pass-fail.
4. Whether the 501 completer and any 502 students who skip the on-ramp need a one-page "what the on-ramp produced" so regular Sprint 1 pages can point at it for everyone.
