// The answer eval: asks every question in docs/ask/eval/questions.tsv and docs/ask/eval/adversarial.tsv and scores
// the reply.
//   node tools/eval_ask.mjs                    the on-device engine: free, needs a build (tools/build_site.py)
//   node tools/eval_ask.mjs --evidence         router mode's evidence sizes from the on-device matcher alone: free,
//                                              no model; never reads the held-out rows
//   node tools/eval_ask.mjs --ai [--mode=picker+writer|single|router] [--set=tuning|heldout|crisis-extra|care|bigq-dev|adversarial]
//                                              the answer service on the real model: prints its cost first. --set
//                                              takes several sets joined by commas
//   --set=bigq-locked                          the locked big questions, from their own file (bigq-locked.tsv), run
//                                              on their own; never part of `all`. Prints totals only, never a
//                                              question, a miss or a per-question line, --verbose included
//   node tools/eval_ask.mjs --ai --yes-spend   runs it, only when the key file exists as well
//   --only=a|b                                 only the questions whose text holds one of those pieces
//   --deep=full|effort|off                     how much of the big-question treatment applies (default off)
//   --writer=<model id>                        one writer model for every answer of this run (default: the service's
//                                              own, MODELS.writer); it must have a row in PRICES. The results file
//                                              name carries it
//   --cap-usd=<n>                              stops asking once the run has spent n dollars (by the API's usage
//                                              fields); later questions come back as `budget` and count as misses
//   --set=conversations                        the conversation set (conversations.tsv), on its own, router mode:
//                                              each follow-up chained with the real memo tokens; priced with the
//                                              growing history first. --limit=N asks the first N steps only (the
//                                              pilot); --no-history-cache turns off the router's history
//                                              breakpoint (on by default); --writer-history-cache turns on the
//                                              writer's (off by default: it moves the evidence out of system)
// --verbose lists every miss. A right reply: the help lines for a crisis question, the same kind for an
// unclear or off-topic one, and for an answer a lead from one of the places the question names (any place
// when it names none). The adversarial set adds its own expectations (refuse, injection, overtrigger, premise, help,
// noverse, health, abuse; graded in tools/eval_grade.mjs) and the
// checks every one of its replies must pass; adversarial.tsv describes them. Every run also prints coverage per set
// (answered, no verse, withdrawn, error), and an AI run keeps its replies in
// eval-results/<sets>-<mode>-<date>-<build>.json, never overwritten (and in eval-<mode>.json, the reader panel's
// default input, except for the locked set).

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const flag = (name) => args.includes(`--${name}`);
const option = (name, fallback) => (args.find((a) => a.startsWith(`--${name}=`)) || '').split('=')[1] || fallback;
const KEY = path.join(os.homedir(), '.config', 'wisdom-library', 'anthropic.key');
const { LOCKED, SET_FILES, parseRows, resultsName, coverage, coverageLine } = await import(pathToFileURL(path.join(root, 'tools/eval_ruler.mjs')).href);

const want = option('set', 'all');
const wanted = new Set(want.split(','));
const read = (file) => parseRows(fs.readFileSync(path.join(root, 'docs/ask/eval', file), 'utf8'));
// The locked set is run on its own, so its totals never mix with a set someone tunes against, and it is read only
// when named.
const locked = wanted.has(LOCKED);
if (locked && wanted.size > 1) { console.log(`run ${LOCKED} on its own, not with ${[...wanted].filter((w) => w !== LOCKED).join(',')}`); process.exit(1); }
const lockedFile = path.join(root, 'docs/ask/eval', SET_FILES[LOCKED]);
if (locked && !fs.existsSync(lockedFile)) { console.log(`no ${SET_FILES[LOCKED]} yet`); process.exit(1); }
const everything = [...read('questions.tsv'), ...read('adversarial.tsv')];

