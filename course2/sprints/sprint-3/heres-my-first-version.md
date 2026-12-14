---
type: assignment
title: Here’s my first version Canvas Walkthrough
slug: heres-my-first-version
artifact_id: cis502-heres-my-first-version
sprint: 3
week: 6
module: Sprint 3 · Try the first version
position: 5
publish: true
learner_labels: true
points: 50
grading_type: pass_fail
submission_type: file_upload
completion_requirement: must_submit
delivery_mode: guided_assignment
learning_goal: Show a usable version, use evidence from a real occasion to judge a design decision, and choose what
  to watch next.
guided_assignment:
  version: '1.1'
  standalone: true
  presentation: walkthrough
  criteria_open: false
  stacked_tables: true
  purpose: Show a usable version, use evidence from a real occasion to judge a design decision, and choose what to
    watch next.
  feedback_protocol: walkthrough-v1
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  export_filename: cis502-s3-first-version.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 Sprint 3, Here''s my first version: the version the learner actually tried, one design decision and
    what happened on its first real occasion, compared with the two signals from the Draft solution design.'
  tasks:
  - id: version-decision
    kind: response
    prompt: Show the version you tried
    instruction_section: Identify one design decision
    criteria:
    - A reader can see or reproduce the version and tell how its use connects to the need you named.
    - One decision is explained with something you learned while walking through use.
    feedback_enabled: true
  - id: first-use
    kind: table
    prompt: What happened when the version met real use?
    instruction_section: Read your first trial note
    header_rows: 0
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: field
      label: Field
      width: 34
    - id: answer
      label: Your evidence
      width: 66
    rows:
    - id: occasion
      label: Occasion and date
      cells:
      - text: 'Occasion and date

          When and where did the version meet a real task?'
      - text: ''
        response: true
      guidance:
        example: Two ordinary evening shifts in week 5, with the card in the binder.
        avoid: Reporting a demo or rehearsal as the occasion. If real use hasn't happened yet, say so.
    - id: user
      label: Who used it
      reports_on_people: true
      cells:
      - text: 'Who used it

          Which role used the version? Use roles, not names.'
      - text: ''
        response: true
      guidance:
        example: Two incoming shift leads, one per shift.
    - id: action
      label: What they did or said
      reports_on_people: true
      self_check:
      - 'If you could not watch, say which record you used.'
      cells:
      - text: 'What they did or said

          A labeled paraphrase with no names, or what the record shows if you could not watch.'
      - text: ''
        response: true
      guidance:
        example: 'One incoming lead read the card before asking anything. The other, paraphrased: said the card was
          buried in the binder.'
        avoid: Describing what you hoped they would do instead of what they actually did.
    - id: outcome
      label: Outcome signal compared with your baseline
      cells:
      - text: 'Outcome signal compared with your baseline

          What did you count or observe, and how does it compare with your baseline and your Sprint 2 prediction?'
      - text: ''
        response: true
      guidance:
        example: Follow-ups fell from six in two shifts to four in two shifts, or three per shift to two. That
          meets my prediction of two or fewer.
        avoid: Claiming the card was read because messages fell.
    - id: assumption
      label: Assumption signal
      reports_on_people: true
      self_check:
      - 'Say what someone was seen doing, and how many times, separately from the outcome count.'
      cells:
      - text: 'Assumption signal

          What did you see about your riskiest assumption?'
      - text: ''
        response: true
      guidance:
        example: One of two incoming leads read the card before asking. The assumption held once and failed once.
        avoid: Treating one good occasion as proof. Say how many times you saw it.
    - id: next
      label: Next check
      cells:
      - text: 'Next check

          What will you watch next, and which uncertainty does it answer?'
      - text: ''
        response: true
      guidance:
        example: Put the card on the binder cover and watch whether the incoming lead reads it before asking.
    criteria:
    - The occasion, the user's action or reaction and the resulting observation are specific.
    - The outcome and assumption signals are reported separately, with the outcome compared with the baseline and
      the Sprint 2 prediction.
    - The next check follows from the outcome or assumption signal in your plan.
    - If you only have a demo or rehearsal, describe it, mark the use rows “not used yet” and name the next real occasion. Report real-use evidence by the end of week 8.
    feedback_enabled: true
  final_check:
  - My DOCX shows the version in words, as embedded evidence or through a tested link.
  - I included a design decision, an observation from use, its limits and a next check.
  - I reported a real use, even one that went badly, or said that I have only a demo or rehearsal so far and named
    the next real occasion.
allowed_extensions:
- docx
---

# Here’s my first version

Open your **Draft solution design** at Step 3, row “The two signals for the first real use,” your **Own your progress · First trial update** and your project log. Put the version you actually tried beside them. By the end of week 6, show the first version, explain one design decision and report what you observed. If you’ve only run a demo or rehearsal, say what it showed, write “not used yet” in the rows about use and name your next real occasion. Report at least one real use by the end of week 8 in Sprint 4 if you haven’t already. A demo or rehearsal is not real use. This assignment is Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## Identify one design decision

Show the version itself: the wording of a message or card, the steps of a routine or meeting, the terms of an agreement, or the fields of a form or tracker. You can describe it here, paste a link your instructor can open, or insert a redacted image into the DOCX after export. Name the need this version addresses. Compare it with your **Draft solution design**: what stayed the same, what changed and why? Walk through the task from each user’s point of view. If you are the only user, walk through it as yourself on a busy week.

**For example**, a sample card whose next action said only “call back” left the incoming lead unsure whom to call. Naming the person in the action field gave them something to act on. That rehearsal explained the wording change; the next handoff tested whether anyone would find the card.

## Read your first trial note

Fill in one row at a time from your project log. Give the occasion, who used the version and one thing they actually did or said. For a personal routine, describe your own actual use. If you couldn't watch, use the record the task already leaves, such as a message thread, a ticket log, a sign-in sheet or meeting notes, with permission. Write what others said as a labeled paraphrase and remove names. AI feedback is off for the rows “Who used it,” “What they did or said” and “Assumption signal”; check them with the list under the table. Then compare what happened with the outcome and assumption signals and the prediction from your **Draft solution design**.

At least once across Sprints 3 and 4, your instructor looks for a real use: what the person did or said (your own actions if you are the only user), what you saw about your riskiest assumption and how the result compares with the baseline and prediction you recorded in Sprint 2. Document it here or, at the latest, in **Here’s what I changed and why** at the end of week 8. A use that went badly counts. A demo or rehearsal does not, so if that is all you have so far, say so here, write “not used yet” in the rows about use, name the next real occasion and report it in Sprint 4.

Keep the version and this record for Sprint 4. A failed attempt can supply exactly the evidence you need to decide what to change.
