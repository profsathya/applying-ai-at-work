---
type: assignment
title: The story and the reflection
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
  purpose: Tell an evidence-backed story of the solution in use and explain the judgments that were yours.
  feedback_protocol: walkthrough-v1
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  export_filename: cis502-story-and-reflection.docx
  tasks:
  - id: story
    kind: response
    prompt: Part 1 · Tell the story of one real use
    instruction_section: Show the solution in context
    criteria:
    - The written or recorded story connects the original need, the actual version, what someone did and the result
      you can support.
    feedback_enabled: true
  - id: evidence
    kind: table
    prompt: Part 1 · Connect each piece of evidence to a claim
    instruction_section: Build the evidence index
    columns:
    - id: piece
      label: Piece
    - id: caption
      label: Evidence, caption and access
    header_rows: 1
    rows:
    - id: piece-one
      label: Piece 1
      cells:
      - text: Piece 1
      - text: ''
        response: true
    - id: piece-two
      label: Piece 2
      cells:
      - text: Piece 2
      - text: ''
        response: true
    - id: piece-three
      label: Piece 3 (optional)
      cells:
      - text: Piece 3 (optional)
      - text: ''
        response: true
    criteria:
    - Each caption names the item, the detail it shows and the claim that detail supports.
    feedback_enabled: true
  - id: reflection
    kind: response
    prompt: Part 2 · What judgment was yours?
    instruction_section: Reflect in your own words
    criteria:
    - Explain a specific steering decision, the evidence that shaped it, a tradeoff and whose needs it affected.
    - Trace the origin of an idea, how you combined inputs, what remains open and what you would do next.
    feedback_enabled: true
  final_check:
  - My DOCX contains both my story (or an accessible recording link) and my own reflection.
  - Two or three captioned pieces let the instructor see what was tried and what the evidence supports. I tested any
    links and removed private details.
allowed_extensions:
- docx
learning_goal: Tell an evidence-backed story of the solution in use and explain the judgments that were yours.
---

# The story and the reflection

Open your own outline, the version you tried, and your Sprint 3 and 4 notes. You will use the same evidence twice. First, show a reader what happened. Then explain how you made a decision that mattered. Submit **one DOCX** with both parts by the end of week 10. Your instructor marks it Complete when each part has its required evidence. An Incomplete comes with a specific revision.

## Show the solution in context

Start with your own outline. Introduce the problem and who experienced it. Take the reader through one actual use of the solution. What did the user do or say? What changed or failed? Give the outcome your evidence supports and one limit. A sole user can report their own real use.

Write the story here, or enter the full instructor-accessible link to your short recorded story and a sentence telling the viewer what to watch. Test sharing without making private work public. A filename alone will not give your reader access.

## Build the evidence index

Choose two or three items that support the story. For each, name the item and write a caption explaining which detail supports which claim. You can put an instructor-accessible link in that row, include the relevant data in words, or insert a redacted image next to its caption after exporting. If you have two pieces, leave the third row empty.

**Fictional captions.** “Photo of the binder cover. The two-field card is visible next to the sign-in sheet, where the incoming lead looks first.” “Shift tally. Before the card, there were six follow-ups in two shifts. In the first trial there were four in two. The tally shows fewer questions on those shifts. We cannot tell what caused the drop.”

## Reflect in your own words

Choose a moment when you steered the work. Which decision was yours? Use a specific observation or stakeholder reaction to explain why you made it. Name the needs in tension, who bore the cost and what changed. Where did your idea come from, and how did you combine your own knowledge with what people and AI offered? Close with what remains uncertain and the first thing you would try next.

In the volunteer project, one lead missed the card inside the binder. That observation explains why its maker chose to move it. The count alone would leave that choice unexplained. Find the equivalent decision in your own work. Write the reflection yourself. If you request feedback, use its question to reconsider your own answer.

After exporting, open the DOCX and check that the story, captions and reflection travel together. Insert any remaining images and save the file before uploading it. Keep this copy as your portfolio record.
