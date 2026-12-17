# CIS 502 · What students check before they submit

**Revision for review.** This is the authoring agent’s editorial assessment, not human approval. Baseline: #334 (`1fbcf2a`); sandbox 286 manifest and `canvas-state` revision `b93aed3`. I adapted the Dec 16 planning sheet’s “What we’re learning” notes on terminology, review order, examples, checks and the download name into the existing activities. No source document conversion, new assessment or Canvas write.

**Read-only context.** CIS 501 Sprint 9 Integrated Problem Document and Readiness Report (instructions and walkthroughs), Sprint 12 “Start your list” and “Test and commit”; CIS 502’s starting-point page, readiness-review route, story instructions and captions, assignment metadata and homepage. I reviewed the revised files below in that sequence of work. The homepage-maintainer review independently confirmed that goals, order, tags and labels still fit. No homepage change was needed.

## What students practice

- Turn evidence about a need into a testable requirement. Separate confirmed and inferred claims. Check the same requirements against each option. Both week 2 directions now use the agreed sequence and question. The shared review follows submission; a pending review still allows drafting and a backup request. This is separate from the catch-up clearance.
- Keep the week 4 plan ungraded and check it before use. One signal tests an assumption; a different one tracks the outcome against the baseline and prediction. The first-version submission refers to the plan, not a second graded upload. A failed trial still counts; reusing that evidence does not turn it into two trials.
- Use the existing answer boxes with shorter cues for the decision and independent reflection. The five graded walkthroughs now state what earns Complete and give students first-person checks before upload. The Options download now says `s2`; earlier files and saved answers remain usable.

### Source counts

Module preview word counts, not reading-time estimates. Each cell shows before → after. Added words name the decision, give examples or make checks explicit; the repeated filename workaround and the misleading grade statement are gone.

| Item | Body | Prompts | Criteria |
|---|---:|---:|---:|
| schedule-a-15-minute-check-in | 360 → 385 | 0 → 0 | 0 → 0 |
| problem-frame-tested | 676 → 766 | 37 → 37 | 70 → 70 |
| compare-ways-to-close-the-gap | 802 → 799 | 0 → 0 | 0 → 0 |
| options-and-direction | 396 → 432 | 17 → 17 | 80 → 80 |
| draft-solution-design | 397 → 448 | 15 → 15 | 114 → 114 |
| heres-my-first-version | 378 → 427 | 11 → 11 | 109 → 109 |
| what-i-changed-and-why | 568 → 632 | 35 → 35 | 154 → 154 |
| the-story-and-the-reflection | 555 → 566 | 27 → 27 | 118 → 118 |

## Observed checks and open questions

- `python canvas_sync/schema.py --all`, `python canvas_sync/schema.py --homepage course2/homepage.yaml`, `python canvas_sync/link_audit.py --all` (218 artifacts, 144 links, zero errors), `python -m py_compile canvas_sync/*.py`, `python -m unittest discover` (407 run, one skip), and `git diff --check` passed. Parsed frontmatter comparisons found only the intended checks, document introductions and filename changes. Task criteria and answer keys are unchanged.
- `python canvas_sync/publish_changed.py --manifest course2/manifests/production.json --state-dir <state> --require-state --dry-run` selected only the eight artifacts below. All eight prior Pages responses and the neighboring starting-point page matched the baseline render byte for byte. A fresh local render changed only those eight HTML files among 67 hosted files.
- `python canvas_sync/preview_module.py --manifest course2/manifests/production.json --sprint <0–5> --state-dir <state> --output <preview> --baseline <before> --check-browser`: Sprint 0 passed. In both revisions, nine walkthroughs lacked the tester’s literal “This Canvas Walkthrough” and four reflections used “How to complete this reflection” rather than its expected walkthrough heading. The same 13 pages failed the same assertions in both runs; the generic checker was not modified.
- Separate local Chrome/Playwright checks used a Canvas-style iframe at 390 and 1280 px, with external requests blocked. All 16 views passed; all 60 synthetic answers per width survived from baseline drafts and appeared in the 12 Word exports. Confirmed the review wording, final checks before upload, filename, native links to 286 and no AI control on the reflection. Full-page layout checked at 320, 390 and 1280 px: no horizontal overflow or unlabeled response fields.
- No learner testing, live submission, AI request, staffing check or deployment. Confirm who handles live and written reviews and who covers delays. Temporary grading exceptions, due dates, a two-example course sequence, a Dojo Lab redesign and a story video correction are separate decisions. The catch-up route and CIS 501 were not changed.

## Review sources and fingerprints

Local skills: `.agents/skills/writing-to-teach/SKILL.md` rev 5, `.agents/skills/writing-learning-goals/SKILL.md` rev 2, `.agents/skills/writing-assignments/SKILL.md` rev 4, `.agents/skills/reviewing-course-text/SKILL.md` rev 6. The homepage maintainer used the same homepage skill listed below.

References (SHA-256):

- `69667d75625fd82ece0872206d867b5e38ac9520a1ad858190114b8f972a65e7  .agents/skills/maintain-homepage/SKILL.md`
- `380c99712205951c5c826aa7f0ee4c45853c032b11cb0e23dbaf0fce7a857917  .agents/skills/create-canvas-walkthrough-assignments/SKILL.md`
- `3db21621b6d48db06a73b9eb063b150c017797b3839e426ce916e53dc91b9b0e  .agents/skills/reviewing-course-text/references/review-record.md`
- `cca09dec02d660db8ba107060aeb85a49461cf75f39c32b062bc24a1e4754af4  docs/AUTHORING.md`
- `222a63ee9b1a2018ad5226dd2b8d7a0980be42e64dab5b71684916c1d7887dd8  docs/AUTHORING_PRESENTATION.md`

Reviewed outputs (SHA-256):

- `fa4e048a1da5528574e66974fb6bb956806ee5328e9d90cf513ed3e88f77d1b2  course2/README.md`
- `481e893f1c3e0cd483ca9f2ce07d25f4359e576ee5cf9ed7a0878e6f3030dfac  course2/sprints/sprint-0/schedule-a-15-minute-check-in.md`
- `a9123d4156707751cc7b337f1a578c95b0a963133e4c007cb8ad08ab58e2597b  course2/sprints/sprint-1/problem-frame-tested.md`
- `22d219af6fb3e4d262d5f7c774df0a041f24f05f8cd3d1484db33b0d05a91f69  course2/sprints/sprint-2/compare-ways-to-close-the-gap.md`
- `5926e210be22c2fcd35c791d1db7df81cd72fe64411ffc42ce3a7510dee6f6c8  course2/sprints/sprint-2/draft-solution-design.md`
- `330671c9ff3e0e8bdab4c5de363d2952167dff6b9a5e0ec8a29b3849c939d817  course2/sprints/sprint-2/options-and-direction.md`
- `0a9c86ea46de1ceab87acf6e23284f12015239479df6f456a4b5cb8b5fab50e8  course2/sprints/sprint-3/heres-my-first-version.md`
- `50b97373f9d2bacc6bff402e14abac25b33e0f1901f6e4d8fb9759280302465e  course2/sprints/sprint-4/what-i-changed-and-why.md`
- `ffeeb4b730990235be33aa2dcaddade09e03eb3ddd8c2d1fcb79b45c814a9abf  course2/sprints/sprint-5/the-story-and-the-reflection.md`
