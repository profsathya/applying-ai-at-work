---
type: assignment
title: Own your progress · First draft of the plan
slug: first-draft-of-the-plan
artifact_id: cis502-first-draft-of-the-plan
sprint: 2
week: 3
module: Sprint 2 · Plan and challenge the first version
position: 3
publish: true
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
  purpose: Make a first plan that another person can challenge.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-first-draft-of-the-plan.docx
  tasks:
  - id: first-steps
    kind: response
    prompt: Walk someone through one use
    instruction_section: One use
    criteria:
    - A person can follow who takes each step, where it happens and what would make it worth the effort.
  - id: signals
    kind: table
    prompt: Choose two things to watch
    instruction_section: Two signals
    columns:
    - id: field
      label: What to watch
      width: 34
    - id: answer
      label: Your plan
      width: 66
    rows:
    - id: outcome
      label: Outcome for the person who has the problem
      cells:
      - text: Outcome for the person who has the problem
      - text: ''
        response: true
    - id: assumption
      label: Sign that the riskiest assumption holds or fails
      cells:
      - text: Sign that the riskiest assumption holds or fails
      - text: ''
        response: true
    criteria:
    - The outcome can be observed and compared. The second signal checks something the solution depends on.
  final_check:
  - Name the need, the people, the steps, a constraint and the cost of trying your idea.
  - Give one observable outcome and a separate signal for your riskiest assumption.
allowed_extensions:
- docx
---

# Own your progress · First draft of the plan

Open **Options and direction** and the requirement from 501 that drove your choice. Write the plan you would bring to a short conversation with your instructor. A rough plan is enough to expose a weak assumption. This required progress update carries no course weight.

## One use

Picture the first time your solution would be useful. In a few sentences, name who does what, when you could start, whose need it meets and who spends extra time or effort. Mention one constraint that limits what you can make.

**Worked example.** At the end of a volunteer shift, the outgoing lead writes the next owner and action on a card in the existing binder. The incoming lead checks it before sending a question. Two fields make the card quick to fill out while the outgoing lead is still busy. The incoming lead gains time only if they look in the binder.

## Two signals

For the outcome, say what you could count or observe, over what period, and what you could compare it with. For the assumption, say what someone would have to do and what you could see if they didn’t. If you lack a baseline, say when you will collect it.

The handoff designer counted six follow-up messages over two earlier shifts. They’ll count messages per shift again. They’ll also watch whether each incoming lead opens the binder **before** asking. A quiet phone alone won’t show whether anyone read the card.

Bring this DOCX and your biggest uncertainty to the plan challenge. Leave your own words in the fields after considering feedback.
