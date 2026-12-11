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
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s4-revision-update.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 4 required check-in: Own your progress · Revision update.'
  - One dated occasion or obstacle, what it suggests about the riskiest assumption, and the next move.
  tasks:
  - id: update
    kind: table
    prompt: What happened on this occasion, what does it suggest, and what will you do next?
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
        example: Monday, week 7. No shift has used the card since the two week-5 shifts in Here’s my first version,
          so I am reporting those. The next shift is Thursday.
        avoid: Re-reporting your Sprint 3 occasion as if it were new, or a rehearsal reported as real use.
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
        example: The wording works once the card is found. Whether leads find it is now the doubt. The assumption
          held once and failed once.
        avoid: Treating fewer follow-up messages as proof that the card was read.
    - id: next
      label: Next move
      cells:
      - text: 'Next move

          What will you check or adjust next, and what do you need from your instructor?'
      - text: ''
        response: true
      guidance:
        example: 'Proposed: move the card to the binder cover for the next two shifts and note whether each lead
          reads it before asking. Question: are two shifts enough before the week 8 report?'
        avoid: Describing the proposed change as if it has already worked.
    criteria:
    - Tie a dated attempt or obstacle to what it suggests about the riskiest assumption.
    - Name a feasible next move, labeled as proposed until someone uses it, and any help you need.
  final_check:
  - I dated the update, named the occasion and version and said whether it is new since Here’s my first version.
  - I paraphrased anyone else’s words and removed names.
  - I picked my next check or adjustment and identified any help I need.
points: 0
grading_type: pass_fail
omit_from_final_grade: true
allowed_extensions:
- docx
learning_goal: Use one recent trial or obstacle to decide what to check next.
---

# Own your progress · Revision update

Open **Here’s my first version** (cis502-s3-first-version.docx) at Step 2, rows “Assumption signal” and “Next check,” and the most recent dated entries in your project log. Open **Draft solution design** if you need the original assumption and measure. This check-in is required, not counted in your grade. Your instructor marks it Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

Submit one update in week 7 before your instructor conversation. If you have another real occasion in week 8, add it as a New Attempt: keep each downloaded file and edit the same draft for the next update.

## Take stock before feedback

Answer each row in a sentence or two. If you alone use the solution, describe your own action. If you report what someone said, write a labeled paraphrase and remove names. AI feedback is off for the row “What happened”; check it with the list under the table. If a Dojo exchange changed the test, mention your decision and keep the dated, anonymized exchange in your project log.

Keep the downloaded file for **Here’s what I changed and why** in week 8. If a live conversation can’t happen, request written feedback through Canvas Inbox. If your instructor is away, ask the teaching team for another reviewer.
