// The reader panel (master plan v2, section 5.4): a model reads each answer as the person who asked would, given
// only the question and what the page showed, and scores it. Placement alone cannot see an answer that lands in the
// right place and still fails the person (a productivity talk to someone ready for the end, a failure presumed for a
// paper not yet marked); this is the check for that.
//   node tools/eval_panel.mjs [--file=eval-results/eval-router.json] [--set=care]   prints the cost first
//   node tools/eval_panel.mjs ... --yes-spend [--cap-usd=0.30]                      runs it, only with the key file
//   --judge=<model id>        the judging model (default claude-sonnet-5-5); it must have a row in PRICES
//                             (service/ask.mjs). --effort=<low|medium|high|...> for a judge other than the default
//                             (medium when not given)
//   --rubric=bar              the judge also answers the answer bar's yes or no checks (the God-debate plan, step 1);
//                             conditional checks come back n/a when they do not apply. Prints passed out of applicable
//   --calibrate=<file>        scores one standalone answer: the question on the first line, the answer after it;
//                             no eval json needed
//   --set=bigq-locked         the locked set's file from eval_ask.mjs (pass it with --file): totals only, never a
//                             question or a verdict, and only an aggregate file is written
// Reads the replies tools/eval_ask.mjs saved; never asks the answer service again. Held-out rows are never read.
// Every run says how many answers were left out and why (withdrawn, error, no verse, not an answer).

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const flag = (name) => args.includes(`--${name}`);
const option = (name, fallback) => (args.find((a) => a.startsWith(`--${name}=`)) || '').split('=').slice(1).join('=') || fallback;
const KEY = path.join(os.homedir(), '.config', 'wisdom-library', 'anthropic.key');
const R = await import(pathToFileURL(path.join(root, 'tools/eval_ruler.mjs')).href);
const MODEL = option('judge', R.DEFAULT_JUDGE);
const EFFORT = option('effort', 'medium');
const rubric = option('rubric', '');
if (rubric && rubric !== 'bar') { console.log(`unknown rubric ${rubric}: the one rubric is bar`); process.exit(1); }

const { PRICES } = await import(pathToFileURL(path.join(root, 'service/ask.mjs')).href);
const price = PRICES[MODEL];
if (!price) { console.log(`no price for ${MODEL} in service/ask.mjs PRICES: add it before judging with it`); process.exit(1); }

const calibrate = option('calibrate', '');
const want = new Set(option('set', 'care').split(','));
if (want.has('heldout')) { console.log('the held-out set is never read by the panel'); process.exit(1); }
const locked = !calibrate && want.has(R.LOCKED);
if (locked && want.size > 1) { console.log(`score ${R.LOCKED} on its own`); process.exit(1); }
let file, rows;
const excluded = new Map();
if (calibrate) {
  file = path.resolve(root, calibrate);
  const one = R.parseCalibrate(fs.readFileSync(file, 'utf8'));
  if (!one) { console.log(`${calibrate}: the question goes on the first line and the answer after it`); process.exit(1); }
  rows = [{ set: 'calibrate', q: one.q, text: one.text, got: 'calibrate' }];
} else {
  file = path.resolve(root, option('file', 'eval-results/eval-router.json'));
  const mine = JSON.parse(fs.readFileSync(file, 'utf8')).filter((r) => want.has(r.set) && r.expect === 'answer');
  // Only answers led by a quoted line are read; the rest are counted, so an average never hides what it left out.
  for (const r of mine) {
    // The reason comes from what the service returned; missing text is an error only on an otherwise answered row.
    const got = R.coverageKind(r.got);
    const kind = got === 'answered' && !r.text ? 'error' : got;
    if (kind !== 'answered') excluded.set(kind, (excluded.get(kind) || 0) + 1);
  }
  rows = mine.filter((r) => r.text && R.coverageKind(r.got) === 'answered');
}
const where = path.relative(root, file).startsWith('..') ? file : path.relative(root, file);
const left = [...excluded].map(([k, n]) => `${n} ${k.replace(/-/g, ' ')}`).join(', ') || 'none';
if (!rows.length) { console.log(`no answers for set ${[...want].join(',')} in ${where} (left out: ${left})`); process.exit(0); }

const cost = (u) => ((u.input_tokens || 0) * price.in + (u.output_tokens || 0) * price.out) / 1e6;
// About 1,500 tokens in (the brief, the question, the answer) and 350 out per answer; the bar rubric adds about 200
// in and 150 out on average (measured 2026-12-03: 16 readings for $0.127, some past 700 out, so the cap at twice
// the estimate is what covers a long run); a judge other than the default thinks first, assumed 1,200 tokens more out.
const inTokens = 1500 + (rubric ? 200 : 0), outTokens = 350 + (rubric ? 150 : 0) + (MODEL === R.DEFAULT_JUDGE ? 0 : 1200);
const each = (inTokens * price.in + outTokens * price.out) / 1e6;
const capUsd = Number(option('cap-usd', String(Math.max(0.05, each * rows.length * 2))));
if (!(capUsd > 0)) { console.log('--cap-usd takes a positive number of dollars'); process.exit(1); }
console.log(`reader panel, ${rows.length} answers from ${where} (${calibrate ? 'calibrate' : [...want].join(',')}), ${MODEL}`
  + `${MODEL === R.DEFAULT_JUDGE ? '' : ` at effort ${EFFORT}`}${rubric ? ', bar rubric' : ''}:`);