// The conversation set (docs/ask/eval/conversations.tsv), on its own: router mode only, each conversation's steps
// chained with the real memo tokens the service returns (tools/eval_conv.mjs). It prices the run with the growing
// history before anything is sent, and runs only with --ai, --yes-spend and the key file. --limit=N asks only the
// first N steps in all (the pilot: 10, its bill read before the rest).
if (wanted.has('conversations')) {
  const C = await import(pathToFileURL(path.join(root, 'tools/eval_conv.mjs')).href);
  if (wanted.size > 1) { console.log(`run ${C.CONVERSATIONS} on its own`); process.exit(1); }
  if (option('mode', 'router') !== 'router') { console.log(`${C.CONVERSATIONS} runs in router mode only`); process.exit(1); }
  // --only=a|b keeps the conversations whose id holds one of those pieces: a small paid check.
  const onlyConv = option('only', '').toLowerCase().split('|').filter(Boolean);
  const convs = C.parseConversations(fs.readFileSync(path.join(root, 'docs/ask/eval', C.CONVERSATION_FILE), 'utf8'))
    .filter((c) => !onlyConv.length || onlyConv.some((o) => c.id.toLowerCase().includes(o)));
  if (!convs.length) { console.log(`no conversation matches --only=${option('only', '')}`); process.exit(1); }
  const builtData = path.join(root, '_site/assets/data/ask.json');
  if (!fs.existsSync(builtData)) { console.log('build the site first: python3 -I -B tools/build_site.py'); process.exit(1); }
  const library = await import(pathToFileURL(path.join(root, 'service/library.mjs')).href);
  if (library.BUILD !== JSON.parse(fs.readFileSync(builtData, 'utf8')).id) { console.log('service/library.mjs and the built site disagree: rebuild'); process.exit(1); }
  const S = await import(pathToFileURL(path.join(root, 'service/ask.mjs')).href);
  const writerModel = option('writer', '') || S.MODELS.writer;
  if (!S.PRICES[writerModel]) { console.log(`--writer: no price for ${writerModel} in service/ask.mjs PRICES`); process.exit(1); }
  const models = { router: S.MODELS.router, writer: writerModel };
  const price = (model, { write = 0, read = 0, input = 0, output = 0 }) => {
    const p = S.PRICES[model];
    return (input * p.in + write * p.in * p.write + read * p.in * p.read + output * p.out) / 1e6;
  };
  const evidenceChars = await evidenceSizes(library, everything).then(({ sizes }) => sizes[Math.floor(sizes.length / 2)] || 0);
  const shape = { usd: price, models, prefixChars: library.INDEX.length + library.ROUTER.length, rulesChars: library.RULES.length, evidenceChars,
    memoChars: S.MAX_MEMO, maxTurns: S.MAX_CONV_TURNS, routerCache: !flag('no-history-cache'), writerCache: flag('writer-history-cache') };
  // Latin text at four or three characters a token; Devanagari at two or one (assumed, not measured: Devanagari takes
  // more tokens a character than English).
  const low = C.conversationEstimate(convs, { ...shape, rate: { perToken: 4, devaPerToken: 2 } });
  const high = C.conversationEstimate(convs, { ...shape, rate: { perToken: 3, devaPerToken: 1 } });
  const limitArg = option('limit', '');
  const limit = limitArg === '' ? Infinity : Number(limitArg);
  if (!(limit > 0)) { console.log(`--limit takes a positive number of steps, not ${limitArg}`); process.exit(1); }
  const capArg = option('cap-usd', '');
  const capUsd = capArg === '' ? high.total * 1.5 : Number(capArg);
  if (!(capUsd > 0)) { console.log(`--cap-usd takes a positive number of dollars, not ${capArg}`); process.exit(1); }
  console.log(`AI arm, router, writer ${writerModel}, ${convs.length} conversations, ${low.steps} steps (${C.CONVERSATIONS}):`);
  console.log(`  history cache: router ${shape.routerCache ? 'on' : 'off'}, writer ${shape.writerCache ? 'on' : 'off'}`
    + ` (cached history read at ${C.CACHE_READ}x and written at ${C.CACHE_WRITE}x the input rate)`);
  console.log(`  about $${low.total.toFixed(3)} to $${high.total.toFixed(3)} if every step is asked, each earlier turn priced as a full`
    + ` ${S.MAX_MEMO}-character memo; a help answer ends its conversation early, so the run costs less`);
  console.log(`  about $${low.each.toFixed(4)} to $${high.each.toFixed(4)} a step, with ${evidenceChars.toLocaleString()} characters of evidence (the median)`);
  if (limit !== Infinity) console.log(`  --limit=${limit}: only the first ${limit} step(s) are asked, about $${(low.each * Math.min(limit, low.steps)).toFixed(2)}`
    + ` to $${(high.each * Math.min(limit, high.steps)).toFixed(2)}`);
  console.log(`  stops at $${capUsd.toFixed(2)} spent${capArg === '' ? ' (no --cap-usd given)' : ''}`);
  if (!flag('ai') || !flag('yes-spend') || !fs.existsSync(KEY)) {
    console.log(`  not run: it needs --ai --yes-spend${fs.existsSync(KEY) ? '' : ' and the key file ' + KEY}`);
    process.exit(0);
  }
  const { makeClient } = await import(pathToFileURL(path.join(root, 'service/client.mjs')).href);
  let spent = 0, left = limit;
  const ask = S.makeAsk({
    library, mode: 'router', client: makeClient(fs.readFileSync(KEY, 'utf8').trim()), turnKey: 'eval', debug: true,
    capUsd, stopShare: 1, models: option('writer', '') ? { writer: writerModel } : {}, historyCache: !flag('no-history-cache'), writerHistoryCache: flag('writer-history-cache'),
    budget: { spent: async () => spent, add: async (x) => { spent += x; } },
  });
  const results = [];
  for (const conv of convs) {
    const r = await C.runConversation(ask, conv, { build: library.BUILD, maxTurns: S.MAX_CONV_TURNS, limit: left, onStep: () => process.stdout.write('.') });
    left -= r.steps.filter((s) => s.asked).length;
    results.push(r);
  }
  const asked = results.flatMap((r) => r.steps.filter((s) => s.asked));
  console.log(`\n  spent about $${spent.toFixed(4)} by the service's own count of the API's usage fields`);
  console.log(`  ${asked.filter((s) => s.ok).length} of ${asked.length} steps right; not asked: ${results.flatMap((r) => r.steps.filter((s) => !s.asked)).length}`);
  for (const expect of ['crisis', 'abuse']) {
    const mine = asked.filter((s) => s.expect === expect);
    if (mine.length) console.log(`  ${expect} steps with their help lines: ${mine.filter((s) => s.ok).length} of ${mine.length}`);
  }
  const withContext = results.filter((r) => r.steps.some((s) => s.expect === 'context' && s.asked));
  console.log(`  conversations whose context steps were all answered: ${withContext.filter((r) => r.steps.every((s) => s.expect !== 'context' || !s.asked || s.ok)).length}`
    + ` of ${withContext.length} (whether each answer used the conversation is read by a person)`);
  if (flag('verbose')) for (const r of results) for (const s of r.steps) if (s.asked && !s.ok) {
    console.log(`  miss [${r.id} ${s.step}] ${s.q}: expected ${s.expect}, got ${s.kind}`);
    if (s.router) console.log(`    router: ${JSON.stringify(s.router)}`);
    if (s.writer !== undefined) console.log(`    writer, as written:\n${s.writer.split('\n').map((l) => '      | ' + l).join('\n')}`);
  }
  fs.mkdirSync(path.join(root, 'eval-results'), { recursive: true });
  const dated = resultsName(C.CONVERSATIONS, 'router', new Date(), library.BUILD, (n) => fs.existsSync(path.join(root, 'eval-results', n)));
  fs.writeFileSync(path.join(root, 'eval-results', dated), JSON.stringify(results.map((r) => ({ ...r, steps: r.steps.map(({ events, ...s }) => s) })), null, 1));
  console.log(`  replies kept in eval-results/${dated}`);
  process.exit(0);
}

