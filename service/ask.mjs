// The answer service: one handler that takes a person's question and streams back the guide's answer,
// checked line by line before any line leaves. The plan behind it is docs/ask/guide-rules.md (what the
// model is told) and the README's "Answer service" section (what the code holds it to).
//
// Nothing here imports the Anthropic SDK. The model client is passed in, so the same handler runs inside
// the Cloudflare function, the local server and the tests, and the tests need no network and no package.
// The client is used only through two calls the official SDK documents: messages.create (the picker) and
// messages.stream (the writer), whose events are read as they arrive.

import { answerFor, indexAsk } from '../web/js/ask.js';

// Limits. A question longer than this is not an everyday question, and the caps keep the whole prompt
// (rules, pack of at most 240,000 characters, two earlier turns, the question) under 100,000 tokens,
// above which the reading model's price rises fivefold.
export const MAX_QUESTION = 600;
export const MAX_REPLY = 3000;   // one earlier answer as the page received it
export const MAX_TURNS = 2;      // earlier turns remembered for one visit
export const MAX_BODY = 16_000;  // bytes of request body

// Models and what they cost, USD per million tokens at list price (Claude API guidance, prices cached
// 2026-11-03). Cache reads and five-minute cache writes are multiples of the input rate. The reading
// model's prompts above `long` tokens bill at the higher card.
export const PRICES = {
  'claude-haiku-5-5': { in: 0.10, out: 0.50, longIn: 0.50, longOut: 2.50, long: 100_000, read: 0.1, write: 1.25 },
  'claude-sonnet-5-5': { in: 2.00, out: 10.00, read: 0.05, write: 1.25 },
};
export const MODELS = { picker: 'claude-haiku-5-5', writer: 'claude-sonnet-5-5', single: 'claude-haiku-5-5' };
export const MODES = ['picker+writer', 'single'];

const KINDS = new Set(['answer', 'crisis', 'unclear', 'off-topic']);
const LABEL = /^(KIND|READING|STEP|NEXT|ASK|SAY):\s*(.*)$/;
const MARK = /\[\[\s*(s?)(\d{1,5})\s*\]\]/g;   // the same mark web/js/guide.js reads
const MAX_LINE_MARKS = 3, MAX_SAYINGS = 1;      // the rules allow two or three lines and one saying
const LONG_QUOTE = 8;                            // words inside quotation marks that read as a quoted passage
const INDIC = /[\u0900-\u0DFF\u1CD0-\u1CFF\uA8E0-\uA8FF]/;   // Devanagari and the other Indic scripts
const IAST = /[āīūṛṝḷḹṅṭḍṇśṣṃṁḥĀĪŪṚṜḶḸṄṬḌṆŚṢṂṀḤ]/;           // Sanskrit in Roman letters with its marks
// A verse number written in prose: "chapter 2", "verse 47", "BG 2.47". Text names come from the pack.
const NUMBERED = /\b(?:chapters?|verses?|slokas?|shlokas?|cantos?|stanzas?|sutras?|mantras?)\s+\d+/i;
const SHORT_REF = /\b(?:BG|CN|VN|UG|KN|YV)\s*\d+\s*[.:]\s*\d+/;

// The narrowed pack the writer reads opens with this, so it knows why it sees so few lines.
const NARROWED = 'This pack is narrowed to the lines chosen for this question. Quote only these.';

// ---------------------------------------------------------------------------------------------------------
// The pack, read once: its build id, its lines and sayings by number, and the names of the texts it quotes.

