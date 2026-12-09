# CIS 502 authoring and implementation review

## Scope and authority

This is the delivered CTI build of [CIS 502 — Designing Solutions with AI](https://cti-courses.instructure.com/courses/286), including the home page, onboarding and five two-week sprints. The editorial assessment is the agents’ own. The course owner authorized implementation and confirmed three assessment decisions. No separate approval of the finished wording or usability study with enrolled students was observed.

The starting evidence was the college Active Course Outline and original numbered labs, Leslie’s current tracker tab, its other four tabs and 25 comments, planning documents and 10 document comments, the December grading and handoff reviews, and course 180’s live embedded materials. One linked Google copy of the approved outline was inaccessible. The current [college outline](https://daweb2.deanza.edu/catalog/courses/outline.html?course=cisd502&y=2026-2027) and original partner-provided lab document were read independently. Original documents and discussions were read only. The [instructor source-to-course map](https://cti-courses.instructure.com/courses/286/pages/instructor-source-to-course-map) contains the detailed provenance and dispositions. Private planning material, staff scoring detail, transcripts and student work are omitted here.

The lead reviewed the renderer, the builder and presentation instructions, course 2 planning, source evidence returned by the three investigators, the assembled module sequence and final native configuration. The reference course was inspected without modification. Earlier plans in `course2/design/` and `briefs/course2.md` remain as historical context. New learner-facing content was written from the reconciled design. The course uses a fictional volunteer shift handoff to connect stakeholder requirements, first use, observation, revision and final narration.

## Authoring and review

| Sprint | Owner | Independent review | Evidence and follow-through |
|---|---|---|---|
| 0 | Lead | Tracker investigator | Use or reconstruct the 501 handoff, set up a private Dojo and prepare for kickoff. Nothing to submit. |
| 1 | Continuity investigator | Planning investigator | Compare a few feasible responses to the problem and explain the choice. |
| 2 | Tracker investigator | Lead | Challenge an actual draft, plan checks for 3–5 assumptions, test the riskiest with one rough version and distinguish use from outcome. |
| 3 | Planning investigator | Continuity investigator | Show a version someone actually used, what was observed and a useful next question. |
| 4 | Continuity investigator | Planning investigator | Reuse the measures, judge the assumption, and show the revised or deliberately retained version. |
| 5 | Tracker investigator | Continuity investigator | Turn in the evidence-backed story and original reflection as two required parts of one assignment. |

The lead owned the transitions and integration. The confirmed assessment decisions were learner-facing Complete/Incomplete with an internal 50-point rubric, instructor and stakeholder feedback without peer matching, and one rough version plus documented checks for the remaining assumptions. There are four required zero-point progress submissions. The approved requirement that all documentation deliverables meet the criteria informed the final course scheme. No numeric threshold was imposed on individual instructor judgments.

The reviews retained short adjacent responses, a continuous example, a text-entry route or Word download matched to the native hand-in, and privacy-preserving alternatives for evidence. Among the fixes were explicit real use by a sole user, a way to show the revised solution without sharing confidential material, and navigation that returns learners to their native Canvas module items. Two new walkthroughs now declare that they are standalone assignments, which avoids the legacy migration reserved for replacements. Native sidebar order, the course welcome button and the home heading at phone width were aligned to course 180. Calendar locks were omitted because this build follows relative sprint weeks.

## Observed validation

The automated source checks were `python canvas_sync/schema.py --all`, `python canvas_sync/link_audit.py --all` and `python -m unittest discover`. Schema validation passed. The link audit reported 200 artifacts and 76 internal links across the repository with zero errors. The unit suite ran 378 tests with one skip and no failures. These checks address structure and rendering behavior. They do not establish learning effectiveness.

The lead checked the live Canvas API against the final sources for all six ordered modules, publication states, completion requirements, submission methods, grading and rubric associations. Workers separately walked all 22 module items in real Canvas Student View, compared the home, instructional reading and walkthrough at 1440 and 390 pixels, activated the native Next links, opened seven text-entry and two upload forms, exercised all draft controls and downloads, played the three captioned videos and verified that the unpublished map was inaccessible to the test student. The lead also opened all 35 distinct CIS 502 destinations in the faculty map as an instructor. The final home-page button opened onboarding at the correct native module item, and the 502 home heading matched the 501 heading at both viewport sizes. A follow-up scoring test used only Canvas’s synthetic Test Student. Saving a partial rubric assessment left the assignment grade unset. Separate Incomplete and Complete marks were visible to the test learner while the numeric rubric scores stayed hidden. The synthetic student was reset after testing. All nine submission records had no attempt, grade, score or saved rubric assessment. No real learner work was submitted or graded. Canvas’s cross-origin clipboard restriction activates a manual-copy fallback with the full answer selected. No actual student account was enrolled or notified. The course remains unpublished.

## Repository guidance used

The lead used the course-build workflow, authoring contract, presentation reference and review-record guidance. The continuity investigator used inspect-canvas and build-sprint; the planning investigator used build-sprint. All three sprint authors used writing-learning-goals, writing-to-teach, writing-assignments and reviewing-course-text. The lead consulted maintain-homepage during the final landing-page review.

| Repository path | Local revision or SHA-256 |
|---|---|
| `.agents/skills/build-course/SKILL.md` | `16a667080afe7ef43522d2f41b5d7e1d2ea7f21b21082054e42133815dd38862` |
| `.agents/skills/build-sprint/SKILL.md` | `23858aed15a5b5f36dd188776a4429a5839607bf0af3e52ff2a2e2dbc8b42695` |
| `.agents/skills/inspect-canvas/SKILL.md` | `87abe2d3c73d3c7ee313d75574b5d74c6891e5cfff4f8edf02a9a652e9e45404` |
| `.agents/skills/writing-learning-goals/SKILL.md` | `2` |
| `.agents/skills/writing-to-teach/SKILL.md` | `5` |
| `.agents/skills/writing-assignments/SKILL.md` | `4` |
| `.agents/skills/reviewing-course-text/SKILL.md` | `6` |
| `.agents/skills/maintain-homepage/SKILL.md` | `69667d75625fd82ece0872206d867b5e38ac9520a1ad858190114b8f972a65e7` |
| `.agents/skills/reviewing-course-text/references/review-record.md` | `3db21621b6d48db06a73b9eb063b150c017797b3839e426ce916e53dc91b9b0e` |
| `docs/AUTHORING.md` | `cca09dec02d660db8ba107060aeb85a49461cf75f39c32b062bc24a1e4754af4` |
| `docs/AUTHORING_PRESENTATION.md` | `572b5b0b9a385e6cbb026661b3302927e95fa1ea5bf1456db0d0bbeeec6721be` |
| `AGENTS.md` | `2f38d6815c096a0b709e42dff63f0af94ebd5d8ba1df1a654df948fc4c56d088` |
| `README-BUILDER.md` | `cbf1e4c940ba7445345274034170a98b113458859eeaa8c3f17ba95dd5d84bec` |

## Reviewed output fingerprints

| Repository path | SHA-256 |
|---|---|
| `course2/README.md` | `58925532cfaccdbd63fbb2227cacd1cb4f2c822249a06c7b5ea0e99c157a9955` |
| `course2/homepage.yaml` | `87ac121b57cb37f0986b457e944a3c433426522f3644148469e231d6753dfd58` |
| `course2/manifests/production.json` | `02208edc19fa3648331f4a14c9d5be202448cfc2a28b361091d846d915ecf0f6` |
| `course2/sprints/sprint-0/assets/preferences.mp4` | `87c5a427e5e8a1994858e94e0a77925197e31a35206c9f45a81f8df3749cb2d1` |
| `course2/sprints/sprint-0/assets/preferences.vtt` | `ca7cb7fde3e6a8b052fd384ffd55e68e98a3e937944323782519d1b22aa57d59` |
| `course2/sprints/sprint-0/assets/restart-brief.txt` | `a4de016cbf6042554de458f6a8d2c50b48696d1d7e3e35d181e054f4e7aa5cb9` |
| `course2/sprints/sprint-0/assets/welcome.mp4` | `93fca7c19ce07eade60aef227b2308025c0120626d3f8e4a36e73c9ce35ee222` |
| `course2/sprints/sprint-0/assets/welcome.vtt` | `5cc9dd9a96e8a69eaa950877ddb676fc99b32662046d6dafb8d2005f4a65f171` |
| `course2/sprints/sprint-0/get-set-up.md` | `0c93b98e98a8d17b7f91dbff25262bc2c5f8263c0de67feb7479953f6cf524da` |
| `course2/sprints/sprint-0/prepare-for-your-kickoff.md` | `c2c0752b578cd90187ba3b5cef917d1cd1f871b1339223aed35a1478e540c117` |
| `course2/sprints/sprint-0/set-up-your-502-dojo.md` | `c53b25f824d82007e067d0cf6fd7191652258460d4de4c10aa83c707ae3333b4` |
| `course2/sprints/sprint-0/welcome-to-cis-502.md` | `7bd9cac2c2b63f91743cc5553598fe18bdc0fe8a4526712b3e63511cca9a967a` |
| `course2/sprints/sprint-1/choose-a-direction.md` | `d5261c73076a06276674e868ed2ce4a623734bd1ecbf008434012f173b18533b` |
| `course2/sprints/sprint-1/compare-ways-to-close-the-gap.md` | `6df962a4399e57357dcf718331bc13b3842f3a2b1a8fb03ea877c173d77609fe` |
| `course2/sprints/sprint-1/options-and-direction.md` | `761f92d2c56bdb8155cc802815adc9ce0cb3cddd68c20b62b902b65cd234df16` |
| `course2/sprints/sprint-1/return-to-your-problem.md` | `5c7c07ba15378aca8fce3db7e4cb4cd4e8ecf8b9d14539d6c881b46823be53a3` |
| `course2/sprints/sprint-1/where-im-starting.md` | `f1fc3d5088c59d85e23201742613b3f912175fd005f7140fe997784c94352b92` |
| `course2/sprints/sprint-2/challenge-the-plan.md` | `cdd71e33e647314b557c63cbb34b0c4a4db4bddc19445b5ee02ef3221b821ff4` |
| `course2/sprints/sprint-2/draft-solution-design.md` | `4429baa79e831bf548bf708c410e7b74c7c1892b00b96250ef7b6619588ab000` |
| `course2/sprints/sprint-2/first-draft-of-the-plan.md` | `e9b9251a7e3b8d341608741108fbfb1e05c133e8b043006b033767bbcea07da4` |
| `course2/sprints/sprint-2/plan-a-version-you-can-try.md` | `725c380862e3e2decde92c36b362bf3f9f9500ac08e4e51df84af7e4dd2d664b` |
| `course2/sprints/sprint-2/plan-and-challenge-the-first-version.md` | `844b4fef8792ada6405d0aee67491c5ff12ab2a6a80dedfc4cf85c75418b13fa` |
| `course2/sprints/sprint-3/follow-the-first-real-use.md` | `71db7b02a6fb637c806a8229baebb76a5a929f7170c504bc2bb123a994f84dd3` |
| `course2/sprints/sprint-3/get-ready-for-the-first-trial.md` | `1b224493cf98012303ddbe167d365956359d076b06f6c1e32d7b0f16b7386338` |
| `course2/sprints/sprint-3/heres-my-first-version.md` | `48de5f1a944fa426f94f03419f232f664be6f656c3cbc8986e396f5f9ed39efb` |
| `course2/sprints/sprint-3/own-your-progress-first-trial-update.md` | `1a14efa24da40035213e837fcf5d616b68e47bf9279e06a49b12f270792a334f` |
| `course2/sprints/sprint-3/try-the-first-version.md` | `380d781f3131f13f248a142d5cd121438bc862da55884be231b9b453b811b94d` |
| `course2/sprints/sprint-4/change-the-solution-using-evidence.md` | `86e5189390aef249cc8a1e33c056e473ad056ab35a8cfa055eeec45d2ead9e93` |
| `course2/sprints/sprint-4/choose-the-next-change.md` | `ffcc0c35663b1e38c66e37e80ee7d541ba0da7857ce0e6de60cd2b6590d0f479` |
| `course2/sprints/sprint-4/compare-the-trial-with-your-plan.md` | `af812501d8bca8e5d74db058317ef3de2d981a280eaf0a0631f6545497e44c7d` |
| `course2/sprints/sprint-4/revision-update.md` | `625ab59c500882bb4b422b7cdac24024bfaf20f6eca3312df877f59bb4e61249` |
| `course2/sprints/sprint-4/what-i-changed-and-why.md` | `4de9ad831d2e509a3075688fcc8ddc10c035d85dfb62891b7c709478bffe571f` |
| `course2/sprints/sprint-5/assets/record-story.mp4` | `660d3a90a1ed493c39772988e885182eb01b65a691574539d676fe25fc783798` |
| `course2/sprints/sprint-5/assets/record-story.vtt` | `fb99556bc8fa4fc1aa26263d4fe580ca9a129d9fae8503870ac1486bfa421148` |
| `course2/sprints/sprint-5/pick-the-story-evidence.md` | `39af206b0770897cf43fb8ace1c12651222a4a2b1f7ff27a4e38405cd90acc4d` |
| `course2/sprints/sprint-5/share-your-story.md` | `7ca06f436a1879f595d341edb33a2a2449970f2b6819bd59c9c903eccbe1fa83` |
| `course2/sprints/sprint-5/tell-the-story-and-reflect.md` | `092ec3a9cb5197384dcaf42fba2aea250b1fe70842c0d9e340d9dc3288d4019d` |
| `course2/sprints/sprint-5/the-story-and-the-reflection.md` | `89e59915a9508dd92b1a92238361862418421ccd3819490cb0fe5e6c9f3a80f1` |
