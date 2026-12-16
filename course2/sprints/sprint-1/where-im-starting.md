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
  - 'CIS 502 · Sprint 1, week 1. This required check-in doesn’t count toward your grade. Use Readiness Report Parts 4 and 5 or the Readiness and next check section of your cleared Restart brief. What did you find or what got in the way? What will you do next, and what’s your baseline or plan?'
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
      cells:
      - text: 'What you did this week

          Which direction did you choose in your Readiness Report, Part 5: My direction (or Readiness and next check in your Restart brief),
          and what did you actually do?'
      - text: ''
        response: true
      guidance:
        example: 'Direction: watch and measure. On Tuesday I watched one shift change at the volunteer desk and counted the follow-up messages the incoming lead sent.'
        avoid: Naming the direction without an action. "Watch and measure" is the plan; the shift you watched is what you did.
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
        example: The outgoing lead skipped the old checklist when the queue grew. The incoming lead sent three messages to find out who owned two open requests.
        avoid: Writing your explanation as the finding. "The lead skipped the checklist" is what you saw; "the checklist is too long" is a guess about why.
    - id: decision
      label: Keep, update or switch the problem
      cells:
      - text: 'Keep, update or switch the problem

          Will you keep, update or switch the problem, and what from your check supports that?'
      - text: ''
        response: true
      guidance:
        example: I’ll keep this problem. The next lead still had to ask who was handling each request. On a busy shift, people skipped the checklist, so any new routine needs to take very little writing.
        avoid: Keeping the problem by default. Point to something you saw, or say what would make you update it.
    - id: baseline
      label: What you'll count or watch next
      cells:
      - text: 'What you''ll count or watch next

          What will you count or watch, and in what unit? This is your baseline. If you have no count yet, say when you will start.'
      - text: ''
        response: true
      guidance:
        example: Follow-up messages the incoming lead sends per shift. Six over two ordinary shifts, or three per shift. I will note any unusually busy shift.
        avoid: A number with no unit or period. "Lots of messages" or "six messages" cannot be compared later; "three per shift" can.
    criteria:
    - Each row answers its own question. Name what you tried for Readiness Report Part 5 or Readiness and next check in your Restart brief. Keep what you found separate
      from your explanation, give a reason for keeping, updating or switching, and give a count with its unit, an observation
      to watch or when you will start one.
  final_check:
  - I dated my check, named my direction from Readiness Report Part 5 or Readiness and next check in your Restart brief and said what I actually tried.
  - I said what I found or what blocked me, separate from my explanation.
  - I said whether I will keep, update or switch the problem, and why.
  - I named what I will count or watch next, with its unit, or when I will start.
  - I left out names, including my own.
points: 0
grading_type: pass_fail
omit_from_final_grade: true
allowed_extensions:
- docx
learning_goal: Decide whether to keep, update or switch your problem after your first check.
---

# Own your progress · Where I’m starting

Open your project log. Find the gap you chose and your direction in **Readiness Report Parts 4 and 5** or **Readiness and next check** in your cleared Restart brief. Use your latest check, even if you made it during catch-up. If your reviewer named a condition, note how you addressed it or what you’ll check next. [See the pickup example](artifact:cis502-return-to-your-problem) if you’re not sure what counts. This check-in is required but doesn’t count toward your grade.

Need help turning this in? [Watch the 36-second submission video on the Welcome page](artifact:cis502-welcome-to-cis-502).

## Record your starting point

A volunteer watched Tuesday’s shift change and wrote, “The lead skipped the old checklist.” They suspected the checklist was too long, but they hadn’t asked the lead yet. They kept the problem and started counting follow-up messages per shift.

Use a sentence or two in each row. If you switched problems, label your new starting point. If you got stuck, say what you tried, what got in the way and what you can check next.

When you report what someone said, label it as a paraphrase and leave out names. Use the checklist under the table for “What you found or what blocked you.” AI feedback is off for that row.

Save the file for [Problem frame, tested](artifact:cis502-problem-frame-tested) in week 2.
