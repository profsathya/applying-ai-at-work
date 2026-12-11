/** Replaces likely personal names and contact details before a response leaves this service.
 *
 * This is a deterministic word screen, not a guarantee: see the limits in services/course-ai/README.md.
 * It never logs, stores or returns the words it removes.
 */
import {createHash} from 'node:crypto';
import vocabulary from './walkthrough-vocabulary.json' with {type: 'json'};

export const NAME_PLACEHOLDER = '[name]';
export const CONTACT_PLACEHOLDER = '[contact]';
export const LINK_PLACEHOLDER = '[link]';

const words = (text: string) => new Set(text.trim().split(/\s+/));

// Ordinary lowercase words from this repository's own course text (scripts/build-vocabulary.py).
const VOCABULARY = new Set<string>(vocabulary);

// Capitalized words that are ordinary in course writing and are never treated as names.
const NOT_NAMES = words(`
  i i'm i'll i've i'd a an the it he she they we you my our your their his her this that these those
  yes no ok okay if when where what which who why how then and but or so because after before
  monday tuesday wednesday thursday friday saturday sunday mon tue tues wed thu thur thurs fri sat sun
  january february march april may june july august september october november december
  jan feb mar apr jun jul aug sep sept oct nov dec spring summer fall autumn winter
  thanksgiving christmas hanukkah ramadan eid easter diwali halloween
  sprint sprints week weeks step steps option options part section sections row rows field date day shift
  version baseline prediction integrated problem document stakeholder map learning updated frame name gap
  conversation results instructions modules file upload custom
  draft solution design direction readiness report restart brief dojo canvas inbox word docx pdf
  here own progress first second third trial update revision story reflection starting plan
  complete incomplete new attempt start assignment submit submission details grades
  paraphrase paraphrased proposed predicted observed verdict question outcome assumption riskiest
  signal held failed unclear kept changed unchanged none recorded copied sign limit
  requirement choice piece item link note caption record
  ai cis english spanish french mandarin cantonese vietnamese tagalog american
  google docs sheets slides drive gmail calendar forms meet excel outlook teams microsoft office
  powerpoint onenote onedrive sharepoint slack zoom trello notion asana jira airtable canva dropbox
  whatsapp messenger signal discord facebook instagram linkedin youtube tiktok apple android windows
  mac chrome safari firefox claude chatgpt copilot gemini zapier salesforce quickbooks square venmo
  wi-fi bluetooth internet web
  mr mrs ms mx dr prof professor coach pastor officer
  mondays tuesdays wednesdays thursdays fridays saturdays sundays
  portuguese arabic chinese japanese korean hindi german italian russian polish somali swahili
  african asian european latino latina hispanic mexican canadian british indian
  christian catholic muslim jewish hindu buddhist
  covid post-it kanban epic workday text chat emergency human resources black
`);

// Roles, everyday nouns and sentence openers. Allowed when capitalized anywhere.
const ROLES_AND_NOUNS = words(`
  mine ours theirs someone somebody nobody everyone everybody anyone anybody one two three both each another other others
  neither either all some most many few people person user users lead leads manager managers supervisor
  supervisors volunteer volunteers customer customers client clients member members staff team teammate
  teammates coworker coworkers colleague colleagues instructor instructors teacher teachers reviewer
  reviewers stakeholder stakeholders owner owners nurse nurses driver drivers cashier cashiers parent
  parents employee employees boss director coordinator host hosts guest guests tester testers reader
  readers sender senders partner partners friend friends neighbor neighbors family mom dad
  card cards binder checklist form tracker template message messages email emails meeting meetings
  schedule queue request requests ticket tickets log sheet list board handoff handoffs department
  office store clinic school church pantry warehouse kitchen front desk operations sales marketing
  finance hr it support service program project routine agreement reminder reminders
  later also just never once still not had has have was were got only now today yesterday tomorrow
  finally next afterward afterwards instead again already since during until while although
`);