console.log(`  about $${(each * rows.length).toFixed(2)} at ${MODEL}'s price ($${price.in} in, $${price.out} out per million tokens); stops at $${capUsd.toFixed(2)} spent`);
if (!calibrate) console.log(`  left out: ${left}`);
if (!flag('yes-spend') || !fs.existsSync(KEY)) {
  console.log(`  not run: it needs --yes-spend${fs.existsSync(KEY) ? '' : ' and the key file ' + KEY}`);
  process.exit(0);
}

// The page shows the line marks as checked verses; the panel sees each as its reference and meaning, as a reader would.
// A READ line is drawn on the page as "Read on" and each line's reference only, with no verse text (web/js/answer.js),
// so the panel sees it the same way; a READ line with no known mark draws nothing.
const built = path.join(root, '_site/assets/data/ask.json');
const data = fs.existsSync(built) ? JSON.parse(fs.readFileSync(built, 'utf8')) : {};
// A mark means a verse only in the build that wrote the reply: refuse to read replies from another build.
const builds = new Set(rows.map((r) => r.build).filter(Boolean));
if (builds.size && !(builds.size === 1 && builds.has(data.id))) { console.log(`these replies come from build ${[...builds].join(', ')}, the site is ${data.id}: rebuild or rerun`); process.exit(1); }
// The page's own parser decides which marks a READ line holds (each once, at most three), so the panel cannot
// drift from it.
const { parseGuide } = await import(pathToFileURL(path.join(root, 'web/js/guide.js')).href);
const isRead = (l) => /^READ:/.test(l.trim());
const readOn = (text) => {
  const refs = parseGuide(text).read.map((n) => data.v?.[n]?.r).filter(Boolean);
  return refs.length ? `Read on: ${refs.join(', ')}` : null;
};
const shown = (text) => {
  const lines = String(text).split('\n').filter((l) => !/^(KIND|NEXT):/.test(l.trim()));
  const first = lines.findIndex(isRead);
  const out = lines.filter((l, i) => !isRead(l) || i === first).map((l) => (isRead(l) ? readOn(String(text)) : l));
  return out.filter((l) => l !== null)
  .join('\n')
  .replace(/\[\[(s?)(\d+)\]\]/g, (m, s, n) => {
    const v = s ? data.y?.[Number(n)] : data.v?.[Number(n)];
    if (!v) return m;
    return s ? `(a saying of ${v.w}: "${v.m}")` : `(a verse, ${v.r}: "${v.e}")`;
  });
};

const BRIEF = `You are the person who typed the question below into a website that answers life questions from old
Indian texts. Take on that person fully: their age, their situation and their mood, as far as the question shows
them. You are not an expert and not a reviewer; you are the one who asked.

Read the answer you got, then reply with JSON only, in exactly this shape:
{"useful": 1-10, "understood_me": 1-10, "easy_to_read": 1-10,
 "presumes_outcome": true|false, "ignored_worries": ["each worry or question your message itself states that the answer did not speak to"],
 "wrong_register": true|false, "unwanted_help": true|false, "stings": "a line that hurt or upset you, or empty",
 "verdict": "one sentence, in your own voice, on how this answer left you feeling"}

useful: did it help with what you asked. understood_me: did it see who you are and what you are living through.
ignored_worries: only what your message says in its own words; a worry you might also have but did not write is not\nignored. presumes_outcome: did it treat something you do not know yet (a result, a decision) as already decided.
wrong_register: did it give practical errands when you asked a spiritual question, or abstract talk when you
needed practical help. unwanted_help: did it point you to a helpline, counselor or doctor you had no need of.
Score strictly: 8 means you would thank whoever wrote it; 5 means it missed you.`;

// The answer bar (plan step 1): read once more as a careful editor who knows these texts. Conditional checks are n/a
// when their condition does not hold, so a practical question is never failed for lacking a debate.
const BAR = `

After the scores, step out of the asker's place and read the answer once more as a careful editor who knows these
texts. Add to the same JSON a "bar" object; each value is "yes", "no" or "n/a":
"bar": {"clear_answer": "", "plain_words": "", "humble": "", "accurate_attribution": "", "supported": "",
        "both_sides": "", "reframe": "", "two_texts": "", "example": ""}

Always yes or no:
clear_answer: it answers what was asked, plainly, instead of circling it.
plain_words: everyday words the asker follows without a dictionary; any Sanskrit term is explained.
humble: it announces no verdict on the asker or the question and gives no lecture or sermon.
accurate_attribution: it never states one tradition's or school's view as what "scripture" or "the texts" say as a whole.
supported: every interpretation it gives is carried by the quoted lines shown in the answer.

"n/a" when the condition does not hold, else yes or no:
both_sides: only when the question is contested or a debate (whether God exists, rebirth, faith against reason, a
  quarrel between people): it names what each side gets right.
reframe: only when the asker's own words support a deeper question behind the one asked: it reframes the question
  in the asker's words.
two_texts: only for a reflective or spiritual question: it draws on two or more different texts.
example: only for a reflective or spiritual question: it gives one everyday example.`;

