// The answer eval: asks every question in docs/ask/eval/questions.tsv and scores the reply.
//   node tools/eval_ask.mjs                    the on-device engine: free, needs a build (tools/build_site.py)
//   node tools/eval_ask.mjs --ai [--mode=single|picker+writer] [--set=tuning|heldout|crisis-extra]
//                                              the answer service on the real model: prints its cost first
//   node tools/eval_ask.mjs --ai --yes-spend   runs it, only when the key file exists as well
// --verbose lists every miss. A right reply: the help lines for a crisis question, the same kind for an
// unclear or off-topic one, and for an answer a lead from one of the places the question names (any place
// when it names none).

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const flag = (name) => args.includes(`--${name}`);
const option = (name, fallback) => (args.find((a) => a.startsWith(`--${name}=`)) || '').split('=')[1] || fallback;
const KEY = path.join(os.homedir(), '.config', 'wisdom-library', 'anthropic.key');

const want = option('set', 'all');
const questions = fs.readFileSync(path.join(root, 'docs/ask/eval/questions.tsv'), 'utf8').split('\n')
  .filter((l) => l.trim() && !l.startsWith('#') && !l.startsWith('set\t'))
  .map((l) => { const [set, expect, places, q] = l.split('\t'); return { set, expect, places: places ? places.split(',') : [], q }; })
  .filter((x) => want === 'all' || x.set === want);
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
  if (flag('verbose')) for (const r of results.filter((x) => !x.ok)) console.log(`  miss [${r.set}] ${r.q}: expected ${r.expect}${r.places.length ? ' from ' + r.places.join(' or ') : ''}, got ${r.got}`);
}

if (!flag('ai')) {
  // The engine arm: today's on-device engine, the very code the page runs.
  const { answerFor, indexAsk } = await import(pathToFileURL(path.join(root, 'web/js/ask.js')).href);
  const A = indexAsk(data);
  const results = questions.map((x) => {
    const r = answerFor(A, x.q);
    const lead = r.lines?.[0]?.from?.i;
    let ok, got;
    if (r.crisis) { got = 'crisis'; ok = x.expect === 'crisis'; }
    else if (!lead) { got = 'nothing'; ok = false; }
    else { got = lead; ok = x.expect === 'answer' && (!x.places.length || x.places.includes(lead)); }
    return { ...x, ok, got };
  });
  report('engine', results);
  process.exit(0);
}

// The AI arm. Its cost is stated before anything is sent, and it runs only with --yes-spend and the key file.
const { makeAsk, PRICES, MODELS } = await import(pathToFileURL(path.join(root, 'service/ask.mjs')).href);
const libraryFile = path.join(root, 'service/library.mjs');
const library = await import(pathToFileURL(libraryFile).href);
if (library.BUILD !== data.id) { console.log('service/library.mjs and the built site disagree: rebuild'); process.exit(1); }
const mode = option('mode', 'picker+writer');

// Tokens at three characters each (pessimistic) and at four (closer to English). Reply lengths are
// assumptions: the writer's 1,200 includes its thinking; the picker's 300 its thinking and its marks.
const usd = (model, { write = 0, read = 0, input = 0, output = 0 }) => {
  const p = PRICES[model];
  return (input * p.in + write * p.in * p.write + read * p.in * p.read + output * p.out) / 1e6;
};
function estimate(perToken) {
  const prefix = (library.RULES.length + library.PACK.length + (mode === 'single' ? 0 : library.PICKER.length)) / perToken;
  const rules = library.RULES.length / perToken, q = 100, n = questions.length;
  const read = mode === 'single' ? MODELS.single : MODELS.picker;
  const first = usd(read, { write: prefix, input: q, output: mode === 'single' ? 1200 : 300 });
  const rest = usd(read, { read: prefix, input: q, output: mode === 'single' ? 1200 : 300 });
  let total = first + rest * (n - 1), cold = first * n;
  if (mode !== 'single') {
    const w1 = usd(MODELS.writer, { write: rules, input: 700, output: 1200 }), w = usd(MODELS.writer, { read: rules, input: 700, output: 1200 });
    total += w1 + w * (n - 1);
    cold += w1 * n;
  }
  return { total, cold };
}
const [low, high] = [estimate(4), estimate(3)];
console.log(`AI arm, ${mode}, ${questions.length} questions (${want}):`);
console.log(`  about $${low.total.toFixed(2)} to $${high.total.toFixed(2)} asked one after another (the pack stays cached)`);
console.log(`  at most about $${high.cold.toFixed(2)} if every question missed the cache`);
if (!flag('yes-spend') || !fs.existsSync(KEY)) {
  console.log(`  not run: it needs --yes-spend${fs.existsSync(KEY) ? '' : ' and the key file ' + KEY}`);
  process.exit(0);
}

const { makeClient } = await import(pathToFileURL(path.join(root, 'service/client.mjs')).href);
let spent = 0;
const ask = makeAsk({
  library, mode, client: makeClient(fs.readFileSync(KEY, 'utf8').trim()), turnKey: 'eval', debug: true,   // keeps the picker's reply
  capUsd: high.cold * 1.5, stopShare: 1,   // the run stops itself well before twice its own estimate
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
  const kind = r.error ? r.error : events.some((e) => e.t === 'crisis') ? 'crisis'
    : events.some((e) => e.t === 'withdraw') ? 'withdrawn:' + events.find((e) => e.t === 'withdraw').why
      : (/^KIND:\s*(\S+)/.exec(text) || [])[1] || 'nothing';
  const first = Number((/\[\[(\d+)\]\]/.exec(text) || [])[1]);
  let ok = kind === x.expect;
  if (ok && x.expect === 'answer' && x.places.length) ok = x.places.some((p) => placeLines.get(p)?.has(first));
  const dbg = events.find((e) => e.t === 'debug');
  results.push({ ...x, ok, got: kind === 'answer' ? `line ${first}` : kind, text, ...(dbg ? { picker: dbg.picker, situation: dbg.situation } : {}) });
  process.stdout.write('.');
}
console.log(`\n  spent about $${spent.toFixed(4)} by the service's own count of the API's usage fields`);
report(`ai ${mode}`, results);
// For the second reader. Kept out of _site/, which is what the host serves, and out of git.
fs.mkdirSync(path.join(root, 'eval-results'), { recursive: true });
fs.writeFileSync(path.join(root, 'eval-results', `eval-${mode}.json`), JSON.stringify(results, null, 1));
