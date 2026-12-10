import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHandler, feedbackRevision, isWithheld} from '../netlify/functions/walkthrough-feedback.mts';
import {WALKTHROUGH_GUIDANCE} from '../netlify/functions/walkthrough-guidance.mts';
import {redactPeople} from '../netlify/lib/walkthrough-people.mts';

// Every name and detail below is fictional.
const origin = 'https://profsathya.github.io';
const env = key => ({
  AI_ALLOWED_ORIGINS: origin, ANTHROPIC_API_KEY: 'test-only', ANTHROPIC_BASE_URL: 'https://provider.example',
}[key]);
const request = body => new Request('https://example.test', {
  method: 'POST', headers: {origin, 'content-type': 'application/json'}, body: JSON.stringify(body),
});
/** Runs one request and returns everything that left the service for the provider. */
async function capture(body, guidance = WALKTHROUGH_GUIDANCE, modelText = 'What did the lead do next?') {
  const sent = [];
  const handler = createHandler(env, async (url, options) => {
    sent.push({url, headers: options.headers, body: options.body});
    return Response.json({content: [{type: 'text', text: modelText}]});
  }, guidance);
  const result = await handler(request(body));
  return {sent, status: result.status, headers: result.headers, json: await result.json()};
}
const row = (label, question, answer, column = 'Your update') =>
  `Field: ${label}\n${question}\n${column}: ${answer}`;

const NAMED = 'On Thursday, week 7, Jordan Alvarez told me, "Sam never opens the binder, ask Priyanka." ' +
  'Email jordan.alvarez@example.org or call 555-201-8890. Dr. Okafor agreed.';
const SECRETS = ['Jordan', 'Alvarez', 'Sam', 'Priyanka', 'Okafor', 'example.org', '555-201-8890'];
async function quietly(run) {
  const calls = [], original = {};
  for (const level of ['log', 'info', 'warn', 'error', 'debug']) {
    original[level] = console[level];
    console[level] = (...args) => calls.push(args.join(' '));
  }
  try { return {outcome: await run(), calls}; } finally { Object.assign(console, original); }
}

test('fields that ask about other people are refused before any provider call, log or echo', async () => {
  // These are the exact requests an older published page would still send for these fields.
  const requests = [
    ['cis502-revision-update', 'update', row('What happened', 'What did someone do, or what stopped the trial?', NAMED)],
    ['cis502-heres-my-first-version', 'first-use', row('What they did or said', 'A labeled paraphrase with no names.', NAMED, 'Your evidence')],
    ['cis502-heres-my-first-version', 'first-use', row('Who used it', 'Which role used the version?', NAMED, 'Your evidence')],
    ['cis502-heres-my-first-version', 'first-use', row('Assumption signal', 'What did you see?', NAMED, 'Your evidence')],
    ['cis502-own-your-progress-first-trial-update', 'trial-update', row('What someone did or said', 'A labeled paraphrase.', NAMED)],
    ['cis502-own-your-progress-first-trial-update', 'trial-update', row('What you tried', 'With whom, and where?', NAMED)],
    ['cis502-where-im-starting', 'starting-point', row('What you found or what blocked you', 'What did you see, hear or read?', NAMED, 'Your answer').replace('Field:', 'Question:')],
    ['cis502-draft-solution-design', 'tests', row('Rough test and what happened', 'What did someone actually do?', NAMED, 'Your evidence or plan')],
    ['cis502-what-i-changed-and-why', 'signals', 'Signal: Riskiest assumption\nDid people use the version the way you expected?\nYour Sprint 2 prediction, copied: x\nWhat you observed: ' + NAMED + '\nHeld, failed or unclear: held'],
    ['cis502-what-i-changed-and-why', 'trial', NAMED],
    ['cis502-draft-solution-design', 'challenge', NAMED],
    ['cis502-the-story-and-the-reflection', 'story', NAMED],
    ['cis502-the-story-and-the-reflection', 'reflection', NAMED],
  ];
  for (const [activity, checkpoint, response] of requests) {
    const {outcome, calls} = await quietly(() => capture({activity, checkpoint, response}));
    assert.equal(outcome.status, 422, `${activity} ${checkpoint}`);
    assert.equal(outcome.sent.length, 0, `${activity} ${checkpoint} reached the provider`);
    assert.match(outcome.json.error, /asks about other people\. Nothing was sent to the AI service/);
    for (const secret of SECRETS) assert.ok(!JSON.stringify(outcome.json).includes(secret), `${secret} echoed`);
    assert.deepEqual(calls, [], 'the service wrote to the console');
  }
});