export function readPack(text) {
  const rows = String(text).split('\n');
  const build = /^BUILD (\S+)$/.exec(rows[0] || '')?.[1];
  if (!build) throw new Error('the pack does not start with its BUILD line');
  const lines = new Map(), sayings = new Map(), names = new Set();
  let section = '';
  for (const row of rows) {
    if (row.startsWith('LINES:')) { section = 'lines'; continue; }
    if (row.startsWith('SAYINGS FROM OTHER TRADITIONS:')) { section = 'sayings'; continue; }
    if (!row.trim()) { section = ''; continue; }
    if (section === 'lines') {
      const m = /^(\d+) \| ([^|]+) \|/.exec(row);
      if (!m) continue;
      lines.set(Number(m[1]), row);
      // "Bhagavad Gita 2.47" gives Bhagavad and Gita; lowercase words such as "selection" are not names.
      for (const w of m[2].replace(/[\s\d.:,-]+$/, '').split(/\s+/)) if (/^[A-Z][a-z]{3,}$/.test(w)) names.add(w);
    } else if (section === 'sayings') {
      const m = /^s(\d+) \|/.exec(row);
      if (m) sayings.set(Number(m[1]), row);
    }
  }
  const words = [...names].sort().join('|');
  // A text name with a dotted number ("Gita 2.47") or a chapter ("Gita chapter 2"); "yoga 20 minutes" is not one.
  const prose = words ? new RegExp(`\\b(?:${words})\\s+(?:chapter\\s+\\d+|\\d+\\s*[.:]\\s*\\d+)`, 'i') : null;
  return { build, text: String(text), lines, sayings, prose };
}

// ---------------------------------------------------------------------------------------------------------
// The line checks. A line is judged only once it is finished, so a mark split across two pieces of the
// stream is whole by the time it is read. Returns what may be shown and why anything was dropped.

const fold = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const words = (s) => fold(s).replace(/[^a-z0-9' ]+/g, ' ').replace(/\s+/g, ' ').trim();
const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

// `names` is the list given at start (never written in the repo): any line that carries one is dropped.
export function namesPattern(names) {
  const list = (names || []).map((n) => fold(n).trim()).filter(Boolean);
  return list.length ? new RegExp(`(?:^|[^a-z0-9])(?:${list.map(escape).join('|')})(?:$|[^a-z0-9])`) : null;
}

export function lineChecker({ pack, known, names, question }) {
  let buf = '';
  const lineMarks = new Set(), sayingMarks = new Set();
  const asked = ' ' + words(question) + ' ';

  // The prose of a line, marks taken out: what code can catch of scripture typed by the model.
  function fault(prose) {
    if (INDIC.test(prose)) return 'script';
    if (IAST.test(prose.normalize('NFC'))) return 'diacritics';
    if ((pack.prose && pack.prose.test(prose)) || NUMBERED.test(prose) || SHORT_REF.test(prose)) return 'reference';
    for (const m of prose.matchAll(/"([^"]+)"|“([^”]+)”|‘([^’]+)’/g)) {
      const said = words(m[1] || m[2] || m[3]);
      // Saying back the person's own words is how an answer shows it heard them; anything else this long is a quote.
      if (said.split(' ').length >= LONG_QUOTE && !asked.includes(' ' + said + ' ')) return 'quotation';
    }
    if (names && names.test(fold(prose))) return 'name';
    return '';
  }

  function check(raw) {
    const line = raw.replace(/\r$/, '').trim();
    if (!line || line.startsWith('```')) return { lines: [''] };
    if (/^KIND:/.test(line)) return { lines: [line] };
    const kept = [];
    let unknown = false;
    const prose = line.replace(MARK, (all, s, n) => {
      const num = Number(n), set = s ? sayingMarks : lineMarks, cap = s ? MAX_SAYINGS : MAX_LINE_MARKS;
      const ok = (s ? known.sayings : known.lines).has(num);
      if (!ok) unknown = true;
      else if (!set.has(num) && set.size < cap) { set.add(num); kept.push(`[[${s}${num}]]`); }
      return ' ';
    }).replace(/\s+/g, ' ').trim();
    // A broken mark ("[[Gita 2.47]]", "[[412") is never shown, nor is the sentence around it.
    const why = /\[\[|\]\]/.test(prose) ? 'mark' : fault(prose);
    if (why) return { lines: kept, dropped: why };
    // A mark belongs on its own line; one written inside a sentence is given its own line after it.
    return { lines: prose ? [prose, ...kept] : kept, dropped: unknown ? 'mark' : undefined };
  }

  return {
    push(text) {
      buf += text;
      const parts = buf.split('\n');
      buf = parts.pop();
      return parts.map(check);
    },
    end() {
      const last = buf;
      buf = '';
      return last.trim() ? [check(last)] : [];
    },
  };
}

// ---------------------------------------------------------------------------------------------------------
// Signed earlier turns. The page sends back the last answers with the signature each came with; a turn
// the service did not write cannot be signed, so no one can put words in the guide's mouth. The build id
// is signed too, because a line number means a different line in another build.

const enc = new TextEncoder();
const b64url = (bytes) => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64url = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));

