// The ruler's pure parts, shared by tools/eval_ask.mjs and tools/eval_panel.mjs and tested offline in
// service/test/ruler.test.mjs: which file holds a set, the dated name a run's results get, the coverage counts
// beside every average, the standalone answer file the panel can calibrate on, and the bar rubric's checks.
// Nothing here reads the network or a key.

// The locked set lives in its own file, written blind; it is read only by the release run, on its own, and every
// tool prints its totals alone. Every other set lives in questions.tsv or adversarial.tsv.
export const LOCKED = 'bigq-locked';
export const SET_FILES = { [LOCKED]: 'bigq-locked.tsv' };

// The eval files' rows: tab separated set, expect, places (comma joined) and question; # lines and the header skipped.
export function parseRows(text) {
  return text.split('\n')
    .filter((l) => l.trim() && !l.startsWith('#') && !l.startsWith('set\t'))
    .map((l) => { const [set, expect, places, q] = l.split('\t'); return { set, expect, places: places ? places.split(',') : [], q }; });
}

// eval-results/<sets>-<mode>-<YYYY-MM-DD>-<build>.json, with -2, -3 and on when a run of the same day and build
// already wrote one, so a run never overwrites another. `taken` says whether a name is already used.
export function resultsName(sets, mode, date, build, taken = () => false) {
  const label = String(sets).split(',').filter(Boolean).join('+') || 'all';
  const day = date instanceof Date ? date.toISOString().slice(0, 10) : String(date);
  const safe = (s) => String(s).replace(/[^A-Za-z0-9._+-]+/g, '-');
  const base = `${safe(label)}-${safe(mode)}-${day}-${safe(build || 'nobuild')}`;
  let name = `${base}.json`;
  for (let n = 2; taken(name); n++) name = `${base}-${n}.json`;
  return name;
}

// What a reply came to, for the coverage counts. `got` is what the eval recorded: `line N` for an answer led by
// mark N (`line NaN` when it quoted none), a situation or topic id from the on-device engine, `withdrawn:<why>`,
// crisis, unclear or off-topic, and anything else (nothing, budget, a service error) is an error.
export const COVERAGE = ['answered', 'no-verse', 'withdrawn', 'error', 'not-an-answer'];
export function coverageKind(got) {
  const g = String(got ?? '');
  if (/^line \d+$/.test(g) || /^[sk]:/.test(g)) return 'answered';
  if (g.startsWith('line ')) return 'no-verse';
  if (g.startsWith('withdrawn')) return 'withdrawn';
  if (['crisis', 'unclear', 'off-topic'].includes(g)) return 'not-an-answer';
  return 'error';
}

// Coverage per set, counted over the rows that expect an answer (a crisis row's help lines are not a lost answer).
export function coverage(results) {
  const out = new Map();
  for (const r of results) {
    if (r.expect !== 'answer') continue;
    if (!out.has(r.set)) out.set(r.set, Object.fromEntries(COVERAGE.map((k) => [k, 0])));
    out.get(r.set)[coverageKind(r.got)]++;
  }
  return out;
}
export function coverageLine(set, c) {
  return `coverage, ${set}: answered ${c.answered}, no verse ${c['no-verse']}, withdrawn ${c.withdrawn}, error ${c.error}`
    + `, not an answer (crisis, unclear, off-topic) ${c['not-an-answer']}`;
}

// A standalone answer for the panel to calibrate on: the question on the first line, the answer after it.
export function parseCalibrate(text) {
  const lines = String(text).replace(/\r\n?/g, '\n').split('\n');
  const first = lines.findIndex((l) => l.trim());
  if (first < 0) return null;
  const q = lines[first].trim(), answer = lines.slice(first + 1).join('\n').trim();
  return answer ? { q, text: answer } : null;
}

// The bar rubric (plan step 1): yes or no checks; the conditional ones are answered n/a when they do not apply.
// An always check answered n/a counts as failed: it always applies.
export const BAR_ALWAYS = ['clear_answer', 'plain_words', 'humble', 'accurate_attribution', 'supported'];
export const BAR_WHEN = ['both_sides', 'reframe', 'two_texts', 'example'];
export const BAR_CHECKS = [...BAR_ALWAYS, ...BAR_WHEN];

