---
type: assignment
title: The story and the reflection Canvas Walkthrough
slug: the-story-and-the-reflection
artifact_id: cis502-the-story-and-the-reflection
sprint: 5
week: 10
module: Sprint 5 · Tell the story and reflect
position: 4
publish: true
learner_labels: true
delivery_mode: guided_assignment
completion_requirement: must_submit
points: 50
grading_type: pass_fail
submission_type: file_upload
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  criteria_open: false
  stacked_tables: true
  feedback_availability: You can ask for AI feedback on the evidence rows only. Review your story and reflection with the checklists.
  purpose: Tell an evidence-backed story of the solution in use and explain the judgments that were yours.
  feedback_protocol: walkthrough-v1
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  export_filename: cis502-s5-story-and-reflection.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 5 graded submission: The story and the reflection.'
  - Part 1 includes your written story or a link to your recording and a captioned evidence index. Part 2 is your own reflection.
  tasks:
  - id: story
    kind: response
    reports_on_people: true
    self_check:
    - 'Connect the original need, the version, what someone did and the result your evidence supports.'
    - 'If you link a recording, say which moment to watch.'
    prompt: Part 1 · Tell the story of one real use
    instruction_section: Show the solution in context
    criteria:
    - The written or recorded story connects the original need, the actual version, what someone did and the result
      you can support.
    - Other people’s words appear as labeled paraphrases with names removed.
  - id: evidence
    kind: table
    prompt: Part 1 · Connect each piece of evidence to a claim
    instruction_section: Build the evidence index
    columns:
    - id: piece
      label: Item
      width: 3
    - id: shows
      label: What it shows
      width: 4
    - id: claim
      label: The claim it supports
      width: 4
    - id: caption
      label: Link, or "inserted after export"
      width: 3
    header_rows: 1
    rows:
    - id: piece-one
      label: Piece 1
      cells:
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Photo of the binder cover. You can read the next owner and next action without opening the binder. Inserted after export.'
        avoid: Saying the photo proves a lead read the card. You’d need an observation or a tally for that.
    - id: piece-two
      label: Piece 2
      cells:
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Shift tally from my log. I counted follow-ups over two shifts at a time. We had six before the card, four with it inside the binder and three with it on the cover. Both leads read it on the cover. I can’t tell what caused the drop. Inserted after export.'
        avoid: Calling the drop in follow-ups proof that the card caused it.
    - id: piece-three
      label: Piece 3 (optional)
      cells:
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Week 7 note, incoming lead (paraphrased, name removed): She saw who was responsible as she picked up the binder. She could use the card during a real shift. Written in this row.'
        avoid: A third item that repeats what the first two already show.
    criteria:
    - Each row names the item, the detail it shows and the one claim that detail supports.
    - Each item is inserted after export, reachable through a link your instructor can open, or written in its row.
    feedback_enabled: true
  - id: reflection
    kind: response
    reports_on_people: true
    self_check:
    - 'Write it yourself. Tell what changed and what the person said or you noticed.'
    - 'Explain your decision, the tradeoff and where your ideas came from. Include a moment you disagreed with AI or changed course.'
    - 'Say what’s still open and what you’d take on next.'
    prompt: Part 2 · What did you decide, and why?
    instruction_section: Reflect in your own words
    criteria:
    - Say what changed, what is still open and what your stakeholder said (or what you noticed as the only user).
    - Explain a decision that was yours, a tradeoff and where your ideas came from, including a moment you and AI
      differed or you changed course, and what you would take on next.
  final_check:
  - My story follows one real use from the original need to the result. I compared the result with my starting measure and prediction or explained why I couldn’t. If I recorded it, I said what to watch for.
  - I connected two or three pieces of evidence to specific claims. I wrote each item in its row, inserted it in the Word file or checked that my instructor can open its link.
  - I wrote my own reflection. I explained what changed, what someone said or I noticed, and what is still open.
  - I traced one decision to my sources, explained a tradeoff and a moment I disagreed with AI or changed course, and said what I’d take on next.
  - I labeled paraphrases and removed identifying details, including my own name.
allowed_extensions:
- docx
learning_goal: Tell an evidence-backed story of the solution in use and explain the judgments that were yours.
---

# The story and the reflection

Turn in **one DOCX** with both parts by the end of week 10. Have your own outline, the version you tried, your project log and **Here’s what I changed and why** (cis502-s4-what-i-changed-and-why.docx) handy. Use the same evidence to tell the story in Part 1 and explain a decision in Part 2.

## Show the solution in context

Who had the problem? Use your outline to describe what you saw in week 2 and what you predicted in week 4. Walk your reader through one time someone used your solution. What did they do or say? If you were the only user, describe what you did.

Compare the result with your starting measure and prediction, or explain why you can’t. What did you learn, even if the idea didn’t work? What’s one thing the evidence can’t tell you?

Paraphrase what people said, label it as a paraphrase and leave out names. Use the checklist under each box to review your story and reflection. AI feedback is off for both to protect the people you write about.

Write your story here, or paste the full link to your recording and say what to watch for. For a recording, use a drive you already have. Keep the link restricted and check that your instructor is listed as a viewer. A filename alone won’t open the recording.

## Build the evidence index

Choose two or three items. For each one, point out a detail and say which claim it supports. Then tell your reader where to find it:

- **A screenshot, photo or demo still:** write “inserted after export” in the row. Add the redacted image next to it in the Word file after you download it.
- **A video or longer demo:** paste the link to the file you shared with your instructor.
- **A count or a short note:** write the relevant data in the row itself.

If you have two pieces, leave the third row empty.

## Reflect in your own words

Read your Sprint 1–4 reflections. Find a decision you can trace to a dated note. You don’t need to upload those notes again. **Write this part yourself, without AI.**

In the volunteer project, follow-up messages dropped. The tally doesn’t tell you why the volunteer moved the card. One lead had missed it inside the binder. That detail explains why the volunteer moved the card to the cover instead of adding the instructions the Dojo suggested.

Try these headings in the box below. A few lines under each are enough.

- **What I noticed.** What changed? Paraphrase what your stakeholder told you. If you were the only user, what did you notice?
- **What I decided.** Which needs were hard to meet at the same time? What did you choose, and what did you give up?
- **Where the idea came from.** How did you combine ideas from people, AI and your own experience? Describe a time you disagreed with AI or changed course.
- **What’s next.** What’s still open? What would you take on next?

For **Complete**, tell the story of one real use, connect two or three pieces of evidence to your claims and explain a decision in your own reflection.

Open the downloaded Word file. Check that the story or recording link, evidence index and reflection are in the same file. Add any missing images and save before you upload. Keep a copy for your portfolio.