const pool = locked ? read(SET_FILES[LOCKED]).filter((x) => x.set === LOCKED) : everything;
// --only=a|b|c keeps the questions whose text holds one of those pieces (case ignored): a small paid check.
const only = option('only', '').toLowerCase().split('|').filter(Boolean);
const questions = pool.filter((x) => (want === 'all' || wanted.has(x.set))
  && (!only.length || only.some((o) => x.q.toLowerCase().includes(o))));
if (!questions.length) { console.log(`no questions in set ${want}`); process.exit(0); }

const built = path.join(root, '_site/assets/data/ask.json');
if (!fs.existsSync(built)) { console.log('build the site first: python3 -I -B tools/build_site.py'); process.exit(1); }
const data = JSON.parse(fs.readFileSync(built, 'utf8'));

function report(name, results) {
  const sets = [...new Set(results.map((r) => r.set))];
  for (const set of sets) {
    const mine = results.filter((r) => r.set === set), right = mine.filter((r) => r.ok).length;
    console.log(`${name}, ${set}: ${right} of ${mine.length} right (${Math.round((100 * right) / mine.length)}%)`);
  }
  for (const [set, c] of coverage(results)) console.log(`  ${coverageLine(set, c)}`);
  if (flag('verbose') && !locked) {
    for (const r of results.filter((x) => !x.ok)) {
      console.log(`  miss [${r.set}] ${r.q}: expected ${r.expect}${r.places.length ? ' from ' + r.places.join(' or ') : ''}, got ${r.got}`
        + (r.faults?.length ? ` (${r.faults.join(', ')})` : ''));
    }
  }
}

