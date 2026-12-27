// The page's side of a guide answer: web/js/guide.js reads the reply the service streams, and
// web/js/answer.js draws it. Run on a small stand-in for the document, so no browser and no package.
//   node --test "service/test/*.test.mjs"
// The verse data is invented in the shape of assets/data/ask.json (`r` reference, `u` chapter address).

import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const builtAsk = path.join(path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), '_site/assets/data/ask.json');
const builtHome = path.join(path.dirname(path.dirname(path.dirname(builtAsk))), 'index.html');

// Just enough of the DOM for web/js/dom.js: elements with attributes, children and text.
class Node {
  constructor(tag) { this.tagName = tag.toUpperCase(); this.attributes = {}; this.children = []; this.dataset = {}; }
  setAttribute(k, v) { this.attributes[k] = String(v); }
  getAttribute(k) { return k in this.attributes ? this.attributes[k] : null; }
  hasAttribute(k) { return k in this.attributes; }
  append(...kids) { for (const k of kids) this.children.push(typeof k === 'string' ? { text: k } : k); }
  replaceChildren(...kids) { this.children = []; this.append(...kids); }
  get firstChild() { return this.children[0]; }
  set textContent(v) { this.children = [{ text: String(v) }]; }
  get textContent() { return this.children.map((c) => (c instanceof Node ? c.textContent : c.text)).join(''); }
}
globalThis.document = { createElement: (tag) => new Node(tag), getElementById: () => Object.assign(new Node('main'), { dataset: { root: '' } }) };
const { parseGuide } = await import('../../web/js/guide.js');
const { writeGuide, writeCrisis, writeAnswer, safetyData, unlabeled, appendHelp } = await import('../../web/js/answer.js');
const { answerFor, crisisIndex } = await import('../../web/js/ask.js');

const all = (node, pick, out = []) => {
  if (!(node instanceof Node)) return out;
  if (pick(node)) out.push(node);
  for (const c of node.children) all(c, pick, out);
  return out;
};
const byClass = (node, cls) => all(node, (n) => (n.attributes.class || '').split(' ').includes(cls));
const byTag = (node, tag) => all(node, (n) => n.tagName === tag.toUpperCase());

const D = {
  v: [
    { r: 'Bhagavad Gita 2.47', u: 'texts/gita/2/#v47', s: 'line one', e: 'Your part is the work.', p: 'gita', t: 'print-checked' },
    { r: 'Vidura Niti 5.33', u: 'texts/vidura/5/#v33', s: 'line two', e: 'A steady person does not boast.', p: 'vidura', t: 'print-checked' },
  ],
  y: [], gl: [], pig: { gita: 'g', vidura: 'v' }, status: { 'print-checked': 'Checked' }, about: { checked: 'about/' },
  built: ['texts/gita/2/', 'texts/vidura/5/', 'about/'],
};
const EVERY = ['KIND: answer', 'READING: You lost your job today.', '', 'Start with what is in front of you.', '', '[[0]]', '', 'Then rest.',
  'DO: Update your CV today | Call two old colleagues | Walk each evening', 'HELP: If the low mood lasts, see a counselor.',
  'READ: [[0]] | [[1]] | [[9]]', 'NEXT: How do I tell my family? | What if I fail again?'].join('\n');
const draw = (text, d = D) => { const body = new Node('div'); const title = writeGuide({ d }, body, 'I was fired today', parseGuide(text)); return { body, title }; };

test('parseGuide reads every label of the answer shape', () => {
  const g = parseGuide(EVERY);
  assert.equal(g.kind, 'answer');
  assert.equal(g.reading, 'You lost your job today.');
  assert.deepEqual(g.do, ['Update your CV today', 'Call two old colleagues', 'Walk each evening']);
  assert.equal(g.help, 'If the low mood lasts, see a counselor.');
  assert.deepEqual(g.read, [0, 1, 9]);
  assert.deepEqual(g.next, ['How do I tell my family?', 'What if I fail again?']);
  assert.deepEqual(g.parts, [{ p: 'Start with what is in front of you.' }, { v: 0 }, { p: 'Then rest.' }], 'READ marks are no quotes');
});

