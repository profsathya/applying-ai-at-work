---
type: assignment
title: Here’s what I changed and why
slug: what-i-changed-and-why
artifact_id: cis502-what-i-changed-and-why
sprint: 4
week: 8
module: Sprint 4 · Change the solution using evidence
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
  purpose: Use evidence from a real trial to judge the assumption and explain a change or a decision to keep the
    version.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s4-assumption-and-change-report.docx
  tasks:
  - id: trial
    kind: response
    prompt: What happened with this version, and what did the person using it say or do?
    instruction_section: Describe a real use
    feedback_enabled: true
    criteria:
    - Include the real occasion, observable action or reaction, and a caption for evidence the reader can interpret.
  - id: signals
    kind: table
    prompt: What did you predict and what did you observe?
    instruction_section: Compare the two signals
    feedback_enabled: true
    columns:
    - id: question
      label: Focus
    - id: answer
      label: Your notes
    rows:
    - id: assumption
      label: Riskiest assumption · predicted signal, observed signal and verdict
      cells:
      - text: Riskiest assumption · predicted signal, observed signal and verdict
      - text: ''
        response: true
    - id: outcome
      label: Outcome · starting point, result in the same unit and limit
      cells:
      - text: Outcome · starting point, result in the same unit and limit
      - text: ''
        response: true
    criteria:
    - Judge the assumption as held, failed or still unclear using a specific observation. Interpret the outcome
      in its original unit or explain the gap.
  - id: decision
    kind: response
    prompt: What did you keep or change, what does the current version look like, and what remains to test?
    instruction_section: Show the version you would use now
    feedback_enabled: true
    criteria:
    - Make the decision traceable to trial evidence. Show the working version or its operation, and clearly label
      any change that has not yet been tried.
  final_check:
  - I showed a real trial and the stakeholder’s reaction or my own behavior during actual use.
  - I judged the riskiest assumption separately from the outcome and stated the limits of the comparison.
  - I showed my version and decision, identified what remains untested, and kept the evidence or accessible link
    inside this DOCX.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Use evidence from a real trial to judge the assumption and explain a change or a decision to keep
  the version.
---

# Here’s what I changed and why

Open your Sprint 2 design, the first version you showed in Sprint 3 and your dated progress updates. This week 8 report is your assumption validation report. You are showing what happened in use. A solution that fell short can provide strong evidence.

## Describe a real use

Identify the version and occasion. Describe what the person actually did and give a short quote or labeled paraphrase of their reaction. If you are the only user, report your own observed behavior. Caption one piece of evidence, such as a dated note, count or redacted photo. A useful caption tells a reader what it shows and what it cannot show. Protect names and identifying details.

## Compare the two signals

Use the same unit or kind of observation from your original design. The assumption asks whether the design worked the way you expected. The outcome asks what changed for the person doing the work. A result can move in the hoped-for direction while the assumption fails.

In the volunteer trial, only one of two leads read the card before asking. That weakened the assumption that placing it inside the binder was enough. Follow-up messages fell from three to two per shift. Two shifts with a quieter queue cannot establish why. Record a missing baseline or an uneven comparison honestly.

## Show the version you would use now

What did the evidence lead you to change or keep? Show the current version or its operation. You can reproduce the fields, paste a short agreement, or add a captioned link your instructor can open. If you use a screenshot or photo instead, insert it into the exported Word file and add a caption there. Submit that single DOCX. Keep sensitive material out of linked evidence, too.

The volunteer moved the card to the cover. On its next two uses both leads read it before asking. That supports trying the cover again on a busy shift. If you have only proposed an adjustment, show the last version actually used, name the proposed change and identify the next chance to test it. Keep this account and its caption for your Sprint 5 story.
