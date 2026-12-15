---
type: assignment
title: Own your progress · First trial update Canvas Walkthrough
slug: own-your-progress-first-trial-update
artifact_id: cis502-own-your-progress-first-trial-update
sprint: 3
week: 5
module: Sprint 3 · Try the first version
position: 3
publish: true
learner_labels: true
points: 0
grading_type: pass_fail
omit_from_final_grade: true
submission_type: file_upload
completion_requirement: must_submit
delivery_mode: guided_assignment
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  criteria_open: false
  stacked_tables: true
  purpose: Distinguish what the current trial shows from what you still need to learn, and ask for useful help.
  feedback_protocol: walkthrough-v1
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  export_filename: cis502-s3-first-trial-update.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 Sprint 3 check-in: First trial update. A short, dated note on where the first version stands, what it
    suggests about the riskiest assumption and the help the learner wants. Later updates arrive as New Attempts.'
  tasks:
  - id: trial-update
    kind: table
    prompt: What happened, and what will you do next?
    instruction_section: Give your instructor a dated update
    header_rows: 0
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: field
      label: Field
      width: 34
    - id: answer
      label: Your update
      width: 66
    rows:
    - id: date
      label: Date and occasion
      cells:
      - text: 'Date and occasion

          Today''s date, and whether you are reporting a rehearsal, a real use or a blocked attempt.'
      - text: ''
        response: true
      guidance:
        example: Monday, week 5. A practice handoff with a sample card. The first real shift is tonight.
    - id: tried
      label: What you tried
      reports_on_people: true
      self_check:
      - 'Describe the place by type, such as “the front desk binder,” not by organization.'
      cells:
      - text: 'What you tried

          Which version did you try, with whom, and where?'
      - text: ''
        response: true
    - id: observed
      label: What someone did or said
      reports_on_people: true
      self_check:
      - 'If nobody has used it yet, name what held up the trial.'
      cells:
      - text: 'What someone did or said

          A labeled paraphrase with no names. If nobody has used it yet, what held up the trial?'
      - text: ''
        response: true
      guidance:
        example: 'Incoming lead, paraphrased: asked who "call back" meant. I changed the sample entry to name the
          person to call.'
        avoid: Reporting a rehearsal as if it were real use. Say which one you saw.
    - id: assumption
      label: What it suggests about your riskiest assumption
      cells:
      - text: 'What it suggests about your riskiest assumption

          Does this support it, cast doubt on it, or leave it untested so far?'
      - text: ''
        response: true
      guidance:
        example: Still untested. The practice handoff checked the wording, but I don't know yet if anyone will find
          the card on a real shift.
        avoid: Claiming the assumption holds because a rehearsal went smoothly.
    - id: next
      label: Next action
      cells:
      - text: 'Next action

          What will you do next, and on what real occasion?'
      - text: ''
        response: true
    - id: help
      label: Question for your instructor
      cells:
      - text: 'Question for your instructor

          What help do you want? If none, say you can continue on your own.'
      - text: ''
        response: true
      guidance:
        example: Can we agree on how to count follow-ups?
    criteria:
    - Give the date and occasion, your action and one observation or specific obstacle.
    - Say what this tells you about your riskiest assumption, what comes next and what help you want.
    feedback_enabled: true
  final_check:
  - I dated the update, distinguished a rehearsal or plan from real use, and named my next move.
  - I included a question for my instructor or said I can continue on my own.
  - I left out names, including my own.
allowed_extensions:
- docx
learning_goal: Distinguish what the current trial shows from what you still need to learn, and ask for useful help.
---

# Own your progress · First trial update

Open your **Draft solution design** at Step 3, row “What the test supports and leaves open,” and the most recent entry in your project log. Find the assumption you decided to watch. In week 5, use a few short answers to tell your instructor where you are. Flag any obstacle or safety concern. No separate meeting is required. This check-in is required, not counted in your grade. It is Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## Give your instructor a dated update

Answer each row in a sentence or two. If nobody has used the version yet, say what is ready, what held up the trial and the next real occasion. When you report what someone said, write a labeled paraphrase and remove names. AI feedback is off for the two rows about people; check them with the list under the table.

Bring the exported `cis502-s3-first-trial-update.docx` to your feedback conversation. Keep each downloaded file. For your next dated update, edit the same draft and submit it as a New Attempt.