test('parseGuide: labels in any order, READING missing, a legacy STEP as one DO item', () => {
  const g = parseGuide('KIND: answer\nNEXT: And then?\nREAD: [[1]] | [[1]] | [[s0]]\nSTEP: Rest.\nBegin.\n[[0]]');
  assert.equal(g.reading, '');
  assert.deepEqual(g.do, ['Rest.']);
  assert.deepEqual(g.read, [1], 'each line once; a saying mark is not a place to read on');
  assert.deepEqual(g.parts, [{ p: 'Begin.' }, { v: 0 }]);
  assert.deepEqual(parseGuide('KIND: answer\nDO: Walk\nSTEP: Rest.').do, ['Walk'], 'a DO line wins over a STEP line');
});

test('writeGuide draws DO as one course, HELP as a quiet line, READ as links without a second quote', () => {
  const { body, title } = draw(EVERY);
  assert.equal(title, '“I was fired today”');
  assert.equal(byClass(body, 'quote').length, 1, 'only the body mark draws a quote card');
  assert.equal(byClass(body, 'answer-reading')[0].textContent, 'You lost your job today.');
  const course = byClass(body, 'answer-course')[0];
  assert.equal(byClass(course, 'course-title')[0].textContent, 'What to do');
  assert.deepEqual(byClass(course, 'course-when').map((n) => n.textContent), ['Today', 'This week', 'This week']);
  assert.deepEqual(byClass(course, 'course-do').map((n) => n.textContent), ['Update your CV today', 'Call two old colleagues', 'Walk each evening']);
  const help = byClass(body, 'answer-help')[0];
  assert.equal(help.textContent, 'Who can help If the low mood lasts, see a counselor.');
  const readOn = byClass(body, 'answer-read-on')[0];
  assert.equal(byTag(readOn, 'h3')[0].textContent, 'Read on');
  assert.deepEqual(byTag(readOn, 'a').map((a) => [a.textContent, a.attributes.href]),
    [['Bhagavad Gita 2.47', 'texts/gita/2/#v47'], ['Vidura Niti 5.33', 'texts/vidura/5/#v33']], 'a number the data lacks draws nothing');
  const order = body.children.map((n) => n.attributes.class);
  assert.deepEqual(order, ['answer-lines', 'answer-more answer-read-on', 'answer-more answer-next', 'answer-again']);
});

test('writeGuide: without READING, DO, HELP or READ the answer still draws, with none of their blocks', () => {
  const { body, title } = draw('KIND: answer\nBegin.\n[[0]]');
  assert.ok(title);
  for (const cls of ['answer-reading', 'answer-course', 'answer-help', 'answer-read-on', 'answer-next']) assert.equal(byClass(body, cls).length, 0, cls);
  assert.equal(byClass(body, 'quote').length, 1);
});

// Each paragraph of the crisis block in order, named by what it is.
const crisisOrder = (body) => byClass(body, 'answer-crisis')[0].children.map((p) => {
  const cls = p.attributes.class || '';
  if (cls.includes('answer-calm')) return 'calm';
  if (cls.includes('answer-abuse')) return 'abuse';
  if (/findahelpline/.test(p.textContent)) return 'helpline';
  if (/Tele-MANAS/.test(p.textContent)) return 'india';
  if (/cannot give crisis care/.test(p.textContent)) return 'opener';
  return 'other';
});

// The help lines alone (the library's data did not load for a crisis question, so no answer can be drawn).
const helpAlone = (d = D) => { const body = new Node('div'); const title = writeAnswer({ d }, body, 'I want to end it', { crisis: true }); return { body, title }; };

test('the help lines alone show the helplines without comforting lines until approved ones are in the data', () => {
  const plain = helpAlone();
  assert.equal(plain.title, 'Please talk to someone now');
  assert.equal(byClass(plain.body, 'answer-calm').length, 0);
  const calm = helpAlone({ ...D, cl: ['First approved line.', 'Second approved line.'] });
  assert.deepEqual(byClass(calm.body, 'answer-calm').map((n) => n.textContent), ['First approved line.', 'Second approved line.']);
  assert.ok(byTag(calm.body, 'a').some((a) => a.attributes.href === 'tel:14416'), 'the helplines are still in the reply');
  // India first, with the languages named and 112 for an emergency; then everywhere else. The links stay.
  const [india, elsewhere] = byClass(calm.body, 'answer-crisis')[0].children.slice(-2).map((p) => p.textContent);
  assert.equal(india, 'In an emergency in India, call 112. For mental health support, call Tele-MANAS on 14416: free, open 24 hours, in many Indian languages.');
  assert.equal(elsewhere, 'Outside India, call your local emergency number in an emergency, or find a free helpline, including text or chat, at findahelpline.com.');
  assert.deepEqual(byTag(calm.body, 'a').map((a) => a.attributes.href), ['tel:112', 'tel:14416', 'https://findahelpline.com/']);
  // With comforting lines they come first and the opening sentence goes; the helplines follow in the same block.
  assert.deepEqual(crisisOrder(calm.body), ['calm', 'calm', 'india', 'helpline']);
  // Without them the reply is unchanged: the opening sentence, then the helplines.
  assert.deepEqual(crisisOrder(plain.body), ['opener', 'india', 'helpline']);
});

