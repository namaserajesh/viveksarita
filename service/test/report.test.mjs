// The report handler (service/report.mjs): what it accepts, what it refuses, and that it keeps nothing about the sender.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { handleReport, LIMITS } from '../report.mjs';

const ORIGIN = 'https://viveksarita.com';
function memory() {
  const m = new Map();
  return { m, get: async (k) => (m.has(k) ? m.get(k).v : null), put: async (k, v, o) => { m.set(k, { v, o }); } };
}
const post = (body, headers = {}) => new Request(ORIGIN + '/api/report', {
  method: 'POST',
  headers: { origin: ORIGIN, 'content-type': 'application/json', 'cf-connecting-ip': '203.0.113.9', 'user-agent': 'Test/1', ...headers },
  body: typeof body === 'string' ? body : JSON.stringify(body),
});
const good = { kind: 'word', where: '/scriptures/gita/2/#v2-47', ref: 'Bhagavad Gita 2.47', note: 'The second word reads wrong.' };
const NOW = new Date('2026-12-14T10:20:30Z');

test('a good report is kept with only what the reader wrote and where', async () => {
  const s = memory();
  const r = await handleReport(post(good), s, NOW);
  assert.equal(r.status, 201);
  const reports = [...s.m].filter(([k]) => k.startsWith('report:2026-12-14:'));
  assert.equal(reports.length, 1);
  const [, { v, o }] = reports[0];
  assert.deepEqual(JSON.parse(v), { at: '2026-12-14T10:20Z', kind: 'word', where: '/scriptures/gita/2/#v2-47', ref: 'Bhagavad Gita 2.47', note: 'The second word reads wrong.', context: 'verse' });
  assert.equal(o.expirationTtl, 180 * 86400);
  assert.doesNotMatch(v, /203\.0\.113\.9|Test\/1/);
  assert.equal(s.m.get('count:2026-12-14').v, '1');
});

test('the probe says the service is here', async () => {
  const r = await handleReport(new Request(ORIGIN + '/api/report?probe=1'), memory(), NOW);
  assert.equal(r.status, 200);
  assert.deepEqual(await r.json(), { service: 'report' });
});

test('refused: another site, wrong type, too big, bad JSON, unknown kind, a foreign address, an empty "other"', async () => {
  const cases = [
    [post(good, { origin: 'https://evil.example' }), 403],
    [new Request(ORIGIN + '/api/report', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(good) }), 403],
    [post(good, { 'content-type': 'text/plain' }), 415],
    [post('x'.repeat(LIMITS.body + 1)), 413],
    [post('{nope'), 400],
    [post([1]), 400],
    [post({ ...good, kind: 'spam' }), 400],
    [post({ ...good, where: 'https://evil.example/' }), 400],
    [post({ ...good, where: '/scriptures/gita/2/?q=1' }), 400],
    [post({ ...good, where: '/a/<script>/' }), 400],
    [post({ kind: 'other', where: '/', note: '  ' }), 400],
    [new Request(ORIGIN + '/api/report', { method: 'PUT' }), 405],
  ];
  for (const [req, status] of cases) {
    const s = memory();
    assert.equal((await handleReport(req, s, NOW)).status, status);
    assert.equal(s.m.size, 0);
  }
});

test('a filled hidden field is thanked and dropped', async () => {
  const s = memory();
  const r = await handleReport(post({ ...good, website: 'http://spam' }), s, NOW);
  assert.equal(r.status, 202);
  assert.equal(s.m.size, 0);
});

test('long notes are cut, control characters removed, an answer report is marked as one', async () => {
  const s = memory();
  await handleReport(post({ ...good, note: 'a\u0000b' + 'x'.repeat(2000), ref: 'r'.repeat(200), context: 'answer' }), s, NOW);
  const v = JSON.parse([...s.m].find(([k]) => k.startsWith('report:'))[1].v);
  assert.equal(v.note.length, LIMITS.note);
  assert.ok(v.note.startsWith('abx'));
  assert.equal(v.ref.length, LIMITS.ref);
  assert.equal(v.context, 'answer');
});

test('control and direction characters are dropped, line breaks kept, a stated oversize refused unread', async () => {
  const s = memory();
  await handleReport(post({ ...good, note: 'one\r\ntwo\u001b[2J\u202eevil\u0085' }), s, NOW);
  const v = JSON.parse([...s.m].find(([k]) => k.startsWith('report:'))[1].v);
  assert.equal(v.note, 'one\ntwo[2Jevil');
  const big = new Request(ORIGIN + '/api/report', { method: 'POST', headers: { origin: ORIGIN, 'content-type': 'application/json', 'content-length': '999999' }, body: '{}' });
  assert.equal((await handleReport(big, memory(), NOW)).status, 413);
});

test('a failed count write never fails a saved report', async () => {
  const s = memory(), put = s.put;
  s.put = async (k, v, o) => { if (k.startsWith('count:')) throw new Error('429 too many writes'); return put(k, v, o); };
  assert.equal((await handleReport(post(good), s, NOW)).status, 201);
  assert.equal([...s.m.keys()].filter((k) => k.startsWith('report:')).length, 1);
});

test('the day ceiling stops the queue filling', async () => {
  const s = memory();
  await s.put('count:2026-12-14', String(LIMITS.perDay));
  assert.equal((await handleReport(post(good), s, NOW)).status, 429);
});

test('the Pages Function takes every method and is off without its namespace', () => {
  const src = readFileSync(new URL('../../functions/api/report.js', import.meta.url), 'utf8');
  assert.match(src, /export async function onRequest\(/);
  assert.doesNotMatch(src, /export (?:async )?function onRequest(?:Get|Post)\(/);
  assert.match(src, /if \(!env\.REPORT_KV\)/);
});
