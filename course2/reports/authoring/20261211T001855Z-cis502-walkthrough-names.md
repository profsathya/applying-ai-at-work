# CIS 502: Canvas Walkthrough names

**Scope:** naming-only revision of existing Canvas Walkthrough assignments in course 286. Editorial review by the authoring task; human approval of the resulting text is not recorded. Baseline main revision `f988a373344d13b913d16bb123e2cac0d64a4366`.

**Benchmark:** read-only inspection of course 180 Modules and CIS 501 source. Both practice and graded examples use the same suffix, such as “Brainstorm your list Canvas Walkthrough,” “First frames Canvas Walkthrough,” and “Integrated Problem Document Canvas Walkthrough.” Source retains the shorter name as the body heading, so CIS 502 now does the same. The rule is for actual Canvas Walkthroughs, not regular content pages. The four required, ungraded check-ins keep the “Own your progress ·” family distinction and their existing Home helper text. The native sprint labels, enrollment sections and assignment steps are not renamed.

**Edits:** add the suffix to the frontmatter titles of the nine walkthroughs, and use those exact labels in the nine teaching-page links that tell the learner which walkthrough to open. Keep short references in prose when discussing submitted work rather than identifying a navigation link. Also remove a duplicate “the bag” in the worked solo trial, noted in review. No other prose, assignments, rubrics, URLs, IDs, deadlines or placement changed. The current Home and sprint index labels already derive from artifact titles, so no curated configuration edit is needed.

**Review:** read `docs/AUTHORING.md` and the relevant `.agents/skills/maintain-homepage/SKILL.md` (SHA-256 `69667d75625fd82ece0872206d867b5e38ac9520a1ad858190114b8f972a65e7`), `.agents/skills/reviewing-course-text/SKILL.md` (local revision 6), and its `references/review-record.md` (SHA-256 `3db21621b6d48db06a73b9eb063b150c017797b3839e426ce916e53dc91b9b0e`). Independent reviewers checked the 501 pattern, potential module-name duplication and existing-ID update semantics. No substantive instruction or requirements changed.

**Verification:** all schema checks and the repository suite passed (392 run, 1 skipped); 200 artifacts and 88 links audited with zero errors. Hosted renders with identical state retained all paths and URLs; all 152 CIS 501 outputs were byte-identical. CIS 502 has the same 38 output paths, of which 26 changed (18 pages plus generated indexes and progress metadata). Browser checks from the candidate home at 320, 390 and 1280 px verified all nine names, nearby grading/check-in labels, existing Canvas target links, sprint listings and assignment headings. A no-network dry run confirmed each assignment uses its stored ID and only its name and iframe title change; pre-change assignment payload hashes matched deployment state. [Canvas updates the associated module-item title](https://github.com/instructure/canvas-lms/blob/master/lib/has_content_tags.rb) when the assignment title changes. A native browser check after release remains necessary to confirm the production app shows both renamed records under the same IDs. No native changes, submissions or live AI calls were made during review.

### Source fingerprints (SHA-256)

- `course2/sprints/sprint-1/compare-ways-to-close-the-gap.md`: `7df46a3f2aa3cbc53ce4906e90b8036cf738d5e593cfb31c2c083f692eef73cd`
- `course2/sprints/sprint-1/options-and-direction.md`: `3f4f91aa874cdf181477c4a0a0508191fd5561dee0ee8885d5739118dbde7e28`
- `course2/sprints/sprint-1/return-to-your-problem.md`: `de5328c1a539d63d6902b215abb69be773df650b930065a694df45f6b64ba1a3`
- `course2/sprints/sprint-1/where-im-starting.md`: `8ec4c4b82da1df181e50cb71bc7a8672451969b15fbf628e023a52766892bf71`
- `course2/sprints/sprint-2/challenge-the-plan.md`: `d62f50c9f6ac6b7d99575a862d241456c6d101c4dce1173624cb209a5295fb56`
- `course2/sprints/sprint-2/draft-solution-design.md`: `924d6063ae185b58b38e3aff27ad6f86038088d4978ee9412eb6ed724555c4dd`
- `course2/sprints/sprint-2/first-draft-of-the-plan.md`: `adf6cf20896317360359574d1efe3d29461e60a9b32cc06e2def8c03fb78e981`
- `course2/sprints/sprint-2/plan-a-version-you-can-try.md`: `06e7c9b4537e02c646a3b84e3158c6bd796b1c984e5f7c7ac8a20d2356d45d52`
- `course2/sprints/sprint-3/follow-the-first-real-use.md`: `2769fcd8344bd6541430b87d12202fe3f323f18164628fa3662c8f349b076b8a`
- `course2/sprints/sprint-3/get-ready-for-the-first-trial.md`: `80fa2e53c480233b582de74ed0d9c7c670d7b448fa5df710827ecda2a5bdc32d`
- `course2/sprints/sprint-3/heres-my-first-version.md`: `eb42339dd0c1a0ae15b0427672a3cd9ffe258c8fee66ca52896458c4c4bacc9e`
- `course2/sprints/sprint-3/own-your-progress-first-trial-update.md`: `d3e4cc6ca3445eaf715c2be76a7a59f95498b9fa227e97efbb7934432cf85751`
- `course2/sprints/sprint-4/choose-the-next-change.md`: `38c8abe543552b243739486fc1e4f0a54aec233a0e9ae44b4f43b21270fcd614`
- `course2/sprints/sprint-4/compare-the-trial-with-your-plan.md`: `02e32e95031166ac2c68b2df0a95ed4205da757c45fa6e11b0eaca29f3398e95`
- `course2/sprints/sprint-4/revision-update.md`: `2262c52649d47b17d86061d9b2723f5ba5567a5ee25c0cc21761c80565725844`
- `course2/sprints/sprint-4/what-i-changed-and-why.md`: `dac11c3b8c230222f67b8fa06a5c44db895cfc91536828e4953b32394fa0669e`
- `course2/sprints/sprint-5/share-your-story.md`: `0751ce9f5c994b8c00c42c7b15424bb258ebcffd5ae773c54a66fc8c62d1243e`
- `course2/sprints/sprint-5/the-story-and-the-reflection.md`: `2e3547fef6b05507a4d9c1bafb84c796080174c686c63e1435f5d93f2160a13f`
