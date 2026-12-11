---
type: assignment
title: Draft solution design Canvas Walkthrough
slug: draft-solution-design
artifact_id: cis502-draft-solution-design
sprint: 2
week: 4
module: Sprint 2 · Plan and challenge the first version
position: 5
publish: true
learner_labels: true
delivery_mode: guided_assignment
completion_requirement: must_submit
points: 50
grading_type: pass_fail
submission_type: file_upload
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  criteria_open: false
  stacked_tables: true
  purpose: Use a challenge and a rough test to decide which first version to put into real use.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s2-draft-solution-design.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 Sprint 2, Draft solution design: the first version the learner will put into real use in Sprint 3,
    one decision shaped by a Dojo and an instructor challenge, and the rough test behind it.'
  tasks:
  - id: version
    kind: table
    prompt: Describe the version you will try
    instruction_section: One version in use
    header_rows: 0
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: field
      label: Field
      width: 34
    - id: answer
      label: Your version
      width: 66
    rows:
    - id: first-step
      label: One ordinary use
      cells:
      - text: 'One ordinary use

          Who starts it and what do they do? Who acts next, and what do they need in front of them?'
      - text: ''
        response: true
      guidance:
        example: At the end of a shift, the outgoing lead writes the next owner and next action on a card in the
          shift binder. The incoming lead reads it before the first question goes out.
    - id: start
      label: How you will start
      cells:
      - text: 'How you will start

          What can you make in a few hours with the time and access you have, and when can it first be used?'
      - text: ''
        response: true
      guidance:
        example: Outgoing leads have about two minutes at the end of a shift, so print ten two-field cards and put
          them in the binder before Thursday's shift.
        avoid: Describing the finished design. Name the version you can make now.
    - id: tradeoff
      label: Who benefits and who pays
      cells:
      - text: 'Who benefits and who pays

          Who gains from this version, and who spends extra time or effort?'
      - text: ''
        response: true
      guidance:
        example: The incoming lead saves time chasing answers. The outgoing lead does a little extra writing while
          still busy.
        avoid: Listing only who benefits. Every version costs someone something.
    - id: requirement
      label: The requirement that matters most
      cells:
      - text: 'The requirement that matters most

          Which requirement from Options and direction does this version serve, and how?'
      - text: ''
        response: true
      guidance:
        example: Every unfinished request has a named owner. The next owner field meets it directly.
    criteria:
    - One ordinary use names who acts and what the next person needs.
    - The version can be made with the stated time and access, and its tradeoff is named.
    - The requirement is linked to the part of the version that serves it.
  - id: challenge
    kind: response
    reports_on_people: true
    self_check:
    - 'Say which question came from the Dojo, which from your instructor, and which decision was yours.'
    prompt: Explain one decision after two challenges
    instruction_section: One design decision
    criteria:
    - Distinguish the AI question, the human challenge and your own reason for changing or retaining a choice.
  - id: tests
    kind: table
    prompt: The rough test
    instruction_section: The rough test
    header_rows: 0
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: field
      label: Field
      width: 34
    - id: answer
      label: Your evidence or plan
      width: 66
    rows:
    - id: assumptions
      label: Assumptions and quick checks
      cells:
      - text: 'Assumptions and quick checks

          List three to five assumptions. Pair each with a quick check and mark it planned or tried.'
      - text: ''
        response: true
      guidance:
        example: 'Incoming lead finds the card in time: watch where a lead looks for the next task (tried). Outgoing
          lead has time: time one entry at a normal handoff (planned). Both leads understand the next action: ask
          each to say what they would do after reading a sample (planned).'
        avoid: A check that asks for an opinion, such as "ask if they like it." A useful check shows what someone
          does.
    - id: riskiest
      label: Riskiest assumption
      cells:
      - text: 'Riskiest assumption

          Which one would hurt the design most if it were wrong, and why?'
      - text: ''
        response: true
      guidance:
        example: That the incoming lead finds the card. If nobody opens the binder, the wording does not matter.
        avoid: Choosing the easiest assumption to test instead of the one that would do the most damage.
    - id: tested
      label: Rough test and what happened
      reports_on_people: true
      self_check:
      - 'Report what the person did, or what the record shows, separately from what you expected.'
      cells:
      - text: 'Rough test and what happened

          What rough version did you try, and what did someone actually do? If you could not watch, what does
          the record show?'
      - text: ''
        response: true
      guidance:
        example: I put a sample card in the binder and asked a willing lead to find the next task. She found it
          only after I pointed to the binder, then explained the next action correctly.
        avoid: Reporting what you expected to happen instead of what the person did.
    - id: supports
      label: What the test supports and leaves open
      cells:
      - text: 'What the test supports and leaves open

          What does this result show, what is still unknown, and what will you keep or change?'
      - text: ''
        response: true
      guidance:
        example: The wording seems clear. Whether a lead finds the card without a prompt is still unknown, so I am
          keeping the card and will watch for that on the first real shift.
        avoid: Treating a prompted find as proof that leads will find the card on their own.
    - id: signals
      label: The two signals for the first real use
      cells:
      - text: 'The two signals for the first real use

          Which outcome and assumption signals will you watch in real use, kept or revised after the rough test?
          Give your baseline and your prediction for the outcome.'
      - text: ''
        response: true
      guidance:
        example: 'Outcome: follow-up messages per shift, baseline three per shift over two comparable shifts.
          Prediction: two or fewer per shift over the first two shifts with the card. Assumption: cards read before
          the first question, out of cards offered. Unchanged after the test.'
        avoid: Folding both into one measure. Fewer messages cannot show that anyone read the card.
    criteria:
    - Three to five assumptions each have a quick check marked planned or tried.
    - The rough test reports what a person did or what a record shows, separate from what you expected.
    - The result names what it supports and what remains unknown. Two distinct signals, a baseline and a prediction
      are recorded before the first real use.
  final_check:
  - Show one feasible version, who it asks for effort and the requirement it serves.
  - Show what AI and your instructor challenged and what you decided.
  - Pair three to five assumptions with checks, report the rough test and carry two distinct signals and your
    prediction into Sprint 3.
