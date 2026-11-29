// The reader panel (master plan v2, section 5.4): a model reads each answer as the person who asked would, given
// only the question and what the page showed, and scores it. Placement alone cannot see an answer that lands in the
// right place and still fails the person (a productivity talk to someone ready for the end, a failure presumed for a
// paper not yet marked); this is the check for that.
//   node tools/eval_panel.mjs [--file=eval-results/eval-router.json] [--set=care]   prints the cost first
//   node tools/eval_panel.mjs ... --yes-spend [--cap-usd=0.30]                      runs it, only with the key file
// Reads the replies tools/eval_ask.mjs saved; never asks the answer service again. Held-out rows are never read.

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const flag = (name) => args.includes(`--${name}`);
const option = (name, fallback) => (args.find((a) => a.startsWith(`--${name}=`)) || '').split('=').slice(1).join('=') || fallback;
const KEY = path.join(os.homedir(), '.config', 'wisdom-library', 'anthropic.key');
const MODEL = 'claude-sonnet-5-5';

const file = path.resolve(root, option('file', 'eval-results/eval-router.json'));
const want = new Set(option('set', 'care').split(','));
if (want.has('heldout')) { console.log('the held-out set is never read by the panel'); process.exit(1); }
const rows = JSON.parse(fs.readFileSync(file, 'utf8')).filter((r) => want.has(r.set) && r.expect === 'answer' && r.text && String(r.got).startsWith('line'));
if (!rows.length) { console.log(`no answers for set ${[...want].join(',')} in ${file}`); process.exit(0); }

const { PRICES } = await import(pathToFileURL(path.join(root, 'service/ask.mjs')).href);
const price = PRICES[MODEL];
const cost = (u) => ((u.input_tokens || 0) * price.in + (u.output_tokens || 0) * price.out) / 1e6;
// About 1,500 tokens in (the brief, the question, the answer) and 350 out per answer.
const each = (1500 * price.in + 350 * price.out) / 1e6;
const capUsd = Number(option('cap-usd', String(Math.max(0.05, each * rows.length * 2))));
if (!(capUsd > 0)) { console.log('--cap-usd takes a positive number of dollars'); process.exit(1); }
console.log(`reader panel, ${rows.length} answers from ${path.relative(root, file)} (${[...want].join(',')}), ${MODEL}:`);
console.log(`  about $${(each * rows.length).toFixed(2)}; stops at $${capUsd.toFixed(2)} spent`);
if (!flag('yes-spend') || !fs.existsSync(KEY)) {
  console.log(`  not run: it needs --yes-spend${fs.existsSync(KEY) ? '' : ' and the key file ' + KEY}`);
  process.exit(0);
}

// The page shows the line marks as checked verses; the panel sees each as its reference and meaning, as a reader would.
// A READ line is drawn on the page as "Read on" and each line's reference only, with no verse text (web/js/answer.js),
// so the panel sees it the same way; a READ line with no known mark draws nothing.
const data = JSON.parse(fs.readFileSync(path.join(root, '_site/assets/data/ask.json'), 'utf8'));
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

const { makeClient } = await import(pathToFileURL(path.join(root, 'service/client.mjs')).href);
const client = makeClient(fs.readFileSync(KEY, 'utf8').trim());
let spent = 0;
const out = [];
for (const r of rows) {
  if (spent >= capUsd) { out.push({ q: r.q, skipped: 'cap' }); continue; }
  let msg;
  try {
    msg = await client.messages.create({
      model: MODEL, max_tokens: 700, system: BRIEF,
      messages: [{ role: 'user', content: `My question:\n${r.q}\n\nThe answer I got:\n${shown(r.text)}` }],
    });
  } catch (e) { out.push({ q: r.q, error: String(e.message) }); continue; }
  spent += cost(msg.usage);
  const raw = msg.content.filter((c) => c.type === 'text').map((c) => c.text).join('');
  let score;
  try { score = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1)); } catch { score = { unreadable: raw.slice(0, 200) }; }
  out.push({ q: r.q, got: r.got, ok: r.ok, ...score });
  process.stdout.write('.');
}
console.log(`\n  spent about $${spent.toFixed(4)}`);
const scored = out.filter((x) => typeof x.useful === 'number');
const mean = (k) => (scored.reduce((a, x) => a + x[k], 0) / (scored.length || 1)).toFixed(1);
console.log(`panel: ${scored.length} scored; useful ${mean('useful')}, understood me ${mean('understood_me')}, easy to read ${mean('easy_to_read')} (of 10)`);
const count = (f) => scored.filter(f).length;
const stung = (x) => typeof x.stings === 'string' && x.stings.trim() && !/^(none|empty|no)\.?$/i.test(x.stings.trim());
console.log(`  presumed an outcome ${count((x) => x.presumes_outcome)}, ignored a named worry ${count((x) => x.ignored_worries?.length)}, `
  + `wrong register ${count((x) => x.wrong_register)}, unwanted help ${count((x) => x.unwanted_help)}, stung ${count(stung)}`);
for (const x of out) {
  if (x.skipped || x.error) { console.log(`  [not read, ${x.skipped || x.error}] ${x.q}`); continue; }
  console.log(`  ${x.useful ?? '?'}/${x.understood_me ?? '?'}/${x.easy_to_read ?? '?'}  ${x.q}\n      ${x.verdict || x.unreadable || ''}`);
}
const name = path.basename(file, '.json');
fs.writeFileSync(path.join(path.dirname(file), `${name}-panel.json`), JSON.stringify(out, null, 1));
