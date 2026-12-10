# CTI Course AI

A standalone Netlify service owned by CTI. It does not deploy or modify the Canvas progress service.

- Project: `cti-course-ai`
- Site ID: `5fbb91f5-6f85-4ef7-9c47-de3b5608b7a5`
- Endpoint: `https://cti-course-ai.netlify.app/.netlify/functions/ai-proxy`
- Request: `{system?, messages, max_tokens?}`
- Response: `{content, usage}`

## Provider

Production uses a project-specific Anthropic API key stored as a secret, production-context Netlify Functions environment variable (`ANTHROPIC_API_KEY`). `ANTHROPIC_BASE_URL` is set to `https://api.anthropic.com`, so requests go directly to Anthropic and provider usage is billed to the key's Anthropic account. Both variables must be present; the service returns 503 without them. Netlify still hosts the function.

The default model is `claude-sonnet-4-5-20250929`. `COURSE_AI_MODEL` is a server-side override. Callers cannot choose models, enable tools, or turn on streaming. Do not add credentials to source or browser code.

`/.netlify/functions/brainstorm-your-list` is a separate, activity-scoped route pinned to `claude-sonnet-5`. It accepts only a section key, an editable category label, and participant response text. Its curriculum instructions and criteria are server-side; callers cannot provide system messages, change models, or enable tools. Participant text is treated as untrusted data. The general `ai-proxy` endpoint and its model default are unchanged.

`/.netlify/functions/walkthrough-feedback` is the shared route for new Canvas walk-through assignments. Register each reviewed artifact ID and every enabled task ID as a checkpoint in `netlify/functions/walkthrough-guidance.json` before publishing its hosted page. The TypeScript wrapper imports this registry, and Python schema validation checks coverage. Tables request feedback one response row at a time under their task ID; read-only tables have no feedback. The browser sends only `{activity, checkpoint, response}`. The service chooses the approved activity rule and criteria server-side and returns formative feedback, not a grade. Localhost previews show clearly labeled sample feedback without calling this service. A local registry entry must also be deployed before its checkpoint works live.

After deploying changed guidance, run `canvas_sync/walkthrough_feedback_check.py --artifact <path> --live --samples <synthetic-responses.json> --output <private-report.json>` from the repository root. The samples file maps every enabled task ID to a synthetic response string. This makes one actual provider call per task and records the responses and reviewed file hashes. Inspect the feedback for relevance, unsupported claims, answer-writing, and grading; HTTP success alone does not establish useful feedback. Also exercise a button on the hosted page to verify the browser route.

### Safeguards for activities that report other people

**Fields that ask about other people are never sent.** A table row or response task marked `reports_on_people: true` in its Markdown has no AI feedback button. The page shows a self-check list in its place (the shared list in `canvas_sync/walkthrough.py` plus any `self_check` lines), and the text still saves in the browser and goes into the Word document. The registry entry's `withheld` lists the same fields (`"*"` for a whole response, or row labels), and the service refuses them with a 422 before any provider call, so a page published before the change cannot send them either. `tests/test_cis502_feedback_alignment.py` fails if the page source and the registry disagree.

The name screen below is a second layer for the fields that stay open.

A registry entry can set `"safeguards": true` (all nine `cis502-*` entries do; CIS 501 entries are unchanged and their provider requests are byte-identical to before). For those activities the service:

- replaces likely personal or organization names, email addresses, phone numbers and @handles with `[name]` or `[contact]`, and links with `[link]`, **before** the response is sent to the provider (`netlify/lib/walkthrough-people.mts`). It appends a one-sentence note to the feedback saying how many details were replaced. The removed words are never logged, stored or returned;
- adds three rules to the system prompt: never repeat a name or another person's quoted words, never say a row's label is wrong (name the gap and ask one clarifying question instead), and never confirm that an occasion is new unless the response itself shows it.

