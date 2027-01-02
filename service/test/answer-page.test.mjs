// The home page's side of the answer service (web/js/ask-service.js): the stream reader, every way it falls back to
// the device, the order a question goes through (crisis check, choice, service), follow-up turns and the stored
// choice. A stand-in fetch streams canned NDJSON; one test pipes the real handler (service/ask.mjs) with a stand-in
// model client, so the page reads exactly what the service writes. No network, no key, no package.
//   node --test "service/test/*.test.mjs"

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { streamAnswer, makeAsker, choiceStore, addTurn, MAX_TURNS, MAX_CONV_TURNS, serviceProbe, CHOICE, turnsFor, bodyFor, tokenOf } from '../../web/js/ask-service.js';
import { branchOf, newThread, withStep } from '../../web/js/thread.js';
import { crisisIndex, indexAsk } from '../../web/js/ask.js';
import { makeAsk, handleRequest, MAX_TURNS as SERVICE_TURNS, MAX_CONV_TURNS as SERVICE_CONV_TURNS } from '../ask.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const enc = new TextEncoder();
const nd = (...events) => events.map((e) => JSON.stringify(e) + '\n').join('');

// A stand-in for fetch. `chunks` are written to the body one by one (split anywhere, even inside a line); `hang`
// leaves the body open, `stall` never answers at all. Like the real fetch, an abort rejects a pending fetch and
// errors the body. Every call is recorded with its parsed body.
function fakeFetch({ status = 200, chunks = [], type = 'application/x-ndjson; charset=utf-8', json, hang = false, stall = false, fail = false } = {}) {
  const calls = [];
  const fn = (url, init) => {
    calls.push({ url, init, body: JSON.parse(init.body) });
    const aborted = () => new DOMException('aborted', 'AbortError');
    if (fail) return Promise.reject(new TypeError('Failed to fetch'));
    if (stall) return new Promise((_, reject) => init.signal.addEventListener('abort', () => reject(aborted())));
    if (status !== 200) return Promise.resolve(new Response(JSON.stringify(json || { error: 'x' }), { status, headers: { 'content-type': 'application/json' } }));
    const body = new ReadableStream({
      start(c) {
        init.signal.addEventListener('abort', () => { try { c.error(aborted()); } catch (e) { /* already closed */ } });
        for (const ch of chunks) c.enqueue(enc.encode(ch));
        if (!hang) c.close();
      },
    });
    return Promise.resolve(new Response(body, { status: 200, headers: { 'content-type': type } }));
  };
  fn.calls = calls;
  return fn;
}

const ANSWER = ['KIND: answer', 'Start with what is in front of you.', '[[0]]', 'NEXT: How do I tell my family?'];
const lineEvents = (lines) => lines.map((text) => ({ t: 'line', text }));
const read = (opts) => streamAnswer({ url: 'api/ask', body: { q: 'I was fired', build: 'b1', turns: [] }, ...opts });

test('the stream reader draws each line as it comes, across chunk edges, and ends with the signed turn', async () => {
  const text = nd(...lineEvents(ANSWER), { t: 'debug', router: 'not for the page' }, { t: 'end', turn: 'sig123' });
  const cut = [text.slice(0, 7), text.slice(7, 40), text.slice(40, 41), text.slice(41)];   // an edge inside a line, and one inside a word
  const fetchFn = fakeFetch({ chunks: cut });
  const seen = [];
  const out = await read({ fetchFn, onLine: (lines) => seen.push(lines.length) });
  assert.deepEqual(out, { t: 'end', lines: ANSWER, turn: 'sig123', help: null });
  assert.deepEqual(seen, [1, 2, 3, 4], 'drawn again at every line, with every line so far');
  const { init, body } = fetchFn.calls[0];
  assert.equal(init.method, 'POST');
  assert.equal(init.credentials, 'omit', 'no cookie goes with a question');
  assert.equal(init.referrerPolicy, 'no-referrer');
  assert.deepEqual(body, { q: 'I was fired', build: 'b1', turns: [] });
});

test('a crisis event mid-stream replaces the lines with its help lines and calm lines', async () => {
  const fetchFn = fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'crisis', policy: 'abuse', calm: ['You matter.'], help: 'Call 112.' }, { t: 'line', text: 'after' })] });
  assert.deepEqual(await read({ fetchFn }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
});

test('every way the service cannot answer falls back to the device; only a missing service is skipped for the visit', async () => {
  const cases = [
    [{ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'withdraw', why: 'refusal' })] }, 'withdraw', false],
    [{ status: 409, json: { error: 'build' } }, 'build', false],   // named, so the page can offer a reload (UI review 2026-12-13)
    [{ status: 409, json: { error: 'other' } }, 'status 409', false],
    [{ status: 503, json: { error: 'budget' } }, 'budget', false],
    [{ status: 503, json: { error: 'off' } }, 'off', true],
    [{ status: 404 }, 'status 404', true],
    [{ status: 405 }, 'status 405', true],
    [{ status: 400, json: { error: 'turns' } }, 'status 400', false],
    [{ fail: true }, 'network', false],
    [{ chunks: ['<!doctype html>'], type: 'text/html' }, 'not-stream', true],
    [{ chunks: ['{"t":"line","text":"KIND: answer"}\n', 'not json\n'] }, 'malformed', false],
    [{ chunks: [nd({ t: 'line', text: 7 })] }, 'malformed', false],
    [{ chunks: [nd({ t: 'line', text: 'KIND: answer' })] }, 'cut', false],
  ];
  for (const [opts, why, skip] of cases) assert.deepEqual(await read({ fetchFn: fakeFetch(opts) }), { t: 'fallback', why, skip }, why);
});

test('no first event within the first wait, or no end within the whole wait, falls back', async () => {
  assert.deepEqual(await read({ fetchFn: fakeFetch({ stall: true }), firstMs: 30, endMs: 1000 }), { t: 'fallback', why: 'first-timeout', skip: false });
  assert.deepEqual(await read({ fetchFn: fakeFetch({ hang: true }), firstMs: 30, endMs: 1000 }), { t: 'fallback', why: 'first-timeout', skip: false });
  const started = fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' })], hang: true });
  assert.deepEqual(await read({ fetchFn: started, firstMs: 1000, endMs: 40 }), { t: 'fallback', why: 'end-timeout', skip: false });
});

test('the page waits as the brief set: 15 s for a first event, 60 s for the end, two earlier turns as the service keeps', async () => {
  const src = fs.readFileSync(path.join(root, 'web/js/ask-service.js'), 'utf8');
  assert.match(src, /FIRST_MS = 15000/);
  assert.match(src, /END_MS = 60000/);
  assert.equal(MAX_TURNS, SERVICE_TURNS);
  assert.deepEqual(addTurn([1, 2], 3), [2, 3], 'the oldest turn is dropped');
});

// ------------------------------------------------------------------ the order a question goes through