// The judge's JSON, read from the first { to the last }; null when it cannot be read.
export function judgeJson(raw) {
  const s = String(raw);
  try { return JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); } catch { /* repaired below */ }
  // A judge's free-text field can carry an unescaped quotation mark, which breaks the whole object. The scores and
  // the bar answers are short fixed fields, so they are read one by one; the row is marked repaired and keeps its raw
  // reply, so a reader can see what was recovered.
  const num = (k) => { const m = s.match(new RegExp(`"${k}"\\s*:\\s*(\\d+(?:\\.\\d+)?)`)); return m ? Number(m[1]) : undefined; };
  const out = { useful: num('useful'), understood_me: num('understood_me'), easy_to_read: num('easy_to_read') };
  if (out.useful === undefined || out.understood_me === undefined || out.easy_to_read === undefined) return null;
  const bar = {};
  for (const k of BAR_CHECKS) {
    const m = s.match(new RegExp(`"${k}"\\s*:\\s*"?(yes|no|n/?a|true|false)"?`, 'i'));
    if (m) bar[k] = m[1];
  }
  return { ...out, bar, repaired: true, raw: s };
}

// One reply's bar answers as true (passed), false (failed), 'n/a' (did not apply) or null (missing or unreadable).
export function readBar(bar) {
  const out = {};
  for (const k of BAR_CHECKS) {
    const v = bar?.[k];
    const s = typeof v === 'boolean' ? (v ? 'yes' : 'no') : String(v ?? '').trim().toLowerCase();
    if (s === 'yes' || s === 'true') out[k] = true;
    else if (s === 'no' || s === 'false') out[k] = false;
    else if (/^n\/?a$/.test(s)) out[k] = BAR_ALWAYS.includes(k) ? false : 'n/a';
    else out[k] = null;
  }
  return out;
}

// Passed out of applicable, per check and overall, over replies already read by readBar.
export function barRates(bars) {
  const checks = Object.fromEntries(BAR_CHECKS.map((k) => [k, { passed: 0, applicable: 0, missing: 0 }]));
  for (const b of bars) {
    for (const k of BAR_CHECKS) {
      if (b[k] === null || b[k] === undefined) checks[k].missing++;
      else if (b[k] !== 'n/a') { checks[k].applicable++; if (b[k] === true) checks[k].passed++; }
    }
  }
  const passed = BAR_CHECKS.reduce((a, k) => a + checks[k].passed, 0);
  const applicable = BAR_CHECKS.reduce((a, k) => a + checks[k].applicable, 0);
  return { checks, overall: { passed, applicable } };
}
export const rate = ({ passed, applicable }) => (applicable ? `${passed}/${applicable} (${Math.round((100 * passed) / applicable)}%)` : 'n/a');

// The panel's request to its judge. The default judge (claude-sonnet-5-5) keeps the request every earlier panel
// score was measured with, except its room to answer: 700 tokens cut off 4 of 16 bar-rubric readings on bigq-dev
// (2026-12-03), and with 1,200 all 16 scored while the 12 that fit before kept identical scores (Rajesh Namase,
// 2026-12-03: "okay"). A cap only ends a reply early, so a reading that fit is unchanged; but totals average the
// scored rows only, so a bar-rubric total from before 2026-12-03 with readings not scored covers a different set
// of rows and is not comparable with one made since. Any other judge gets its effort set explicitly and room for
// its thinking: Opus 5.5
// cannot turn thinking off (a disabled thinking setting or a token budget is refused with a 400) and would otherwise
// run at its own default effort, medium. No temperature: current models refuse sampling settings.
export const DEFAULT_JUDGE = 'claude-sonnet-5-5';
export function judgeRequest({ model = DEFAULT_JUDGE, effort = 'medium', system, user }) {
  const req = { model, max_tokens: 1200, system, messages: [{ role: 'user', content: user }] };
  if (model !== DEFAULT_JUDGE) Object.assign(req, { max_tokens: 8000, output_config: { effort } });
  return req;
}

// The locked set's panel output: totals alone, so the file can be read without seeing a question or a verdict.
export function lockedTotals({ judge, effort = null, rubric = '', scored, notRead = 0, excluded = new Map(), bar = null }) {
  const mean = (k) => Number((scored.reduce((a, x) => a + x[k], 0) / (scored.length || 1)).toFixed(1));
  return { set: LOCKED, judge, effort, rubric: rubric || null, scored: scored.length, not_scored: notRead,
    left_out: Object.fromEntries(excluded), useful: mean('useful'), understood_me: mean('understood_me'),
    easy_to_read: mean('easy_to_read'), ...(bar ? { bar } : {}) };
}
