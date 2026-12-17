---
type: assignment
title: Own your progress · Revision update Canvas Walkthrough
slug: revision-update
artifact_id: cis502-revision-update
sprint: 4
week: 7
module: Sprint 4 · Change the solution using evidence
position: 3
publish: true
delivery_mode: guided_assignment
submission_type: file_upload
completion_requirement: must_submit
learner_labels: true
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  criteria_open: false
  stacked_tables: true
  purpose: Use one recent trial or obstacle to decide what to check next.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response and decide what to revise in your own words.
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s4-revision-update.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 4 required check-in: Own your progress · Revision update.'
  - Give the date. What did the trial or obstacle tell you about your riskiest assumption? What will you try next?
  tasks:
  - id: update
    kind: table
    prompt: How did the trial go? What will you try next?
    instruction_section: Take stock before feedback
    feedback_enabled: true
    bold_field_names: true
    label_field_questions: true
    header_rows: 0
    columns:
    - id: field
      label: Field
      width: 2
    - id: answer
      label: Your update
      width: 5
    rows:
    - id: date
      label: Date and occasion
      cells:
      - text: 'Date and occasion

          Which real use are you reporting, and is it new since Here’s my first version? If there has been none,
          say so and name the next occasion.'
      - text: ''
        response: true
      guidance:
        example: Monday, week 7. I’m looking back at the two shifts from week 5 in Here’s my first version. No one has used the card since then. Our next shift is Thursday.
        avoid: Counting the same shift twice or calling a rehearsal real use.
    - id: happened
      label: What happened
      reports_on_people: true
      self_check:
      - 'If the trial stopped, say what stopped it.'
      cells:
      - text: 'What happened

          What did someone do, or what stopped the trial?'
      - text: ''
        response: true
      guidance:
        example: 'Week 5: one of two incoming leads read the card before asking who owned the open request. Paraphrase,
          the other lead: the card was buried in the binder, so she asked first.'
        avoid: Quoting a colleague by name. Write a labeled paraphrase with names removed.
    - id: meaning
      label: What it suggests
      cells:
      - text: 'What it suggests

          What does this mean for your riskiest assumption?'
      - text: ''
        response: true
      guidance:
        example: The leads understood the card once they saw it. I thought both would find it before asking, but only one did.
        avoid: Treating fewer follow-up messages as proof that the card was read.
    - id: next
      label: Next move
      cells:
      - text: 'Next move

          What will you check or adjust next, and what do you need from your instructor?'
      - text: ''
        response: true
      guidance:
        example: 'I’d like to move the card to the binder cover and see if each lead reads it before asking. Would two shifts give us enough to go on for week 8?'
        avoid: Describing the proposed change as if it has already worked.
    criteria:
    - Tie a dated attempt or obstacle to what it suggests about the riskiest assumption.
    - Name a feasible next move, labeled as proposed until someone uses it, and any help you need.
  final_check:
  - I dated the update, named the occasion and version and said whether it is new since Here’s my first version.
  - I paraphrased anyone else’s words and removed names, including my own.
  - I picked my next check or adjustment and identified any help I need.
points: 0
grading_type: pass_fail
omit_from_final_grade: true
allowed_extensions:
- docx
learning_goal: Use one recent trial or obstacle to decide what to check next.
---

# Own your progress · Revision update

In **Here’s my first version** (cis502-s3-first-version.docx), find “Assumption signal” and “Next check” in Step 2. Compare those rows with your latest log entries. Check **Draft solution design** if you need the original assumption and measure.

Turn in one written update in week 7. It’s required but doesn’t count toward your grade. You don’t need a meeting. If you haven’t had another trial, say which earlier one you’re reviewing. Record any later use in your log for week 8.

## Take stock before feedback

Write a sentence or two per row. If you worked alone, describe what you did. Paraphrase what others said, label it as a paraphrase and leave out names. Use the checklist under the table for “What happened.” AI feedback is off for that row.

Did a Dojo reply change how you tested your idea? Say what you decided. Remove identifying details and save the exchange and date in your log.

Keep the downloaded file for **Here’s what I changed and why** in week 8. If you need help interpreting a result or finding a safe opportunity, ask in Canvas Inbox.
