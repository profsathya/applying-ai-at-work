---
purpose: What the CIS 502 course generator needs beyond the Proposed arc tab, drawn from building and grading CIS 501; the Self-check records for the six graded items, the exemplar pages and moves to reproduce, one running example, the 501 handoff vocabulary, grading findings as page constraints, and the voice rules
status: v0.1 draft, 9 December 2026 (Leslie with Claude; Self-check lines pending Leslie and Melisa's read, Sprint 1 first)
depends_on: CIS 502 Sprint Planning, Proposed arc (Leslie) tab; course1/design/self-check-guide.md; course1/design/sprint-1-self-checks.md (v0.4.1); course1/design/sprint-2-self-checks.md (v0.6); course1/design/sprint-5-self-checks.md (v0.1); course2/reports/authoring/20261209T195330Z-cis502-designing-solutions.md
---

# CIS 502 build brief

The Proposed arc tab says what students do and what they hand in. It does not say how a page should read, what full points looks like on each line, which example to carry through the course, or what 501 learners actually did that the pages need to head off. This brief holds those. It is written for whoever or whatever writes the pages next, and it is to be read with the arc tab, not instead of it.

## 1. Write the Self-check records first

In 501 the lines with their points were settled in a design record before the page was written, and the page text was derived from the lines. The 9 December build wrote pages first and improvised the final-check lines, which is why they read "I explained my choice against..." (the guide bans "I wrote" phrasing) and carry no points.

The records for the six graded items are in section 2. Each follows `course1/design/self-check-guide.md`: five lines, each an observable statement of full points in the page's own words, points adding to 50, three rungs (full, 3, 1) with the 3 rung as the pass standard, a rank, a tag, and a gate where the core thing can be absent. The full-points lines go on the page with their points. The rungs stay in the record and come back in the grading comment.

Carried in from the 501 first batches: rungs only, no single-point deductions; score each thing once; a held or unchanged result, with why, is a full answer; AI-shaped writing is noted for a check-in, not deducted; read for meaning, and if the idea is there in the learner's own words, give the points; a blank part is a 1 on its line, not a 0 on the item.

Open decision for the header of each record: whether the student sees the points or Complete/Incomplete. The records are written at 50 with 35 passing either way.

## 2. Self-check records

Sprint 1 settled with Leslie, 10 December. Sprints 2 to 5 pending.

### Sprint 1. Options and direction, 50 points

Graded at the end of Sprint 1. The zero-point "Where I'm starting" check-in in week 1 carries the 501 direction follow-through (did you do the quick look your Readiness Report said you would, and what did it tell you) and whether the problem still holds after the break; neither is scored here.

Gate: fewer than two options, or no direction chosen, is not a pass, whatever the other lines score.

| # | On the page | Pts | 3 rung (pts) | 1 rung (pts) | Rank | Tag |
|---|---|---|---|---|---|---|
| 1 | You compared two or three options, each a different way to close the gap, and each says in a sentence what would happen and when. | 14 | Two options, but one is the same idea in different clothes, or one is a label with no how. Each option should change something different, and say what happens. (10) | One option, or none says how it would work. (3) | 2 | completeness |
| 2 | You chose a direction and said why this option over the others, pointing to the requirements it meets that they do not. | 18 | A choice with a reason, but the others are not compared, or no requirement is pointed to. A choice is only a choice against something. (13) | A choice with no reason, or the reason is a feeling or "AI recommended it." (4) | 1 | judgment |
| 3 | You name any people or tools this solution depends on you having access to, and whether you have that access now. | 8 | Named, but without saying whether you have it. The gap between "my partner" and "my partner has agreed" is the point. (6) | Missing. (2) | 4 | specificity |
| 4 | You identify a specific metric that should be different once your solution is working, and say where that metric stands today. | 10 | A metric is named but not where it stands today, or what is named cannot be counted or measured. (7) | No metric. (2) | 3 | honesty |

Total 50. Passing 35. Partial on every line gives 36. Four lines, under the guide's target of five, because the item is a decision, not a document.

Grading note. A line tests only what is on the page in front of the grader. Where the sprint wants students to use earlier work (start from the 4c rows of the Integrated Problem Document), the page says where to look and the sample shows it; the line tests the result, not the source. Two reasonable options that appear nowhere in the student's 501 work are not marked down. Read for meaning. Rungs only.

Page guidance that goes with the lines, not scored: this is the first time the course asks for a solution, and 501 kept them away from solutions on purpose, so say so; start from the 4c rows, since each one that met most requirements is half an option ("adopt this and add what it misses"); a solution can be a routine, an agreement between people, a practice plan, a tool you adopt, or a decision, and the sample shows a non-tool option; "metric" gets a plain gloss and three examples (months over budget, deadlines missed, pauses to translate in a debate); the metric can change in Sprint 2 when the plan is written, so no one is locked in by a week-1 guess; costs and benefits wait for Sprint 2; time estimates are not asked for.

Decisions on the way to these lines (Leslie, 10 December): "drawn from what already exists in 501" is page guidance, not a scoring test, because the grader cannot check provenance without the 501 document open and should not dock new ideas. "Go and look" (checking the chosen option) moved to Sprint 2, because a student cannot know what to check until the plan exists; in Sprint 1 the look available is at the problem, and the zero-point check-in carries it. "Over the strongest alternative" became "over the others," since one alternative was a floor, not a ceiling. "One thing that should be different" became "a specific metric," which rules out feelings.

### Sprints 2 to 5

(Pending. Sprint 2, Draft solution design, next: the arc names eight things for five lines, so the first decision is which merge.)

## 3. Exemplar pages and the moves to reproduce

Point the generator at these 501 pages and ask it to reproduce their moves, not their content:

- `course1/sprints/sprint-14/problem-frame.md` (reading presentation, lines with points open under Steps, standing instruction with pass mark and gate)
- `course1/sprints/sprint-14/first-frames-walk-through.md` (walkthrough, final_check with points, per-card criteria that match, pointer line to the points)
- `course1/sprints/sprint-16/what-exists-and-what-it-means.md` (two steps, one entry, "go and look" made explicit with examples)
- `course1/sprints/sprint-16/problem-frame-is-it-worth-pursuing.md` (verdict with reasons, "no" is a full answer)
- `course1/sprints/sprint-9/integrated-problem-document-canvas-walkthrough.md` (what to bring, "Missing something? Use what you have", each section has one job, where to look)
- `course1/sprints/sprint-14/dojo-lab-test-widen-choose.md` and `course1/dojo/dojo-labs.txt` (the Dojo Lab three-part page and the brief format)

The moves:

- A direct opening that says what the page is for in one or two sentences, then "What you need" or "What to bring."
- Steps in the order the student does them, each with a plain instruction, a short sample in the running example, and "Where to look" naming the earlier document and section.
- A "Missing something? Use what you have" block wherever a page depends on earlier work. Naming a gap is fine; writing as if it is not there is not.
- The standing instruction near submission: points, pass mark, and the gate in one sentence ("50 points; 35 passes. No plan pasted in Step 2 is not a pass.").
- The Self-check lines with points, open on reading pages, in the final check on walkthroughs. Per-card criteria on a walkthrough say the same thing as the lines, in the same words.
- A sample after each step, in the running example, written the way a student would write it, not the way a rubric would.
- Instructions that matter for grading never sit only at the bottom of the page. 501 learners missed the second-upload instruction for exactly that reason.

What not to do, from the 9 December output: compressed labels in place of instructions ("Option 1 · operation, source, fit and cost"); self-check lines that start with "I"; an example students cannot picture; rubric vocabulary ("feasible," "distinct," "constraint") where a plain word works.

## 4. One running example

501 used Elena's dental office for the concept checks and Dana's account handovers for the walkthroughs, the same characters every sprint. 502 needs one example that looks like the cohort's problems: a routine or an agreement with a tracker, not an app, with one or two people around it who can react.

Proposed: Sam, who shares household money with a partner and keeps running past the monthly budget. The 501 requirements Sam brings: both of them know what is left for shared expenses before the month ends; the check takes under ten minutes a week; nothing new to pay for. What exists: the budgeting app Sam already has, which categorizes but does not prompt a conversation. Sprint 1 options: a weekly ten-minute check-in with a shared note, the app's alerts turned on and a rule for what happens when one fires, or a cash envelope for the one category that overruns. Sam picks the check-in. Sprint 2 plan: Sunday evening, fifteen minutes, one shared note with three lines, starts next week, "working" means both can say the number without looking. Riskiest assumption: the partner will keep showing up. Sprint 3 first version in use by week 5; the partner skips week two; Sam moves it to a time that already exists (after a standing call). Sprint 4: the measure is weeks both knew the number, four of six; the assumption held with the change. Sprint 5: the story and the reflection.

Sam is fictional and a composite. No real learner's words or details go into the example.

## 5. The 501 handoff, by name

Pages should point at these exactly, so students find them:

- Integrated Problem Document: Section 1a (the problem), 1b (the current Problem Frame), 2 (what I know and how sure I am), 3 (how the problem changed or why it held), 4a (what a solution must do: two to four requirements, each confirmed or inferred), 4b (one conflict), 4c (what already exists or has been tried, against the requirements).
- Readiness Report: Part 0 (verdict before looking), 1 (where I stand), 2 (how I have grown in how I work), 3 (how my thinking has changed), 4 (what I still need to learn), 5 (my direction: read up, investigate what is out there, talk to someone, watch and measure, try something small; and the verdict again).
- Problem Frame, Parts 1 to 7, with Part 6 assumptions and their Status column and Part 3c filled in Sprint 2.
- Stakeholder Map: each person's "Next question to ask." Stakeholder Validation Report: "The next question you would ask" and "What still needs validation."
- Dig into your assumptions tables and the What already exists table from Sprint 2.

Some students will arrive without some of these. The missing-work block on each page says what to use instead.

## 6. What 501 learners did, as constraints on the pages

Each of these was seen in grading and is a sentence a 502 page should say out loud.

- Assumptions were written about details inside the problem ("one round takes a week") rather than about whether the problem or the solution holds. Where 502 asks for the riskiest assumption, say: the one that, if wrong, means this solution does not work, and give an example of each kind.
- "How risky" was read as "how serious," not "how likely." Ask the likelihood question directly: how likely is the answer that would sink this, and why.
- Part 6 filled up with "other people have this problem too." In 502, an assumption about whether others share the problem is not an assumption about the solution.
- Instructions placed at the bottom of a page were missed (the second upload after the Dojo Lab). Anything the grade depends on goes near the top and in the standing instruction.
- Text-file uploads exported empty through the de-identification tool. Word only, as the 9 December build already requires.
- Submissions arrived without the artifact the gate depends on (no pasted frame). Each graded item names its gate on the page.
- Polished, technical, evenly structured writing appeared in several submissions. Not deducted; noted for a 1:1. Pages ask for the student's own words and for a moment they can point to.
- Learners read a criteria box only when it was open on the page. Points on the lines, visible.
- "I chose not to investigate" was offered as what was tried. Say that looking means opening the thing, reading its pages, or asking someone, and give the three examples.

## 7. Voice

Plain words a stranger would use. Short sentences. Hyphens and colons are fine in moderation; no em dashes. Questions over directives in feedback and in prompts ("What did you give up?" rather than "State the tradeoff"). Refer to earlier work by what it is ("your requirements") rather than by number where a plain reference works, and give the number once in "Where to look." A sentence beats a label. Say who does what.

## 8. The 502 Dojo brief

The arc calls for a lean, separate 502 Dojo with new skills, so it can help students build as well as push back. Keep the 501 brief's rules (one question at a time, ask what the student thinks first, never rewrite their work, say when you are pushing and why, ease off when a line has been defended, do not invent facts about their situation) and its round structure with named roles. Add the modes 502 needs: challenger for the Sprint 2 plan, builder's partner for Sprint 3 (small steps, define done first, show what is wrong), tough audience for the story. The brief lives in a course document the Dojo reads, as in 501, so it can change without students re-pasting.
