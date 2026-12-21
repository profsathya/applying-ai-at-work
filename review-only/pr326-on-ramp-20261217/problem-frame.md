---
type: assignment
title: Problem Frame Canvas Walkthrough
slug: problem-frame
artifact_id: cis502-on-ramp-pr326-problem-frame
publish: false
delivery_mode: guided_assignment
submission_type: file_upload
guided_assignment:
  tasks:
  - id: which-and-why
    kind: response
    prompt: Which problem did you choose, and why this one?
    criteria:
    - Answer all four questions and name a backup you could really use. Explain why the main choice fits
      this course.
    feedback_enabled: false
    feedback_omission_reason: Use your own notes and judgment. This walkthrough does not send your work
      to an AI feedback service.
    instruction_section: Which problem did you choose, and why this one?
  - id: problem-frame
    kind: response
    prompt: Paste the full revised seven-part frame. Keep 3c blank.
    criteria:
    - The gap, cost and current handling are traceable to a real routine. All seven parts are here, with
      uncertainties and Part 3c left for Sprint 1.
    feedback_enabled: false
    feedback_omission_reason: Use your own notes and judgment. This walkthrough does not send your work
      to an AI feedback service.
    instruction_section: Your revised frame
  - id: requirements-tradeoff
    kind: table
    prompt: What must any solution do, and where do two of those pull against each other?
    instruction_section: Requirements and tradeoff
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
    - id: requirement-1
      label: Requirement 1
      cells:
      - text: 'Requirement 1


          What must any solution do? Say where this came from: something you saw, read, or heard from
          someone involved.'
      - text: ''
        response: true
      guidance:
        example: 'The incoming volunteer can name the next owner of each open repair before taking new
          work. Source: I had to stop and ask at one handoff, and the desk lead said it happens on most
          shift changes.'
        avoid: Naming a tool. "Use a shared tracker" is a fix. "Can name the next owner before taking
          new work" is what any fix has to achieve.
    - id: requirement-2
      label: Requirement 2
      cells:
      - text: 'Requirement 2


          A second thing any solution must do, with where it came from.'
      - text: ''
        response: true
      guidance:
        example: 'The outgoing volunteer writes each detail only once. Source: the outgoing lead told
          me the slip already duplicates the logbook.'
        avoid: Inventing a limit nobody has checked, such as "in under two minutes," unless someone told
          you that.
    - id: requirement-3
      label: Requirement 3 (optional)
      cells:
      - text: 'Requirement 3 (optional)


          Leave blank if two are enough.'
      - text: ''
        response: true
      guidance:
        example: 'Works on shifts that do not overlap. Source: the Saturday handoff has no overlap, per
          the schedule.'
        avoid: Padding the list. Two real requirements beat four guesses.
    - id: requirement-4
      label: Requirement 4 (optional)
      cells:
      - text: 'Requirement 4 (optional)


          Leave blank if not needed.'
      - text: ''
        response: true
      guidance:
        example: Customers are not asked to repeat information they already gave.
        avoid: Repeating a requirement in different words.
    - id: tradeoff
      label: One tradeoff
      cells:
      - text: 'One tradeoff


          Which two of your requirements pull against each other, and who would feel it?'
      - text: ''
        response: true
      guidance:
        example: A second record would help the incoming volunteer name the owner, but it asks the outgoing
          lead to write the name twice. The outgoing lead feels it.
        avoid: Saying there is no tradeoff. If every requirement can be met at no cost to anyone, one
          of them is probably not a requirement.
    criteria:
    - Two to four requirements that say what any solution must do without naming a fix, each with where
      it came from, and one place where two of them pull against each other.
    feedback_enabled: false
    feedback_omission_reason: Use your own notes and judgment. This walkthrough does not send your work
      to an AI feedback service.
  - id: next-check
    kind: response
    prompt: Which assumption will you check first, and how?
    instruction_section: Your next check
    criteria:
    - One assumption about the problem that could be wrong, and one of the five ways to check it. Choosing
      is enough; the check itself happens in Sprint 1 week 1.
    feedback_enabled: false
    feedback_omission_reason: Use your own notes and judgment. This walkthrough does not send your work
      to an AI feedback service.
  - id: what-changed
    kind: response
    prompt: Explain what changed or held up, one suggestion you weighed, and what you’d check next.
    criteria:
    - Explain the reasoning behind one decision in your own words. Use an anonymous paraphrase, not a
      transcript. An open question is not a result.
    feedback_enabled: false
    feedback_omission_reason: Use your own notes and judgment. This walkthrough does not send your work
      to an AI feedback service.
    instruction_section: What changed
  version: '1.0'
  presentation: walkthrough
  export_filename: cis502-on-ramp-problem-frame.docx
  feedback_omission_reason: Use your own notes and judgment. This walkthrough does not send your work
    to an AI feedback service.
  final_check:
  - I answered the four choice questions and explained why the main choice fits this course.
  - I included the complete frame in my own words. Part 3c is blank. Part 6 separates assumptions from
    what I know.
  - The problem says who can’t do or know what, or who has to redo something. Someone pays a visible cost,
    and I can reach a person who knows the routine.
  - I listed two to four requirements without naming a fix, said where each came from, and named one tradeoff.
  - I named one assumption to check first and which of the five ways I will use.
  - I explained what changed or why I kept the frame and why I accepted or declined one suggestion. I
    did not attach a transcript or private notes.