allowed_extensions:
- docx
---

# Draft solution design

Open your **Own your progress · First draft of the plan**, the Dojo and instructor notes in your project log, and the result of your rough test. You are choosing what to put into real use in Sprint 3. Include a disappointing result if that is what you observed. This assignment is Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## One version in use

Walk through one ordinary use of the version you can make in hours, one field at a time. Keep each answer to a sentence or two. The version might be a message, a routine, a meeting format, an agreement, a checklist, a form or a tool.

## One design decision

Name one question the Dojo raised and one that your instructor raised, live or in writing. Say which decision was yours and why. Paraphrase what your instructor said and remove any names. AI feedback is off for this step because it reports what other people said; use the checklist under the box. If your instructor challenge hasn't happened yet, request written comments in Canvas Inbox and note the date you asked.

**Worked example.** The Dojo suggested adding an instructions field. The instructor asked where the incoming lead looks first. The designer kept the card to two fields because outgoing leads have little time, and tested whether anyone could find it. A question about visibility changed the test, even though the card stayed the same.

## The rough test

Pair each of your top three to five assumptions with a quick way to check it, and explain why one poses the greatest risk. Describe the rough version you tried and what someone actually did. If you could not watch, use the record the task already leaves, such as a message thread, a ticket log, a sign-in sheet or meeting notes, with permission. Then say how that evidence affects the version you will take into real use.

For example, a lead who finds a card **after a prompt** shows that its words may be clear, while discovery remains uncertain. On the next shift, record whether the lead finds it unprompted. Count follow-up questions separately. If a rough test has yet to happen, leave those rows open, run a small safe check, then return to finish this task.

For the last row, open **Own your progress · First draft of the plan** at Step 2, **Choose two signals, predict the outcome and name your uncertainty**, row “Your prediction.” Keep both signals as they were or revise them after the test. Copy your prediction, or revise it and say why, before the first real use. Keep this file handy in Sprint 3. In Sprint 4 you'll copy this prediction beside what actually happened, so leave it as written once real use begins.