test('the same name on a field that stays open is screened before the provider call', async () => {
  const {outcome, calls} = await quietly(() => capture({activity: 'cis502-revision-update', checkpoint: 'update',
    response: row('What it suggests', 'What does this mean for your riskiest assumption?', NAMED)}));
  assert.equal(outcome.status, 200);
  assert.equal(outcome.sent.length, 1);
  const everythingSent = JSON.stringify(outcome.sent);
  for (const secret of SECRETS) {
    assert.ok(!everythingSent.includes(secret), `${secret} was sent to the provider`);
    assert.ok(!JSON.stringify(outcome.json).includes(secret), `${secret} was echoed`);
  }
  assert.deepEqual(calls, []);
  const prompt = JSON.parse(outcome.sent[0].body).messages[0].content;
  assert.match(prompt, /\[name\] \[name\] told me, "\[name\] never opens the binder, ask \[name\]\."/);
  assert.match(prompt, /Thursday, week 7/);
  assert.match(outcome.json.content, /^What did the lead do next\?\n\nNote: before this went to the AI model, 7 capitalized words or details/);
});

test('an anonymized answer on an open field is forwarded unchanged and gets plain feedback', async () => {
  const response = row('Date and occasion', 'Which real use are you reporting?',
    'Thursday, week 7. One evening shift used the card on the binder cover, after I submitted my first version.');
  const outcome = await capture({activity: 'cis502-revision-update', checkpoint: 'update', response});
  const prompt = JSON.parse(outcome.sent[0].body).messages[0].content;
  assert.ok(prompt.includes(response));
  assert.ok(!prompt.includes('[name]'));
  assert.deepEqual(outcome.json, {content: 'What did the lead do next?'});
});