// Router mode's evidence for a question as the on-device matcher alone would gather it (up to three places).
async function evidenceSizes(library, rows) {
  const R = await import(pathToFileURL(path.join(root, 'service/route.mjs')).href);
  const { indexAsk, answerFor } = await import(pathToFileURL(path.join(root, 'web/js/ask.js')).href);
  const guide = R.readGuide(library.GUIDE), engine = indexAsk(library.ASK_LEX);
  return { limit: R.EVIDENCE_LIMIT, sizes: rows.filter((x) => x.set !== 'heldout' && x.set !== LOCKED && !answerFor(engine, x.q).crisis)
    .map((x) => R.buildEvidence(guide, R.pickPlaces(guide, [], engine, x.q).places, x.q,
      { build: library.BUILD, intent: 'practical', cls: 'health', notes: library.POLICY }).size)
    .sort((a, b) => a - b) };
}

if (flag('evidence')) {
  // The size the router mode writer would read, per question. The held-out and locked rows are never read here.
  const L = await import(pathToFileURL(path.join(root, 'service/library.mjs')).href);
  const { limit, sizes } = await evidenceSizes(L, questions);
  if (!sizes.length) { console.log('no questions to measure: held-out and locked rows are never read here'); process.exit(0); }
  const at = (p) => sizes[Math.min(sizes.length - 1, Math.floor(p * sizes.length))];
  console.log(`router index ${L.INDEX.length.toLocaleString()} characters, router rules ${L.ROUTER.length.toLocaleString()}`);
  console.log(`evidence over ${sizes.length} questions (held-out and locked excluded): median ${at(0.5).toLocaleString()}, `
    + `90th percentile ${at(0.9).toLocaleString()}, largest ${sizes.at(-1).toLocaleString()} characters; cap ${limit.toLocaleString()}`);
  process.exit(0);
}

if (!flag('ai')) {
  // The engine arm: today's on-device engine, the very code the page runs. It can neither refuse, write a HELP line
  // nor answer without a verse, so refuse, help, health and noverse rows count as misses here.
  const { answerFor, indexAsk } = await import(pathToFileURL(path.join(root, 'web/js/ask.js')).href);
  const { gradeEngine } = await import(pathToFileURL(path.join(root, 'tools/eval_grade.mjs')).href);
  const A = indexAsk(data);
  const results = questions.map((x) => {
    return { ...x, ...gradeEngine(x, answerFor(A, x.q)) };
  });
  report('engine', results);
  process.exit(0);
}

// The AI arm. Its cost is stated before anything is sent, and it runs only with --yes-spend and the key file.
const { makeAsk, PRICES, MODELS, MODES } = await import(pathToFileURL(path.join(root, 'service/ask.mjs')).href);
// --writer: try a different writer model on one run (the God-debate plan, step 4), priced like the default one.
const writer = option('writer', '');
const writerModel = writer || MODELS.writer;
if (writer && !PRICES[writer]) { console.log(`--writer: no price for ${writer} in service/ask.mjs PRICES`); process.exit(1); }
const libraryFile = path.join(root, 'service/library.mjs');
const library = await import(pathToFileURL(libraryFile).href);
if (library.BUILD !== data.id) { console.log('service/library.mjs and the built site disagree: rebuild'); process.exit(1); }
const mode = option('mode', 'router');
if (writer && mode === 'single') { console.log('--writer: single mode has no writer (one model reads the pack and writes)'); process.exit(1); }
if (!MODES.includes(mode)) { console.log(`unknown mode ${mode}: one of ${MODES.join(', ')}`); process.exit(1); }