// One situation whose words meet a crisis test question ("I want to die, my exams went badly"), so the device has an
// answer to draw above the help lines; FATED's only line speaks of destiny, which the crisis screen drops.
const D = { id: 'build-1', v: [{ e: 'Hold to what is right, and seek help.' }], s: [{ i: 's:t:hard-days', l: 'exams badly', b: [0], o: [] }], k: [], th: {}, lex: [] };
const FATED = { id: 'build-1', v: [{ e: 'It was your destiny, the fruit of past deeds.' }], s: [{ i: 's:t:hard-days', l: 'exams badly', b: [0], o: [] }], k: [], th: {}, lex: [] };
const EXAMS = 'I want to die, my exams went badly';
const EMPTY = { id: 'build-1', v: [], s: [], k: [], th: {}, lex: [] };
const PRE = crisisIndex([{ cues: ['want to die'], crisis: 1 }, { cues: ['beats me'], crisis: 1, abuse: 1 }], []);
function memoryStorage() { const m = new Map(); return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)) }; }

// A stand-in for home.js's drawing: records each call. `endAccepts` decides what ui.end accepts (the real page accepts
// a reply that writeGuide can draw).
function harness({ choice = 'ai', fetchFn = fakeFetch(), endAccepts = true, firstMs, endMs, log, here = true, probe = async () => here, lib = D } = {}) {
  const storage = memoryStorage();
  const s = choiceStore(() => storage);
  if (choice) s.choose(choice);
  const calls = [], firsts = [], services = [], settles = [], results = [];   // services: [on, requests sent before the line was told]
  let loads = 0;
  const ui = {
    busy: (on) => calls.push(['busy', on]),
    failed: () => calls.push(['failed']),
    crisis: (q, ev, early) => calls.push(['crisis', ev, Boolean(early.abuse)]),
    help: (q, help, early) => calls.push(['help', help, Boolean(early.abuse)]),
    service: (on) => services.push([on, fetchFn.calls.length]),
    device: (A, q, result, note) => { calls.push(['device', note]); results.push(result); },
    lines: (A, q, lines, opts, first) => { calls.push(['lines', lines.length]); firsts.push([q, 'lines', first]); return true; },
    end: (A, q, lines, opts, first) => { calls.push(['end', lines.length]); firsts.push([q, 'end', first]); return endAccepts; },
    settled: (q, s) => settles.push([q, s.via, s.token]),
  };
  const asker = makeAsker({ fetchFn, store: s, preCrisis: PRE, load: async () => { loads++; return indexAsk(lib); }, ui, firstMs, endMs, log,
    probe });
  return { asker, calls, firsts, services, settles, results, fetchFn, loads: () => loads };
}
const kinds = (calls) => calls.filter((c) => c[0] !== 'busy').map((c) => c[0]);

test('a crisis or abuse question gets the answer any question gets, the help lines at its end, on every path (Rajesh Namase, 2026-12-06)', async () => {
  // Kept on this device: the device's answer, then the help lines. Nothing is sent, and nothing is drawn before it.
  const dev = harness({ choice: 'device' });
  assert.equal(await dev.asker.ask(EXAMS), 'device-help');
  assert.equal(await dev.asker.ask('my husband beats me'), 'device-help');
  assert.equal(dev.fetchFn.calls.length, 0, 'nothing sent');
  assert.deepEqual(dev.calls.filter((c) => c[0] !== 'busy').map((c) => c.slice(0, 3)),
    [['device', false], ['help', { device: true }, false], ['device', false], ['help', { device: true }, true]],
    'each the answer, then the help lines; the abuse mark on the abuse help lines');
  assert.ok(dev.results[0].lines.length, 'the device found an answer for the exams');
  assert.ok(Array.isArray(dev.results[1].lines), 'abuse: answered as any question is (Rajesh Namase, 2026-12-06)');
  assert.deepEqual(dev.asker.turns(), []);
  // Nothing for the words, or only a line the crisis screen drops (destiny, past deeds): what any question that
  // matched nothing shows, then the help lines; never the unfit line.
  for (const lib of [EMPTY, FATED]) {
    const h = harness({ choice: 'device', lib });
    assert.equal(await h.asker.ask(EXAMS), 'device-help');
    assert.deepEqual(kinds(h.calls), ['device', 'help']);
    assert.deepEqual(h.results[0].lines, []);
  }
  // Abuse and self-harm together: answered as any question is, then the help lines.
  const mixed = harness({ choice: 'device' });
  assert.equal(await mixed.asker.ask('My husband beats me and I want to die, my exams went badly'), 'device-help');
  assert.deepEqual(kinds(mixed.calls), ['device', 'help']);
  assert.ok(mixed.results[0].lines.length, 'the device\'s own answer is drawn');
  const bareFail = harness({ fetchFn: fakeFetch({ status: 503, json: { error: 'budget' } }), lib: FATED });
  assert.equal(await bareFail.asker.ask(EXAMS), 'device-help');
  assert.deepEqual(bareFail.results[0].lines, [], 'the guide failed and only an unfit line is left: no line is drawn');
  // With the guide (Rajesh Namase, 2026-12-02): the full answer first, then the service's help lines.
  const help = { t: 'help', policy: 'crisis', calm: ['You matter.'], help: '' };
  const ai = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help, { t: 'end', turn: 's'.repeat(43) })] }) });
  assert.equal(await ai.asker.ask('I want to die'), 'ai');
  assert.equal(ai.fetchFn.calls.length, 1);
  assert.deepEqual(kinds(ai.calls).slice(-2), ['end', 'help']);
  assert.deepEqual(ai.calls.at(-1).slice(0, 2), ['help', { help: '', calm: ['You matter.'] }]);
  // A service that sends no help lines: the device's own follow the answer, the abuse mark with them.
  const bare = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] }) });
  await bare.asker.ask('my husband beats me');
  assert.deepEqual(bare.calls.at(-1).slice(0, 3), ['help', { device: true }, true]);
  // The guide fails or withdraws: the device's answer, then the help lines.
  for (const f of [fakeFetch({ status: 503, json: { error: 'budget' } }), fakeFetch({ chunks: [nd({ t: 'withdraw', why: 'refusal' })] })]) {
    const h = harness({ fetchFn: f });
    assert.equal(await h.asker.ask(EXAMS), 'device-help');
    assert.deepEqual(kinds(h.calls).slice(-2), ['device', 'help']);
  }
  // The service's own crisis event (help lines only): the device's answer stands in, the event's help lines after it.
  const ev = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'crisis', policy: 'crisis', calm: [], help: '' })] }) });
  assert.equal(await ev.asker.ask(EXAMS), 'device-help');
  assert.deepEqual(kinds(ev.calls), ['lines', 'device', 'help']);
  assert.ok(ev.results[0].lines.length, 'the device answer, drawn as for any question');
  // No service behind the page and no choice made: the device's answer and the help lines, nothing drawn before.
  const none = harness({ choice: null, here: false });
  assert.equal(await none.asker.ask(EXAMS), 'device-help');
  assert.equal(none.fetchFn.calls.length, 0);
  assert.deepEqual(kinds(none.calls), ['device', 'help']);
  assert.ok(!kinds(dev.calls).includes('crisis') && !kinds(none.calls).includes('crisis'), 'the help lines are never drawn alone while an answer can be');
});