// Given names that are not everyday words: treated as names wherever they appear capitalized,
// and in lowercase when longer than three letters.
const GIVEN_NAMES = words(`
  aaliyah aaron abby abdul abigail adam adrian adriana ahmed aidan aisha alan albert alejandro alex
  alexa alexander alexandra alexis ali alice alicia alisha allison alyssa amanda amber amelia amir amy
  ana andre andrea andres andrew angel angela angelica anita ann anna anne anthony antonio ariana
  ashley ashok austin ava barbara beatriz ben benjamin beth bethany betty bianca brandon brenda brian
  brianna brittany bruce bryan caleb cameron carl carla carlos carmen carol caroline carolyn catherine
  cathy cedric charles charlie charlotte chen cheryl chloe chris christian christina christine
  christopher cindy claire claudia cody colin connor courtney craig cristina crystal cynthia daisy
  dana daniel daniela danielle darius darnell david deborah debra deepak denise dennis derek deshawn
  destiny diana diane diego dmitri dominic donald donna dorothy douglas dylan eddie edgar eduardo
  edward elaine elena eli elijah elizabeth ella ellen emily emma emmanuel eric erica erik erin ethan
  eva evan evelyn fatima felipe fernando fiona francisco frank gabriel gabriela gary george gina
  gloria gonzalo greg gregory hannah harold hassan heather hector helen henry hiro ian ibrahim
  imani isaac isabel isabella ivan jack jackie jacob jacqueline jada jake jamal james jamie jane janet
  janice jasmine jason javier jay jean jeff jeffrey jenna jennifer jenny jeremy jerry jesse jessica
  jesus jill jim jimmy jin joan joanna joe joel john johnny jon jonathan jordan jorge jose joseph
  josh joshua juan judy julia julian julie justin kai kareem karen karina kate katherine kathleen
  kathy katie kayla keisha keith kelly ken kenneth kevin khalid kim kimberly kofi krishna kristen
  kyle lakshmi latoya laura lauren lea leah lee lena leo leon leslie liam lin linda lindsay lisa liz
  logan lopez lori louis lucas lucia lucy luis luke lydia madison malik manuel marcus margaret maria
  mariana marie mario marisol martha martin mary mateo matt matthew megan mei melanie melissa michael
  michelle miguel mike min mohammed molly monica nadia nancy naomi natalie natasha nathan neil
  nicholas nick nicole nina noah noor olivia omar oscar pablo pamela patricia patrick paul paula pedro
  peter phil philip priya rachel rafael rahul raj ramon raymond rebecca ricardo richard rick rita
  rob robert roberto robin rodrigo roger ronald rosa roy ruben ruth ryan sabrina sam samantha samuel
  sandra sanjay sara sarah scott sean sergio seth shanice shannon sharon shawn sheila shirley simon
  sofia sophia stacy stephanie stephen steve steven sunita susan sylvia tamara tanya tara teresa
  terrence terry theresa thomas tiffany tim timothy tina todd tom tony tracy travis trevor tyler
  valerie vanessa veronica vicky victor victoria vincent vivian walter wei wendy william xavier
  yolanda yusuf zach zachary zoe
  beverly lily fred ming tasha chidi bongani thandiwe nkechi priyanka nia kwame amara
`);

// Given names that are also everyday words. Treated as names when capitalized in mid-sentence,
// or at the start of a sentence when a speech or action verb follows.
const EVERYDAY_NAMES = words(`
  will mark grace rose hope joy faith frank jack bill bob sue pat don rob art dawn chase hunter mason
  carter parker taylor dean drew grant guy miles reed wade lane page iris ivy jade pearl ruby violet
  olive holly heather amber crystal daisy jasmine robin angel destiny victor jean terry roger nick rick
  josh carol earl penny sandy min hung sharon summer june april may august
`);

