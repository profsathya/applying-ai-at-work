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
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response and decide what to revise in your own words.
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s2-options-and-direction.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502, Sprint 2, week 3: Options and direction. Use the requirements and baseline from your Tested Problem Frame. Keep this file for your week 4 plan.'
  tasks:
  - id: since
    kind: table
    prompt: What changed since you submitted your frame?
    instruction_section: Since week 2
    feedback_enabled: false
    feedback_omission_reason: Reports a reviewer's reply and a check the student did; AI cannot judge either.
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
    - id: review
      label: Your reviewer's reply
      cells:
      - text: 'Your reviewer''s reply

          What did your reviewer say, and what did you keep, change or drop because of it? If the reply has not arrived, write the date you asked.'
      - text: ''
        response: true
      guidance:
        example: My reviewer asked whether the packer ever checks the bag against the original order. They do not. I added a requirement that the packer can check against the order without a second person.
        avoid: Summarizing the reply without saying what you did with it. "They said it looked good" is a reply. "I kept all four requirements" is a decision.
    - id: next-check
      label: Your next check
      cells:
      - text: 'Your next check

          At the end of Sprint 1 you named one assumption to check and how. What did you find, or what is still in the way?'
      - text: ''
        response: true
      guidance:
        example: I assumed items go missing because the order is long. I watched three pickups. Two of the three missing items were on short orders, so length is not the cause.
        avoid: Skipping this because the check is not finished. Say what you did so far and when the rest will happen.
    criteria:
    - Say what your reviewer said and what you did with it, and what your Sprint 1 check found or where it stands. If nothing changed, say so in a sentence.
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
        example: 'Shelf slip: I copy each order onto a slip grouped by shelf and mark each line as the item goes into the bag. Pickup check: I pack as usual and compare the bag with the order before handing it over.'
        avoid: Counting the same idea twice. Printing the slip or reading it on a phone does not change how the packing works.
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
        example: 'Shelf slip: our stock-count sheet already groups items by shelf, and I have used it. Pickup check: I watched a lunch counter compare items with the receipt before handing over an order.'
        avoid: Treating an AI suggestion as checked. Until a source, observation or conversation confirms it, label it a possibility.
    - id: requirement
      label: Requirement fit
      cells:
      - text: 'Requirement fit

          Which requirement from your Tested Problem Frame does it meet, and which does it strain?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: Both meet "one packer can do it alone." The slip catches a missed line while packing but depends on copying the order correctly. The pickup check uses the original order but catches mistakes after sealing, while the customer waits.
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
        example: 'Shelf slip: a minute of my time per order before packing. Pickup check: time on every handoff, including customers whose bags were already complete.'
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
        example: The shelf slip. "Catch a missed item before the bag is sealed" mattered most, because I am the only person at pickup.
        avoid: Choosing the option you liked first and finding a reason afterward. Say which requirement decided it.
    - id: trade-off
      label: What you give up
      cells:
      - text: 'What you give up

          What does the option you did not choose offer that yours does not, and who bears that cost?'
      - text: ''
        response: true
      guidance:
        example: The pickup check compares against the original order, so a copying mistake cannot slip through. With the slip, it can.
        avoid: Skipping what the other option does better. The pickup check, for example, catches a copying mistake that the slip cannot.
    - id: resources
      label: What you have to try it
      cells:
      - text: 'What you have to try it

          Which time, tools and people are available now?'
      - text: ''
        response: true
      guidance:
        example: I have the printed orders, paper and a pencil, and I work every pickup shift this week.
        avoid: Listing what you would need instead of what you have. If something is missing, say when you can get it.
    - id: baseline
      label: Your baseline
      cells:
      - text: 'Your baseline

          What is your starting count and its unit, or a dated observation? If you have neither, when and how will you get one?'
      - text: ''
        response: true
      guidance:
        example: Two of the last five pickup orders reopened to add a missing item, from my project log, dated.
        avoid: A number with no unit or period. "Two bags" cannot be compared later unless you say out of how many pickups.
    criteria:
    - Explain a feasible choice over a named alternative using the requirement that mattered most, what you give up, the
      resources you have and a starting count with its unit, a dated observation or when you will get one.
  final_check:
  - I said what my reviewer's reply and my Sprint 1 check changed, or that nothing changed.
  - I compared two or three different ways to close the same gap. I said how each works, where I found it and how I checked it.
  - I named a requirement each option meets, one it strains and who pays the cost.
  - I explained which requirement decided my choice, what I give up and what I have to try it.
  - I included my starting count with its unit and time period, a dated observation or a plan for when and how to get one.
  - I labeled paraphrases and removed names, including my own.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Choose a direction you can try and explain why it fits your evidence and constraints.
---

# Options and direction

Sprint 1 ended with a problem you had tested. This walkthrough is where you decide how to solve it. You will record what has changed since you submitted your frame, compare two or three ways to close the gap against the same requirements, and choose one. The choice you make here is what you plan in week 4 and build in Sprint 3, so take the comparison seriously, and take the choice lightly. You can change it if the plan or the test tells you to.

Open your Tested Problem Frame and keep it beside you. If you have not read **Find two or three ways to close the gap**, read it first. It shows the pickup packer working through every step on this page.

## Since week 2

Two things happened after you submitted your frame. A reviewer replied, and you did the check you named in your last step. Start by saying what each one changed. Sometimes the answer is nothing, and that is a fine answer. Sometimes the reviewer named a requirement you missed, or your check showed the gap is not what you thought, and you need to say so here before you compare options against the wrong frame.

If your reviewer has not replied yet, write the date you asked and keep going. You can still compare options against the requirements you have.

## Compare two or three options

Give each option a short name. Two is enough. If you have two, leave the third column blank.

For each option, say how it would work in a sentence or two, where the idea came from and how you checked it, which of your requirements it meets and which it strains, and what it costs. Use the same two to four requirements from your Tested Problem Frame for every option. That is what makes the comparison fair.

A source is something you saw, read or were told by someone who does the work. An AI suggestion is a lead until you check it. If you describe what someone said, label it a paraphrase and leave out names.

## Choose a direction

Say which option you will try and which single requirement tipped the decision. Then say what you give up: what does the option you did not choose do better, and who bears that cost? Check what you actually have to try it this week: time, materials, permission and help. If you think someone will agree but have not asked, say so.

Copy your baseline from your Tested Problem Frame, with its unit and time period, or your dated observation. If you switched problems in Sprint 1, use the new starting point. If you have no count yet, say when and how you will get one. Do not invent a number.

## What a pass requires

Two or three options that are genuinely different, each checked against the same requirements, with a source for each. One choice, with the requirement that decided it, what you give up and what you have to try it. A baseline with its unit, or a dated plan to get one. And a sentence on what changed since week 2, even if the sentence is "nothing."

Keep **cis502-s2-options-and-direction.docx**. Week 4 starts from your choice.