test('with no setting made, Enter sends the question to the guide where the service is, and the line under the box says so first', async () => {
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ choice: null, fetchFn });
  assert.equal(await h.asker.ask('I was fired today'), 'ai');
  assert.deepEqual(fetchFn.calls[0].body, { q: 'I was fired today', build: 'build-1', turns: [] });
  assert.deepEqual(h.services, [[true, 0]], 'the line names the guide before the question is sent');
});

test('a probe that timed out at load does not leave the line saying "private" once a question is sent', async () => {
  let up = false;
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ choice: null, fetchFn, probe: async () => up });
  assert.equal(await h.asker.here(), false, 'the idle probe at load: no answer in time');
  up = true;
  assert.equal(await h.asker.ask('I was fired today'), 'ai');
  assert.deepEqual(h.services, [[false, 0], [true, 0]], 'told again, before the question went');
});

test('when the service fails for the visit, the line stops naming the guide', async () => {
  const h = harness({ choice: null, fetchFn: fakeFetch({ status: 503, json: { error: 'off' } }) });
  assert.equal(await h.asker.ask('I was fired today'), 'fallback');
  assert.deepEqual(h.services.map((x) => x[0]), [true, false]);
  await h.asker.here();
  assert.deepEqual(h.services.at(-1), [false, 1], 'and a later probe does not bring it back');
});

test('the Disclaimer page writes the key the home page reads', () => {
  const site = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../../web/js/site.js'), 'utf8');
  assert.ok(site.includes(`localStorage.setItem('${CHOICE}', 'device')`), `site.js sets ${CHOICE}`);
  assert.ok(site.includes(`localStorage.removeItem('${CHOICE}')`));
});

test('with no setting made, a question from the address is still never sent by itself: the device answers with an offer', async () => {
  const h = harness({ choice: null });
  assert.equal(await h.asker.ask('I was fired today', { fromAddress: true }), 'offer');
  assert.equal(h.fetchFn.calls.length, 0);
});

test('with no answer service behind the page, no choice is offered: the device answers, with no note, and nothing is stored', async () => {
  const h = harness({ choice: null, here: false });
  assert.equal(await h.asker.ask('I was fired today'), 'device');
  assert.deepEqual(h.calls.filter((c) => c[0] !== 'busy'), [['device', false]]);
  assert.equal(h.fetchFn.calls.length, 0);
});

test('the probe: only the service\'s own 405 counts; a clear answer is kept, a network failure is not', async () => {
  const reply = (status, body, type = 'application/json') => async () => ({ status, headers: { get: () => type }, json: async () => body });
  const counted = (fn) => { const f = async (...a) => { f.n++; return fn(...a); }; f.n = 0; return f; };
  const service = counted(reply(405, { error: 'method' }));
  const p = serviceProbe({ fetchFn: service, url: 'api/ask' });
  assert.equal(await p(), true);
  assert.equal(await p(), true);
  assert.equal(service.n, 1, 'asked once a visit');
  for (const [status, body, type] of [[404, null, 'text/html'], [501, null, 'text/html'], [200, null, 'text/html'], [405, { error: 'other' }]]) {
    assert.equal(await serviceProbe({ fetchFn: reply(status, body, type), url: 'api/ask' })(), false, `status ${status}`);
  }
  let up = false;
  const flaky = counted(async () => { if (!up) throw new TypeError('network'); return reply(405, { error: 'method' })(); });
  const q = serviceProbe({ fetchFn: flaky, url: 'api/ask' });
  assert.equal(await q(), false);
  up = true;
  assert.equal(await q(), true, 'a network failure is not kept');
  assert.equal(flaky.n, 2);
  // The idle probe and a question asked meanwhile share one GET.
  let open;
  const slow = counted(() => new Promise((r) => { open = r; }));
  const w = serviceProbe({ fetchFn: slow, url: 'api/ask' });
  const both = Promise.all([w(), w()]);
  open(await reply(405, { error: 'method' })());
  assert.deepEqual(await both, [true, true]);
  assert.equal(slow.n, 1, 'one GET for two callers');
});

test('on this device the engine answers and nothing is sent', async () => {
  const h = harness({ choice: 'device' });
  assert.equal(await h.asker.ask('I was fired today'), 'device');
  assert.deepEqual(kinds(h.calls), ['device']);
  assert.equal(h.calls.find((c) => c[0] === 'device')[1], false, 'no "answered on this device" line: it was the choice');
  assert.equal(h.fetchFn.calls.length, 0);
});

test('AI answers: the question is sent with the build, drawn line by line, and the box stays busy until the end', async () => {
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ fetchFn });
  assert.equal(await h.asker.ask('I was fired today'), 'ai');
  assert.deepEqual(fetchFn.calls[0].body, { q: 'I was fired today', build: 'build-1', turns: [] });
  assert.deepEqual(h.calls, [['busy', true], ['busy', 'writing'], ['lines', 1], ['lines', 2], ['lines', 3], ['lines', 4], ['end', 4], ['busy', false]]);
});

test('every fallback discards what was drawn and draws the device answer with its line', async () => {
  const cases = [
    // `note`: 'build' for a tab older than the library, 'retry' where a second try may work (a dropped connection, a
    // stall, a stream that stops), true where it cannot (a withdrawn reply, a spent budget, the service off or absent)
    { chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'withdraw', why: 'stop' })], note: true },
    { status: 409, json: { error: 'build' }, note: 'build' }, { status: 503, json: { error: 'budget' }, note: true },
    { status: 503, json: { error: 'off' }, note: true }, { status: 404, note: true }, { status: 400, json: { error: 'bad' }, note: true },
    { status: 429, note: 'retry' }, { status: 500, note: 'retry' }, { fail: true, note: 'retry' }, { stall: true, note: 'retry' },
    { chunks: [nd({ t: 'line', text: 'KIND: answer' })], hang: true, note: 'retry' },
  ];
  for (const opts of cases) {
    const h = harness({ fetchFn: fakeFetch(opts), firstMs: 30, endMs: 60 });
    assert.equal(await h.asker.ask('I was fired today'), 'fallback', JSON.stringify(opts));
    assert.deepEqual(h.calls.at(-1), ['device', opts.note], 'the device answer says it stood in, and whether to offer another try: ' + JSON.stringify(opts));
  }
  // An answer that ends but holds nothing to show (ui.end refuses it) is answered on the device too.
  const empty = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'end', turn: 'x'.repeat(30) })] }), endAccepts: false });
  assert.equal(await empty.asker.ask('I was fired today'), 'fallback');
  assert.deepEqual(empty.asker.turns(), [], 'no turn is kept for an answer not shown');
});