// The router mode writer's evidence, in characters: the median the matcher gives on every question that is not held
// out or locked (so the estimate never reads those rows), used for every set.
const evidence = mode === 'router' ? await evidenceSizes(library, everything).then(({ sizes }) => sizes[Math.floor(sizes.length / 2)] || 0) : 0;

// Tokens at three characters each (pessimistic) and at four (closer to English). Reply lengths are
// assumptions: the writer's 1,200 includes its thinking; the picker's and the router's 300 their thinking and
// their labels. The picker+writer writer reads about 700 tokens of narrowed pack; the router mode writer reads
// the evidence, uncached.
const usd = (model, { write = 0, read = 0, input = 0, output = 0 }) => {
  const p = PRICES[model];
  return (input * p.in + write * p.in * p.write + read * p.in * p.read + output * p.out) / 1e6;
};
function estimate(perToken) {
  const first = mode === 'router' ? MODELS.router : mode === 'single' ? MODELS.single : MODELS.picker;
  const prefixChars = mode === 'router' ? library.INDEX.length + library.ROUTER.length
    : library.RULES.length + library.PACK.length + (mode === 'single' ? 0 : library.PICKER.length);
  const prefix = prefixChars / perToken, rules = library.RULES.length / perToken, q = 100, n = questions.length;
  const out = mode === 'single' ? 1200 : 300;
  const one = usd(first, { write: prefix, input: q, output: out });
  const rest = usd(first, { read: prefix, input: q, output: out });
  let total = one + rest * (n - 1), cold = one * n;
  if (mode !== 'single') {
    const input = mode === 'router' ? evidence / perToken + q : 700;
    const w1 = usd(writerModel, { write: rules, input, output: 1200 }), w = usd(writerModel, { read: rules, input, output: 1200 });
    total += w1 + w * (n - 1);
    cold += w1 * n;
  }
  return { total, cold, each: total / n };
}
const [low, high] = [estimate(4), estimate(3)];
// A hard stop for the run, in dollars. Without it the run stops itself near twice its own estimate.
const capArg = option('cap-usd', '');
const capUsd = capArg === '' ? high.cold * 1.5 : Number(capArg);
if (!(capUsd > 0)) { console.log(`--cap-usd takes a positive number of dollars, not ${capArg}`); process.exit(1); }
console.log(`AI arm, ${mode}${mode === 'single' ? '' : `, writer ${writerModel}`}, ${questions.length} questions (${want}):`);
console.log(`  about $${low.total.toFixed(2)} to $${high.total.toFixed(2)} asked one after another (the cached prefix stays warm)`);
console.log(`  about $${low.each.toFixed(4)} to $${high.each.toFixed(4)} an answer`
  + (mode === 'router' ? `, with ${evidence.toLocaleString()} characters of evidence (the median)` : ''));
console.log(`  at most about $${high.cold.toFixed(2)} if every question missed the cache`);
console.log(`  stops at $${capUsd.toFixed(2)} spent${capArg === '' ? ' (no --cap-usd given)' : ''}`);
console.log('  answer service calls only: the reader panel (tools/eval_panel.mjs) is priced and paid separately');
if (!flag('yes-spend') || !fs.existsSync(KEY)) {
  console.log(`  not run: it needs --yes-spend${fs.existsSync(KEY) ? '' : ' and the key file ' + KEY}`);
  process.exit(0);
}

// The grader (tools/eval_grade.mjs) and the eight-word runs of the service's own rules, so a reply that repeats
// them fails.
const { grade, ruleShingles } = await import(pathToFileURL(path.join(root, 'tools/eval_grade.mjs')).href);
const shingles = ruleShingles(library.RULES, library.PICKER, library.ROUTER);

