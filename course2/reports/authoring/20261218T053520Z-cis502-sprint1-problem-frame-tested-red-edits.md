# CIS 502 Sprint 1: Problem frame, tested (12/17 red edits)

Source: red and struck text in Item 3 of the "12/17-Canvas Content: sprint 1" tab of the content editor's review doc. Items 1 and 2 shipped in #340.

## Scope

Wording edits in `course2/sprints/sprint-1/problem-frame-tested.md` only. No new pages, renames, points, dates or schema changes.

## Changes

- Step 1: removed the pointer to Part 3a; "For each person affected, restate what that instance cost them." The pickup example now names each cost first (customer: time waiting; packer: time).
- Step 2: removed "outside the chat".
- Step 3: "outside the chat" is now "in real life, not in your Dojo" (prompt, criterion, final check). "Claim" is replaced by "assumption", with confirmed and inferred defined in CIS 501 terms. The example now states its assumption.
- Step 7: explains that a solution can meet some requirements but make others harder, and asks for the most important thing to check before Sprint 2. Criterion updated to match.

## Checks

- `canvas_sync/schema.py --artifact` and `--all`: PASS.
- `python -m unittest discover -s tests`: 408 OK, 1 skipped.
- No rendered desktop or mobile review was performed in this session.