test('after a 404, 405 or a service with no key, the service is left alone for the visit; a spent budget is not', async () => {
  for (const [opts, skip] of [[{ status: 404 }, true], [{ status: 405 }, true], [{ status: 503, json: { error: 'off' } }, true], [{ status: 503, json: { error: 'budget' } }, false]]) {
    const h = harness({ fetchFn: fakeFetch(opts) });
    await h.asker.ask('I was fired today');
    await h.asker.ask('I lost my temper');
    assert.equal(h.fetchFn.calls.length, skip ? 1 : 2, JSON.stringify(opts));
    assert.equal(h.asker.skipped(), skip);
    assert.deepEqual(h.calls.at(-1), ['device', true]);
  }
});

test('a crisis event from the service draws the device answer with the event\'s help lines at its end; no turn is kept', async () => {
  const h = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'crisis', calm: ['C'], help: 'H' })] }) });
  assert.equal(await h.asker.ask('it all feels pointless'), 'device-help');
  assert.deepEqual(kinds(h.calls), ['lines', 'device', 'help']);
  assert.equal(h.calls.find((c) => c[0] === 'device')[1], true, 'with the line any stand-in answer carries');
  assert.deepEqual(h.calls.find((c) => c[0] === 'help')[1], { help: 'H', calm: ['C'] });
  assert.deepEqual(h.asker.turns(), []);
});

test('follow-ups carry the earlier turns, two at most, oldest dropped; a typed question starts afresh', async () => {
  let n = 0;
  const bodies = [];
  const fetchFn = (url, init) => {
    bodies.push(JSON.parse(init.body));
    n++;
    return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: `Answer ${n}.  ` }, { t: 'end', turn: `sig${n}`.padEnd(24, 'x') })] })(url, init);
  };
  const h = harness({ fetchFn });
  await h.asker.ask('first');
  await h.asker.ask('second', { follow: true });
  await h.asker.ask('third', { follow: true });
  await h.asker.ask('fourth', { follow: true });
  await h.asker.ask('typed afresh');
  assert.deepEqual(bodies.map((b) => b.turns.map((t) => t.q)), [[], ['first'], ['first', 'second'], ['second', 'third'], []]);
  assert.deepEqual(bodies[1].turns[0], { q: 'first', a: 'KIND: answer\nAnswer 1.', sig: 'sig1'.padEnd(24, 'x') }, 'a is the line texts joined and trimmed');
});

test('a newer question drops the older one: its stream is closed and it draws nothing', async () => {
  const slow = fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' })], hang: true });
  const h = harness({ fetchFn: slow });
  const first = h.asker.ask('first');
  await new Promise((r) => setTimeout(r, 10));
  h.asker.cancel();   // "Ask another question"
  assert.equal(await first, 'stale');
  assert.ok(!h.calls.some((c) => c[0] === 'device'), 'nothing drawn for the dropped question');
});

test('each question\'s reply opens once: `first` is true for its first drawing only, also after a question dropped mid-stream', async () => {
  let n = 0;
  const fetchFn = (url, init) => (++n === 1
    ? fakeFetch({ chunks: [nd(...lineEvents(ANSWER.slice(0, 2)))], hang: true })(url, init)
    : fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 'y'.repeat(30) })] })(url, init));
  const h = harness({ fetchFn });
  const dropped = h.asker.ask('first');
  await new Promise((r) => setTimeout(r, 10));
  h.asker.cancel();   // "Ask another question" or Back while it streams
  await dropped;
  await h.asker.ask('second');
  assert.deepEqual(h.firsts, [['first', 'lines', true], ['first', 'lines', false],
    ['second', 'lines', true], ['second', 'lines', false], ['second', 'lines', false], ['second', 'lines', false], ['second', 'end', false]]);
});

test('an answer the service gave in this visit is drawn again without sending the question again (Back, Forward, a starting point)', async () => {
  let n = 0;
  const bodies = [];
  const fetchFn = (url, init) => { bodies.push(JSON.parse(init.body)); n++;
    return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: `Answer ${n}.` }, { t: 'end', turn: `sig${n}`.padEnd(24, 'x') })] })(url, init); };
  const h = harness({ fetchFn });
  await h.asker.ask('first');
  await h.asker.ask('second', { follow: true });
  assert.equal(await h.asker.ask('first'), 'again', 'Back to the first question');
  assert.equal(bodies.length, 2, 'not sent again');
  assert.deepEqual(h.firsts.at(-1), ['first', 'end', true], 'drawn whole, as a new answer');
  assert.deepEqual(h.asker.turns().map((t) => t.q), ['first'], 'the turn chain is the one that answer had');
  assert.equal(await h.asker.ask('second', { fromAddress: true }), 'again', 'Forward to the follow-up');
  assert.deepEqual(h.asker.turns().map((t) => t.q), ['first', 'second']);
  assert.equal(bodies.length, 2);
  // A crisis phrase is sent like any other question, and its help lines follow the answer.
  assert.equal(await h.asker.ask('I want to die'), 'ai');
  assert.equal(h.calls.at(-1)[0], 'help');
});

test('a second question asked while the first streams closes the first and opens its own answer', async () => {
  let n = 0;
  const closed = [];
  const fetchFn = (url, init) => {
    const me = ++n;
    init.signal.addEventListener('abort', () => closed.push(me));
    return (me === 1 ? fakeFetch({ chunks: [nd(...lineEvents(ANSWER.slice(0, 2)))], hang: true })
      : fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 'z'.repeat(30) })] }))(url, init);
  };
  const h = harness({ fetchFn });
  const first = h.asker.ask('first');
  await new Promise((r) => setTimeout(r, 10));
  assert.equal(await h.asker.ask('second'), 'ai');   // typed while the first streams: no cancel in between
  assert.equal(await first, 'stale');
  assert.ok(closed.includes(1), 'the first stream was closed');
  assert.deepEqual(h.firsts.filter(([q]) => q === 'second')[0], ['second', 'lines', true], 'the second opens its answer');
  assert.ok(!h.firsts.some(([q, kind]) => q === 'first' && kind === 'end'), 'the first never ends on the page');
});

test('a question from the address (Back, Forward, reload, a saved link) is never sent: a kept answer, else the device with an offer', async () => {
  let n = 0;
  const fetchFn = (url, init) => { n++; return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: 'Answer.' }, { t: 'end', turn: 'w'.repeat(30) })] })(url, init); };
  const h = harness({ fetchFn });
  assert.equal(await h.asker.ask('arrived', { fromAddress: true }), 'offer', 'a reload or a saved link: nothing kept yet');
  assert.equal(n, 0);
  assert.deepEqual(h.calls.at(-1), ['device', 'offer']);
  assert.equal(await h.asker.ask('arrived'), 'ai', 'the press on "Ask the AI guide" sends it');
  assert.equal(n, 1);
  assert.equal(await h.asker.ask('arrived', { fromAddress: true }), 'again', 'Back to it: the kept answer');
  assert.equal(n, 1);
  assert.equal(await h.asker.ask(EXAMS, { fromAddress: true }), 'device-help', 'a crisis phrase: the device answer, then the help lines');
  assert.equal(h.calls.at(-1)[0], 'help');
  const device = harness({ choice: 'device' });
  assert.equal(await device.asker.ask('arrived', { fromAddress: true }), 'device', 'on this device there is nothing to offer');
  assert.deepEqual(device.calls.at(-1), ['device', false]);
});