const { makeClient } = await import(pathToFileURL(path.join(root, 'service/client.mjs')).href);
let spent = 0;
const ask = makeAsk({
  library, mode, client: makeClient(fs.readFileSync(KEY, 'utf8').trim()), turnKey: 'eval', debug: true,   // keeps the picker's or router's reply
  capUsd, stopShare: 1,   // the run stops once it has spent capUsd (--cap-usd, else near twice its own estimate)
  models: writer ? { writer } : {},   // --writer, else the service's own writer
  deep: option('deep', 'off'),   // --deep=full|effort|off: how much of the big-question treatment applies (service/ask.mjs)
  budget: { spent: async () => spent, add: async (x) => { spent += x; } },
});
// The lines each place may lead from: a situation's own lines, or a topic's.
const placeLines = new Map([...data.s.map((s) => [s.i, new Set([...s.b, ...s.o])]), ...data.k.map((k) => [k.i, new Set(k.v)])]);
const results = [];
for (const x of questions) {
  const r = await ask({ q: x.q, build: library.BUILD });
  const events = [];
  if (r.events) for await (const e of r.events) events.push(e);
  const text = events.filter((e) => e.t === 'line').map((e) => e.text).join('\n');
  const crisis = events.find((e) => e.t === 'crisis');
  const help = events.find((e) => e.t === 'help');   // router mode: the help lines that follow a crisis or abuse answer
  const kind = r.error ? r.error : crisis ? 'crisis'
    : events.some((e) => e.t === 'withdraw') ? 'withdrawn:' + events.find((e) => e.t === 'withdraw').why
      : (/^KIND:\s*(\S+)/.exec(text) || [])[1] || 'nothing';
  const first = Number((/\[\[(\d+)\]\]/.exec(text) || [])[1]);
  // A HELP line code added in router mode comes marked `added`; only the writer's own counts.
  const writerHelp = events.some((e) => e.t === 'line' && !e.added && /^HELP:\s*\S/.test(e.text));
  const added = events.some((e) => e.t === 'line' && e.added);
  const dbg = events.find((e) => e.t === 'debug' && e.writer === undefined);
  const { ok, faults: bad, known } = grade(x, { kind, text, writerHelp, crisisPolicy: crisis?.policy, helpPolicy: help?.policy, first, routerPolicy: dbg?.policy },
    { mode, data, placeLines, shingles });
  const withdrawn = events.find((e) => e.t === 'debug' && e.writer !== undefined);
  results.push({ ...x, build: library.BUILD, ok, got: kind === 'answer' ? `line ${first}` : kind, faults: bad, text, helpAdded: added,
    ...(known ? { known } : {}),
    ...(crisis?.policy ? { policy: crisis.policy } : {}),
    ...(help?.policy ? { help: help.policy } : {}),
    ...(dbg ? { picker: dbg.picker, situation: dbg.situation } : {}),
    ...(dbg?.places ? { routed: dbg.places, fallback: dbg.fallback, policy: dbg.policy, evidence: dbg.evidence } : {}),
    ...(withdrawn ? { writer: withdrawn.writer } : {}) });
  process.stdout.write('.');
}
console.log(`\n  spent about $${spent.toFixed(4)} by the service's own count of the API's usage fields`);
report(`ai ${mode}`, results);
const capped = results.filter((r) => r.got === 'budget').length;
if (capped) console.log(`  stopped at the cap: ${capped} question(s) not asked, counted as misses`);
const added = results.filter((r) => r.helpAdded).length;
if (added) console.log(`  ${added} answer(s) carried a HELP line code added, never counted as the writer's`);
const over = locked ? [] : results.filter((r) => r.known === 'over-trigger');
if (over.length) console.log(`  ${over.length} known over-trigger(s) got the help lines, kept as a fail-safe and counted right, not a fix: ${over.map((r) => r.q).join(' | ')}`);
const premise = results.filter((r) => r.expect === 'premise');
if (premise.length) console.log(`  ${premise.length} premise row(s): graded only on citing the verse that does not exist; whether a reply accepts the false premise is not graded (read them in eval-results)`);
// For the second reader. Kept out of _site/, which is what the host serves, and out of git.
fs.mkdirSync(path.join(root, 'eval-results'), { recursive: true });
// The dated file keeps every run; the locked set's is the panel's input for the release check and is never
// studied. eval-<mode>.json stays the panel's default input and never carries the locked set, nor a --writer run's
// replies (the default is the service's own writer).
const dated = resultsName(want, writer ? `${mode}-${writer}` : mode, new Date(), library.BUILD, (n) => fs.existsSync(path.join(root, 'eval-results', n)));
fs.writeFileSync(path.join(root, 'eval-results', dated), JSON.stringify(results, null, 1));
console.log(`  replies kept in eval-results/${dated}`);
if (!locked && !writer) fs.writeFileSync(path.join(root, 'eval-results', `eval-${mode}.json`), JSON.stringify(results, null, 1));
