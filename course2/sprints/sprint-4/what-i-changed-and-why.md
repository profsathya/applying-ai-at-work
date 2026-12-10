---
type: assignment
title: Here’s what I changed and why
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
  purpose: Use evidence from a real trial to judge the assumption and explain a change or a decision to keep the
    version.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s4-what-i-changed-and-why.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 4 graded submission: Here’s what I changed and why.'
  - It reports the most recent real use since Sprint 3, compares the riskiest assumption and the outcome with the
    Sprint 2 plan, and shows the version in use now.
  tasks:
  - id: trial
    kind: response
    prompt: What happened in the most recent real use since Sprint 3?
    instruction_section: Describe the most recent real use
    feedback_enabled: true
    criteria:
    - Name the version and an occasion after your Sprint 3 submission, or say what stopped use and when the next
      occasion is.
    - Describe what the person actually did, with a labeled paraphrase and no names.
    - Caption one piece of evidence so a reader knows what it shows and what it cannot show.
  - id: signals
    kind: table
    prompt: What did you predict and what did you observe?
    instruction_section: Compare the two signals
    feedback_enabled: true
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: question
      label: Signal
      width: 3
    - id: predicted
      label: What you predicted in Sprint 2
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
        example: 'Predicted: the incoming lead reads the card before asking who follows up. Observed: inside the
          binder, 1 of 2 leads read it first; on the cover, 2 of 2. Verdict: failed inside the binder, held on the
          cover for two shifts.'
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
        example: 'Predicted: fewer than the starting 3 follow-up messages per shift (6 in two shifts). Observed: 2
          per shift with the card inside the binder, 1.5 per shift on the cover. Verdict: unclear. The count fell,
          but four shifts and a quieter queue cannot show why.'
        avoid: Switching units, such as messages per week before and per shift after, or leaving out the starting
          point.
    criteria:
    - Judge the assumption as held, failed or unclear using something you saw someone do.
    - Compare the outcome with its starting point in the same unit, or say why you can't, and name one limit.
  - id: decision
    kind: response
    prompt: What did you keep or change, what does the current version look like, and what remains to test?
    instruction_section: Show the version you would use now
    feedback_enabled: true
    criteria:
    - Make the decision traceable to trial evidence. Show the working version or its operation, and clearly label
      any change that has not yet been tried.
  final_check:
  - I reported a use after Sprint 3, or explained why none happened.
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

Open **Draft solution design** at Step 3, row “The two signals for the first real use”; **Here’s my first version** at Step 2, your first real use; your **Own your progress · Revision update** and your project log. You are showing what happened when the version was used again after Sprint 3. A solution that fell short can provide strong evidence. Your instructor marks this Complete when each essential task has the required evidence; otherwise Incomplete with the needed revision named in a written comment.

## Describe the most recent real use

Describe the most recent real use since your Sprint 3 submission: the version, the occasion and what the person did. If the version hasn’t been used again since Sprint 3, say what stopped it and when the next occasion is. If you are the only user, report your own observed behavior.

Give a labeled paraphrase of the person’s reaction, such as “Paraphrase, incoming lead: …”. Paraphrase other people’s words and remove names before you request feedback. Then caption one piece of evidence, such as a dated note, count or redacted photo. A useful caption tells a reader what it shows and what it cannot show.

**Fictional caption.** “Dated tally from two shifts after the card moved to the cover. It shows both incoming leads read the card before asking; it cannot show whether the quieter queue also helped.”

## Compare the two signals

Use the same unit or kind of observation you chose in Sprint 2. The assumption asks whether people used the version the way you expected. The outcome asks what changed for the person doing the work. A result can move in the hoped-for direction while the assumption fails, so fill in each row separately. If you have no starting count, say so rather than inventing one, and record an uneven comparison honestly.

## Show the version you would use now

What did the evidence lead you to change or keep? Show the current version or its operation. You can reproduce the fields, paste a short agreement, or add a captioned link your instructor can open. If you use a screenshot or photo instead, insert it into the exported Word file and add a caption there. Submit that single DOCX, **cis502-s4-what-i-changed-and-why.docx**. Keep sensitive material out of linked evidence, too.

The volunteer kept the card on the cover. Both leads reading it on two shifts supports trying the cover again on a busy shift. If you have only proposed an adjustment, show the last version actually used, name the proposed change and identify the next chance to test it. Keep this account and its caption in your project log for your Sprint 5 story.