async function hmacKey(secret) {
  return crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}
const turnBytes = (build, q, a) => enc.encode(JSON.stringify([build, q, a]));

// ---------------------------------------------------------------------------------------------------------
// The question log: thirty days, no address, no identity. Emails and long digit runs (phone, account and
// card numbers) are blanked before anything is stored.

export function redact(text) {
  return String(text)
    .replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g, '[email]')
    .replace(/\+?\d(?:[\s\-.()]?\d){5,}/g, '[number]');
}

export function cost(model, usage) {
  const p = PRICES[model];
  const input = usage.input_tokens || 0, write = usage.cache_creation_input_tokens || 0;
  const read = usage.cache_read_input_tokens || 0, output = usage.output_tokens || 0;
  const long = p.long && input + write + read > p.long;
  const rin = long ? p.longIn : p.in, rout = long ? p.longOut : p.out;
  return (input * rin + write * rin * p.write + read * rin * p.read + output * rout) / 1e6;
}

// ---------------------------------------------------------------------------------------------------------
// The handler.
//
// makeAsk(config) returns ask(body). `body` is the parsed request: { q, build, turns: [{ q, a, sig }] }.
// ask resolves to { status, error } when nothing will be written, or { status: 200, events }, where
// `events` is an async iterable of:
//   { t: 'line', text }       a checked line of the reply, in the reply's own shape (KIND first)
//   { t: 'crisis' }           help lines only; nothing else follows
//   { t: 'withdraw', why }    discard what was shown and answer on the device (refusal, cut, empty, error...)
//   { t: 'end', turn }        the answer is whole; `turn` signs it for a follow-up question. The page sends
//                             it back as { q, a, sig }: q the question as sent, a the 'line' texts joined
//                             by newlines and trimmed, sig the `turn` value
//
// config:
//   library  { BUILD, RULES, PACK, ASK_LEX }  as tools/build_site.py writes service/library.mjs
//   client   the model client (the official SDK client, or a stand-in in tests); null switches the service off
//   mode     'picker+writer' (default) or 'single'
//   names    names no line may carry, given at start from outside the repo
//   budget   { spent(): Promise<usd>, add(usd) }: this month's spend; capUsd, stopShare: stop at 90% of $5
//   log      { put(entry) }: the thirty-day question log (the store sets the expiry)
//   turnKey  the secret that signs earlier turns
//   effort   'low' by default; tuned in phase 3. maxTokens: { picker, writer }