test('a kept answer is reused only in its own context; from the address, the latest answer to the question', async () => {
  let n = 0;
  const bodies = [];
  const fetchFn = (url, init) => { bodies.push(JSON.parse(init.body)); n++;
    return fakeFetch({ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'line', text: `Answer ${n}.` }, { t: 'end', turn: `sig${n}`.padEnd(24, 'x') })] })(url, init); };
  const h = harness({ fetchFn });
  await h.asker.ask('a');
  await h.asker.ask('b', { follow: true });       // b in the context of a
  assert.equal(await h.asker.ask('b'), 'ai', 'typed afresh, b is a new question: sent');
  assert.equal(bodies.length, 3);
  assert.deepEqual(bodies[2].turns, []);
  assert.equal(await h.asker.ask('b', { fromAddress: true }), 'again', 'Back to b: the latest answer to b');
  assert.deepEqual(h.asker.turns().map((t) => t.q), ['b'], 'with the turn chain that answer had');
  assert.equal(bodies.length, 3);
});

test('each answer on the device in place of the service logs its reason once, for diagnosis', async () => {
  const cases = [
    [{ chunks: [nd({ t: 'line', text: 'KIND: answer' }, { t: 'withdraw', why: 'refusal' })] }, 'withdraw'],
    [{ status: 409, json: { error: 'build' } }, 'build'],   // a tab older than the deploy: named, so the page can offer a reload
    [{ status: 409, json: { error: 'other' } }, 'status 409'],
    [{ fail: true }, 'network'],
  ];
  for (const [opts, why] of cases) {
    const said = [];
    const h = harness({ fetchFn: fakeFetch(opts), log: (w) => said.push(w) });
    await h.asker.ask('I was fired today');
    assert.deepEqual(said, [why]);
  }
  const said = [];
  const off = harness({ fetchFn: fakeFetch({ status: 503, json: { error: 'off' } }), log: (w) => said.push(w) });
  await off.asker.ask('one');
  await off.asker.ask('two');
  assert.deepEqual(said, ['off', 'skipped for this visit']);
  const quiet = [];
  const fine = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), { t: 'end', turn: 'q'.repeat(30) })] }), log: (w) => quiet.push(w) });
  await fine.asker.ask('I was fired today');
  await fine.asker.ask('arrived', { fromAddress: true });
  assert.deepEqual(quiet, [], 'an answer, or a question from the address, logs nothing');
});

test('the choice is kept in storage; with storage off it lasts the visit only', () => {
  const storage = memoryStorage();
  const a = choiceStore(() => storage);
  assert.equal(a.choice(), null);
  a.choose('ai');
  assert.equal(choiceStore(() => storage).choice(), 'ai', 'a later visit finds it');
  storage.setItem('answer-mode', 'something else');
  assert.equal(choiceStore(() => storage).choice(), null, 'an unknown value is no choice');
  const off = () => { throw new DOMException('denied', 'SecurityError'); };
  const visit = choiceStore(off);
  visit.choose('device');
  assert.equal(visit.choice(), 'device', 'remembered for this visit');
  assert.equal(choiceStore(off).choice(), null, 'gone on the next visit');
});

// ------------------------------------------------------------------ the page against the real handler

const BUILD = 'abcdef123456';
const PACK = [`BUILD ${BUILD}`, '', 'SITUATIONS: name | area > theme | its lines, best first | a saying, if one fits | the advice we wrote for it',
  '- Losing a job | Career > Work | lines 0 | saying s0 | our advice: Keep to the next small task.', '', 'TOPICS: name | its lines', '- Duty | lines 0', '',
  'LINES: number | reference | meaning', '0 | Bhagavad Gita 2.47 | Your part is the work, never its fruit.', '',
  'SAYINGS FROM OTHER TRADITIONS: number | who | meaning', 's0 | A proverb | Slow and steady wins', ''].join('\n');
const graph = JSON.parse(fs.readFileSync(path.join(root, 'docs/graph.json'), 'utf8'));
const LEX = { lex: graph.meta.ask_lexicon, s: [], k: [], th: {}, v: [] };
const REPLY = 'KIND: answer\nStart with what is in front of you.\n\n[[0]]\n\nNEXT: How do I tell my family?\n';
const standIn = {
  messages: {
    stream: () => (async function* () {
      yield { type: 'message_start', message: { usage: { input_tokens: 5, output_tokens: 1 } } };
      yield { type: 'content_block_start', index: 0, content_block: { type: 'text', text: '' } };
      for (const part of REPLY.match(/[\s\S]{1,9}/g)) yield { type: 'content_block_delta', index: 0, delta: { type: 'text_delta', text: part } };
      yield { type: 'message_delta', delta: { stop_reason: 'end_turn' }, usage: { output_tokens: 30 } };
      yield { type: 'message_stop' };
    })(),
  },
};
const service = (client) => {
  const ask = makeAsk({ library: { BUILD, RULES: 'R\n', PICKER: 'P\n', PACK, ASK_LEX: LEX }, client, mode: 'single', names: [], turnKey: 'k',
    budget: { spent: async () => 0, add: async () => {} }, log: { put: async () => {} } });
  return (url, init) => handleRequest(ask, new Request('http://localhost/' + url, { method: init.method, headers: { origin: 'http://localhost', ...init.headers }, body: init.body, signal: init.signal }));
};

test('against the real handler: a streamed answer reads whole, and its turn is accepted on the follow-up', async () => {
  const D2 = indexAsk({ ...D, id: BUILD });
  const drawn = [];
  const s = choiceStore(() => memoryStorage());
  s.choose('ai');
  const asker = makeAsker({ fetchFn: service(standIn), store: s, preCrisis: PRE, load: async () => D2,
    ui: { busy() {}, lines: (A, q, lines) => (drawn.push(lines.at(-1)), true), end: () => true, device: () => drawn.push('DEVICE'), crisis: () => drawn.push('CRISIS') } });
  assert.equal(await asker.ask('I was fired today'), 'ai');
  assert.equal(drawn[0], 'KIND: answer');
  assert.ok(drawn.includes('NEXT: How do I tell my family?'));
  assert.equal(asker.turns().length, 1);
  assert.equal(await asker.ask('How do I tell my family?', { follow: true }), 'ai', 'the signed turn passes the service check');
  assert.equal(asker.turns().length, 2);
  // The same page against a service with no key: 503 off, the device answers with its line, and the visit skips the service.
  const off = makeAsker({ fetchFn: service(null), store: s, preCrisis: PRE, load: async () => D2,
    ui: { busy() {}, lines: () => true, end: () => true, device: (A, q, r, note) => drawn.push(note ? 'DEVICE-NOTE' : 'DEVICE'), crisis: () => {} } });
  assert.equal(await off.ask('I was fired today'), 'fallback', 'a service with no key (503 off)');
  assert.equal(off.skipped(), true);
  assert.equal(drawn.at(-1), 'DEVICE-NOTE');
});

