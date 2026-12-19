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
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response and decide what to revise in your own words.
  export_filename: cis502-s3-first-version.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 Sprint 3, week 6: Here’s my first version. Compare what you tried with the week 4 plan you reviewed with the Dojo and your instructor. Separate what people did from what happened to the problem.'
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
    prompt: What happened when someone tried it?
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
      display_question: When and where did you or someone else use it for a real task?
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
        example: 'One incoming lead read the card before asking anything. Second lead (paraphrased): The card was buried in the binder.'
        avoid: Describing what you hoped they would do instead of what they actually did.
    - id: outcome
      label: Outcome signal compared with your baseline
      cells:
      - text: 'Outcome signal compared with your baseline

          What did you count or observe, and how does it compare with your baseline and your Sprint 2 prediction?'
      - text: ''
        response: true
      guidance:
        example: We used to get six follow-ups in two shifts. This time we got four. That’s two per shift, down from three. I predicted two or fewer per shift.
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
  - I showed the version I tried and the requirement it addresses. My instructor can open any link I used.
  - I explained one decision using my week 4 plan, the Dojo question, the reviewer’s question and my rough test.
  - For a real use, I dated the occasion and described what someone did. I checked my assumption separately from the outcome and compared the outcome with my baseline and prediction.
  - If I only rehearsed, I said what I learned, marked the use rows “not used yet” and named the next real occasion.
  - I noted what I still can’t tell and what I’ll check next. I labeled paraphrases and removed names, including my own.
allowed_extensions:
- docx
---

# Here’s my first version

Put your week 4 plan, **Draft solution design**, next to the version you tried. What stayed the same? What changed? Use your **First trial update** and project log to explain one decision. Turn in just this walkthrough. The plan is a reference, not a second graded file.

## Identify one design decision

Show the wording of your card, the steps of your routine or the part of your solution someone used. Describe it here, link to a copy your instructor can open or insert a redacted image into the DOCX after export.

Which requirement did this version address? What did your week 4 plan ask someone to do? Explain one decision you kept or changed after the Dojo challenge, your instructor’s review and the rough test. What difference did that decision make when you tried it?

Use your own words. Leave out names, quotes and private comments. Save people’s reactions for the next step.

> **Volunteer example.** The Dojo suggested adding instructions. My reviewer asked where the next lead would look. In the rough test, the lead understood the card once I pointed it out. I kept it to two fields so the outgoing lead could fill it in quickly. On the next shift, I watched to see if anyone found it without help.

## Read your first trial note

Use one dated entry from your log. If you couldn’t watch, use a record of the task with permission. Label paraphrases and remove names. AI feedback is off for “Who used it,” “What they did or said” and “Assumption signal.” Use the checklist under the table.

Find “The two signals for the first real use” in Step 3 of **Draft solution design**. Compare your result with your baseline and prediction. Did your assumption hold up? Point to what you saw, even if you’re still unsure.

At least once across Sprints 3 and 4, show what someone did or said in **real use**, including your own experience if you’re the only user. Include both comparisons above. Report it here or in **Here’s what I changed and why** at the end of week 8. A use that went badly counts. A demo or rehearsal does not. If you’ve only rehearsed, say what it showed, write “not used yet” in the use rows and name your next real occasion.

For **Complete**, show your version and the requirement it addresses. Use the Dojo challenge, reviewer’s question and rough test to explain one decision. For real use, date the occasion, compare the outcome with your baseline and prediction, and say separately what you saw about your assumption. If you’ve only rehearsed, say what the rehearsal showed, mark the use rows “not used yet” and name the next real occasion. In either case, say what you’ll check next. Keep this file and the version for Sprint 4.
