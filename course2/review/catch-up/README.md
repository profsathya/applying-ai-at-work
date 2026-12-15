# CIS 502 restart practice pages

These are the two earlier reading practices for CTI 286 module items 18112 and 18113. The two-week proposal lives in [its own review guide](../501-bridge/release-checklist.md) and does not replace these items in place. The course is unpublished; the old module and pages may be marked Published inside that shell. The older release procedure below is historical and not instructions to re-release these practices. This folder remains outside production discovery because the ordinary publisher cannot adopt unmapped Canvas records without risking duplicates.

The renderer uses the same reading template and iframe shell as the course. It writes local files only. To rebuild the two approved Pages files against the current 286 deployment-state snapshot, run from the repository root:

```sh
PYTHONPATH=. python course2/review/catch-up/render_hosted_practices.py ../review-output \
  --pages --base-url https://profsathya.github.io/Common-Curriculum/deanza \
  --state /path/to/canvas-state/course2/production.json
```

## Release order

1. Keep the two Markdown files here as the only source. Compare the two generated `deanza/course2/activities/` files to the SHA-256 entries in `review.json`. Only those two learner HTML files go into Common-Curriculum. Do not publish review metadata or Canvas shells to Pages.
2. Before enabling links in Sprint 0, confirm both public files return the new content. Check the `#restart-brief-template` and `#readiness` anchors, and open the next page from the first. These files work with the already hosted scheduling page. A previous version returning HTTP 200 is insufficient.
3. Release the ordinary CIS 502 sources through the existing course-only publisher. The start page and kickoff use sibling links to these readings, not links to hidden Canvas items. Check Home, Sprint 0 order and both routes in the unpublished course. Confirm the hosted practice hashes again after the regular build.
4. The two existing Canvas drafts are a separate adoption step. Before a separately authorized replacement, verify the course is still unpublished, use `verify_binding` with a course-scoped client, preserve both original bodies and match module item, page ID, title and current body. Use only the corresponding generated iframe body. Do not create duplicate pages, edit deployment state or change a publication flag as part of body replacement.
5. Only with approval for a module move, move **Build your restart brief** as one unit between Sprint 0 and Sprint 1. Verify the other six modules remain in the same relative order, and no item, visibility, completion or release setting changed. The regular sort orders items within a module, not modules. Direct links from Sprint 0 work without this move and without exposing the draft module.

If the practice release fails, leave existing navigation in place. To roll back after both releases, restore the ordinary course links before reverting either practice. For future edits rebuild from Markdown and repeat the two-file check. The brief stays private, with no extra grade or upload.