sprint: 0
week: 1
module: 'On-ramp: frame a problem before you start (if you did not take 501)'
position: 4
points: 0
walkthrough_after: cis502-on-ramp-pr326-first-frames
---

# Problem Frame

Turn in the frame you’re prepared to use. You don’t need a solution, a completed stakeholder check or a measured starting point yet. You do need a real routine, a visible cost, someone you can reach, two to four things any solution must do, and one assumption you will check first.

Export one Word file with all your responses and upload it to this assignment. Your instructor reads it and gives **Pass** or **Needs resubmission** as a private submission comment. Submitting the file and getting a Pass are different steps. If you receive Needs resubmission, update the same file and resubmit it here. If you’re still stuck after another try, ask your instructor for a short check-in or a written review. Wait for Pass before using this frame as your Sprint 1 project.

## Which problem did you choose, and why this one?

Answer these four questions in order:

1. Which problem did you choose, and what connects you to it?
2. Why can you work on it in this course? Name the routine, who you can reach and a small change you could safely try later.
3. Why did you set aside the alternative candidates?
4. What’s your backup if you can’t safely check your first choice?

> **Repair desk example.** I chose repair handoffs because I volunteer on the incoming shift. I can describe the slips and reach the desk lead; I may be able to try a change at the handoff later. Pickup messages matter, but I don’t handle them on my shift. If we can’t safely work on handoffs, pickup messages are my backup once I know who can help.

## Your revised frame

Copy your updated Parts 1 through 7, including 3a and 3b; leave 3c blank. Make sure Part 2 says what happens to whom, Part 4 shows what people do today and who sets the limits, and Part 5 leaves more than one solution open. Keep each Part 6 assumption on its own line, with its source part and who could check it.

> **Check the sentence you’ll carry forward.** "Incoming volunteers sometimes can’t tell from the handoff slip who should act on an open repair" describes a gap. "We need a tracker" chooses a fix before testing the gap.

## Requirements and tradeoff

A **requirement** says what any solution must do. "Use a tracker" names a tool. "The incoming volunteer can name the next owner before taking new work" tells you how to judge a tracker or any other option.

Write two to four requirements. For each, ask: how could I tell if it’s met, and what did I see or hear that makes it matter? Say where each one came from. Don’t invent a time limit nobody has checked.

Then name one tradeoff. A second record might save the incoming volunteer time but make the outgoing lead write the same name twice. Which two of your requirements pull against each other like that, and who would feel it? If the tradeoff is a guess, say so.

Sprint 1 asks you to test these requirements. Here you only have to write them down.

## Your next check

Of everything in your frame, pick the one assumption that would change your decision the most if it turned out to be wrong. Then choose how you will check it in Sprint 1 week 1. There are five ways: read up, investigate what’s already out there, talk to someone, watch and measure, or try something small with permission. Name the way and, if you can, the source or occasion.

You are choosing here, not checking. An AI answer can’t verify itself.

> **Repair desk example.** I’m assuming the owner isn’t written anywhere besides the slip. If it is, a blank slip isn’t the real gap. I’ll talk to someone: I’ll ask the desk lead where the next owner is normally recorded.

## What changed

Write a short before-and-after line, or explain why the original held up. Name one Dojo suggestion you used or set aside and why. A paraphrase is enough. If you used the paper or colleague option, note that instead.

> **Repair desk example.** I narrowed "nobody knows who owns the repairs" to "the incoming volunteer couldn’t tell who owned one open repair from the slip." I didn’t accept "replace the slips." Ownership could already be recorded somewhere else.

Use roles instead of names and leave out original records, screenshots and full Dojo chats. This check does not count toward your course grade. Your instructor will tell you when you can start Sprint 1.
