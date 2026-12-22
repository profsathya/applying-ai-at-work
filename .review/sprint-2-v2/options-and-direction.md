---
type: assignment
title: Options and direction Canvas Walkthrough
slug: options-and-direction
artifact_id: cis502-options-and-direction
sprint: 2
week: 3
module: Sprint 2 · Plan and challenge the first version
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
  purpose: Compare three ways to solve your problem against the same requirements and choose one you can
    try.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response
    and decide what to revise in your own words.
  feedback_protocol: walkthrough-v1
  export_filename: cis502-s2-options-and-direction.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502, Sprint 2, week 3: Options and direction. Use the requirements and baseline from your Tested
    problem frame and your three options from My options so far. Keep this file for your week 4 plan.'
  tasks:
  - id: since
    kind: table
    prompt: What changed since you submitted your frame?
    instruction_section: Since week 2
    feedback_enabled: false
    feedback_omission_reason: Reports a review reply and a check the student did; AI cannot judge either.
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
      label: Your week 2 review
      cells:
      - text: 'Your week 2 review


          What did your reviewer say, and what did you keep, change or drop because of it? If the reply
          has not arrived, write the date you asked.'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: My supervisor asked whether month end is worse. I looked at the tracker
          for the last three month ends: the backlog was bigger, but normal days had unlogged forms too.
          I kept the problem and the requirements as they were.'
        avoid: Summarizing the reply without saying what you did with it. "She said it looked fine" is
          a reply. "I kept all three requirements" is a decision.
    - id: next-check
      label: Your next check
      cells:
      - text: 'Your next check


          At the end of Sprint 1 you planned one check. What did you find, or what is still in the way?'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: I timed logging for five days. About four minutes a form, and most of
          that is opening the form, saving the PDF and pasting the path, not typing the tracker line.'
        avoid: Skipping this because the check is not finished. Say what you did so far and when the rest
          will happen.
    criteria:
    - Say what your reviewer said and what you did with it, and what your Sprint 1 check found or where
      it stands. If nothing changed, say so in a sentence.
  - id: options
    kind: table
    prompt: How would each option solve the problem?
    instruction_section: Compare three options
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
      label: Option 3
      width: 4
    rows:
    - id: how
      label: How it would work
      cells:
      - text: 'How it would work


          Give the option a short name. What would change, who does it, and when?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: AI draft: an assistant reads each form email and fills in the tracker
          line, and I check it before saving. Two batches: I stop at noon and at four and log everything
          that came in. Subject line: each site puts the form type and site name in the subject, so I
          can log from the inbox view.'
        avoid: Three versions of one idea. Changing where the information sits is not a new option.
    - id: why-work
      label: Why you think it could work
      cells:
      - text: 'Why you think it could work


          What have you seen, been told by someone who does the work, or found already working somewhere?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: AI draft: I tried it on ten old emails and it got the site and form type
          right on eight. Two batches: the finance lead’s assistant already does invoices this way. Subject
          line: a help desk I called uses one, but my Dojo pointed out most sites forward the form without
          editing the email.'
        avoid: Liking it as the reason. "It seems efficient" is a feeling. Ten old emails, a colleague
          who does it, or a place where it already works is a reason.
    - id: requirement
      label: Requirement fit
        strain?
      cells:
      - text: 'Requirement fit


          For each requirement from your Tested problem frame, does this option meet it, miss it, or is
          it unclear?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: AI draft: meets same-day logging and no change for the sites; unclear
          on time, since I still have to check each line. Two batches: meets same-day and no change for
          sites; misses time, nothing gets faster. Subject line: meets same-day and time; misses no change
          for the sites.'
        avoid: Marking every requirement met. If an option meets all of them with no strain, look again.
          Use the same list for all three.
    - id: cost
      label: What it costs and who pays
      cells:
      - text: 'What it costs and who pays


          What time, materials, permission or help does it take, and who gives it up?'
      - text: ''
        response: true
      - text: ''
        response: true
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: AI draft: my supervisor’s permission to use the assistant on form emails,
          and a minute per form to check the draft. Two batches: the finance lead waits until noon for
          anything that arrived at nine. Subject line: five sites change a habit, and someone has to remind
          them.'
        avoid: Counting only money. Time, attention, permission and who has to change a habit are costs
          too.
    criteria:
    - Three options that are different responses to the same problem. For each one, say how it would work,
      why you think it could work, how it scores against each requirement, and what it costs and who pays.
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
        example: 'Sam’s answer: The AI draft. "Sites don’t have to change how they send forms" mattered
          most, because I can start it this week without asking five offices for anything.'
        avoid: Choosing the option you liked first and finding a reason afterward. Say which requirement
          decided it.
    - id: trade-off
      label: What you give up
      cells:
      - text: 'What you give up


          What does an option you did not choose do better, and who feels that?'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: The subject line would make the tracker line almost automatic and would
          not depend on the AI reading the email right. I feel that every time I correct a draft. If the
          draft keeps getting the site wrong, I may come back to it.'
        avoid: Skipping what the other option does better. Every real choice gives something up.
    - id: resources
      label: What you have to try it
      cells:
      - text: 'What you have to try it


          What time, tools, permission and people do you have now? If you think someone will agree but
          have not asked, say so.'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: I have the shared inbox and the tracker. My supervisor said yes to trying
          the assistant on form emails as long as no attachments go into it. I have not asked the finance
          lead yet, but she only sees the tracker, so nothing changes for her.'
        avoid: Listing what you would need instead of what you have. If something is missing, say when
          you can get it.
    - id: baseline
      label: Your baseline
      cells:
      - text: 'Your baseline


          Copy your starting count from your Tested problem frame, with its unit and time period. If you
          do not have one yet, say when and how you will get it.'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: 6 of 14 forms still unlogged at the end of Tuesday, before I changed anything.'
        avoid: A number with no unit or period. "Six forms" cannot be compared later unless you say out
          of how many, on what day.
    criteria:
    - A choice over named alternatives, with the requirement that decided it, what you give up, what you
      have to try it, and a baseline with its unit and period or a dated plan to get one.
  final_check:
  - I said what my week 2 review and my Sprint 1 check changed, or that nothing changed.
  - I compared three different ways to solve the same problem and said why I think each could work.
  - I scored each option against the same requirements and said what each costs and who pays.
  - I named the requirement that decided my choice, what I give up, and what I have to try it.
  - I copied my baseline with its unit and time period, or said when and how I will get one.
  - I left out names, including my own.