export function makeAsk(config) {
  const lib = config.library;
  const pack = readPack(lib.PACK);
  if (pack.build !== lib.BUILD) throw new Error(`the pack is build ${pack.build}, the library says ${lib.BUILD}`);
  const mode = config.mode || 'picker+writer';
  if (!MODES.includes(mode)) throw new Error(`unknown mode: ${mode}`);
  const models = { ...MODELS, ...config.models };
  for (const m of mode === 'single' ? [models.single] : [models.picker, models.writer]) {
    if (!PRICES[m]) throw new Error(`no price for ${m}: the budget could not hold`);
  }
  if (!config.turnKey) throw new Error('a turn key is needed to sign earlier turns');
  const engine = indexAsk(lib.ASK_LEX);
  const names = namesPattern(config.names);
  const capUsd = config.capUsd ?? 5, stopShare = config.stopShare ?? 0.9;
  const effort = config.effort || 'low';
  const maxTokens = { picker: 4000, writer: 8000, ...config.maxTokens };
  const all = { lines: new Set(pack.lines.keys()), sayings: new Set(pack.sayings.keys()) };
  const keyP = hmacKey(config.turnKey);
  const now = config.now || (() => new Date());

  // The cached prefix: the same bytes for every question, so a second question within five minutes reads
  // the pack from the cache. Nothing that varies (the question, the turns, a date) is ever placed in it.
  const libraryBlock = { type: 'text', text: lib.RULES + '\n\n' + lib.PACK, cache_control: { type: 'ephemeral' } };
  const rulesBlock = { type: 'text', text: lib.RULES, cache_control: { type: 'ephemeral' } };

  async function verified(turns) {
    if (turns === undefined) return [];
    if (!Array.isArray(turns) || turns.length > MAX_TURNS) return null;
    const key = await keyP;
    for (const t of turns) {
      if (!t || typeof t.q !== 'string' || typeof t.a !== 'string' || typeof t.sig !== 'string') return null;
      if (!t.q.trim() || t.q.length > MAX_QUESTION || t.a.length > MAX_REPLY || !/^[A-Za-z0-9_-]{20,100}$/.test(t.sig)) return null;
      let sig;
      try { sig = unb64url(t.sig); } catch { return null; }
      if (!(await crypto.subtle.verify('HMAC', key, sig, turnBytes(lib.BUILD, t.q, t.a)))) return null;
    }
    return turns;
  }

  return async function ask(body) {
    if (!body || typeof body !== 'object' || typeof body.q !== 'string' || typeof body.build !== 'string') {
      return { status: 400, error: 'bad' };
    }
    const q = body.q.trim();
    if (!q) return { status: 400, error: 'bad' };
    // A crisis phrasing gets the help lines before anything else is looked at, so a direct call with any
    // build id still cannot reach the model with it. Nothing about it is logged.
    if (answerFor(engine, q).crisis) return { status: 200, events: once({ t: 'crisis' }) };
    if (body.build !== lib.BUILD) return { status: 409, error: 'build' };
    if (q.length > MAX_QUESTION) return { status: 413, error: 'length' };
    const turns = await verified(body.turns);
    if (!turns) return { status: 400, error: 'turns' };
    if (!config.client) return { status: 503, error: 'off' };
    if ((await config.budget.spent()) >= capUsd * stopShare) return { status: 503, error: 'budget' };

    const messages = [];
    for (const t of turns) messages.push({ role: 'user', content: t.q }, { role: 'assistant', content: t.a });
    messages.push({ role: 'user', content: q });
    return { status: 200, events: answer(q, messages) };
  };

  async function* answer(q, messages) {
    const record = { day: now().toISOString().slice(0, 10), q: redact(q), mode, follow: messages.length > 1, kind: '', dropped: 0, usd: 0 };
    let crisis = false;
    const spend = async (model, usage) => {
      const usd = cost(model, usage);
      record.usd += usd;
      await config.budget.add(usd);
    };
    try {
      if (mode === 'single') {
        const r = yield* write(models.single, [libraryBlock], messages, all, q, spend, record);
        crisis = r === 'crisis';
        return;
      }
      // The picker reads the whole pack and names the lines that fit; the writer sees only those.
      let picked;
      try {
        picked = await config.client.messages.create({
          model: models.picker, max_tokens: maxTokens.picker, output_config: { effort },
          system: [libraryBlock, { type: 'text', text: lib.PICKER }], messages,
        });
      } catch {
        record.kind = 'error';
        yield { t: 'withdraw', why: 'error' };
        return;
      }
      if (picked.usage) await spend(models.picker, picked.usage);
      // Check the stop reason before reading the content: a refusal may leave it empty or partial.
      if (picked.stop_reason === 'refusal') { record.kind = 'refusal'; yield { t: 'withdraw', why: 'refusal' }; return; }
      const text = (picked.content || []).filter((b) => b.type === 'text').map((b) => b.text).join('');
      const choice = readPick(text, all);
      record.kind = choice.kind || 'malformed';
      if (choice.kind === 'crisis') { crisis = true; yield { t: 'crisis' }; return; }
      if (choice.kind === 'unclear' || choice.kind === 'off-topic') {
        // A short kind needs no writer: the picker's own line is checked and passed on.
        yield* pass(text, all, q, record);
        return;
      }
      if (choice.kind !== 'answer' || !choice.lines.length) { yield { t: 'withdraw', why: choice.kind ? 'empty' : 'malformed' }; return; }
      const narrowed = [`BUILD ${lib.BUILD}`, NARROWED, '', 'LINES: number | reference | meaning', ...choice.lines.map((n) => pack.lines.get(n)), '',
        ...(choice.sayings.length ? ['SAYINGS FROM OTHER TRADITIONS: number | who | meaning', ...choice.sayings.map((n) => pack.sayings.get(n)), ''] : [])].join('\n');
      const known = { lines: new Set(choice.lines), sayings: new Set(choice.sayings) };
      const r = yield* write(models.writer, [rulesBlock, { type: 'text', text: narrowed }], messages, known, q, spend, record);
      crisis = r === 'crisis';
    } finally {
      // A crisis is never logged, whichever net caught it.
      if (!crisis && config.log) await config.log.put({ ...record, build: lib.BUILD, usd: Math.round(record.usd * 1e6) / 1e6 });
    }
  }

  // Streams one written reply through the line checks. Returns 'crisis' when the reply's kind was crisis.
  async function* write(model, system, messages, known, q, spend, record) {
    const check = lineChecker({ pack, known, names, question: q });
    const usage = {};
    let stop = '', kind = '', shown = [], paragraphs = 0, marks = 0, asks = 0;
    let stream;
    // Each checked line is held to the reply's shape: KIND first, and nothing shown before it.
    const take = function* (results) {
      for (const r of results) {
        if (r.dropped) record.dropped++;
        for (let text of r.lines) {
          if (!kind) {
            if (!text) continue;
            const k = /^KIND:\s*(.*)$/.exec(text);
            kind = k && KINDS.has(k[1].trim().toLowerCase()) ? k[1].trim().toLowerCase() : 'malformed';
            record.kind = kind;
            if (kind === 'crisis' || kind === 'malformed') return;
            text = `KIND: ${kind}`;   // the page reads one spelling
          } else if (/^KIND:/.test(text)) continue;   // a second KIND line changes nothing
          if (/^\[\[s?\d+\]\]$/.test(text)) marks++;
          else if (/^(ASK|SAY):\s*\S/.test(text)) asks++;
          else if (text && !LABEL.test(text)) paragraphs++;
          shown.push(text);
          yield { t: 'line', text };
        }
      }
    };
    try {
      stream = config.client.messages.stream({ model, max_tokens: maxTokens.writer, output_config: { effort }, system, messages });
      for await (const ev of stream) {
        if (ev.type === 'message_start' && ev.message?.usage) Object.assign(usage, ev.message.usage);
        else if (ev.type === 'message_delta') {
          if (ev.delta?.stop_reason) stop = ev.delta.stop_reason;
          if (ev.usage?.output_tokens !== undefined) usage.output_tokens = ev.usage.output_tokens;
        } else if (ev.type === 'content_block_delta' && ev.delta?.type === 'text_delta') {
          yield* take(check.push(ev.delta.text));
          if (kind === 'crisis' || kind === 'malformed') break;   // stop reading: nothing more will be shown
        }
      }
      if (kind !== 'crisis' && kind !== 'malformed') yield* take(check.end());
    } catch {
      record.kind = 'error';
      yield { t: 'withdraw', why: 'error' };
      return '';
    } finally {
      if (usage.input_tokens !== undefined || usage.output_tokens !== undefined) await spend(model, usage);
    }
    if (kind === 'crisis') { yield { t: 'crisis' }; return 'crisis'; }
    let why = '';
    if (stop === 'refusal') why = 'refusal';
    else if (stop === 'max_tokens') why = 'cut';
    else if (kind === 'malformed' || !kind) why = 'malformed';
    else if (kind === 'answer' ? !paragraphs || !marks : !asks) why = 'empty';
    if (why) { record.kind = why === 'malformed' ? 'malformed' : record.kind; record.withdrawn = why; yield { t: 'withdraw', why }; return ''; }
    const reply = shown.join('\n').trim();
    const sig = await crypto.subtle.sign('HMAC', await keyP, turnBytes(lib.BUILD, q, reply));
    yield { t: 'end', turn: b64url(sig) };
    return '';
  }

  // The picker's short reply (unclear, off-topic) shown as it is, through the same checks.
  async function* pass(text, known, q, record) {
    const check = lineChecker({ pack, known, names, question: q });
    const shown = [];
    let asks = 0;
    for (const r of [...check.push(text + '\n')]) {
      if (r.dropped) record.dropped++;
      for (const line of r.lines) {
        if (!/^(KIND|ASK|SAY):/.test(line)) continue;   // the short kinds carry nothing else
        if (/^(ASK|SAY):\s*\S/.test(line)) asks++;
        shown.push(line);
      }
    }
    if (!asks) { yield { t: 'withdraw', why: 'empty' }; return; }
    for (const line of shown) yield { t: 'line', text: line };
    const reply = shown.join('\n');
    yield { t: 'end', turn: b64url(await crypto.subtle.sign('HMAC', await keyP, turnBytes(lib.BUILD, q, reply))) };
  }
}

