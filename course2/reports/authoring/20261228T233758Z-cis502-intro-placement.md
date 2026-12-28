# CIS 502 · Preserve assignment settings when adding introductions

This mechanical revision supersedes the **placement and release notes** in [the first review](20261228T225651Z-cis502-sprint-3-5-introductions.md). The readings, routes and homepage wording are unchanged. Independent approval of the revised release is pending.

## What changed

The earlier candidate `af22f4b8` incremented 13 positions. The protected publisher includes position in the payload hash. In an offline control run that candidate sent seven assignment updates, including null due dates, point values, grading types and upload rules. The fixture had synthetic dates and settings. It establishes a write risk without demonstrating drift in Canvas.

The replacement uses `position: 1` for each introduction. A `module_header` describes the parent and has no module item. Both `source_sequences` and the publisher’s final order check exclude it. Existing learner items already start at 2. All 13 existing item files now match main exactly. Only the three new readings qualify for automatic content publication. No changes to shared code, course configuration, or the drift policy were needed.

## Builder verification

I tested the candidate with main `3ef4999dd061b98d6be099ba403c768226592b20` and a disposable copy of `canvas-state` at `87cf635da68204c505db9a0b953961155043e85b`. The homepage maintainer also checked the combined Sprint 1 and Sprints 3–5 order using `.agents/skills/maintain-homepage/SKILL.md` (SHA-256 `69667d75625fd82ece0872206d867b5e38ac9520a1ad858190114b8f972a65e7`).

- `python -m unittest -v tests.test_cis502_intro_release` covers learner order, prior slots and an offline first insertion. Both tests failed with the original placement and passed with the revised placement. They exercise the change selector, drift-enabled publisher and renderer with a mock client.
- The separate release simulation used the automatic diff selection and `publish_changed.py` with `--only-files`, the three selected `--file` arguments, `--require-state`, `--check-drift` and local hosted output. The network boundary returned simulated responses. No external writes occurred.
- With existing published modules and sparse item positions, the publisher created three pages and three module items. There were zero assignment requests. All 47 prior state entries and seven sets of synthetic assignment settings remained unchanged. Existing hosted activities changed only in their sequence labels.
- With the simulator appending new items, the fallback used 16 position-only module-item updates. It preserved all existing item IDs and relative order. A clean retry made no writes. A synthetic edit to one introduction triggered drift refusal with no writes.
- Schema checks, link audit (148 links, zero errors), compilation, offline renders and 413 browser-enabled unit tests passed. Twelve offline browser routes at 1280 and 390 px reached the expected first activities through the website and simulated Canvas wrappers. All six introduction screenshots matched the earlier review captures byte for byte.

These are local results. The sandbox’s live settings and module visibility were not inspected. As with any page creation, the existing publisher resolves the parent module by name and can create or publish a missing or hidden module. After authorized release, verify the three mappings, first position, view completion and Next in the sandbox. Short welcome videos remain deferred.

## Reviewed output hashes

| File | SHA-256 |
| --- | --- |
| `course2/sprints/sprint-3/introduction-try-the-first-version.md` | `e08738d0df661a972975d30b9a341349621157019a8f599781a96ba9baa30445` |
| `course2/sprints/sprint-4/introduction-change-the-solution-using-evidence.md` | `a318737323711265c048236912956f47ce64f5d4e1b0aa531b452c49a81ad71e` |
| `course2/sprints/sprint-5/introduction-tell-the-story-and-reflect.md` | `6274a5a9d67748c0224b9ad6fc3fdbdaa2aaff1662f149ef05ff93b5defc176e` |
| `tests/test_cis502_intro_release.py` | `de75c84d92da182d4786100918028d0b1a24244bc46c044906bbd34dcac960bd` |
| `course2/homepage.yaml` on the review branch | `17d14cd36388d3b9c664b8e4894c991b259fd7a4b09d7e306a986596cc4b9500` |
| `course2/homepage.yaml` with #357 included | `69ed7e69506b7af4b413960a5bb7ba1ba1f35766f0f59c2fb7287bc1f8cc296a` |
