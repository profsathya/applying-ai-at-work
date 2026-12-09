---
type: assignment
title: Draft solution design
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
  purpose: Use a challenge and a rough test to decide which first version to put into real use.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-draft-solution-design.docx
  tasks:
  - id: version
    kind: response
    prompt: Describe the version you will try
    instruction_section: One version in use
    criteria:
    - Connect each key step to the person and requirement it serves. Name a limit and the tradeoff you accepted.
  - id: challenge
    kind: response
    prompt: Explain one decision after two challenges
    instruction_section: One design decision
    criteria:
    - Distinguish the AI question, the human challenge and your own reason for changing or retaining a choice.
  - id: tests
    kind: table
    prompt: Plan several checks and interpret one rough test
    instruction_section: The rough test
    columns:
    - id: field
      label: Decision
      width: 34
    - id: answer
      label: Your evidence or plan
      width: 66
    rows:
    - id: assumptions
      label: Three to five assumptions, each paired with a quick check
      cells:
      - text: Three to five assumptions, each paired with a quick check
      - text: ''
        response: true
    - id: tested
      label: Riskiest assumption, rough version tried and what actually happened
      cells:
      - text: Riskiest assumption, rough version tried and what actually happened
      - text: ''
        response: true
    - id: signals
      label: Outcome, comparison and separate assumption signal for the first real use
      cells:
      - text: Outcome, comparison and separate assumption signal for the first real use
      - text: ''
        response: true
    criteria:
    - Separate tests you planned from the one you tried. State what the test supports, what remains unknown and the
      signs to watch in real use.
  final_check:
  - Show one feasible version and a tradeoff.
  - Show what AI and a human challenged and what you decided.
  - Pair three to five assumptions with checks, report the rough test and carry two distinct signals into Sprint 3.
allowed_extensions:
- docx
---

# Draft solution design

Open your **First draft of the plan**, the short notes from your Dojo and instructor challenge, and the result of your rough test. You are choosing what to put into real use in Sprint 3. Include a disappointing result if that is what you observed.

## One version in use

Walk through one ordinary use of the version you can make in hours. Who acts first? What does the next person need? Name how you could start, a resource or limit, who benefits and who pays a cost. Identify the requirement that matters most.

## One design decision

Name one question the Dojo raised and one that your instructor raised, live or in writing. Say which decision was yours and why. A brief, anonymized paraphrase is enough.

**Worked example.** The Dojo suggested adding an instructions field. The instructor asked where the incoming lead looks first. The designer kept the card to two fields because outgoing leads have little time, and tested whether anyone could find it. A question about visibility changed the test, even though the card stayed the same.

## The rough test

Pair each of your top three to five assumptions with a quick way to check it. Explain why one poses the greatest risk. Describe the rough version you tried, what someone actually did, and how that evidence affected the version you will take into real use. Mark each remaining check as planned or tried.

For example, a lead who finds a card **after a prompt** shows that its words may be clear, while discovery remains uncertain. On the next shift, record whether the lead finds it unprompted. Count follow-up questions separately. If a rough test has yet to happen, leave the result open, run a small safe check, then return to finish this task.

Keep the design and both signals handy in Sprint 3. You’ll compare real use with what you expected here.