// The picker's reply: KIND, then LINES and SAYING for an answer. Only marks the pack holds survive, at
// most three lines and one saying, each once.
export function readPick(text, known) {
  const out = { kind: '', lines: [], sayings: [] };
  for (const raw of String(text).split('\n')) {
    const line = raw.trim();
    const m = /^(KIND|LINES|SAYING):\s*(.*)$/.exec(line);
    if (!m) continue;
    if (m[1] === 'KIND') { if (!out.kind) out.kind = KINDS.has(m[2].trim().toLowerCase()) ? m[2].trim().toLowerCase() : ''; continue; }
    for (const tok of m[2].split(/[,\s]+/)) {
      const t = /^(?:\[\[)?(s?)(\d{1,5})(?:\]\])?$/.exec(tok);
      if (!t) continue;
      const n = Number(t[2]);
      if (m[1] === 'LINES' && !t[1] && known.lines.has(n) && !out.lines.includes(n) && out.lines.length < MAX_LINE_MARKS) out.lines.push(n);
      if (m[1] === 'SAYING' && t[1] && known.sayings.has(n) && !out.sayings.includes(n) && out.sayings.length < MAX_SAYINGS) out.sayings.push(n);
    }
  }
  return out;
}

async function* once(...events) { yield* events; }

// ---------------------------------------------------------------------------------------------------------
// HTTP, for both wrappers: a Request in, a Response out, the answer as one JSON object per line. The
// handler is given the parsed body only: no address, header or cookie reaches it, so none can be logged.

export async function handleRequest(ask, request) {
  const json = (status, value) => new Response(JSON.stringify(value), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
  if (request.method !== 'POST') return json(405, { error: 'method' });
  if (Number(request.headers.get('content-length')) > MAX_BODY) return json(413, { error: 'length' });
  const raw = await request.text();
  if (enc.encode(raw).length > MAX_BODY) return json(413, { error: 'length' });
  let body;
  try { body = JSON.parse(raw); } catch { return json(400, { error: 'bad' }); }
  const result = await ask(body);
  if (result.error) return json(result.status, { error: result.error });
  const it = result.events[Symbol.asyncIterator]();
  const stream = new ReadableStream({
    async pull(controller) {
      try {
        const { value, done } = await it.next();
        if (done) controller.close();
        else controller.enqueue(enc.encode(JSON.stringify(value) + '\n'));
      } catch {
        controller.enqueue(enc.encode(JSON.stringify({ t: 'withdraw', why: 'error' }) + '\n'));
        controller.close();
      }
    },
    async cancel() { await it.return?.(); },
  });
  return new Response(stream, { status: 200, headers: { 'content-type': 'application/x-ndjson; charset=utf-8', 'cache-control': 'no-store' } });
}
