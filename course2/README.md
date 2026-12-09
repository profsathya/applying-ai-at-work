# CIS 502 — Designing Solutions with AI

[Open the CTI Canvas course](https://cti-courses.instructure.com/courses/286). The course is built on six modules, beginning with onboarding before week 1. In weeks 1–10, learners choose a solution, design and challenge a first version, try it in use, revise it using evidence and tell the story of what happened.

## Maintaining this course

- `sprints/` contains the learner-facing Markdown and media. `homepage.yaml` defines the landing page and item order within each sprint on that page.
- `manifests/production.json` selects the CIS 502 Canvas shell and hosted path. Mutable deployment IDs are in `course2/production.json` on the repository’s `canvas-state` branch.
- The [instructor source-to-course map](https://cti-courses.instructure.com/courses/286/pages/instructor-source-to-course-map) records the controlling design, comment decisions, approval status, grading details and corresponding Canvas destinations. It is unpublished and kept outside the learner modules.
- `design/` and `briefs/course2.md` preserve earlier planning. Where they describe a different sequence or assessment, consult the instructor map before editing the live course.
- See [the builder guide](../README-BUILDER.md) and [authoring presentation](../docs/AUTHORING_PRESENTATION.md) for validation and deployment.
