---
type: assignment
title: Options and direction Canvas Walkthrough
slug: options-and-direction
artifact_id: cis502-options-and-direction
sprint: 2
week: 3
module: Sprint 2 · Plan and challenge the first version
position: 3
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
  purpose: Choose a direction you can try and explain why it fits your evidence and constraints.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s1-options-and-direction.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502, Sprint 2, week 3: Options and direction. Use the needs and starting measure from Problem frame, tested. Keep this file for your week 4 plan.'
  tasks:
  - id: options
    kind: table
    prompt: How would each option close the gap?
    instruction_section: Compare two or three options
    feedback_enabled: true
    bold_field_names: true
    label_field_questions: true
    columns:
    - id: question
      label: Question
      width: 3
    - id: one
      label: Option 1
      width: 4
    - id: two
      label: Option 2
      width: 4
    - id: three
      label: Option 3 (optional)
      width: 4
    rows:
    - id: how
      label: How it would work
      cells:
      - text: 'How it would work

          Give the option a short name. What would actually happen, who does it and when?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Binder card: the outgoing lead fills in two fields, next owner and next action, on a card in the handoff binder. Spoken handoff: at shift change both leads stand at the desk for two minutes while the outgoing lead names each open request and its next owner.'
        avoid: Same fields in a different tool is one option, not two. A chat message with the card's two fields is the card in another medium, not a different response to the gap.
    - id: source
      label: Where the idea came from
      cells:
      - text: 'Where the idea came from

          Where did you find it (your setting, your field or another field), and how did you check it?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Binder card: a café worker described passing a paper order slip to the next person, and I asked her how slips really move on a busy night. Spoken handoff: a neighboring volunteer group uses one, and I watched it once.'
        avoid: Treating an AI suggestion as checked. Until a source, observation or conversation confirms it, label it a possibility.
    - id: requirement
      label: Which 501 requirement it serves
      display_label: Requirement fit (501 Section 4a or restart brief item 3)
      display_question: From 501 Section 4a or restart brief item 3, which need does each option meet, and which does it strain?
      cells:
      - text: 'Which 501 requirement it serves

          Which requirement from Section 4a does it meet, and which does it strain?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: Both meet "the incoming lead can tell who owns each open request." The card keeps writing to two fields during a busy shift. The spoken handoff needs no writing but fails when the two leads are not at the desk at the same time.
        avoid: Don’t mark every need as met. Name the one each option serves best and the one it strains.
    - id: cost
      label: What it costs and who pays
      cells:
      - text: 'What it costs and who pays

          What time, materials or help does it take, and who gives it up?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Binder card: a stack of cards and a minute of the outgoing lead''s writing. Spoken handoff: the outgoing lead stays two minutes past the end of every shift.'
        avoid: Counting only money. Time, attention and who has to change a habit are costs too.
    criteria:
    - Each option is a different response to the same gap, not the same idea in another tool. For each one, say how it
      would work, where it came from and how you checked it, which requirement it serves and what it costs.
  - id: choice
    kind: table
    prompt: Which option will you try, and where are you starting?
    instruction_section: Choose a direction
    feedback_enabled: true
    bold_field_names: true
    label_field_questions: true
    header_rows: 0
    columns:
    - id: question
      label: Question
      width: 4
    - id: answer
      label: Your answer
      width: 6
    rows:
    - id: choice
      label: Your choice
      cells:
      - text: 'Your choice

          Which option will you try, and which requirement mattered most in choosing it?'
      - text: ''
        response: true
      guidance:
        example: The binder card. "Very little writing during a busy shift" mattered most, and the card asks for two fields.
        avoid: Choosing the option you liked first and finding a reason afterward. Say which requirement decided it.
    - id: trade-off
      label: What you give up
      cells:
      - text: 'What you give up

          What does the option you did not choose offer that yours does not, and who bears that cost?'
      - text: ''
        response: true
      guidance:
        example: The spoken handoff lets the incoming lead ask a question on the spot. With the card, she has to work from what the outgoing lead wrote.
        avoid: Saying nothing is lost. Every choice gives something up; name it so a reader can see the trade.
    - id: resources
      label: What you have to try it
      cells:
      - text: 'What you have to try it

          Which time, tools and people are available now?'
      - text: ''
        response: true
      guidance:
        example: The handoff binder is already at the desk, and two shift leads agreed to try the card for two weeks.
        avoid: Listing what you would need instead of what you have. If something is missing, say when you can get it.
    - id: baseline
      label: Your baseline
      cells:
      - text: 'Your baseline

          What is your starting count and its unit, or a dated observation? If you have neither, when and how will you get one?'
      - text: ''
        response: true
      guidance:
        example: Six follow-up messages over two ordinary shifts, or three per shift, from my project log.
        avoid: A number with no unit or period. "Six messages" cannot be compared later unless you say over how many shifts.
    criteria:
    - Explain a feasible choice over a named alternative using the requirement that mattered most, what you give up, the
      resources you have and a starting count with its unit, a dated observation or when you will get one.
  final_check:
  - I compared at least two genuinely different options and said where each came from and how I checked it.
  - I named the requirement that decided my choice, what I give up and the resources I have.
  - I recorded my baseline with its unit, or when and how I will get one.
  - I left out names, including my own.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Choose a direction you can try and explain why it fits your evidence and constraints.
---

# Options and direction

Open **Problem frame, tested**. Use the needs you checked, including any you changed after review. If a reply is pending, say so and [ask for a backup](artifact:cis502-schedule-a-15-minute-check-in). By the end of week 3, choose one way to close the gap. [See the pickup comparison](artifact:cis502-compare-ways-to-close-the-gap).

## Compare two or three options

Give each option a short name. Two are enough. Leave the third column blank unless you have a third option.

For each, name a source or observation you checked in your setting, your field or another field. Label unchecked AI suggestions. If you describe what someone said, label it as a paraphrase and leave out names before requesting feedback.

Each option should be a different response to the same gap. In the fictional handoff, an incoming lead needs to see who owns the next action, while the outgoing lead has little time to write. A paper order slip described by a café worker suggested a two-field binder card. A neighboring volunteer group suggested a second option: a standing two-minute spoken handoff at shift change. A chat message with the card's two fields would not be a third option. It is the card in another tool.

In **Requirement fit**, name one need each option meets and one it strains. Who benefits and who takes on extra work? Use the needs you updated in **restart brief item 3** or **501 Section 4a**.

## Choose a direction

Which requirement tipped the decision? Explain what you give up by choosing this option. Check what you can actually use this week: time, materials, permission and help. If you need someone’s agreement, separate “they said yes” from “I still need to ask.”

Copy your week 2 baseline with its unit and time period, or your dated observation. If you switched problems, explain why and use the new starting point. Still missing evidence? Say when and how you’ll get it. Don’t invent a count.

The volunteer chose the card because the binder and two willing leads were already there, and it kept writing to two fields. Choosing it gives up the chance to ask the outgoing lead a question on the spot. Three follow-up messages per shift gives the pair a starting measure. Whether the next lead will actually read the card is the question they take into week 4.

Submit the exported Word file in **Options and direction** in Sprint 2. The filename still starts with `cis502-s1`. Keep a copy for your plan.
