---
type: assignment
title: Here’s what I changed and why Canvas Walkthrough
slug: what-i-changed-and-why
artifact_id: cis502-what-i-changed-and-why
sprint: 4
week: 8
module: Sprint 4 · Change the solution using evidence
position: 5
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
  purpose: Use evidence from a real trial to judge the assumption and explain a change or a decision to keep the
    version.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s4-what-i-changed-and-why.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 4 graded submission: Here’s what I changed and why.'
  - It reports the most recent real use and its date, compares the riskiest assumption and the outcome with the
    baseline and prediction recorded in Sprint 2, and shows the version in use now.
  tasks:
  - id: trial
    kind: response
    reports_on_people: true
    self_check:
    - 'Give the date and say whether it came before or after you submitted Here’s my first version.'
    - 'If it is the use you reported there, say so and explain what you changed because of it. That evidence counts; it is not a second trial.'
    - 'Caption one piece of evidence: what it shows and what it cannot show.'
    prompt: What happened in your most recent real use, and when?
    instruction_section: Describe the most recent real use
    criteria:
    - Date your most recent real use and say whether it came before or after Here’s my first version. If it is the
      use you reported there, say so and explain what you changed because of it.
    - Describe what the person actually did, with a labeled paraphrase and no names.
    - Caption one piece of evidence so a reader knows what it shows and what it cannot show.
  - id: signals
    kind: table
    prompt: What did you predict in Sprint 2 and what did you observe?
    instruction_section: Compare the two signals
    feedback_enabled: true
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: question
      label: Signal
      width: 3
    - id: predicted
      label: Your Sprint 2 prediction, copied
      width: 4
    - id: observed
      label: What you observed
      width: 4
    - id: answer
      label: Held, failed or unclear
      width: 4
    rows:
    - id: assumption
      label: Riskiest assumption
      reports_on_people: true
      self_check:
      - 'Copy your Sprint 2 assumption signal as written, then report what someone was seen doing, not an outcome count.'
      cells:
      - text: 'Riskiest assumption

          Did people use the version the way you expected?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Copied prediction: cards read before the first question, out of cards offered.
          Observed: inside the binder, 1 of 2 leads read it first; on the cover, 2 of 2. Verdict: failed inside the
          binder, held on the cover for two shifts.'
        avoid: Calling a change validated because the count fell, when nobody was seen using it. Fewer messages
          is an outcome; reading the card is the assumption.
    - id: outcome
      label: Outcome
      cells:
      - text: 'Outcome

          What changed for the person doing the work, in your original unit?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Copied prediction: baseline three per shift over two comparable shifts; two or fewer per shift
          over the first two shifts with the card. Observed: 2 per shift with the card inside the binder, 1.5 per
          shift on the cover. Verdict: held, with a limit. The count met the prediction, but four shifts and a
          quieter queue cannot show that the card caused it.'
        avoid: Rewriting the prediction to fit the result, switching units, such as messages per week before and
          per shift after, or leaving out the starting point.
    criteria:
    - Copy your Sprint 2 assumption signal, baseline and prediction as you wrote them, or write "none recorded."
    - Judge the assumption as held, failed or unclear using something you saw someone do.
    - Compare the outcome with its starting point in the same unit, or say why you can't, and name one limit.
  - id: decision
    kind: response
    prompt: What did you keep or change, what does the current version look like, and what remains to test?
    instruction_section: Show the version you would use now
    feedback_enabled: true
    criteria:
    - Make the decision traceable to trial evidence, which can be the use you reported in Here’s my first version.
      Show the working version or its operation, and clearly label any change that has not yet been tried.
  final_check:
  - I dated my most recent real use and said whether it came before or after I submitted Here’s my first version,
    or explained why there has been no new use.
  - In Here’s my first version or in this submission, I documented at least one real use, even one that went badly.
  - I copied my Sprint 2 assumption signal, baseline and prediction as written, or wrote "none recorded."
  - I described what the person did with a labeled paraphrase and no names, and captioned one piece of evidence.
  - I judged the riskiest assumption separately from the outcome and stated the limits of the comparison.
  - I showed my version and decision, identified what remains untested, and kept the evidence or accessible link
    inside this DOCX.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Use evidence from a real trial to judge the assumption and explain a change or a decision to keep
  the version.
---

# Here’s what I changed and why

Open **Draft solution design** at Step 3, row “The two signals for the first real use”; **Here’s my first version** at Step 2, your first real use; your **Own your progress · Revision update** and your project log. You are showing what real use has told you so far and what you decided. A solution that fell short can provide strong evidence. Your instructor marks this Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## Describe the most recent real use

Describe your most recent real use: its date, the version, the occasion and what the person did. Say whether that date falls before or after you submitted **Here’s my first version**. If your most recent use is the one you reported there, say so and explain what you changed because of it. That evidence counts; it is not a second trial, so do not present it as a new one. If the version has not been used at all, say what stopped it and name the next occasion. If you are the only user, report your own observed behavior.

At least once across Sprints 3 and 4, your instructor looks for a real use, the person’s reaction (your own if you are the only user), what you saw about your riskiest assumption and a comparison with the baseline and prediction you recorded in Sprint 2. It is due in **Here’s my first version** or, at the latest, in this submission. A use that went badly counts. A demo or rehearsal does not.

Give a labeled paraphrase of the person’s reaction, such as “Paraphrase, incoming lead: …”, with names removed. AI feedback is off for this step because it asks about other people; use the checklist under the box. Then caption one piece of evidence, such as a dated note, count or redacted photo. A useful caption tells a reader what it shows and what it cannot show.

**Fictional caption.** “Dated tally from two shifts after the card moved to the cover. It shows both incoming leads read the card before asking; it cannot show whether the quieter queue also helped.”

## Compare the two signals

On a narrow screen, each signal is a card with its prompt, labeled fields and any available AI feedback together.

Open **Draft solution design** at Step 3, row “The two signals for the first real use,” and copy what you wrote then into the second column: your assumption signal in the first row, your baseline and outcome prediction in the second. Do not rewrite either to fit the result. If you recorded none, write “none recorded,” add nothing now and name the starting point you are using. If there has been no real use, write “not used yet” under What you observed. Keep the unit you chose in Sprint 2. The assumption asks whether people used the version the way you expected. The outcome asks what changed for the person doing the work. One can move without the other, so fill in each row separately.

## Show the version you would use now

What did the evidence lead you to change or keep? Show the current version or its operation. You can reproduce the fields, paste a short agreement, or add a captioned link your instructor can open. If you use a screenshot or photo instead, insert it into the exported Word file and add a caption there. Submit that single DOCX, **cis502-s4-what-i-changed-and-why.docx**. Keep sensitive material out of linked evidence, too.

The volunteer kept the card on the cover. Both leads reading it on two shifts supports trying the cover again on a busy shift. If you have only proposed an adjustment, show the last version actually used, name the proposed change and identify the next chance to test it. Keep this account and its caption in your project log for your Sprint 5 story.