// Everyday sentence openers the course text happens not to use in lowercase.
const COMMON_OPENERS = words(`
  however unfortunately fortunately yesterday tonight eventually meanwhile overall basically surprisingly
  luckily sadly honestly initially originally previously recently usually typically generally normally
  sometimes often occasionally rarely apparently obviously clearly hopefully thankfully personally actually
  additionally furthermore moreover therefore thus hence otherwise nevertheless nonetheless besides anyway
  though although whereas unless whenever wherever whoever whatever whichever everything anything nothing
  something everywhere anywhere somewhere nowhere everybody morning afternoon evening noon midnight earlier
  soon lately early late twice maybe perhaps probably possibly definitely certainly surely indeed
  essentially ultimately immediately suddenly gradually slowly quickly simply mostly mainly partly nearly
  almost roughly approximately exactly about around across after against along among before behind below
  beside between beyond despite down except for from inside into like near off onto out outside over past
  per plus than through throughout toward towards under unlike upon with within without according
  regarding given considering assuming based compared following including depending looking going getting
  having being doing making taking using trying working talking asking telling seeing knowing thinking
  feeling giving finding keeping putting moving running starting stopping changing adding removing testing
  checking counting reading writing sending waiting reconciling scheduling training covering closing opening
  couldn't wouldn't shouldn't didn't doesn't don't isn't aren't wasn't weren't hasn't haven't hadn't can't
  won't there's that's it's here's what's who's let's i'd we'd they'd we're they're you're we've they've
  four five six seven eight nine ten eleven twelve several half last next every any more less fewer
  management leadership traffic attendance turnover inventory payroll shipping delivery deliveries
  speaking huddle county pharmacy chaplain receiving pallets invoices orders customers patients residents
`);

for (const word of EVERYDAY_NAMES) GIVEN_NAMES.delete(word);

const TITLES = words('mr mrs ms mx dr prof professor coach pastor officer');

const SPEECH_VERBS = words(`
  said says told asked asks replied replies wrote texted emailed messaged mentioned complained answered
`);
const ACTION_VERBS = words(`
  read reads opened opens used uses tried forgot ignored missed skipped found looked checked noticed
  thought felt wanted needed agreed refused laughed paused liked left did didn't never always also
`);