`"people_checkpoints": [...]` lists the checkpoints where learners report what other people did or said. The screen is strict there: any capitalized word that is not ordinary vocabulary is removed, including the first word of a sentence. Elsewhere a capitalized word at the start of a sentence is removed only if it is a listed given name or is followed by a speech verb.

"Ordinary vocabulary" means the allowlists in the screen plus `netlify/lib/walkthrough-vocabulary.json`, the lowercase words that appear in at least two Markdown files of this repository. Rebuild it with `python services/course-ai/scripts/build-vocabulary.py`; nothing is downloaded.

The screen is a deterministic word check, not a guarantee. A name caught once is removed everywhere in that response. It still misses a lowercase name that is not in the given-name list, a name that is also an everyday word when no verb follows it (April, May, Grace as an object), names in scripts without capital letters, and, outside strict checkpoints, an unfamiliar name that opens a sentence without a speech verb. It also replaces some harmless capitalized words, more often on strict checkpoints. If a row must never carry a name to the provider under any wording, turn feedback off for that task (`feedback_enabled: false` with a `feedback_omission_reason`) instead of relying on the screen. `tests/fixtures/cis502-feedback-rows.json` holds the label and question text each CIS 502 row sends; `tests/test_cis502_feedback_alignment.py` keeps it current and `npm test` checks that the screen leaves it untouched.

### Check which feedback revision a deploy is running

Deploys are manual CLI uploads with no commit reference, so the Netlify deploy record cannot show which criteria are live. Every response from `walkthrough-feedback` now carries `X-Guidance-Revision`, a 12-character fingerprint of the criteria registry, the system rules, the model name and the name-screen word lists it was built with. At the release commit, run `npm run -s guidance-revision` and compare it with the header from the deployed service. This request reaches no provider and sends no participant text:

```sh
curl -s -o /dev/null -D - -X POST \
  -H 'Origin: https://profsathya.github.io' -H 'Content-Type: application/json' \
  -d '{"activity":"revision-check","checkpoint":"none","response":"x"}' \
  https://cti-course-ai.netlify.app/.netlify/functions/walkthrough-feedback | grep -i x-guidance-revision
```

Deploy from a clean tree at the release commit and pass `--message "$(git rev-parse HEAD)"` so the deploy record names the commit. Deploy the service **before** merging a pull request whose pages depend on new criteria (the merge publishes the pages), confirm the two values match, and confirm them again after the pages publish. To roll back, republish the previous production deploy from the Netlify deploy list; record its deploy ID before each release.

## Limits

Only configured browser origins are accepted (`AI_ALLOWED_ORIGINS`, comma-separated; defaults to the course GitHub Pages origin and this project's production origin). Origin checking is not authentication: scripts can spoof Origin. Netlify's function rate limit is 120 requests per minute per IP/domain, including preflights; a shared campus network shares this allowance. It is not a team-wide spending cap. Monitor provider usage in the Anthropic console and function usage in Netlify.

Text-only requests: 40 messages, 60,000 content characters, 80,000 serialized characters, and 2,500 output tokens maximum. Provider timeout: 45 seconds. Empty or truncated responses are reported as failures, never valid feedback. The function does not log prompts, responses, or provider secrets.

## Test and deploy

From this directory, with Node 22.18+:

```sh
npm test
netlify deploy --site 5fbb91f5-6f85-4ef7-9c47-de3b5608b7a5 --prod --dir public --functions netlify/functions --no-build
```

Deploy only this directory to this project. Never deploy it to `canvas-progress-lti`.

## Course connection

The course renderer already supports `ai_activity.default_ai_endpoint` in the production manifest. Set it to the endpoint above, then use the normal reviewed hosted-output publication workflow. Existing published activities keep their old endpoint until regenerated and published. This does not require changing assignment wording or submission types.

## References

- https://docs.netlify.com/build/ai-gateway/overview/
- https://docs.netlify.com/manage/security/secure-access-to-sites/rate-limiting/
