# CIS 502 walkthrough and media revision

## Scope and sources

Revised the existing [CTI course 286](https://cti-courses.instructure.com/courses/286). The editorial judgments in this record belong to the agents. The course owner authorized implementation and defined the essential-evidence rule for Complete or Incomplete. The owner did not separately review the resulting prose or videos. No participant usability study was conducted.

Three investigators independently opened the 501 reference, the existing 502 course, and its implementation and media workflows. The first read each live 501 Canvas wrapper and hosted iframe, exercised [Stakeholder Conversation](https://cti-courses.instructure.com/courses/180/assignments/7166) and checked all eight instructional clips. The second traced the home page and 22 live 502 module items, including each submission’s prerequisite, judgment, evidence, output and next use. The third checked the scoring, DOCX and registered-feedback pipelines and verified the existing voice profile against its local source record. Leslie’s controlling sprint sequence, the first-build comment ledger, the course handoff and the grading review governed the comparison. The [instructor map](https://cti-courses.instructure.com/courses/286/pages/instructor-source-to-course-map) preserves the detailed evidence and private staff link.

## Ownership and decisions

| Sprint | Author | Independent reviewer | What changed |
|---|---|---|---|
| 0 | Integration lead | 502 investigator | Reopen the three 501 documents, test Dojo preferences, arrange a kickoff and prepare to submit Word documents in later sprints. No assignment. |
| 1 | 501 investigator | Integration lead | Revisit the decision and compare two or three options using checked sources, constraints and baseline evidence. |
| 2 | Integration lead | 502 investigator | Separate two challenges and two measures, plan several checks and bring one rough version into real use. |
| 3 | 502 investigator | 501 investigator | Distinguish rehearsal from an observed occasion and retain what happened when someone actually used the first version. |
| 4 | 501 investigator | Integration lead | Compare the same outcome measure, check adoption and explain what the learner changed or retained. |
| 5 | 502 investigator | 501 investigator | Submit a written or recorded story, a captioned evidence index and the learner’s own reflection in one document. |

The media investigator produced three narrated demonstrations from the course owner’s saved voice, matched the final walkthrough interface, aligned WebVTT captions and included transcripts. All student-facing examples are fictional. The lead owned integration and grading. Seven pasted-text assignments and two unrestricted upload assignments became nine short walkthroughs attached to the same native IDs. Every learner assignment accepts one DOCX, and every check-in remains required with no course weight. Instructor scoring remains in the restricted team workflow. Numeric rating data was visible to a learner through an attached rubric. The five original rubrics were preserved separately. No change was made to course 180.

## Checks and fixes

The lead ran the repository schema, link and Python unit suites, plus the service-level tests. The repository suite ran 380 tests including one skip. All 10 feedback service tests passed. Live student tests exposed two teaching problems. The row-specific coach could conflate adoption and outcome or request evidence from rows it could not see. It could also ask for work a learner had already supplied. The final service guidance recognizes firsthand observation and three valid planned checks. The Word export was strengthened with actual paragraph styles, structured tables and active evidence links.

Workers exercised 25 actual AI replies across all 18 checkpoints, revised and reloaded every form, and imported every final DOCX into LibreOffice Writer. The lead used native Student View to submit each exported file and verify nine PDF rejections. Both statuses were posted on a weighted assignment and a zero-weight check-in. In Grades the student saw a cross or check. Submission Details displayed the mark in words and the written comment. No internal score or rubric data appeared. Original assignment and module IDs and the course’s unpublished state were read back from Canvas. All disposable grade and submission data was removed. Across the full final navigation test, the workers opened the home page and 22 module items at 1440 and 390 px and played all three narrated videos to the end with audible signal, captions and transcripts. The lead confirmed released bytes for 44 hosted files under the CIS 502 path. The link check covered 30 hosted pages, their assets, the restart brief and all native destinations. The [released course materials](https://github.com/profsathya/applying-ai-at-work/actions/runs/48396534673) and [hosting revision](https://github.com/profsathya/Common-Curriculum/commit/84c37db4e9f00e61737ffa3f477753ddaaf65f0f) identify the deployed versions.

The principal repository checks were `python canvas_sync/schema.py --all`, `python canvas_sync/link_audit.py --all`, `python -m unittest discover` and the course AI service test suite. These can be repeated without using any student records. The final Canvas traversal, grading privacy checks and media playback checks required authorized instructor and Test Student access.

## Repository guidance

The lead and workflow investigator used the existing walkthrough authoring contract, the builder instructions, the presentation rules and the review-record contract. The sprint workers compared the existing 501 authoring examples with the 502 source. The files below specify the versions used.

| File | Local revision or SHA-256 |
|---|---|
| `.agents/skills/create-canvas-walkthrough-assignments/SKILL.md` | `380c99712205951c5c826aa7f0ee4c45853c032b11cb0e23dbaf0fce7a857917` |
| `.agents/skills/reviewing-course-text/SKILL.md` | `6` |
| `.agents/skills/writing-to-teach/SKILL.md` | `5` |
| `.agents/skills/writing-assignments/SKILL.md` | `4` |
| `.agents/skills/reviewing-course-text/references/review-record.md` | `3db21621b6d48db06a73b9eb063b150c017797b3839e426ce916e53dc91b9b0e` |
| `AGENTS.md` | `2f38d6815c096a0b709e42dff63f0af94ebd5d8ba1df1a654df948fc4c56d088` |
| `README-BUILDER.md` | `cbf1e4c940ba7445345274034170a98b113458859eeaa8c3f17ba95dd5d84bec` |
| `docs/AUTHORING_PRESENTATION.md` | `572b5b0b9a385e6cbb026661b3302927e95fa1ea5bf1456db0d0bbeeec6721be` |
| `docs/LOCAL_VIDEOS.md` | `df3130f26ba03f44302273d45db8ae62dbf791cd14ab59fb1df429dfa3d9bca4` |

## Reviewed output fingerprints

Course source and media as released, plus associated serializer, feedback, test and maintenance changes.

| Path | SHA-256 |
|---|---|
| `canvas_sync/assets/walkthrough-docx.js` | `199aab73b8daf0510a545540e3c8e3a14199c88a349b50c1ec2f352354c72340` |
| `canvas_sync/push.py` | `33862171e7074ff623e53ff6a3f1c89927863f783882da949d612555dfa17af0` |
| `canvas_sync/walkthrough.py` | `37a5af4a1f30324f639ca0a64d60fef571809d6e0a0972ea4ae97b0709e25172` |
| `course2/README.md` | `b5befc6cd7d38891a1b10c52692dc5a4a71173df79a3fcc20757e353fabcf5eb` |
| `course2/homepage.yaml` | `87ac121b57cb37f0986b457e944a3c433426522f3644148469e231d6753dfd58` |
| `course2/manifests/production.json` | `02208edc19fa3648331f4a14c9d5be202448cfc2a28b361091d846d915ecf0f6` |
| `course2/progress.md` | `fbbe6c20b02b453fb0fd71ab733faad1e2025a470676c1b1bc3560f33d359cac` |
| `course2/sprints/sprint-0/assets/preferences.mp4` | `653f35e386cf590fe6bdc1b99182bde5af6121c3d43f50e610080bc014565ef5` |
| `course2/sprints/sprint-0/assets/preferences.vtt` | `c3dae123b956272dc83b92758ca4841e9550934ecf99c18a6ca07cdf260728a0` |
| `course2/sprints/sprint-0/assets/welcome.mp4` | `27f3042897ce1eea0739da841a5c2f7dde343980fb42838371f9e4eb63083467` |
| `course2/sprints/sprint-0/assets/welcome.vtt` | `05d123125c2ae97652d04fb010b2048ec703add86e5f19ed59c3d7a3bd4f7a92` |
| `course2/sprints/sprint-0/set-up-your-502-dojo.md` | `47b08bbc1a86f249e9ad986027a0be49099cb0a077d9e8cc66e0c199792ef9b2` |
| `course2/sprints/sprint-0/welcome-to-cis-502.md` | `401957f2e59d0c764f0ec243ca48e02185ab931c4c76eddcb3975e58716154fa` |
| `course2/sprints/sprint-1/compare-ways-to-close-the-gap.md` | `0bac8078d9e7fe664618683ac865cbbfd756c371fcf97ea3adad4a3c6ffd3a26` |
| `course2/sprints/sprint-1/options-and-direction.md` | `5d6e92096df676938be5ab3570db8d89e57c7d7fdf1048e1e09395ad4b793137` |
| `course2/sprints/sprint-1/return-to-your-problem.md` | `40ef33c929d45c0c6922ae0590864c5274c2e60dbeb9e4f9287d5849fe7c64cb` |
| `course2/sprints/sprint-1/where-im-starting.md` | `cc9e29cff79271bf173c6338b62bf9e58817ac0caabd7d6f672279daf0270466` |
| `course2/sprints/sprint-2/challenge-the-plan.md` | `20917f2b661ba19a24cf995de0e69aee3c4fd9efe03ff892d6e1753d34558532` |
| `course2/sprints/sprint-2/draft-solution-design.md` | `7536baa2aed9b68a1e5698ad48eeefb6d21628676901395886a39758b2ff7067` |
| `course2/sprints/sprint-2/first-draft-of-the-plan.md` | `913f9a7ec392c7d74d671afe44202a3dea0f10b274a673d3d2bacac6e9893b15` |
| `course2/sprints/sprint-2/plan-a-version-you-can-try.md` | `2d1383448ec99e0119ada53fee87cb6eb3c99724a9f7d6a789063c31411206a7` |
| `course2/sprints/sprint-3/follow-the-first-real-use.md` | `9b503fd075970f4ce5d1885af6ec99df5573d7143c7da4de8d8c961b3e6d088b` |
| `course2/sprints/sprint-3/get-ready-for-the-first-trial.md` | `e5cc9a276d08d432196bfa01926cb55d0b5dee4e47e6a478074ef063b1c829e0` |
| `course2/sprints/sprint-3/heres-my-first-version.md` | `c8bcde87639c8923fa26c4468919cd39347463f9b27fabd7d190de7d1d6f64bc` |
| `course2/sprints/sprint-3/own-your-progress-first-trial-update.md` | `17454f4729ed6293c660adb6df8326fffbcf2a64ff47bd1471028432b99d0948` |
| `course2/sprints/sprint-4/choose-the-next-change.md` | `3061dc675c693bef24d7cdb38558e1408a545795b7b94f890e07fccf5528f39c` |
| `course2/sprints/sprint-4/compare-the-trial-with-your-plan.md` | `3e54308c7d1e734954e7fd9980f29241186a3c6bee8c8c844a897e0369062c01` |
| `course2/sprints/sprint-4/revision-update.md` | `2ecb9585f170e482261225db7c38bc516bf20cf718b9dbaeafd480873952f49d` |
| `course2/sprints/sprint-4/what-i-changed-and-why.md` | `cf2b3c9250d5d5e2d4fa9460dfece8dbc9e359afa7deba756873cce4ae5a0aef` |
| `course2/sprints/sprint-5/assets/record-story.mp4` | `b3eb99a5c84240f8596e0c65668b2a047a7d67f2c7ce4be19a86253f9b1612e3` |
| `course2/sprints/sprint-5/assets/record-story.vtt` | `f481d573c107f63905109ddf604208f13fc08f9ba74d39b8a7b4d489df0ddd0e` |
| `course2/sprints/sprint-5/pick-the-story-evidence.md` | `0b302664e85a5a46eb8b004115e127f2bba35ca06f54bcef33afb092deb13bea` |
| `course2/sprints/sprint-5/share-your-story.md` | `95081cfb1d00847ba8488b53b85629b2c3ff5883d9261d92ef350fb79d0e86bb` |
| `course2/sprints/sprint-5/the-story-and-the-reflection.md` | `cd931dce89437a4803612632827b404ab90548f0cdbd8b0e637cf17943ccd83e` |
| `schema/frontmatter.schema.json` | `a2c45a0c36f2b86777f032909255e874eccfac5ae0fc762444e5cccc0cd30f19` |
| `services/course-ai/netlify/functions/walkthrough-guidance.json` | `e41587581afc610750a34c93a9d105ef10c72068f623e1fbcf37db82ee965864` |
| `tests/test_cis502_revision.py` | `b3f95f07a1a38b1d0d00fd08db375f4ad01d13e5ea074d92a7cb7468423bd57b` |