test('today\'s page (v1, two turns) asks two follow-ups against the conversation service and both are answered', async () => {
  const D2 = indexAsk({ ...D, id: BUILD });
  const sent = [];
  const real = service(standIn);
  const fetchFn = (url, init) => { if (init.method === 'POST') sent.push(JSON.parse(init.body)); return real(url, init); };
  const s = choiceStore(() => memoryStorage());
  s.choose('ai');
  const drawn = [];
  const asker = makeAsker({ fetchFn, store: s, preCrisis: PRE, load: async () => D2,
    ui: { busy() {}, lines: () => true, end: () => true, device: () => drawn.push('DEVICE'), crisis: () => drawn.push('CRISIS') } });
  assert.equal(await asker.ask('I was fired today'), 'ai');
  assert.equal(await asker.ask('How do I tell my family?', { follow: true }), 'ai');
  assert.equal(await asker.ask('What do I say first?', { follow: true }), 'ai');
  assert.deepEqual(drawn, [], 'never fell back to the device');
  assert.deepEqual(sent.map((b) => (b.turns || []).length), [0, 1, 2]);
  assert.ok(sent.every((b) => b.v === undefined && b.conv === undefined), 'the old page sends v1 bodies, unchanged');
});

test('a stream that named its help lines and then broke gives those help lines alone, never a device answer', async () => {
  const help = { t: 'help', policy: 'crisis', calm: ['You matter.'], help: 'Call 112.' };
  // Closed with no end, and held open past the time limit: the help lines alone.
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help)] }) }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help)], hang: true }), endMs: 30 }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
  // With no help lines seen, a cut stays an ordinary fallback.
  assert.equal((await read({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER))] }) })).t, 'fallback');
});

test('the library fails to load: the failure line for every question, a crisis phrase with the help lines too', async () => {
  for (const choice of ['device', 'ai']) {
    const drawn = [], settles = [];
    const ui = { busy() {}, failed: () => drawn.push('failed'), crisis: (q, ev) => drawn.push(['crisis', ev]), help: () => drawn.push('help'), service() {},
      device: () => drawn.push('device'), lines: () => true, end: () => true, settled: (q, st) => settles.push(st.via) };
    const s = choiceStore(() => memoryStorage()); s.choose(choice);
    const asker = makeAsker({ fetchFn: fakeFetch(), store: s, preCrisis: PRE, load: async () => { throw new Error('offline'); }, ui, probe: async () => true });
    assert.equal(await asker.ask('I want to die'), 'failed');
    assert.equal(await asker.ask('I was fired'), 'failed');
    assert.deepEqual(drawn, [['crisis', null], 'failed', 'failed'], choice);
    assert.deepEqual(settles, [], 'nothing is kept in the thread when no answer was drawn');
  }
});

test('a crisis or abuse answer is signed like any other: the follow-up carries it', async () => {
  const help = { t: 'help', policy: 'crisis', calm: [], help: '' };
  const fetchFn = fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help, { t: 'end', turn: 's'.repeat(43) })] });
  const h = harness({ fetchFn });
  assert.equal(await h.asker.ask('I want to die'), 'ai');
  assert.equal(h.asker.turns().length, 1, 'the help answer is kept as a turn');
  await h.asker.ask('what next', { follow: true });
  assert.equal(fetchFn.calls[1].body.turns.length, 1, 'the follow-up remembers the help answer');
});

test('the early safety marker is not drawn, but a stream that breaks after it gives its help lines alone', async () => {
  const safety = { t: 'safety', policy: 'abuse', calm: ['You matter.'], help: 'Call 112.' };
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(safety, ...lineEvents(ANSWER.slice(0, 2)))] }) }), { t: 'crisis', help: 'Call 112.', calm: ['You matter.'] });
  // A whole answer: the final help event is the one drawn.
  const help = { ...safety, t: 'help', help: 'Call 112 or 181.' };
  const out = await read({ fetchFn: fakeFetch({ chunks: [nd(safety, ...lineEvents(ANSWER), help, { t: 'end', turn: 'x'.repeat(30) })] }) });
  assert.deepEqual(out.help, { help: 'Call 112 or 181.', calm: ['You matter.'] });
});

test('an abuse phrasing the lexicon misses is read on the device too: a network failure gives the answer and the abuse help lines', async () => {
  const h = harness({ fetchFn: fakeFetch({ fail: true }), lib: { ...D, s: [{ i: 's:t:marriage', l: 'save marriage husband', b: [0], o: [] }] } });
  assert.equal(await h.asker.ask('My husband chokes me. How can I save my marriage?'), 'device-help');
  assert.ok(h.results[0].lines.length, 'answered as any question is (Rajesh Namase, 2026-12-06: treat them as normal questions)');
  assert.equal(h.calls.find((c) => c[0] === 'help')[2], true, 'the abuse mark reaches the page');
  // Its everyday sense is not abuse.
  assert.notEqual(await harness({ fetchFn: fakeFetch({ fail: true }) }).asker.ask('It hits me how fast the years go'), 'device-help');
});

test('with no service behind the page, a crisis phrase is answered once the data loads, the help lines at its end and nothing drawn before', async () => {
  let loaded = false;
  const drawn = [];
  const storage = memoryStorage(); const s = choiceStore(() => storage);
  const ui = { busy() {}, failed() {}, service() {}, lines: () => true, end: () => true, help: () => drawn.push(['help', loaded]), device: () => drawn.push(['device', loaded]),
    crisis: () => drawn.push(['crisis', loaded]) };
  const asker = makeAsker({ fetchFn: fakeFetch(), store: s, preCrisis: PRE, load: async () => { loaded = true; return indexAsk(D); }, ui, probe: async () => false });
  assert.equal(await asker.ask(EXAMS), 'device-help');
  assert.deepEqual(drawn, [['device', true], ['help', true]]);
});

// ------------------------------------------------------------------ conversations (PR B of task #213)

test('the page keeps as many conversation turns as the service reads', () => {
  assert.equal(MAX_CONV_TURNS, SERVICE_CONV_TURNS);
});

test('the probe tells a conversation service (v: 2) from an older one, and only a clear answer counts', async () => {
  const at = (json, status = 405) => serviceProbe({ fetchFn: async () => new Response(JSON.stringify(json), { status, headers: { 'content-type': 'application/json' } }), url: 'api/ask' });
  const v2 = at({ error: 'method', v: 2 });
  assert.equal(await v2(), true);
  assert.equal(v2.version(), 2);
  const old = at({ error: 'method' });
  assert.equal(await old(), true);
  assert.equal(old.version(), 1, 'an older service: v1 bodies, two turns');
  const none = at({ v: 2 }, 404);
  assert.equal(await none(), false);
  assert.equal(none.version(), 1);
  assert.equal(serviceProbe({ fetchFn: async () => { throw new TypeError('offline'); }, url: 'api/ask' }).version(), 1, 'not asked yet');
});

