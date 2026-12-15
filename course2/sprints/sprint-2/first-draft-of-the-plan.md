---
type: assignment
title: Own your progress · First draft of the plan Canvas Walkthrough
slug: first-draft-of-the-plan
artifact_id: cis502-first-draft-of-the-plan
sprint: 2
week: 4
module: Sprint 2 · Plan and challenge the first version
position: 8
publish: false
completion_requires_published: true
learner_labels: true
delivery_mode: guided_assignment
completion_requirement: must_submit
points: 0
submission_type: file_upload
grading_type: pass_fail
omit_from_final_grade: true
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  criteria_open: false
  stacked_tables: true
  purpose: Make a first plan that another person can challenge.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s2-first-draft-of-the-plan.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 Sprint 2 check-in: First draft of the plan. A rough plan for one use of the chosen solution, two signals
    to watch, a prediction written before any trial and the uncertainty the learner will raise with the instructor.
    The date is in the last row.'
  tasks:
  - id: first-steps
    kind: response
    prompt: Walk someone through one use
    instruction_section: One use
    criteria:
    - A person can follow who takes each step, where it happens and what would make it worth the effort.
  - id: signals
    kind: table
    prompt: Choose two signals, predict the outcome and name your uncertainty
    instruction_section: Two signals
    header_rows: 0
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: field
      label: Field
      width: 34
    - id: answer
      label: Your plan
      width: 66
    rows:
    - id: outcome
      label: Outcome for the person who has the problem
      cells:
      - text: 'Outcome for the person who has the problem

          What will you count or observe, over what period, and where does it stand right now?'
      - text: ''
        response: true
      guidance:
        example: Follow-up messages about who owns an unfinished request, counted per shift. Two earlier shifts
          had six, or three per shift. I will count the next two comparable shifts the same way.
        avoid: A goal with no count or comparison, such as "handoffs go more smoothly."
    - id: prediction
      label: Your prediction
      cells:
      - text: 'Your prediction

          Before any trial, what do you expect that count or observation to be, and by when?'
      - text: ''
        response: true
      guidance:
        example: Right now there are three follow-up messages per shift. I expect two or fewer per shift over the
          first two shifts with the card.
        avoid: A direction with no number or period, such as "fewer messages," or a prediction adjusted after
          real use begins.
    - id: risk
      label: Your riskiest assumption
      cells:
      - text: 'Your riskiest assumption

          What must be true for this to work? State it so it could turn out false.'
      - text: ''
        response: true
      guidance:
        example: The incoming lead will find and read the card before asking anyone what to do.
        avoid: A hope that cannot turn out false, such as "the card will help."
    - id: assumption
      label: The sign that it holds or fails
      cells:
      - text: 'The sign that it holds or fails

          What would someone have to do, and what could you see if they didn''t?'
      - text: ''
        response: true
      guidance:
        example: For each card offered, whether the incoming lead opens the binder to it before sending a first
          question.
        avoid: Using the outcome count as proof the version was used. Fewer messages cannot show that anyone read
          the card.
    - id: uncertainty
      label: Biggest uncertainty to raise at the plan challenge
      cells:
      - text: 'Biggest uncertainty to raise at the plan challenge

          Which part of this plan are you least sure about?'
      - text: ''
        response: true
      guidance:
        example: I don't know whether the binder is where an incoming lead looks first on a busy shift.
        avoid: A general worry such as "will this work?" Name the part you cannot check yet.
    - id: date
      label: Date
      cells:
      - text: 'Date

          When did you complete this draft?'
      - text: ''
        response: true
    criteria:
    - The outcome can be observed and compared, with a baseline or the date you will collect one.
    - The prediction is a separate entry, written before any trial, in the same unit as the baseline and with
      a time.
    - The assumption could turn out false, and its sign is something a person does, separate from the outcome count.
    - The uncertainty names a specific part of the plan.
  final_check:
  - Name the need, the people, the steps, a constraint and the cost of trying your idea.
  - Give one observable outcome with its baseline, your prediction, your riskiest assumption and a separate sign
    that it holds or fails.
  - Name the uncertainty you will raise and date the draft.
allowed_extensions:
- docx
---

# Own your progress · First draft of the plan

Open **Options and direction** at Step 2, row “Your choice,” where you named the requirement that mattered most. Write the plan you would bring to a short conversation with your instructor. A rough plan is enough to expose a weak assumption. This check-in is required, not counted in your grade. It is Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## One use

Picture the first time your solution would be useful. In a few sentences, name who does what, when you could start, whose need it meets and who spends extra time or effort. Mention one constraint that limits what you can make.

**Worked example.** At the end of a volunteer shift, the outgoing lead writes the next owner and action on a card in the existing binder. The incoming lead checks it before sending a question. Two fields make the card quick to fill out while the outgoing lead is still busy. The incoming lead gains time only if they look in the binder.

## Two signals

For the outcome, say what you could count or observe, over what period, and what you could compare it with. Start from the baseline in **Options and direction**, row “Your baseline.” If you lack one, say when you will collect it.

Then write your prediction as its own entry: what you expect that count or observation to be, and by when. Write it before any trial and leave it as written once real use begins. In Sprint 4 you will copy it beside what actually happened. A wrong prediction is still useful.

Last, state your riskiest assumption so it could turn out false, and name what someone would have to do if it holds.

The handoff designer counted six follow-up messages over two earlier shifts, or three per shift. They predict two or fewer per shift over the first two shifts with the card, and they'll count messages per shift again. Separately, they'll watch whether each incoming lead opens the binder **before** asking. A quiet phone alone won't show whether anyone read the card.

Name your biggest uncertainty in the table and bring the exported DOCX to the plan challenge. Leave your own words in the fields after considering feedback.
