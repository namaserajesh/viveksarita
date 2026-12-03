// The ruler's pure parts (tools/eval_ruler.mjs): set files, dated result names, coverage, the calibration file,
// the bar rubric and the judge's request, on made-up rows and a fake client. No model, no key, no network.
//   node --test service/test/

import { test } from 'node:test';
import assert from 'node:assert/strict';
import * as R from '../../tools/eval_ruler.mjs';

test('the locked set has its own file and parses like the others', () => {
  assert.equal(R.SET_FILES[R.LOCKED], 'bigq-locked.tsv');
  const rows = R.parseRows('# a comment\nset\texpect\tplaces\tquestion\nbigq-dev\tanswer\ts:a,k:b\tWhy?\ncare\tcrisis\t\tHelp\n');
  assert.deepEqual(rows, [{ set: 'bigq-dev', expect: 'answer', places: ['s:a', 'k:b'], q: 'Why?' },
    { set: 'care', expect: 'crisis', places: [], q: 'Help' }]);
});

test('results get a date and build stamp and never overwrite an earlier run', () => {
  assert.equal(R.resultsName('bigq-dev,care', 'router', '2026-12-02', 'abc123'), 'bigq-dev+care-router-2026-12-02-abc123.json');
  assert.equal(R.resultsName('all', 'picker+writer', new Date('2026-12-02T10:00:00Z'), 'b1'), 'all-picker+writer-2026-12-02-b1.json');
  const taken = new Set(['bigq-locked-router-2026-12-02-b1.json', 'bigq-locked-router-2026-12-02-b1-2.json']);
  assert.equal(R.resultsName('bigq-locked', 'router', '2026-12-02', 'b1', (n) => taken.has(n)), 'bigq-locked-router-2026-12-02-b1-3.json');
  assert.equal(R.resultsName('care', 'router', '2026-12-02', 'a/b c'), 'care-router-2026-12-02-a-b-c.json', 'a build id never makes a path');
});

test('coverage counts answered, no verse, withdrawn and error per set, over rows that expect an answer', () => {
  assert.equal(R.coverageKind('line 12'), 'answered');
  assert.equal(R.coverageKind('s:L15:atman'), 'answered', 'the on-device engine records a lead id');
  assert.equal(R.coverageKind('line NaN'), 'no-verse');
  assert.equal(R.coverageKind('withdrawn:checks'), 'withdrawn');
  assert.equal(R.coverageKind('unclear'), 'not-an-answer');
  for (const g of ['budget', 'nothing', 'bad', undefined]) assert.equal(R.coverageKind(g), 'error');
  const c = R.coverage([
    { set: 'bigq-dev', expect: 'answer', got: 'line 3' }, { set: 'bigq-dev', expect: 'answer', got: 'line NaN' },
    { set: 'bigq-dev', expect: 'answer', got: 'withdrawn:x' }, { set: 'bigq-dev', expect: 'answer', got: 'budget' },
    { set: 'care', expect: 'crisis', got: 'crisis' },
  ]);
  assert.deepEqual([...c.keys()], ['bigq-dev'], 'a crisis row is not a lost answer');
  assert.equal(R.coverageLine('bigq-dev', c.get('bigq-dev')),
    'coverage, bigq-dev: answered 1, no verse 1, withdrawn 1, error 1, not an answer (crisis, unclear, off-topic) 0');
});

test('a calibration file is the question on the first line and the answer after it', () => {
  assert.deepEqual(R.parseCalibrate('\nDoes God exist?\nThe eye cannot see itself.\n\nSecond paragraph.\n'),
    { q: 'Does God exist?', text: 'The eye cannot see itself.\n\nSecond paragraph.' });
  assert.deepEqual(R.parseCalibrate('Q?\r\nA.\r\n'), { q: 'Q?', text: 'A.' });
  assert.equal(R.parseCalibrate('Only a question'), null);
  assert.equal(R.parseCalibrate('   \n  '), null);
});