const TOKEN = /\p{L}[\p{L}\p{M}'’-]*/gu;
const URL = /\b(?:https?:\/\/|www\.)[^\s<>"')\]]+/gi;
const EMAIL = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g;
const HANDLE = /(^|[\s(])@[A-Za-z_][A-Za-z0-9_.]+/g;
const PHONE = /(?:\+?\d[\s.-]?)?(?:\(\d{3}\)|\d{3})[\s.-]\d{3}[\s.-]\d{4}\b|\b\d{10,}\b/g;

const base = (token: string) => token.toLowerCase().replace(/’/g, "'").replace(/'s$/, '');
const possessive = (token: string) => /['’]s$/i.test(token) ? token.slice(-2) : '';
const capitalized = (token: string) => /^\p{Lu}/u.test(token) && /\p{Ll}/u.test(token);
const allCaps = (token: string) => /^\p{Lu}{3,}$/u.test(token.replace(/['’]s$/i, ''));
const knownPart = (word: string) => NOT_NAMES.has(word) || ROLES_AND_NOUNS.has(word) || COMMON_OPENERS.has(word) ||
  VOCABULARY.has(word);
// "Spanish-speaking" is ordinary when each part is.
const known = (word: string) => knownPart(word) || (word.includes('-') && word.split('-').every(part => !part || knownPart(part)));

/** True when only spaces, quotes and list or emphasis marks separate this position from a sentence break. */
function opensSentence(text: string, index: number): boolean {
  if (index > 0 && /["'“‘]/.test(text[index - 1])) return true;   // first word of quoted speech
  let i = index - 1;
  while (i >= 0 && /[ \t"'“”‘’()[\]*_]/.test(text[i])) i--;
  return i < 0 || /[.!?:;\n\r·|#>•–]/.test(text[i]) || (text[i] === '-' && (i === 0 || /\s/.test(text[i - 1])));
}

/**
 * `strict` is for checkpoints that report what other people did or said. There, any capitalized word
 * that is not ordinary course vocabulary is removed, including at the start of a sentence.
 */
export function redactPeople(text: string, options: {strict?: boolean} = {}): {text: string; count: number} {
  const strict = options.strict === true;
  let count = 0;
  let out = text
    .replace(URL, () => LINK_PLACEHOLDER)
    .replace(EMAIL, () => { count++; return CONTACT_PLACEHOLDER; })
    .replace(PHONE, () => { count++; return CONTACT_PLACEHOLDER; })
    .replace(HANDLE, (_, lead) => { count++; return lead + NAME_PLACEHOLDER; });
  const tokens = [...out.matchAll(TOKEN)].map(match => ({word: match[0], index: match.index!}));
  const gapAfter = (n: number) => tokens[n + 1]
    ? out.slice(tokens[n].index + tokens[n].word.length, tokens[n + 1].index) : null;
  const flagged = new Set<number>();
  tokens.forEach((token, n) => {
    const word = base(token.word);
    if (word.length < 2 || /^(name|contact|link)$/.test(word) && out[token.index - 1] === '[') return;
    const previous = tokens[n - 1];
    if (previous && TITLES.has(base(previous.word)) && /^\.?[ \t]+$/.test(gapAfter(n - 1)!) &&
        !NOT_NAMES.has(word)) { flagged.add(n); return; }                       // "Dr. Okafor", "mr okafor"
    if (previous && /^\p{Lu}$/u.test(previous.word) && gapAfter(n - 1) === '. ' && capitalized(token.word) &&
        !known(word)) { flagged.add(n); return; }                               // "T. Mokoena"
    const next = /^[ \t]+$/.test(gapAfter(n) ?? '') ? base(tokens[n + 1].word) : '';
    const speech = SPEECH_VERBS.has(next), acts = speech || ACTION_VERBS.has(next);
    if (allCaps(token.word)) {
      if (GIVEN_NAMES.has(word) || (!known(word) && (speech || (strict && word.length > 5)))) flagged.add(n);
      return;
    }
    if (!capitalized(token.word)) return;
    const start = opensSentence(out, token.index);
    if (EVERYDAY_NAMES.has(word)) {            // "May opened the binder", "I asked Grace"
      if (acts || (!start && !NOT_NAMES.has(word))) flagged.add(n);
      return;
    }
    if (NOT_NAMES.has(word)) return;
    if (GIVEN_NAMES.has(word)) { flagged.add(n); return; }
    if (known(word)) return;
    // An unfamiliar capitalized word: a name in mid-sentence; at the start of a sentence only
    // when a speech verb follows, unless this checkpoint is strict.
    if (!start || strict || (speech && !/(s|ly|ing|ed)$/.test(word))) flagged.add(n);
  });
  // The rest of a name: a capitalized neighbour of a flagged word.
  tokens.forEach((token, n) => {
    if (flagged.has(n) || !(capitalized(token.word) || allCaps(token.word))) return;
    const word = base(token.word);
    if (NOT_NAMES.has(word) || ROLES_AND_NOUNS.has(word)) return;
    if (flagged.has(n - 1) && /^[ \t]+$/.test(gapAfter(n - 1)!)) flagged.add(n);
    else if (flagged.has(n + 1) && /^[ \t]+$/.test(gapAfter(n)!) && !VOCABULARY.has(word)) flagged.add(n);
  });
  // A word flagged once is removed everywhere it appears with a capital, and in lowercase too
  // unless it is an ordinary word.
  const names = new Set([...flagged].map(n => base(tokens[n].word)));
  tokens.forEach((token, n) => {
    const word = base(token.word);
    if (!names.has(word)) return;
    if (capitalized(token.word) || allCaps(token.word) || !known(word) && !EVERYDAY_NAMES.has(word)) flagged.add(n);
  });
  [...flagged].sort((a, b) => b - a).forEach(n => {
    const token = tokens[n];
    count++;
    out = out.slice(0, token.index) + NAME_PLACEHOLDER + possessive(token.word) +
      out.slice(token.index + token.word.length);
  });
  // Lowercase use of an unambiguous given name ("jordan said") is still a name.
  out = out.replace(TOKEN, token => {
    const word = base(token);
    if (token === token.toLowerCase() && word.length > 3 && GIVEN_NAMES.has(word)) {
      count++;
      return NAME_PLACEHOLDER + possessive(token);
    }
    return token;
  });
  return {text: out, count};
}

/** Changes whenever the screen's word lists change, so a deploy can be told apart. */
export function peopleScreenFingerprint(): string {
  const lists = [NOT_NAMES, ROLES_AND_NOUNS, COMMON_OPENERS, GIVEN_NAMES, EVERYDAY_NAMES, TITLES, SPEECH_VERBS, ACTION_VERBS, VOCABULARY];
  return createHash('sha256').update(JSON.stringify(lists.map(list => [...list].sort()))).digest('hex').slice(0, 12);
}
