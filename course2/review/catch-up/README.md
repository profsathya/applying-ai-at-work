# CIS 502 restart practice pages

These two Markdown sources are for existing CTI 286 module items 18112 and 18113. The Canvas module and both Pages stay unpublished. This folder is deliberately outside production discovery: the ordinary publisher cannot adopt unmapped Canvas records and may create duplicates.

The renderer uses the same reading template and iframe shell as the course. It writes local files only. To rebuild the two approved Pages files against the current 286 deployment-state snapshot, run from the repository root:

```sh
PYTHONPATH=. python course2/review/catch-up/render_hosted_practices.py ../review-output \
  --pages --base-url https://profsathya.github.io/Common-Curriculum/deanza \
  --state /path/to/canvas-state/course2/production.json
```

Publish only the two generated `deanza/course2/activities/` HTML files. Each existing Canvas Page later receives its matching generated iframe body only after the CTI 286 module items and both existing Page IDs have been verified. Do not create pages or alter their publication flags, assignments or module settings. The participant work remains a private brief; no additional upload.