test('regression: citing the Sprint 3 use honestly in Sprint 4 is accepted, not counted as a second trial', async () => {
  const honest = 'My most recent real use is still the two week-5 shifts I reported in Here\u2019s my first version. ' +
    'One of two incoming leads read the card inside the binder before asking. Because of that, I moved the card to the binder cover. ' +
    'That move has not been used on a real shift yet, so it is proposed; the next shift that can use it is Thursday of week 8.';
  const claimedNew = 'This is my new use since Sprint 3: the two week-5 shifts with the card inside the binder, where one of two leads read it first. ' +
    'I kept the card inside the binder.';
  const criteria = WALKTHROUGH_GUIDANCE['cis502-what-i-changed-and-why'].checkpoints.decision;
  assert.match(criteria, /Evidence from the use already reported in Here's my first version is valid evidence/);
  assert.match(criteria, /never ask for a second use, never count it as a new use and do not raise whether it is new/);
  assert.match(criteria, /Only if the response presents that same earlier event as a new use/);
  for (const response of [honest, claimedNew]) {
    const outcome = await capture({activity: 'cis502-what-i-changed-and-why', checkpoint: 'decision', response});
    assert.equal(outcome.status, 200);
    const sent = JSON.parse(outcome.sent[0].body);
    assert.ok(sent.messages[0].content.includes(response), 'evidence reaches the reviewer unchanged');
    assert.match(sent.messages[0].content, /CHECKPOINT CRITERIA: Connect the learner's change/);
  }
  // The same honest citation on the revision update's occasion row reaches the timing rules, which accept it first.
  const update = WALKTHROUGH_GUIDANCE['cis502-revision-update'].checkpoints.update;
  assert.ok(update.indexOf('(1) If the learner says the occasion is the earlier one') < update.indexOf('(3) If the learner presents the occasion as new'));
});

test('the service source never writes participant text to a log', () => {
  for (const file of ['functions/walkthrough-feedback.mts', 'lib/walkthrough-people.mts', 'functions/walkthrough-guidance.mts']) {
    const source = readFileSync(new URL('../netlify/' + file, import.meta.url), 'utf8');
    assert.doesNotMatch(source, /console\.|process\.stdout|process\.stderr/, file);
  }
});

test('redaction catches the common shapes of a name and leaves course wording alone', () => {
  const hit = (text, expected) => assert.equal(redactPeople(text).text, expected);
  hit('I asked Dana to try it.', 'I asked [name] to try it.');
  hit('Dana said it was buried.', '[name] said it was buried.');
  hit('Quillon said it was buried.', '[name] said it was buried.');            // unlisted name + speech verb
  hit('then jordan said no', 'then [name] said no');
  hit('The lead used Dana’s card.', 'The lead used [name]’s card.');
  hit('Message @dana.r about it', 'Message [name] about it');
  hit('I work at Brightwell Foods.', 'I work at [name] [name].');
  hit('See https://example.org/staff/dana-r for the tally.', 'See [link] for the tally.');
  const keep = text => assert.deepEqual(redactPeople(text), {text, count: 0});
  keep('Monday, week 7. No shift has used the card since Here’s my first version. The next shift is Thursday.');
  keep('Leads said the card was buried. Nobody read it. Then asked again.');
  keep('We track it in Google Sheets and Slack, per Sprint 3 and Draft solution design, Step 3.');
  keep('Option 1: Card in the binder. Option 2: Spoken handoff at shift change.');
  keep('The Manager and the Director asked for a Checklist.');
  keep('Will the card work? Mark each row. Frank feedback helps. May I ask?');
});

test('a name caught once is removed everywhere, with the rest of the name', () => {
  const text = 'The night lead, Zanele, read the card. Zanele liked it. "Ikaika never opens the binder," she told me. ' +
    'Quillon Mbeki agreed. Later ZANELE and zanele both signed.';
  assert.equal(redactPeople(text, {strict: true}).text,
    'The night lead, [name], read the card. [name] liked it. "[name] never opens the binder," she told me. ' +
    '[name] [name] agreed. Later [name] and [name] both signed.');
  // Without strict mode the mid-sentence catch still clears every later use of the same name.
  assert.match(redactPeople(text).text, /^The night lead, \[name\], read the card\. \[name\] liked it\./);
  assert.match(redactPeople(text).text, /\[name\] \[name\] agreed\. Later \[name\] and \[name\] both signed\./);
});

test('strict checkpoints remove an unfamiliar name that opens the answer or a sentence', () => {
  const strict = text => redactPeople(text, {strict: true}).text;
  assert.equal(strict('Your update: Quillon read the card before asking.'), 'Your update: [name] read the card before asking.');
  assert.equal(strict('Nkemdirim skipped the checklist on Thursday, week 7.'), '[name] skipped the checklist on Thursday, week 7.');
  assert.equal(strict('José read it. Renée forgot. Олександр left.'), '[name] read it. [name] forgot. [name] left.');
  assert.equal(strict('JORDAN ALVAREZ read it first. mr okafor signed off.'), '[name] [name] read it first. mr [name] signed off.');
  assert.equal(strict('- Quillon\n- Ikaika'), '- [name]\n- [name]');
  // Ordinary sentences are left alone.
  for (const text of ['However, nobody read the card. Yesterday two leads asked first. Reading it took a minute.',
    'Thursday, week 7: one of two incoming leads read the card before asking. Paraphrase, the other lead: the card was buried in the binder, so she asked first.',
    'I hung the card by the door. We meet on Fridays. The Emergency Room team uses a Morning check-in.']) {
    assert.deepEqual(redactPeople(text, {strict: true}), {text, count: 0});
  }
  for (const [activity, entry] of Object.entries(WALKTHROUGH_GUIDANCE)) {
    for (const checkpoint of entry.people_checkpoints || []) assert.ok(entry.safeguards && entry.checkpoints[checkpoint], activity);
  }
  assert.deepEqual(WALKTHROUGH_GUIDANCE['cis502-revision-update'].people_checkpoints, ['update']);
  assert.ok(WALKTHROUGH_GUIDANCE['cis502-what-i-changed-and-why'].people_checkpoints.includes('decision'));
});

test('known limits of the name screen stay visible', () => {
  // Outside strict checkpoints, an unfamiliar name that opens a sentence without a speech verb is not caught.
  assert.equal(redactPeople('Quillon never opens the binder.').count, 0);
  // Not caught anywhere: lowercase unlisted names, months used as names, and scripts without capital letters.
  assert.equal(redactPeople('my coworker quillon said it was buried', {strict: true}).count, 0);
  assert.equal(redactPeople('May opened the binder.', {strict: true}).count, 1);   // caught only because a verb follows
  assert.equal(redactPeople('I gave it to May.', {strict: true}).count, 0);
  assert.equal(redactPeople('王芳 asked first.', {strict: true}).count, 0);
});

test('a failure inside the screen fails closed without calling the provider', async () => {
  const guidance = {guarded: {title: 'G', rule: 'R', safeguards: true, people_checkpoints: {includes() { throw new Error('x'); }},
    checkpoints: {one: 'C'}}};
  const outcome = await capture({activity: 'guarded', checkpoint: 'one', response: 'I asked Dana.'}, guidance);
  assert.equal(outcome.status, 503);
  assert.equal(outcome.sent.length, 0);
  assert.ok(!JSON.stringify(outcome.json).includes('Dana'));
});

test('only activities that opt in are screened and get the stricter rules', async () => {
  const guidance = {
    plain: {title: 'Plain', rule: 'Review.', checkpoints: {one: 'Criteria.'}},
    guarded: {title: 'Guarded', rule: 'Review.', safeguards: true, checkpoints: {one: 'Criteria.'}},
  };
  const plain = await capture({activity: 'plain', checkpoint: 'one', response: 'I asked Dana.'}, guidance);
  const guarded = await capture({activity: 'guarded', checkpoint: 'one', response: 'I asked Dana.'}, guidance);
  const body = outcome => JSON.parse(outcome.sent[0].body);
  assert.match(body(plain).messages[0].content, /I asked Dana\./);
  assert.doesNotMatch(body(plain).system, /label is wrong|\[name\]/);
  assert.match(body(guarded).messages[0].content, /I asked \[name\]\./);
  for (const rule of [/Never repeat a personal name/, /Never say that a row's label is wrong/,
    /never confirm that it is unless the response itself gives a week, date or sequence/,
    /Where the criteria do not ask about newness, do not raise it/, /ask one clarifying question/]) {
    assert.match(body(guarded).system, rule);
  }
  assert.ok(body(guarded).system.startsWith(body(plain).system));
});

test('all nine CIS 502 activities opt in and CIS 501 activities are unchanged', () => {
  const ids = Object.keys(WALKTHROUGH_GUIDANCE);
  const guarded = ids.filter(id => WALKTHROUGH_GUIDANCE[id].safeguards === true);
  assert.equal(guarded.length, 9);
  assert.ok(guarded.every(id => id.startsWith('cis502-')));
  assert.ok(ids.filter(id => !id.startsWith('cis502-')).every(id => !('safeguards' in WALKTHROUGH_GUIDANCE[id])));
});

test('every reply carries the guidance revision so a deploy can be checked', async () => {
  const revision = feedbackRevision();
  assert.match(revision, /^[0-9a-f]{12}$/);
  const ok = await capture({activity: 'cis502-revision-update', checkpoint: 'update', response: 'x'});
  assert.equal(ok.headers.get('x-guidance-revision'), revision);
  assert.match(ok.headers.get('access-control-expose-headers'), /X-Guidance-Revision/);
  const missing = await capture({activity: 'nope', checkpoint: 'nope', response: 'x'});
  assert.equal(missing.status, 404);
  assert.equal(missing.sent.length, 0);                 // the check costs no provider call
  assert.equal(missing.headers.get('x-guidance-revision'), revision);
  const edited = structuredClone(WALKTHROUGH_GUIDANCE);
  edited['cis502-revision-update'].checkpoints.update += ' ';
  assert.notEqual(feedbackRevision(edited), revision);
});

test('criteria for the four flagged walkthroughs carry the paired-case rules', () => {
  const at = (activity, checkpoint) => WALKTHROUGH_GUIDANCE[activity].checkpoints[checkpoint];
  assert.match(at('cis502-options-and-direction', 'options'), /sent by email in one option and by chat in another[^.]*is one option, not two/);
  assert.match(at('cis502-options-and-direction', 'options'), /treat them as different[^.]*do not invent a similarity/);
  assert.match(at('cis502-options-and-direction', 'options'), /On the How it would work row only/);
  assert.match(at('cis502-first-draft-of-the-plan', 'signals'), /accept an answer that fits its row/);
  assert.match(at('cis502-first-draft-of-the-plan', 'signals'), /Your prediction:/);
  for (const [activity, checkpoint] of [['cis502-revision-update', 'update']]) {
    assert.match(at(activity, checkpoint), /week 5 or 6 occasion without saying it came after the submission[^.]*do not call it new/);
    assert.match(at(activity, checkpoint), /you cannot tell: say so and ask which it was instead of assuming/);
    assert.match(at(activity, checkpoint), /week 7 or week 8\), treat it as new and do not ask for dates as well/);
    assert.match(at(activity, checkpoint), /ask one question only/);
  }
  for (const [activity, checkpoint] of [['cis502-what-i-changed-and-why', 'trial'], ['cis502-draft-solution-design', 'challenge'],
    ['cis502-the-story-and-the-reflection', 'story'], ['cis502-the-story-and-the-reflection', 'reflection']]) {
    assert.ok(!(checkpoint in WALKTHROUGH_GUIDANCE[activity].checkpoints), `${activity} ${checkpoint} still has criteria`);
    assert.deepEqual(WALKTHROUGH_GUIDANCE[activity].withheld[checkpoint], ['*']);
  }
  assert.match(at('cis502-what-i-changed-and-why', 'signals'), /copied, not rewritten after the result/);
  assert.match(at('cis502-what-i-changed-and-why', 'signals'), /'none recorded', accept that/);
});

test('the name screen leaves every CIS 502 row label and question untouched', () => {
  const rows = JSON.parse(readFileSync(new URL('./fixtures/cis502-feedback-rows.json', import.meta.url), 'utf8'));
  assert.ok(rows.length > 30);
  for (const row of rows) {
    const entry = WALKTHROUGH_GUIDANCE[row.activity];
    assert.equal(isWithheld(entry.withheld, row.checkpoint, row.request), row.withheld, `withheld ${row.activity} ${row.row}`);
    if (!row.withheld) assert.ok(entry.checkpoints[row.checkpoint], `${row.activity} ${row.checkpoint}`);
    assert.deepEqual(redactPeople(row.request), {text: row.request, count: 0}, `${row.activity} ${row.row}`);
    assert.deepEqual(redactPeople(row.request, {strict: true}), {text: row.request, count: 0}, `strict ${row.activity} ${row.row}`);
  }
});
