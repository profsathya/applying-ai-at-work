---
type: assignment
title: Draft solution design Canvas Walkthrough
slug: draft-solution-design
artifact_id: cis502-draft-solution-design
sprint: 2
week: 4
module: Sprint 2 · Plan and challenge the first version
position: 6
publish: true
learner_labels: true
delivery_mode: guided_assignment
completion_requirement: must_submit
points: 0
omit_from_final_grade: true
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
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response and decide what to revise in your own words.
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s2-draft-solution-design.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 2, week 4. This required check-in doesn’t count toward your grade. Describe what you’ll try in Sprint 3 and how the Dojo, your instructor and the rough test shaped one decision.'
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
        avoid: Overlooking the extra minute someone spends writing at the end of a shift.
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
        example: The lead understood the card once I pointed to it. I’ll keep the wording and watch whether the next lead finds it without help.
        avoid: Assuming leads can find the card on their own because one found it after you pointed to the binder.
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
  - I can walk someone through one use, show which requirement it meets and say who takes on extra work.
  - I explained what the Dojo and my reviewer each questioned and why I kept or changed one decision.
  - I paired three to five assumptions with checks marked planned or tried. I named the riskiest one, what the rough test showed and what’s still open.
  - I recorded two different signals. One tracks what someone does. The other compares the outcome with my baseline and dated prediction.
  - I removed names, including my own.
allowed_extensions:
- docx
---

# Draft solution design

Bring your private plan, review notes and rough test results. Submit one Word file before the first real use. This week 4 check-in is required because the next steps in the course build on it. It doesn’t count toward your grade.

Plan that first use now. When could you safely try this in someone’s usual routine? Leave yourself time to learn from it and make a change.

## One version in use

Choose a version you can make in a few hours. It might be a message, a checklist or a change to a routine. Describe what happens from start to finish. A sentence or two per field is enough.

## One design decision

What did the Dojo question? What did your instructor question, live or in writing? Explain what you decided and why. Paraphrase your instructor’s comments and leave out names. AI feedback is off here. Use the checklist under the box.

Still waiting? Date the request in your log and [ask for a backup reviewer](artifact:cis502-schedule-a-15-minute-check-in). Keep drafting and add the reviewer’s question when you hear back.

**Worked example.** The Dojo suggested adding an instructions field. The instructor asked where the incoming lead looks first. The volunteer kept the card to two fields because the outgoing lead had little time to write. The instructor’s question changed the test: could the next lead find the card without help?

## The rough test

List three to five assumptions and a quick check for each. Which one worries you most, and why? Describe the rough version you tried and what someone did. If you couldn’t watch, use an existing record, such as a sign-in sheet or ticket log, with permission. How did that affect what you plan to try next?

Suppose the lead understood the card **after you pointed to it**. You still don’t know if they’d find it on their own. Watch for that on the next shift and count follow-up questions separately.

Haven’t tried a rough test yet? Leave those rows open, run a small, safe check and come back to finish.

Use the last row for two signals. What will you watch someone do to check your riskiest assumption? What outcome will you compare with the baseline from **Problem frame, tested**? Date your prediction before the first real use. Use the same unit and a comparable period. If your rough test changed your prediction, explain why.

**Quick check.** Can you answer both questions from your last row?

- How will you tell whether the lead read the card?
- How many follow-up messages do you expect per shift, compared with before?

Use your own two signals. Save this file for **Here’s my first version** and **Here’s what I changed and why**. You won’t upload the plan again.