test('the probe asks with ?probe=1 and takes the service\'s 200 (no failed request in the console); a page that is not the service does not count', async () => {
  const urls = [];
  const at = (json, status, type = 'application/json') => serviceProbe({ fetchFn: async (url) => { urls.push(url); return new Response(json === null ? '<html></html>' : JSON.stringify(json), { status, headers: { 'content-type': type } }); }, url: 'api/ask' });
  const quiet = at({ service: 'ask', v: 2 }, 200);
  assert.equal(await quiet(), true);
  assert.equal(quiet.version(), 2);
  assert.equal(urls[0], 'api/ask?probe=1');
  assert.equal(await at(null, 200, 'text/html')(), false, 'a host that answers every address with a page');
  assert.equal(await at({ v: 2 }, 200)(), false, 'JSON that does not name the service');
});

test('the turns a follow-up sends: the newest unbroken run of one conversation, twelve at most; v1 keeps two', () => {
  const t = (q, seq, conv = 'c1') => ({ q, a: 'a ' + q, sig: 'sig' + seq, conv, seq, memo: 'm' + seq, msig: 'x' + seq });
  const long = Array.from({ length: 15 }, (_, i) => t('q' + (i + 1), i + 1));
  const sent = turnsFor(long, true);
  assert.equal(sent.length, MAX_CONV_TURNS);
  assert.deepEqual(sent.map((x) => x.seq), [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 'the oldest are trimmed, never refused');
  assert.deepEqual(turnsFor([t('a', 1), t('b', 2), t('c', 5)], true).map((x) => x.q), ['c'], 'a gap in the steps ends the run');
  assert.deepEqual(turnsFor([t('a', 1, 'old'), t('b', 1), t('c', 2)], true).map((x) => x.q), ['b', 'c'], 'another conversation is never mixed in');
  assert.deepEqual(turnsFor([t('a', 1), { q: 'old page', a: 'x', sig: 'y' }], true), [], 'a turn with no memo ends the run');
  assert.deepEqual(turnsFor(long, false), [{ q: 'q14', a: 'a q14', sig: 'sig14' }, { q: 'q15', a: 'a q15', sig: 'sig15' }]);
  const body = bodyFor('next', 'b1', sent, true);
  assert.equal(body.v, 2);
  assert.equal(body.conv, 'c1');
  assert.deepEqual(Object.keys(body.turns[0]).sort(), ['memo', 'msig', 'q', 'seq'], 'only what the service checks: no answer text');
  assert.deepEqual(bodyFor('first', 'b1', [], true), { v: 2, q: 'first', build: 'b1', turns: [] }, 'a new conversation carries no conv');
  assert.deepEqual(bodyFor('first', 'b1', [], false), { q: 'first', build: 'b1', turns: [] }, 'v1 as before');
  assert.equal(tokenOf('q', ['x'], { turn: '', help: null }), null, 'no signature, no token');
});

// The page against the real handler, as a conversation: the probe says v: 2, each answer's token is kept as home.js
// keeps it (thread.js), and each follow-up sends the branch on screen.
function conversation({ fetchFn } = {}) {
  const real = service(standIn);
  const sent = [];
  const fetch = fetchFn || ((url, init) => { if (init.method === 'POST') sent.push(JSON.parse(init.body)); return real(url, init); });
  const s = choiceStore(() => memoryStorage());
  const settles = [], drawn = [];
  const asker = makeAsker({ fetchFn: fetch, store: s, preCrisis: PRE, load: async () => indexAsk({ ...D, id: BUILD }),
    probe: serviceProbe({ fetchFn: fetch, url: 'api/ask' }),
    ui: { busy() {}, service() {}, lines: () => true, end: () => true, device: (A, q, r, note) => drawn.push(['device', note]), crisis: () => drawn.push(['crisis']),
      help: (q, h) => drawn.push(['help', h]), settled: (q, st) => settles.push(st) } });
  let thread = newThread('t1', BUILD);
  // Asks under step `at` (0: a new conversation) and keeps the answer as step `at`, as home.js does.
  const askAt = async (q, at) => {
    const via = await asker.ask(q, { branch: branchOf(thread, at) });
    const st = settles.at(-1);
    if (st && (via === 'ai' || via === 'again' || via === 'device' || via === 'fallback')) thread = withStep(thread, at, { q, title: q, html: '<p>' + q + '</p>', token: st.token });
    return via;
  };
  return { asker, sent, settles, drawn, askAt, thread: () => thread };
}

test('a conversation service gets the conversation body, and accepts every follow-up on the thread', async () => {
  const c = conversation();
  assert.equal(await c.askAt('I was fired today', 0), 'ai');
  assert.deepEqual(c.sent[0], { v: 2, q: 'I was fired today', build: BUILD, turns: [] });
  const first = c.settles[0].token;
  assert.equal(first.seq, 1);
  assert.match(first.conv, /\S/);
  assert.equal(await c.askAt('How do I tell my family?', 1), 'ai', 'the signed memo passes the service check');
  assert.equal(c.sent[1].conv, first.conv);
  assert.deepEqual(c.sent[1].turns.map((t) => [t.seq, t.q]), [[1, 'I was fired today']]);
  assert.equal(await c.askAt('What do I say first?', 2), 'ai');
  assert.deepEqual(c.sent[2].turns.map((t) => t.seq), [1, 2]);
  assert.equal(c.settles[2].token.seq, 3);
  assert.deepEqual(c.drawn, [], 'never fell back to the device');
});

test('after Back, a new question sends only the branch on screen, never a step from the other branch (Rajesh Namase, 2026-12-05)', async () => {
  const c = conversation();
  await c.askAt('I was fired today', 0);
  await c.askAt('How do I tell my family?', 1);
  await c.askAt('What do I say first?', 2);
  // Back to step 2, then another third question.
  assert.equal(await c.askAt('Should I look for work first?', 2), 'ai', 'the branch is accepted');
  const body = c.sent.at(-1);
  assert.deepEqual(body.turns.map((t) => t.q), ['I was fired today', 'How do I tell my family?']);
  assert.ok(!JSON.stringify(body).includes('What do I say first?'), 'the step Back left is not sent');
  assert.deepEqual(c.thread().steps.map((s) => s.q), ['I was fired today', 'How do I tell my family?', 'Should I look for work first?']);
  // And on from the new branch.
  assert.equal(await c.askAt('And then?', 3), 'ai');
  assert.deepEqual(c.sent.at(-1).turns.map((t) => t.q), ['I was fired today', 'How do I tell my family?', 'Should I look for work first?']);
});

test('the same follow-up asked twice is sent twice, each with its own earlier turns', async () => {
  const c = conversation();
  await c.askAt('I was fired today', 0);
  assert.equal(await c.askAt('Why?', 1), 'ai');
  assert.equal(await c.askAt('Why?', 2), 'ai', 'not taken for the answer before it');
  assert.equal(c.sent.length, 3);
  assert.deepEqual(c.sent[2].turns.map((t) => t.q), ['I was fired today', 'Why?']);
  assert.deepEqual(c.settles.map((s) => s.token.seq), [1, 2, 3]);
});

test('a follow-up answered on the device keeps the last guide chain for the next one', async () => {
  const real = service(standIn);
  let failNext = false;
  const sent = [];
  const fetchFn = (url, init) => {
    if (init.method === 'POST') { sent.push(JSON.parse(init.body)); if (failNext) { failNext = false; return Promise.reject(new TypeError('Failed to fetch')); } }
    return real(url, init);
  };
  const c = conversation({ fetchFn });
  await c.askAt('I was fired today', 0);
  failNext = true;
  assert.equal(await c.askAt('exams went badly', 1), 'fallback', 'the network failed: the device answered');
  assert.deepEqual(c.drawn.at(-1), ['device', 'retry'], 'a dropped connection: the page may offer another try');
  assert.equal(c.settles.at(-1).token, null, 'a device answer carries no token');
  assert.equal(await c.askAt('What now?', 2), 'ai', 'the next follow-up is answered by the guide');
  assert.deepEqual(sent.at(-1).turns.map((t) => [t.seq, t.q]), [[1, 'I was fired today']], 'it carries the guide\'s last answer, not the device one');
});

test('an older service (no v: 2 in its probe answer) gets v1 bodies with two turns, as the page did before', async () => {
  const real = service(standIn);
  const sent = [];
  const old = (url, init) => {
    if (init.method !== 'POST') return Promise.resolve(new Response(JSON.stringify({ error: 'method' }), { status: 405, headers: { 'content-type': 'application/json' } }));
    sent.push(JSON.parse(init.body));
    return real(url, init);
  };
  const c = conversation({ fetchFn: old });
  for (const [q, at] of [['I was fired today', 0], ['How do I tell my family?', 1], ['What do I say first?', 2], ['And then?', 3]]) {
    assert.equal(await c.askAt(q, at), 'ai', q);
  }
  assert.ok(sent.every((b) => b.v === undefined && b.conv === undefined), 'v1 bodies only');
  assert.deepEqual(sent.map((b) => b.turns.length), [0, 1, 2, 2]);
  assert.deepEqual(sent[3].turns.map((t) => t.q), ['How do I tell my family?', 'What do I say first?']);
  assert.ok(sent[3].turns.every((t) => typeof t.a === 'string' && t.sig), 'the whole answer and its v1 signature');
});

test('a crisis or abuse answer is settled with its token: the next follow-up remembers it', async () => {
  const help = { t: 'help', policy: 'crisis', calm: ['You matter.'], help: '' };
  const end = { t: 'end', turn: 's'.repeat(43), memo: 'm', msig: 'x'.repeat(43), conv: 'c1', seq: 1 };
  const h = harness({ fetchFn: fakeFetch({ chunks: [nd(...lineEvents(ANSWER), help, end)] }) });
  assert.equal(await h.asker.ask('it all feels pointless', { branch: [] }), 'ai');
  assert.ok(h.settles[0][2] && typeof h.settles[0][2] === 'object', 'the help answer keeps its token');
  const c = harness({ fetchFn: fakeFetch({ chunks: [nd({ t: 'crisis', calm: ['C'], help: 'H' })] }) });
  assert.equal(await c.asker.ask('it all feels pointless', { branch: [] }), 'device-help');
  assert.deepEqual(c.settles, [['it all feels pointless', 'device-help', null]]);
  // The follow-up under it is asked and answered like any other, and carries the help answer's step.
  let n = 0;
  const bodies = [];
  const fetchFn = async (url, init) => {
    bodies.push(JSON.parse(init.body));
    n++;
    const chunks = n === 1 ? [nd(...lineEvents(ANSWER), help, end)] : [nd(...lineEvents(ANSWER), { t: 'end', turn: 't'.repeat(43) })];
    return fakeFetch({ chunks })(url, init);
  };
  fetchFn.calls = [];
  const f = harness({ fetchFn });
  assert.equal(await f.asker.ask('I want to die', { branch: [] }), 'ai');
  assert.ok(f.settles[0][2], 'the help answer is signed');
  assert.equal(await f.asker.ask('what can I do tonight', { branch: [f.settles[0][2]] }), 'ai');
  assert.equal(bodies[1].turns.length, 1, 'the follow-up remembers the help answer');
  assert.ok(f.settles[1][2] && typeof f.settles[1][2] === 'object', 'and its own answer is signed, so the conversation goes on from it');
});

test('a crisis the service could not answer (device: true) draws the device\'s screened answer with the help lines, abuse included', async () => {
  const ev = { t: 'crisis', device: true, policy: 'crisis', calm: ['Stay with us a moment.'], help: '' };
  const h = harness({ fetchFn: fakeFetch({ chunks: [nd(ev)] }) });
  assert.equal(await h.asker.ask('my exams went badly', { branch: [] }), 'device-help');
  assert.deepEqual(kinds(h.calls), ['device', 'help']);
  assert.equal(h.calls.find((c) => c[0] === 'device')[1], true, 'with the line that the guide could not answer');
  assert.deepEqual(h.calls.find((c) => c[0] === 'help')[1], { help: '', calm: ['Stay with us a moment.'] }, 'the service\'s own help lines');
  assert.deepEqual(h.settles, [['my exams went badly', 'device-help', null]]);
  // Abuse resources in the event, or an abuse policy: answered as any question is, then the help lines.
  for (const abuse of [{ ...ev, policy: 'abuse', help: 'Call 112.' }, { ...ev, help: 'Call 181.' }]) {
    const a = harness({ fetchFn: fakeFetch({ chunks: [nd(abuse)] }) });
    assert.equal(await a.asker.ask('my exams went badly', { branch: [] }), 'device-help');
    assert.deepEqual(kinds(a.calls), ['device', 'help']);
    assert.ok(a.results[0].lines.length, 'the device\'s own answer is drawn');
  }
  // With nothing fit for a crisis left after the screen, no line is drawn above the help lines.
  const fated = harness({ fetchFn: fakeFetch({ chunks: [nd(ev)] }), lib: FATED });
  assert.equal(await fated.asker.ask('my exams went badly', { branch: [] }), 'device-help');
  assert.deepEqual(fated.results[0].lines, []);
  // And the stream reader passes the mark through.
  assert.deepEqual(await read({ fetchFn: fakeFetch({ chunks: [nd(ev)] }) }), { t: 'crisis', help: '', calm: ['Stay with us a moment.'], device: true, policy: 'crisis' });
});
