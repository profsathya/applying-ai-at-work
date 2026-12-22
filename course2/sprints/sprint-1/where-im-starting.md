---
type: assignment
title: Own your progress · Where I’m starting Canvas Walkthrough
slug: where-im-starting
artifact_id: cis502-where-im-starting
sprint: 1
week: 1
module: Sprint 1 · Choose a direction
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
  purpose: Decide whether to keep, update or switch your problem after your first check.
  feedback_endpoint: https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback
  feedback_protocol: walkthrough-v1
  feedback_availability: Then, if you would like additional help, select Get AI feedback on one response and decide what to revise in your own words.
  after_submit_section: Watch how to submit
  export_filename: cis502-s1-where-im-starting.docx
  guidance_labels:
    avoid: Trap to avoid
  document_prefix:
  - 'CIS 502 · Sprint 1, week 1. This required check-in doesn’t count toward your grade. Use Readiness Report Parts 4 and 5, Readiness and next check in your Restart brief or notes on your new problem. Keep a dated check that still fits. Label any next step you haven’t tried yet.'
  - Your problem is in the first row. The date of the check is in the second row.
  tasks:
  - id: starting-point
    kind: table
    prompt: What did checking your direction tell you?
    instruction_section: Record your starting point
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
    - id: problem
      label: My problem
      cells:
      - text: 'My problem

          What problem are you working on? Restate it in a sentence or two from Integrated Problem Document Section 1a (The problem) or the Problem frame section of your Restart brief. What goal does solving it serve? Take it from Part 1 of your problem frame in Integrated Problem Document Section 1b or the Problem frame section of your Restart brief. If you switched problems, state the new one.'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: Problem: On busy days, forms from the five sites sit in my inbox unlogged, so the finance lead can’t see them and sites don’t know where their form is. Goal: The finance lead can review every form on time, and sites always know where their form is.'
        avoid: Stating a fix as the problem. "I need a form system" is a solution. "Forms sit in my inbox unlogged" is the problem.
    - id: date
      label: Date
      feedback_enabled: false
      cells:
      - text: 'Date

          When did you make this check? Use the date you did it, even if that was during CIS 501 or catch-up.'
      - text: ''
        response: true
    - id: occasion
      label: What you did this week
      display_label: What you actually checked
      display_question: Which direction did you choose, or which check from your Restart brief are you using, and why? What did you try? If the check still fits, use its original date.
      cells:
      - text: 'What you did this week

          Which direction did you choose in your Readiness Report, Part 5: My direction (or which check from your Restart brief are you using),
          and why? What did you actually do?'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: Direction: watch and measure. On Tuesday I counted every form that came in and checked how many were still unlogged at the end of the day.'
        avoid: Naming the direction without an action. "Watch and measure" is the plan. Counting the forms left unlogged is what you did.
    - id: dojo
      label: What your Dojo raised
      cells:
      - text: 'What your Dojo raised

          Paste one or two lines from your Dojo exchange. Did it change which assumption you checked? Why or why not?'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: My Dojo asked, “What if month end is the real problem and normal days are fine?” I kept my Tuesday check, because it shows whether normal days are a problem too, and made month end my next step.'
        avoid: Pasting the exchange without a decision. Say what you kept or changed, and why.
    - id: finding
      label: What you found or what blocked you
      reports_on_people: true
      self_check:
      - 'Say what you saw, heard or read, and label anything someone told you as a paraphrase.'
      cells:
      - text: 'What you found or what blocked you

          What did you see, hear or read? If you could not check, what did you try and what stopped you?'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: 14 forms came in, and 6 were still unlogged at the end of the day. Site lead (paraphrased): They emailed twice asking where their travel request was.'
        avoid: Writing your explanation as the finding. "6 forms weren’t logged" is what you saw. "I was too busy" is a guess about why.
    - id: decision
      label: Keep, update or switch the problem
      cells:
      - text: 'Keep, update or switch the problem

          Look at what your check showed about who the problem costs and how, what people need, and the assumption you were testing. Will you keep, update or switch the problem? What from your check supports that?'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: Keep it. Tuesday was a normal day, yet 6 of 14 forms were left unlogged and a site had to follow up. I don’t know yet which days are worst, so I’ll check that before choosing a fix.'
        avoid: Keeping the problem by default. Point to something you saw, or say what would make you update it.
    - id: baseline
      label: Baseline (or when you’ll get one)
      display_label: Baseline (or when you’ll get one)
      display_question: What did you count or observe before making a change? Give the unit and period or the step you watched. Count it the same way later so you can compare. Didn’t count anything? Describe one recent time the problem happened, with the date. No baseline yet? Say what you’ll check and when. A count can be items, incidents, times something went wrong, people who mentioned it, or minutes spent. You decide what’s worth counting.
      cells:
      - text: 'Baseline (or when you’ll get one)

          What did you count or observe before making a change? Give the unit and period or the step you watched. Count it the same way later so you can compare. Didn’t count anything? Describe one recent time the problem happened, with the date. No baseline yet? Say what you’ll check and when. A count can be items, incidents, times something went wrong, people who mentioned it, or minutes spent. You decide what’s worth counting.'
      - text: ''
        response: true
      guidance:
        example: 'Sam’s answer: 6 of 14 forms unlogged at the end of the day on Tuesday, before I changed anything. I’ll count each form once. If I hadn’t counted, I’d write, “On Tuesday, a site emailed about a hiring request I hadn’t logged.”'
        avoid: A number with no unit or period. "A lot of forms" can’t be compared later. "6 of 14 forms on Tuesday" can.
    criteria:
    - Restate your problem and the goal it serves. Name the direction you chose at the end of CIS 501, what you wanted to explore and why, and what you actually tried. If you hadn’t tried it yet, make the check now. Say what your Dojo raised and what you decided. Keep findings separate from explanations. Say why you’ll keep, update or switch the problem. Give a count with a unit and period, a repeatable observation or a plan to get one.
  final_check:
  - I restated my problem and its goal.
  - I named my direction and dated what I actually tried.
  - I tested my pick with my Dojo and said what I decided.
  - I said what I found or what blocked me, separate from my explanation.
  - I said whether I will keep, update or switch the problem, and why.
  - I gave a starting count or observation, or said what I’ll check and when.
  - I left out names, including my own.