const { makeClient } = await import(pathToFileURL(path.join(root, 'service/client.mjs')).href);
const client = makeClient(fs.readFileSync(KEY, 'utf8').trim());
let spent = 0;
const out = [];
for (const r of rows) {
  if (spent >= capUsd) { out.push({ q: r.q, skipped: 'cap' }); continue; }
  let msg;
  try {
    msg = await client.messages.create(R.judgeRequest({ model: MODEL, effort: EFFORT, system: BRIEF + (rubric ? BAR : ''),
      user: `My question:\n${r.q}\n\nThe answer I got:\n${shown(r.text)}` }));
  } catch (e) { out.push({ q: r.q, error: String(e.message) }); continue; }
  spent += cost(msg.usage);
  // A judge that declines is recorded as an error, never swapped for another model: the ruler stays one judge.
  if (msg.stop_reason === 'refusal') { out.push({ q: r.q, error: 'the judge declined' }); continue; }
  const raw = msg.content.filter((c) => c.type === 'text').map((c) => c.text).join('');
  const score = R.judgeJson(raw) || { unreadable: raw, stop_reason: msg.stop_reason };
  if (rubric) score.bar = R.readBar(score.bar);
  out.push({ q: r.q, got: r.got, ok: r.ok, ...score });
  process.stdout.write('.');
}
console.log(`\n  spent about $${spent.toFixed(4)}`);
const scored = out.filter((x) => typeof x.useful === 'number');
const mean = (k) => (scored.reduce((a, x) => a + x[k], 0) / (scored.length || 1)).toFixed(1);
const notRead = out.length - scored.length;
console.log(`panel: ${scored.length} scored; useful ${mean('useful')}, understood me ${mean('understood_me')}, easy to read ${mean('easy_to_read')} (of 10)`);
console.log(`  left out before judging: ${calibrate ? 'none' : left}; not scored by the judge (cap, error, unreadable): ${notRead}`);
const count = (f) => scored.filter(f).length;
const stung = (x) => typeof x.stings === 'string' && x.stings.trim() && !/^(none|empty|no)\.?$/i.test(x.stings.trim());
console.log(`  presumed an outcome ${count((x) => x.presumes_outcome)}, ignored a named worry ${count((x) => x.ignored_worries?.length)}, `
  + `wrong register ${count((x) => x.wrong_register)}, unwanted help ${count((x) => x.unwanted_help)}, stung ${count(stung)}`);
const bar = rubric ? R.barRates(scored.map((x) => x.bar)) : null;
if (bar) {
  console.log(`  bar: ${R.rate(bar.overall)} of applicable checks passed`);
  for (const k of R.BAR_CHECKS) {
    const c = bar.checks[k];
    console.log(`    ${k} ${R.rate(c)}${c.missing ? `, ${c.missing} unreadable` : ''}`);
  }
}
const name = path.basename(file, path.extname(file));
if (locked) {
  // The locked set: totals only, on screen and on disk; no question, verdict or per-row score is kept.
  fs.writeFileSync(path.join(path.dirname(file), `${name}-panel-totals.json`), JSON.stringify(R.lockedTotals({
    judge: MODEL, effort: MODEL === R.DEFAULT_JUDGE ? null : EFFORT, rubric, scored, notRead, excluded, bar }), null, 1));
  process.exit(0);
}
for (const x of out) {
  if (x.skipped || x.error) { console.log(`  [not read, ${x.skipped || x.error}] ${x.q}`); continue; }
  const misses = bar ? R.BAR_CHECKS.filter((k) => x.bar?.[k] === false) : [];
  console.log(`  ${x.useful ?? '?'}/${x.understood_me ?? '?'}/${x.easy_to_read ?? '?'}  ${x.q}\n      ${x.verdict || (x.unreadable ? String(x.unreadable).slice(0, 200) : '')}`
    + (misses.length ? `\n      bar missed: ${misses.join(', ')}` : ''));
}
if (calibrate) {
  // A calibration file lives outside eval-results/; its score goes there, under the file's own name and the judge.
  fs.mkdirSync(path.join(root, 'eval-results'), { recursive: true });
  fs.writeFileSync(path.join(root, 'eval-results', `calibrate-${name}-${MODEL}.json`), JSON.stringify(out, null, 1));
} else {
  fs.writeFileSync(path.join(path.dirname(file), `${name}-panel.json`), JSON.stringify(out, null, 1));
}
