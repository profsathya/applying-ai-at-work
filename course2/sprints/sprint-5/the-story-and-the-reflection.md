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
  feedback_availability: Get AI feedback is available on evidence rows only. Use the checklists for your story and reflection.
  purpose: Tell an evidence-backed story of the solution in use and explain the judgments that were yours.
  feedback_protocol: walkthrough-v1
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  export_filename: cis502-s5-story-and-reflection.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 5 graded submission: The story and the reflection.'
  - Part 1 is the story of one real use (written, or a recording link) with a captioned evidence index. Part 2
    is the learner’s own reflection.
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
        example: 'Photo of the binder cover. Shows the two-field card on the cover, with next owner and next action
          readable. Supports: an incoming lead can find the card without opening the binder. Inserted after export.'
        avoid: Claiming a photo shows the card was read. A photo shows where something is; a tally or an observation
          shows use.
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
        example: 'Shift tally from my project log. Shows six follow-ups in two shifts before the card, four with
          it inside the binder, three with it on the cover, and both leads reading it on the cover. Supports: leads
          read the card once it moved; the cause of the drop is unclear. Inserted after export.'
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
        example: 'Dated note, week 7, incoming lead (paraphrase, name removed). Shows she saw the next owner as she
          picked up the binder. Supports: the card was usable during a real shift. Written in this row.'
        avoid: A third item that repeats what the first two already show.
    criteria:
    - Each row names the item, the detail it shows and the one claim that detail supports.
    - Each item is inserted after export, reachable through a link your instructor can open, or written in its row.
    feedback_enabled: true
  - id: reflection
    kind: response
    reports_on_people: true
    self_check:
    - 'Write it yourself. Say what changed, what is still open and what your stakeholder said, or what you noticed as the only user.'
    prompt: Part 2 · What judgment was yours?
    instruction_section: Reflect in your own words
    criteria:
    - Say what changed, what is still open and what your stakeholder said (or what you noticed as the only user).
    - Explain a decision that was yours, a tradeoff and where your ideas came from, including a moment you and AI
      differed or you changed course, and what you would take on next.
  final_check:
  - My DOCX contains both my story (or an accessible recording link) and the reflection I wrote myself.
  - Two or three items show what was tried and what the evidence supports, each inserted after export, linked or
    written in its row.
  - My reflection explains a decision that was mine, a tradeoff, where my ideas came from, a moment AI and I differed
    or I changed course, and what I would take on next.
  - I checked access to any linked files, paraphrased other people’s words and removed private details, including my own name.
allowed_extensions:
- docx
learning_goal: Tell an evidence-backed story of the solution in use and explain the judgments that were yours.
---

# The story and the reflection

Open your own outline, the version you tried, your project log and **Here’s what I changed and why** (cis502-s4-what-i-changed-and-why.docx). You will use the same evidence twice. First, show a reader what happened. Then explain a decision that mattered. Submit **one DOCX** with both parts by the end of week 10. Your instructor marks it Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## Show the solution in context

Start with your own outline. Introduce the problem, who experienced it and your starting measure from week 2. Compare your week 4 prediction with what happened, or explain why you can’t. Take the reader through one actual use of the solution. What did the user do or say? What changed or failed? Give the outcome your evidence supports and one limit. A sole user can report their own real use. If you include what someone said, paraphrase it and remove names. AI feedback is off for the story and the reflection because they report on other people; check them with the list under each box.

Write the story here, or enter the full link to your short recorded story and a sentence telling the viewer what to watch. Store the recording on a drive you already use, give your instructor access and keep the link restricted. Check that the sharing panel lists your instructor as a viewer. A filename alone will not give your reader access.

## Build the evidence index

Choose two or three items that support the story. In each row, name the item, say what detail it shows and name the one claim that detail supports. Then show the reader how to see it:

- **A screenshot, photo or demo still:** after you download the DOCX, insert the redacted image next to its row and write “inserted after export” in its row.
- **A video or longer demo:** paste the link to the file you shared with your instructor.
- **A count or a short note:** write the relevant data in the row itself.

If you have two pieces, leave the third row empty.

## Reflect in your own words

Read your Sprint 1–4 reflections and find one decision you can trace to a dated note. Use that moment to explain your thinking. **Write this part yourself, without AI.** You don’t need to upload those notes again. In a few short paragraphs, cover:

1. What changed, and what is still open.
2. What your stakeholder said along the way, paraphrased. If you were the only user, what you noticed in your own use.
3. A moment when you and AI saw things differently, or when you changed course. What did you notice, and what did you decide?
4. A tradeoff: where things pulled in different directions, between people or between your own needs, and how you decided.
5. Where your ideas came from, and how you combined what you learned from people, AI and your own experience.
6. What you would take on next.

In the volunteer project, one lead missed the card inside the binder. That observation explains why its maker moved the card to the cover; the count alone would leave the choice unexplained. Earlier, the Dojo suggested adding an instructions field, and the maker rejected it to keep the card quick to fill in at the end of a shift. Find the equivalent decision in your own work.

Use the checklist under the box to review your reflection.

After exporting, open the DOCX and check that the story, evidence index and reflection travel together. Insert any remaining images and save the file before uploading it. Keep this copy as your portfolio record.