points: 0
grading_type: pass_fail
omit_from_final_grade: true
allowed_extensions:
- docx
learning_goal: Decide whether to keep, update or switch your problem after your first check.
---

# Own your progress · Where I’m starting

If you need to jog your memory, find the gap and direction in **Readiness Report Parts 4 and 5** or **Evidence and baseline** and **Readiness and next check** in your Restart brief. Bring a dated check that still fits. Label a reviewer’s open question as a next step until you’ve checked it.

This check-in is required because **Tested problem frame Canvas Walkthrough** and the rest of the course build on it. It doesn’t count toward your grade.

## Record your starting point

At the end of CIS 501, you chose a direction in Readiness Report Part 5. Now record what checking that direction showed you. Took the 502 onramp? Record your catch-up Week 2 check if it still fits. If your reviewer gave you a condition, check that first.

The examples in each row follow Sam, the fictional paperwork example from Check your starting point.

“6 of 14 forms weren’t logged by the end of the day” is an observation. “I was too busy” is a guess until you check it.

Use a sentence or two per row. If you switched problems, state the new problem in the My problem row and label the new starting point. If you got stuck, say what you tried, what got in the way and what you can check next.

When you report what someone said, label it as a paraphrase and leave out names. Use the checklist under the table for “What you found or what blocked you.” AI feedback is off for that row.

Save the file for [Tested problem frame](artifact:cis502-problem-frame-tested) in week 2.

Your written answers are enough. Images and links are optional.

## Watch how to submit

Need the upload steps? Watch this 36-second video.

```video
{"src":"assets/submit-a-canvas-walkthrough.mp4","title":"How to submit a Canvas Walkthrough (36 seconds)","captions":"assets/submit-a-canvas-walkthrough.vtt"}
```
