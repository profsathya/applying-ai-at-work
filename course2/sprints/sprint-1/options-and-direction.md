---
type: assignment
title: Options and direction
slug: options-and-direction
artifact_id: cis502-options-and-direction
sprint: 1
week: 2
module: Sprint 1 · Choose a direction
position: 5
publish: true
delivery_mode: guided_assignment
submission_type: file_upload
completion_requirement: must_submit
learner_labels: true
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  purpose: Choose a direction you can try and explain why it fits your evidence and constraints.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s1-options-and-direction.docx
  tasks:
  - id: options
    kind: table
    prompt: How would each option close the gap?
    instruction_section: Compare two or three options
    feedback_enabled: true
    columns:
    - id: question
      label: Focus
    - id: answer
      label: Your notes
    rows:
    - id: one
      label: Option 1 · operation, source, fit and cost
      cells:
      - text: Option 1 · operation, source, fit and cost
      - text: ''
        response: true
    - id: two
      label: Option 2 · operation, source, fit and cost
      cells:
      - text: Option 2 · operation, source, fit and cost
      - text: ''
        response: true
    - id: three
      label: Option 3 · optional
      cells:
      - text: Option 3 · optional
      - text: ''
        response: true
    criteria:
    - Each option should be a different response to the same gap. Make its source and fit clear enough to check.
  - id: choice
    kind: response
    prompt: Which option will you try, what does that choice cost, and where are you starting?
    instruction_section: Choose a direction
    feedback_enabled: true
    criteria:
    - Use a requirement, a conflict, available resources and the starting evidence to explain a feasible choice
      over a named alternative.
  final_check:
  - I compared at least two distinct options and identified a source I checked.
  - I explained my choice against a real requirement, a competing need and the resources I have.
  - I recorded the starting evidence or the next occasion when I can capture it.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Choose a direction you can try and explain why it fits your evidence and constraints.
---

# Options and direction

Open your Integrated Problem Document at sections 4a–4c, your Stakeholder Map and your week 1 check-in. Your Sprint 0 starter brief can stand in for the 501 documents. By the end of week 2, use a requirement, a conflict and the gap left by an existing approach to make one choice. A routine or an agreement can be a candidate.

## Compare two or three options

Give each option a short name. Explain what would actually happen, which need it serves, where the idea came from and what it costs the people involved. Include one source or observation you checked in your field or another field. Label anything suggested by AI that you have not checked. Two options are enough. Leave the last row empty unless you have a third direction to compare.

For example, an incoming lead needs to see who owns the next action, while the outgoing lead has little time to write. A paper order slip described by a café worker suggested a two-field binder card. A chat message could use the same fields without paper, but the team’s shift log shows older messages get buried. Both options name an owner. Only one leaves the reminder at the handoff station.

## Choose a direction

Which requirement mattered most? Explain why one option is worth trying and what you give up by choosing it. Name the time, tools and people available. Bring forward a starting count with its unit or a dated observation. If you have neither, identify the first occasion when you can capture one.

The volunteer chose the card because the binder and two willing leads were already there. Keeping it on paper sacrifices remote visibility. Three follow-up messages per shift gives the pair a starting measure. Whether the next lead will actually read the card is the question they take into Sprint 2. Take your chosen option, constraint and starting evidence into your own Sprint 2 design.
