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
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response and decide what to revise in your own words.
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s4-what-i-changed-and-why.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 4 graded submission: Here’s what I changed and why.'
  - Date the most recent real use. Judge your assumption separately from the outcome. Compare the outcome with your Sprint 2 baseline and prediction. Show the version you’d use now.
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
        avoid: Assuming the leads read the card just because they sent fewer messages.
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
        avoid: Changing your prediction, leaving out the baseline or comparing messages per week with messages per shift.
    criteria:
    - Copy your Sprint 2 assumption signal, baseline and prediction as you wrote them, or write "none recorded."
    - Judge the assumption as held, failed or unclear using something you saw someone do.
    - Compare the outcome with its starting point in the same unit, or say why you can't, and name one limit.
  - id: decision
    kind: response
    prompt: Show what you kept or changed. What do you still need to test?
    instruction_section: Show the version you would use now
    feedback_enabled: true
    criteria:
    - Make the decision traceable to trial evidence, which can be the use you reported in Here’s my first version.
      Show the working version or its operation, and clearly label any change that has not yet been tried.
  final_check:
  - I dated the most recent real use. I said whether it came before or after Here’s my first version, or explained why there hasn’t been a newer use. If I reused that trial, I explained what I kept or changed because of it.
  - I described what someone did, labeled any paraphrase and removed names, including my own. My caption says what one piece of evidence can and can’t show.
  - I copied my Sprint 2 signals, baseline and prediction as written or marked a missing entry “none recorded.”
  - I explained whether the assumption held, failed or is still unclear. I compared the outcome in the same unit or explained why I couldn’t, and named one limit.
  - I showed the version, tied my decision to the evidence and labeled any untested change. My evidence or a link my instructor can open is in this DOCX.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Use evidence from a real trial to judge the assumption and explain a change or a decision to keep
  the version.
---

# Here’s what I changed and why

Look back at Step 2 of **Here’s my first version**, your **Revision update** and your project log. Even if your solution didn’t work, what did you learn that helped you decide what to keep or change?

## Describe the most recent real use

Give the date, the task, the version you tried and what the person did. If you’re the only user, describe what you did. Say whether that date falls before or after you submitted **Here’s my first version**.

Still working from the trial you reported there? Keep its original date and explain what you kept or changed because of it. That evidence counts; it is not a second trial, so do not present it as a new one. If nobody has tried it yet, explain what got in the way and when you could try it.

At least once across Sprints 3 and 4, show a real use, the person’s reaction and what you learned about your riskiest assumption. Compare the result with your Sprint 2 baseline and prediction. Include this evidence in **Here’s my first version** or, at the latest, in this submission. A use that went badly counts. A demo or rehearsal does not.

Label your paraphrase (for example, “Incoming lead (paraphrased): …”) and remove names. This step asks about people, so AI feedback is off. Use the checklist under the box.

Caption one piece of evidence, such as a dated note, count or redacted photo. What does it show? What can’t it tell you?

**Example caption.** “Shift tally, week 7. On both shifts after we moved the card to the cover, the incoming lead read it before asking a question. We logged three follow-ups, down from six over two shifts before the card. The tally can’t tell me whether the card caused the drop.”

## Compare the two signals

Open **Draft solution design**, Step 3, “The two signals for the first real use.” Copy the original entries into **Your Sprint 2 prediction, copied**. Include the baseline with the prediction in the Outcome row. Do not rewrite either to fit the result.

- **Riskiest assumption:** Did people use it as expected? Say whether the assumption held, failed or is still unclear. Separate what you **confirmed** by watching or checking a record from what you **inferred**. “Both leads read the card” is an observation. “They read it because I moved it” is an inference.
- **Outcome:** Compare the baseline, prediction and result in the same unit. If you can’t compare the two counts, say why. Name one limit. For example, fewer messages on a quieter shift might have nothing to do with the card.

If you made no prediction, write “none recorded” and name your starting point. If there has been no real use, write “not used yet” under **What you observed**. That note doesn’t replace a real use. If you can’t try it safely, contact your instructor now.

## Show the version you would use now

Show what you’d use now and explain what you kept or changed. Copy the fields here, paste a short agreement or add a captioned link your instructor can open. For a photo or screenshot, add it and the caption to the Word file after you download it. Keep private details out of the file and any links. Submit just **cis502-s4-what-i-changed-and-why.docx**.

The volunteer kept the card on the cover because both incoming leads read it there. Next, they’ll see if that holds on a busy shift.

If you haven’t tried your change yet, show the last version you used. Label the proposed change and say when you can test it. Keep your notes and caption in your log for Sprint 5.

For **Complete**, show what happened on one real occasion and when. Judge your assumption and compare the outcome with your plan. Caption your evidence and show how it informed the version you’d use now. The same use you reported in Sprint 3 counts.
