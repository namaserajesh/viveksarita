// The home page's conversation as kept in one tab (web/js/thread.js): the stored shape with its format and build,
// steps by number for Back and Forward, a new branch after Back, and that what is kept is what was shown, never
// bare line numbers.
//   node --test "service/test/*.test.mjs"

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { FORMAT, KEY, branchOf, newId, newThread, stepOf, threadStore, validThread, withStep } from '../../web/js/thread.js';

function memoryStorage() {
  const m = new Map();
  return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: (k) => m.delete(k), m };
}
const tok = (q, seq) => ({ q, a: 'answer to ' + q, sig: 's' + seq, conv: 'c1', seq, memo: 'm' + seq, msig: 'x' + seq });
const step = (q, token = null, html = '<p>' + q + '</p>') => ({ q, title: 'For “' + q + '”', html, token });

test('a thread is kept in this tab with its format and build; a broken or older copy reads as none', () => {
  const s = memoryStorage();
  const store = threadStore(() => s);
  assert.equal(store.load(), null, 'nothing kept yet');
  const t = withStep(newThread('t1', 'build-a'), 0, step('I lost my job', tok('I lost my job', 1)));
  assert.equal(store.save(t), true);
  assert.deepEqual(store.load(), t);
  assert.equal(JSON.parse(s.getItem(KEY)).f, FORMAT);
  for (const bad of ['not json', JSON.stringify({ ...t, f: FORMAT + 1 }), JSON.stringify({ ...t, steps: [] }),
    JSON.stringify({ ...t, steps: [{ q: 'x', title: 't', html: 1, token: null }] }), JSON.stringify({ ...t, build: undefined })]) {
    s.setItem(KEY, bad);
    assert.equal(store.load(), null, bad.slice(0, 40));
  }
  store.save(t);
  store.clear();
  assert.equal(store.load(), null, '"Start a new conversation" deletes it');
});

test('with storage off or full, nothing throws: the thread lives on the page only', () => {
  const off = threadStore(() => { throw new Error('SecurityError'); });
  assert.equal(off.load(), null);
  assert.equal(off.save(newThread('t', 'b')), false);
  off.clear();
  const full = threadStore(() => ({ getItem: () => null, setItem: () => { throw new Error('QuotaExceededError'); }, removeItem() {} }));
  assert.equal(full.save(newThread('t', 'b')), false);
});

test('each history entry shows exactly its first steps; a new question after Back starts a branch from the step on screen', () => {
  let t = newThread('t1', 'b');
  t = withStep(t, 0, step('first', tok('first', 1)));
  t = withStep(t, 1, step('second', tok('second', 2)));
  t = withStep(t, 2, step('third', tok('third', 3)));
  assert.equal(stepOf({ conv: 't1', step: 2 }, t), 2);
  assert.equal(stepOf({ conv: 't1', step: 4 }, t), 0, 'a step the thread does not hold');
  assert.equal(stepOf({ conv: 'other', step: 1 }, t), 0, 'another conversation');
  assert.equal(stepOf({ held: true }, t), 0, 'a crisis entry');
  assert.equal(stepOf(null, t), 0);
  // Back to step 2, then a new question: the third answer is dropped, and the branch carries the first two only.
  assert.deepEqual(branchOf(t, 2).map((x) => x.q), ['first', 'second']);
  const branched = withStep(t, 2, step('another third', tok('another third', 3)));
  assert.deepEqual(branched.steps.map((s) => s.q), ['first', 'second', 'another third']);
  assert.deepEqual(t.steps.map((s) => s.q), ['first', 'second', 'third'], 'the thread it came from is untouched');
});

test('the same question asked twice is two steps, each restored by its own number', () => {
  let t = newThread('t1', 'b');
  t = withStep(t, 0, step('Why?', tok('Why?', 1), '<p>one</p>'));
  t = withStep(t, 1, step('Why?', tok('Why?', 2), '<p>two</p>'));
  assert.equal(t.steps.length, 2);
  assert.equal(t.steps[stepOf({ conv: 't1', step: 1 }, t) - 1].html, '<p>one</p>');
  assert.equal(t.steps[stepOf({ conv: 't1', step: 2 }, t) - 1].html, '<p>two</p>');
});

test('a device answer has no token: the branch keeps the guide\'s signed answers around it', () => {
  let t = newThread('t1', 'b');
  t = withStep(t, 0, step('first', tok('first', 1)));
  t = withStep(t, 1, step('worked out here', null));
  assert.deepEqual(branchOf(t, 2).map((x) => x.q), ['first']);
  assert.deepEqual(branchOf(null, 3), []);
});

test('what is kept is what was shown: the quote text, its meaning and reference, never a bare line number', () => {
  // The page keeps an exchange's drawn markup (home.js snapshot), in which every quote is already written out. A
  // later build that numbers its lines differently cannot change what a kept step shows.
  const shown = '<p class="answer-lead">Start small.</p><blockquote class="quote"><p>Your part is the work, never its fruit.</p>'
    + '<p class="quote-src"><a href="gita/2/#v47">Bhagavad Gita 2.47</a></p></blockquote>';
  const s = memoryStorage();
  const store = threadStore(() => s);
  store.save(withStep(newThread('t1', 'build-a'), 0, step('I lost my job', tok('I lost my job', 1), shown)));
  const raw = s.getItem(KEY);
  assert.doesNotMatch(raw, /\[\[\d+\]\]/, 'no positional marks are kept');
  const back = store.load();
  assert.equal(back.steps[0].html, shown, 'shown again exactly, whatever the new build numbers its lines');
  assert.notEqual(back.build, 'build-b', 'the page compares the build and offers a new conversation instead of a follow-up');
});

test('a conversation id is fresh each time and safe in a history entry', () => {
  const a = newId(), b = newId();
  assert.match(a, /^t[0-9a-z]{18}$/);
  assert.notEqual(a, b);
  assert.equal(validThread(newThread(a, 'b')), null, 'a thread with no step is not kept');
});
