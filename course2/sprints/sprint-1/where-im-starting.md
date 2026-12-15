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
  - 'CIS 502, Sprint 1, week 1 check-in (required, not counted in the grade): the first check from Readiness Report Part 5 or restart brief item 6, the result or blocker, the decision and the baseline or plan.'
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

          Which direction did you choose in your Readiness Report, Part 5: My direction (or item 6 of your restart brief),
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
        example: Keep. Requests still lose their owner at shift change, and the skipped checklist supports my requirement that any routine take very little writing during a busy shift.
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
    - Each row answers its own question. Name what you tried for Readiness Report Part 5 or restart brief item 6. Keep what you found separate
      from your explanation, give a reason for keeping, updating or switching, and give a count with its unit, an observation
      to watch or when you will start one.
  final_check:
  - I dated my check, named my direction from Readiness Report Part 5 or restart brief item 6 and said what I actually tried.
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

Open your project log. Find the gap you chose and your direction in **Readiness Report Parts 4 and 5** or **item 6** of your [restart brief](artifact:cis502-prepare-for-your-kickoff). Use the check you tried in week 1. [See the pickup example](artifact:cis502-return-to-your-problem) if you’re not sure what counts. This check-in is required but doesn’t count toward your grade.

Need help turning this in? [Watch the 36-second submission video on the Welcome page](artifact:cis502-welcome-to-cis-502). Downloading the Word file does not submit it.

## Record your starting point

A volunteer planned to watch one shift change. “The lead skipped the old checklist during Tuesday’s handoff” is something they saw. “The checklist is too long” is their explanation, which they still need to check. They kept the problem and began counting follow-up messages per shift.

Use a sentence or two in each row. If you switch problems, label the new starting point. If your action is blocked, say what you tried, the obstacle and the next check you can reach. If a row repeats what someone told you, write a labeled paraphrase and leave out names. AI feedback is off for the row “What you found or what blocked you,” so check it with the list under the table. Save the file for [Problem frame, tested](artifact:cis502-problem-frame-tested) in week 2.