points: 50
grading_type: pass_fail
allowed_extensions:
- docx
learning_goal: Compare three ways to solve your problem against the same requirements and choose one you
  can try.
---

# Options and direction

You have three options and your requirements. This walkthrough is where you compare them and choose one. The choice you make here is what you plan in week 4 and build in Sprint 3, so take the comparison seriously and the choice lightly. You can change it if the plan or the test tells you to.

Keep your Tested problem frame and My options so far open. Each step below has one short note on how to think about it and Sam’s answer as an example.

## Since week 2

Two things happened after you submitted your frame. Your reviewer replied, and you did the check you planned. Say what each one changed. Sometimes the answer is nothing, and that is fine. Sometimes the reviewer named a requirement you missed, or your check showed the problem is not quite what you thought, and you need to say so before you compare options against the wrong frame. If your reviewer has not replied yet, write the date you asked and keep going.

> **Sam’s answer.** My supervisor asked whether month end is worse. I checked the last three month ends in the tracker. The backlog was bigger, but normal days had unlogged forms too, so I kept the problem. My timing check found that logging takes about four minutes a form, and most of that is opening the form and saving the PDF, not typing the tracker line.

## Compare three options

Copy your three options from My options so far and fill in the four rows for each. The row that does the work is **Requirement fit**. Score every option against the same list of requirements, one word each: meets, misses, or unclear. When you are done, look across the row. The requirement where the options split is the one that is about to decide your choice, and this is usually the first time you find out which requirement that is.

For **Why you think it could work**, the test is whether you have anything beyond liking the idea: something you saw, someone who does the work telling you, or a place where it already works. Trying an idea on a few old examples counts.

> **Sam’s answer.** All three meet same-day logging. The AI draft and the two batches leave the sites alone; the subject line asks five offices to change a habit. The two batches do nothing about the time per form. So the options split on two requirements, and I can see which one I care about more.

## Choose a direction

Pick the option you will try and name the single requirement that tipped it. Then say what you give up: what an option you did not choose does better, and who feels that. Check what you actually have to try it this week: time, tools, permission, people. If you think someone will agree but have not asked, say so. Finally, copy your baseline with its unit and time period. Do not invent a number.

> **Sam’s answer.** The AI draft, because I can start it this week without asking five sites for anything. I give up the near-automatic tracker line the subject line would have given me. I have the inbox, the tracker, and my supervisor’s yes. Baseline: 6 of 14 forms unlogged at the end of Tuesday.

## What a pass requires

Your form says what changed since week 2, even if the answer is nothing. It compares three options that are actually different, gives a reason each could work, and scores all three against the same requirements with a cost for each. It names one choice and the requirement that decided it, says what you give up and what you have to try it, and carries your baseline with its unit and time period.

Keep **cis502-s2-options-and-direction.docx**. Week 4 starts from your choice.