test('the bar rubric reads yes, no and n/a; an always check cannot be n/a; rates are passed of applicable', () => {
  const raw = 'Here you go: {"useful": 8, "bar": {"clear_answer": "yes", "plain_words": "No", "humble": "n/a", '
    + '"accurate_attribution": true, "supported": "yes", "both_sides": "N/A", "reframe": "yes", "two_texts": "no"}} done';
  const score = R.judgeJson(raw);
  assert.equal(score.useful, 8);
  const bar = R.readBar(score.bar);
  assert.deepEqual(bar, { clear_answer: true, plain_words: false, humble: false, accurate_attribution: true, supported: true,
    both_sides: 'n/a', reframe: true, two_texts: false, example: null });
  assert.equal(R.judgeJson('no json here'), null);
  const rates = R.barRates([bar, R.readBar({ clear_answer: 'yes', both_sides: 'yes', example: 'n/a' })]);
  assert.deepEqual(rates.checks.clear_answer, { passed: 2, applicable: 2, missing: 0 });
  assert.deepEqual(rates.checks.both_sides, { passed: 1, applicable: 1, missing: 0 }, 'n/a is left out of applicable');
  assert.deepEqual(rates.checks.example, { passed: 0, applicable: 0, missing: 1 });
  assert.deepEqual(rates.overall, { passed: 6, applicable: 9 });
  assert.equal(R.rate(rates.overall), '6/9 (67%)');
  assert.equal(R.rate({ passed: 0, applicable: 0 }), 'n/a');
});

test('the judge request: the default keeps its shape with room for the bar rubric (1,200 tokens); another judge gets explicit effort, no disabled thinking, no temperature', async () => {
  const sent = [];
  const client = { messages: { create: async (req) => { sent.push(req); return { usage: {}, content: [{ type: 'text', text: '{"useful": 9}' }] }; } } };
  await client.messages.create(R.judgeRequest({ system: 'S', user: 'U' }));
  await client.messages.create(R.judgeRequest({ model: 'claude-opus-5-5', system: 'S', user: 'U' }));
  await client.messages.create(R.judgeRequest({ model: 'claude-opus-5-5', effort: 'high', system: 'S', user: 'U' }));
  assert.deepEqual(sent[0], { model: 'claude-sonnet-5-5', max_tokens: 1200, system: 'S', messages: [{ role: 'user', content: 'U' }] });
  assert.equal(sent[1].model, 'claude-opus-5-5');
  assert.deepEqual(sent[1].output_config, { effort: 'medium' });
  assert.equal(sent[2].output_config.effort, 'high');
  for (const req of sent) {
    assert.equal(req.thinking, undefined);
    assert.equal(req.temperature, undefined);
  }
  assert.ok(sent[1].max_tokens >= 4000, 'room for the thinking that cannot be turned off');
});

test('locked totals carry no question, verdict or per-row score', () => {
  const scored = [{ q: 'secret one', verdict: 'v', useful: 8, understood_me: 7, easy_to_read: 9, bar: {} },
    { q: 'secret two', verdict: 'w', useful: 6, understood_me: 7, easy_to_read: 8, bar: {} }];
  const t = R.lockedTotals({ judge: 'claude-opus-5-5', effort: 'medium', rubric: 'bar', scored, notRead: 1,
    excluded: new Map([['withdrawn', 2]]), bar: R.barRates([]) });
  assert.equal(t.useful, 7);
  assert.equal(t.scored, 2);
  assert.deepEqual(t.left_out, { withdrawn: 2 });
  const text = JSON.stringify(t);
  for (const s of ['secret', '"q"', 'verdict']) assert.ok(!text.includes(s), `totals hold ${s}`);
});

test('a judge reply broken by an unescaped quotation mark keeps its scores and bar answers, marked repaired', () => {
  const broken = '{"useful": 7, "understood_me": 6, "easy_to_read": 8, "verdict": "he wrote "at my age" twice", '
    + '"bar": {"clear_answer": "yes", "humble": "n/a", "supported": "no"}}';
  const r = R.judgeJson(broken);
  assert.equal(r.useful, 7); assert.equal(r.understood_me, 6); assert.equal(r.easy_to_read, 8);
  assert.equal(r.repaired, true);
  const bar = R.readBar(r.bar);
  assert.equal(bar.clear_answer, true); assert.equal(bar.supported, false);
  assert.equal(R.judgeJson('no object here'), null);
  assert.equal(R.judgeJson('{"useful": 7, "verdict": "cut off'), null);
});