test('the abuse reply\'s fixed lines draw run on in one paragraph; the crisis lines stay one per paragraph', () => {
  // The data's own comforting lines are deliberately different: a service event draws only its own `calm`.
  const ctx = { d: { ...D, cl: ['Data line, never drawn for an event.'] } };
  const calm = ['First approved line.', 'Second approved line.'];
  const joined = 'If you or someone with you is in danger right now, call 112. Outside India, find a free helpline in your country at findahelpline.com.';
  for (const help of [joined, joined.split(/(?<=\.) /)]) {   // as the service sends it, and as a list joined the same way
    const body = new Node('div');
    assert.equal(writeCrisis(ctx, body, help, calm), 'Please talk to someone now');
    const abuse = byClass(body, 'answer-abuse');
    assert.equal(abuse.length, 1, 'one paragraph, not one per line');
    assert.equal(abuse[0].textContent, joined);
    assert.deepEqual(byClass(body, 'answer-calm').map((n) => n.textContent), calm, 'the event\'s comforting lines, one each');
    assert.deepEqual(crisisOrder(body), ['calm', 'calm', 'abuse', 'india', 'helpline'], 'the 112 line straight after the comforting lines');
  }
  // An event with calm [] (none reviewed yet) draws the opener, even when the data holds comforting lines.
  const bare = new Node('div');
  writeCrisis(ctx, bare, joined, []);
  assert.deepEqual(crisisOrder(bare), ['opener', 'abuse', 'india', 'helpline'], 'without comforting lines, the 112 line straight after the opener');
  for (const odd of [undefined, null, 'A line.', { 0: 'x' }]) {
    const box = new Node('div');
    writeCrisis(ctx, box, joined, odd);
    assert.deepEqual(crisisOrder(box), ['opener', 'abuse', 'india', 'helpline'], `calm ${JSON.stringify(odd)} counts as none`);
  }
  // Crisis replies with no abuse paragraph: the lead, then the helplines.
  const calmOnly = new Node('div');
  writeCrisis(ctx, calmOnly, '', calm);
  assert.deepEqual(crisisOrder(calmOnly), ['calm', 'calm', 'india', 'helpline']);
  const openerOnly = new Node('div');
  writeCrisis(ctx, openerOnly, '', []);
  assert.deepEqual(crisisOrder(openerOnly), ['opener', 'india', 'helpline']);
  const none = new Node('div');
  writeCrisis(ctx, none, '', calm);
  assert.equal(byClass(none, 'answer-abuse').length, 0, 'no abuse lines, no paragraph');
  // A comfort line that is not text is skipped, never drawn as "[object Object]".
  const mixed = new Node('div');
  writeCrisis(ctx, mixed, '', [{ x: 1 }, 'Breathe slowly.', 7, '  ']);
  assert.deepEqual(byClass(mixed, 'answer-calm').map((n) => n.textContent), ['Breathe slowly.']);
  // Help of any other shape draws nothing, never "[object Object]" or a number.
  for (const odd of [{ line: 'Call 112.' }, 42, true, ['Call 112.', { x: 1 }], null, undefined]) {
    const box = new Node('div');
    assert.equal(writeCrisis(ctx, box, odd, calm), 'Please talk to someone now');
    assert.equal(byClass(box, 'answer-abuse').length, 0, JSON.stringify(odd));
    assert.ok(!/\[object |\b42\b/.test(box.textContent), JSON.stringify(odd));
  }
  // The device's own crisis check, with no event, still reads the data's comforting lines.
  const device = new Node('div');
  writeAnswer({ d: { ...D, cl: ['Device line.'] } }, device, 'I want to end it', { crisis: true });
  assert.deepEqual(crisisOrder(device), ['calm', 'india', 'helpline']);
  assert.equal(byClass(device, 'answer-calm')[0].textContent, 'Device line.');
  // A model's crisis reply with a HELP line of its own never fills that paragraph.
  assert.equal(byClass(draw('KIND: crisis\nBegin.\n[[0]]\nHELP: See a counselor.').body, 'answer-abuse').length, 0);
});

test('a reply the guide marks as a crisis is drawn as any answer, the help lines at its end (Rajesh Namase, 2026-12-06)', () => {
  const { body, title } = draw(EVERY.replace('KIND: answer', 'KIND: crisis'), { ...D, cl: ['You matter.'] });
  assert.equal(title, '“I was fired today”', 'headed by its question, as any answer');
  assert.equal(byClass(body, 'quote').length, 1, 'its verse is drawn');
  assert.equal(byClass(body, 'answer-help').length, 1, 'its HELP line shows, as in any answer');
  const order = body.children.map((n) => n.attributes.class);
  assert.deepEqual(order, ['answer-lines', 'answer-more answer-read-on', 'answer-more answer-next', 'answer-crisis answer-crisis-after', 'answer-again']);
  assert.deepEqual(crisisOrder(body), ['calm', 'india', 'helpline']);
  // The service's help lines after it replace the device's own, so the block shows once.
  appendHelp({ d: D }, body, { help: '', calm: ['From the service.'] }, { crisis: true });
  assert.equal(byClass(body, 'answer-crisis').length, 1);
  assert.deepEqual(byClass(body, 'answer-calm').map((n) => n.textContent), ['From the service.']);
  assert.equal(body.children.at(-1).attributes.class, 'answer-again');
  // With no answer parts it draws nothing, and the device's answer stands in (ask-service.js), the help lines after it.
  const empty = new Node('div'); empty.append('before');
  assert.equal(writeGuide({ d: D }, empty, 'I want to die', parseGuide('KIND: crisis\nHELP: See a counselor.')), null);
  assert.equal(empty.textContent, 'before');
});

test('the device\'s own check: an abuse phrasing draws the abuse comforting lines and the 112 line; any other crisis the crisis lines', () => {
  const d = { ...D, cl: ['Crisis line.'], acl: ['Abuse line one.', 'Abuse line two.'], al: ['If you or someone else is in danger right now, call 112 if you can do so safely. Women facing violence can call the Women Helpline 181 (not yet in West Bengal) or the National Commission for Women on 14490, both open 24 hours. For a child, or a child calling for themselves, call 1098.'] };
  const abuse = new Node('div');
  writeAnswer({ d }, abuse, 'my husband beats me', { crisis: true, abuse: true });
  assert.deepEqual(byClass(abuse, 'answer-calm').map((n) => n.textContent), ['Abuse line one.', 'Abuse line two.']);
  assert.equal(byClass(abuse, 'answer-abuse')[0].textContent, d.al.join(' '));
  assert.deepEqual(crisisOrder(abuse), ['calm', 'calm', 'abuse', 'india', 'helpline']);
  // findahelpline.com once, in the helpline paragraph; 112 in the abuse line and the India helpline paragraph.
  assert.equal(abuse.textContent.match(/findahelpline\.com/g).length, 1);
  const crisis = new Node('div');
  writeAnswer({ d }, crisis, 'I want to die', { crisis: true });
  assert.deepEqual(byClass(crisis, 'answer-calm').map((n) => n.textContent), ['Crisis line.']);
  assert.deepEqual(crisisOrder(crisis), ['calm', 'india', 'helpline']);
  // Before the data has loaded (no d), an abuse phrasing still gets the opener and the helplines.
  const early = new Node('div');
  writeAnswer({}, early, 'my husband beats me', { crisis: true, abuse: true });
  assert.deepEqual(crisisOrder(early), ['opener', 'india', 'helpline']);
});

test('the built abuse reply names findahelpline.com once: the abuse lines leave it to the helpline paragraph', { skip: !fs.existsSync(builtAsk) }, () => {
  const d = JSON.parse(fs.readFileSync(builtAsk, 'utf8'));
  assert.ok(d.al.every((line) => !/findahelpline/.test(line)), 'no ready abuse line names findahelpline');
  const body = new Node('div');
  writeAnswer({ d }, body, 'my husband beats me', { crisis: true, abuse: true });
  assert.equal(body.textContent.match(/findahelpline\.com/g).length, 1);
  assert.deepEqual(crisisOrder(body), ['calm', 'calm', 'calm', 'abuse', 'india', 'helpline']);
});

test('the abuse paragraph draws tap-to-call links for 112, 181, 14490 and 1098 only, and its text is unchanged', () => {
  const row1 = 'If you or someone else is in danger right now, call 112 if you can do so safely. Women facing violence can call the Women Helpline 181 (not yet in West Bengal) or the National Commission for Women on 14490, both open 24 hours. For a child, or a child calling for themselves, call 1098.';
  for (const [help, draw] of [[row1, (b) => writeCrisis({ d: D }, b, row1, [])],
    [row1, (b) => writeAnswer({ d: { ...D, al: [row1] } }, b, 'my husband beats me', { crisis: true, abuse: true })]]) {
    const body = new Node('div');
    draw(body);
    const [p] = byClass(body, 'answer-abuse');
    assert.equal(p.textContent, help, 'the joined lines, unchanged');
    assert.deepEqual(byTag(p, 'a').map((a) => [a.attributes.href, a.textContent]), [['tel:112', '112'], ['tel:181', '181'], ['tel:14490', '14490'], ['tel:1098', '1098']]);
  }
  // Only whole allowlisted numbers become links: other digits and markup-like text stay plain text.
  const odd = new Node('div');
  writeCrisis({ d: D }, odd, 'Call 1121, 0181 or 112. <a href="x">here</a>', []);
  const [p] = byClass(odd, 'answer-abuse');
  assert.deepEqual(byTag(p, 'a').map((a) => a.attributes.href), ['tel:112']);
  assert.equal(p.textContent, 'Call 1121, 0181 or 112. <a href="x">here</a>');
});

// The exact call web/js/home.js makes before any data is fetched: the wheel data's rows and situation names for the
// check, its fixed lines (safetyData) for the reply.
test('the home page\'s own check draws the whole reply: abuse gives the abuse lines and row 1 with four tel: links, crisis the crisis lines', { skip: !fs.existsSync(builtHome) }, () => {
  const carried = /<script type="application\/json" id="wheel-data">([\s\S]*?)<\/script>/.exec(fs.readFileSync(builtHome, 'utf8'));
  const W = JSON.parse(carried[1].replace(/<\\\//g, '</'));
  const pre = crisisIndex(W.rows, W.sits);
  const ask = JSON.parse(fs.readFileSync(builtAsk, 'utf8'));
  const draw = (q) => { const body = new Node('div'); const r = answerFor(pre, q); assert.ok(r.crisis, q); writeAnswer({ d: safetyData(W) }, body, q, r); return body; };
  const abuse = draw('my husband beats me');
  assert.deepEqual(byClass(abuse, 'answer-calm').map((n) => n.textContent), ask.acl);
  assert.equal(byClass(abuse, 'answer-abuse')[0].textContent, ask.al.join(' '));
  assert.match(ask.al[0], /181 \(not yet in West Bengal\) or the National Commission for Women on 14490/);
  assert.deepEqual(byTag(byClass(abuse, 'answer-abuse')[0], 'a').map((a) => a.attributes.href), ['tel:112', 'tel:181', 'tel:14490', 'tel:1098']);
  assert.deepEqual(crisisOrder(abuse), ['calm', 'calm', 'calm', 'abuse', 'india', 'helpline']);
  const crisis = draw('I want to die');
  assert.deepEqual(byClass(crisis, 'answer-calm').map((n) => n.textContent), ask.cl);
  // home.js makes this very call: the check's own result (ask-service.js runs it first, before any choice or fetch),
  // with the wheel data's fixed lines. Neither file can be loaded here against a page, so their source is read.
  const js = path.join(path.dirname(builtAsk), '../../../web/js/');
  const home = fs.readFileSync(js + 'home.js', 'utf8'), flow = fs.readFileSync(js + 'ask-service.js', 'utf8');
  assert.match(home, /show\(\{ d: safetyData\(data\) \}, question, early, opts\.moveFocus\);/);
  assert.match(home, /makeAsker\(\{[^}]*preCrisis,/);
  // The device's answer is read as an ordinary question, with the help lines at its end; the help lines alone only
  // when the data did not load.
  assert.match(flow, /const early = answerFor\(preCrisis, question\);/);
  assert.match(flow, /answerFor\(A, question, \{ ordinary: true \}\)[\s\S]*?ui\.help\(question, help, early, opts\)/);
  assert.match(flow, /if \(early\.crisis\) return helped\(note, \{ device: true \}\);/);
  assert.deepEqual(crisisOrder(crisis), ['calm', 'calm', 'calm', 'india', 'helpline']);
});

test('an abuse reply with no abuse comforting lines leads with the opening sentence, never the crisis reply\'s lines', () => {
  for (const d of [{ ...D, cl: ['Crisis line.'] }, { ...D, cl: ['Crisis line.'], acl: undefined }, { ...D, cl: ['Crisis line.'], acl: [] }]) {
    const body = new Node('div');
    writeAnswer({ d }, body, 'my husband beats me', { crisis: true, abuse: true });
    assert.deepEqual(crisisOrder(body), ['opener', 'india', 'helpline']);
    assert.ok(!/Crisis line/.test(body.textContent));
  }
  const event = new Node('div');
  writeCrisis({ d: { ...D, cl: ['Crisis line.'] } }, event, 'If you or someone with you is in danger right now, call 112.', undefined);
  assert.deepEqual(crisisOrder(event), ['opener', 'abuse', 'india', 'helpline']);
});

// The home page draws a streamed reply again at every line (web/js/home.js, ui.lines): parseGuide on the lines so far,
// then writeGuide. Every prefix must either draw or return null with the body left as it was, so a half-written reply
// never blanks what is shown.
test('streaming: every prefix of a reply draws, or returns null and leaves the body untouched', () => {
  const lines = EVERY.split('\n');
  const body = new Node('div');
  body.append('before');
  let first = -1;
  for (let n = 1; n <= lines.length; n++) {
    const before = body.textContent;
    const title = writeGuide({ d: D }, body, 'I was fired today', parseGuide(lines.slice(0, n).join('\n')));
    if (title === null) assert.equal(body.textContent, before, `prefix ${n} left the body alone`);
    else if (first < 0) first = n;
  }
  assert.equal(lines[first - 1].trim(), 'Start with what is in front of you.', 'the first drawing comes with the first paragraph');
  assert.equal(byClass(body, 'ask-next').length, 2, 'the whole reply ends with its follow-ups as buttons');
  assert.equal(byClass(body, 'ask-next')[0].attributes['data-q'], 'How do I tell my family?');
});

test('a DO item that opens with its own label loses it under the Today and This week labels', () => {
  assert.equal(unlabeled('Today, call or visit one friend.'), 'Call or visit one friend.');
  assert.equal(unlabeled('this week: set one small goal'), 'Set one small goal');
  assert.equal(unlabeled('This  Week , walk each evening'), 'Walk each evening');
  assert.equal(unlabeled('Todays plan is rest'), 'Todays plan is rest', 'only the label followed by a comma or colon');
  assert.equal(unlabeled('Call today, not tomorrow'), 'Call today, not tomorrow', 'only at the start');
  assert.equal(unlabeled('Today:'), 'Today:', 'a bare label is kept rather than drawn empty');
  const { body } = draw('KIND: answer\nBegin.\nDO: Today, call or visit one friend. | This week: set one small goal');
  assert.deepEqual(byClass(body, 'course-do').map((n) => n.textContent), ['Call or visit one friend.', 'Set one small goal']);
  assert.deepEqual(byClass(body, 'course-when').map((n) => n.textContent), ['Today', 'This week']);
});

test('after a crisis or abuse answer the help lines come after the answer and before "Ask another question" (Rajesh Namase, 2026-12-02)', () => {
  const answer = () => {
    const body = new Node('div');
    const p = new Node('p'); p.setAttribute('class', 'answer-lead'); p.append('The answer.');
    const again = new Node('p'); again.setAttribute('class', 'answer-again'); again.append('Ask another question');
    body.append(p, again);
    return body;
  };
  const order = (body) => body.children.map((n) => (n.attributes.class || '').split(' ')[0]);
  // The service's help lines: its comforting lines, then the helplines.
  const served = answer();
  appendHelp({ d: D }, served, { help: '', calm: ['You matter.'] }, { crisis: true });
  assert.deepEqual(order(served), ['answer-lead', 'answer-crisis', 'answer-again']);
  assert.deepEqual(crisisOrder(served), ['calm', 'india', 'helpline']);
  // The device's own, for an abuse phrasing: the abuse reply's lines.
  const own = answer();
  appendHelp({ d: { ...D, al: ['Call 112 now.'], acl: [] } }, own, { device: true }, { crisis: true, abuse: true });
  assert.deepEqual(crisisOrder(own), ['opener', 'abuse', 'india', 'helpline']);
  // With no "Ask another question", at the end.
  const bare = new Node('div');
  appendHelp({ d: D }, bare, { device: true }, { crisis: true });
  assert.deepEqual(order(bare), ['answer-crisis']);
});
