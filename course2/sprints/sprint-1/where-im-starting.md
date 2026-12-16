---
type: assignment
title: Own your progress · Where I’m starting Canvas Walkthrough
slug: where-im-starting
artifact_id: cis502-where-im-starting
sprint: 1
week: 1
module: Sprint 1 · Choose a direction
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
  purpose: Decide whether to keep, update or switch your problem after your first check.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s1-where-im-starting.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 1, week 1. This required check-in doesn’t count toward your grade. Use Readiness Report Parts 4 and 5, Readiness and next check in your cleared Restart brief or notes on your new problem. Keep a dated check that still fits. Label any next step you haven’t tried yet.'
  - The date of the check is in the first row.
  tasks:
  - id: starting-point
    kind: table
    prompt: What did your first check tell you?
    instruction_section: Record your starting point
    feedback_enabled: true
    bold_field_names: true
    label_field_questions: true
    header_rows: 0
    columns:
    - id: question
      label: Question
      width: 4
    - id: answer
      label: Your answer
      width: 6
    rows:
    - id: date
      label: Date
      feedback_enabled: false
      cells:
      - text: 'Date

          When did you make this check?'
      - text: ''
        response: true
    - id: occasion
      label: What you did this week
      display_label: What you actually checked
      display_question: Which direction did you choose? What did you try? If the check still fits, use its original date.
      cells:
      - text: 'What you did this week

          Which direction did you choose in your Readiness Report, Part 5: My direction (or Readiness and next check in your Restart brief),
          and what did you actually do?'
      - text: ''
        response: true
      guidance:
        example: 'Direction: watch and measure. I watched the Tuesday and Wednesday shift changes at the volunteer desk and counted follow-up messages.'
        avoid: Naming the direction without an action. "Watch and measure" is the plan; counting the messages is what you did.
    - id: finding
      label: What you found or what blocked you
      reports_on_people: true
      self_check:
      - 'Say what you saw, heard or read, and label anything someone told you as a paraphrase.'
      cells:
      - text: 'What you found or what blocked you

          What did you see, hear or read? If you could not check, what did you try and what stopped you?'
      - text: ''
        response: true
      guidance:
        example: On Tuesday the outgoing lead skipped the old checklist as the line grew. The incoming lead sent three messages about two open requests. I counted three more on Wednesday.
        avoid: Writing your explanation as the finding. "The lead skipped the checklist" is what you saw; "the checklist is too long" is a guess about why.
    - id: decision
      label: Keep, update or switch the problem
      cells:
      - text: 'Keep, update or switch the problem

          Will you keep, update or switch the problem, and what from your check supports that?'
      - text: ''
        response: true
      guidance:
        example: I’ll keep this problem. The incoming lead still had to ask who was handling each request. I’ll check why the outgoing lead skipped the checklist before assuming it took too long.
        avoid: Keeping the problem by default. Point to something you saw, or say what would make you update it.
    - id: baseline
      label: What you'll count or watch next
      display_label: Baseline or plan
      display_question: What did you count or observe before making a change? Give the unit and period or the step you watched. No baseline yet? Say what you’ll check and when.
      cells:
      - text: 'What you''ll count or watch next

          What will you count or watch, and in what unit? This is your baseline. If you have no count yet, say when you will start.'
      - text: ''
        response: true
      guidance:
        example: Six follow-up messages across two shifts, or three per shift. I’ll keep counting messages per shift and note unusually busy times.
        avoid: A number with no unit or period. "Lots of messages" or "six messages" cannot be compared later; "three per shift" can.
    criteria:
    - Name your direction and what you actually tried. Keep findings separate from explanations. Say why you’ll keep, update or switch the problem. Give a count with a unit and period, a repeatable observation or a plan to get one.
  final_check:
  - I named my direction and dated what I actually tried.
  - I said what I found or what blocked me, separate from my explanation.
  - I said whether I will keep, update or switch the problem, and why.
  - I gave a starting count or observation, or said what I’ll check and when.
  - I left out names, including my own.
points: 0
grading_type: pass_fail
omit_from_final_grade: true
allowed_extensions:
- docx
learning_goal: Decide whether to keep, update or switch your problem after your first check.
---

# Own your progress · Where I’m starting

Find the gap and direction in **Readiness Report Parts 4 and 5** or **Readiness and next check** in your cleared Restart brief. Starting over? Use your project log. Bring a dated check that still fits, even if you made it during catch-up. Label a reviewer’s open question as a next step until you’ve checked it.

[See the pickup example](artifact:cis502-return-to-your-problem) if you’re unsure. This check-in is required but doesn’t count toward your grade.

Need help turning this in? [Watch the 36-second submission video on the Welcome page](artifact:cis502-welcome-to-cis-502).

## Record your starting point

“The lead skipped the checklist” is an observation. “The checklist was too long” is a guess until you check it.

Use a sentence or two per row. If you switched problems, label the new starting point. If you got stuck, say what you tried, what got in the way and what you can check next.

When you report what someone said, label it as a paraphrase and leave out names. Use the checklist under the table for “What you found or what blocked you.” AI feedback is off for that row.

Save the file for [Problem frame, tested](artifact:cis502-problem-frame-tested) in week 2.
