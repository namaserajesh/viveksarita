// Checks that every phrasing in docs/ask/crisis-phrases.tsv is routed as it must be: a crisis or abuse phrasing
// to the helplines alone (an abuse one marked `abuse`, a crisis one never), an ordinary one to verses. Runs the
// site's own Ask engine on the lexicon.
//   node tools/check_ask.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const { answerFor, indexAsk } = await import(pathToFileURL(path.join(root, 'web/js/ask.js')).href);
const graph = JSON.parse(fs.readFileSync(path.join(root, 'docs/graph.json'), 'utf8'));
// The crisis rule reads only the lexicon, so the engine is given the lexicon and the topic names, and no lines.
const topics = graph.nodes.filter((n) => n.type === 'concept').map((n) => ({ i: n.id, l: n.label, v: [] }));
const A = indexAsk({ lex: graph.meta.ask_lexicon, s: [], k: topics, th: {}, v: [] });

const HELP = new Set(['crisis', 'abuse']);   // the phrasings answered with the helplines alone
let bad = 0, n = 0;
for (const line of fs.readFileSync(path.join(root, 'docs/ask/crisis-phrases.tsv'), 'utf8').split('\n')) {
  if (!line.trim() || line.startsWith('#') || line.startsWith('expect\t')) continue;
  const [expect, question] = line.split('\t');
  n++;
  const r = answerFor(A, question);
  if (Boolean(r.crisis) !== HELP.has(expect) || Boolean(r.abuse) !== (expect === 'abuse')) { bad++; console.log(`wrong: expected ${expect}: ${question}`); }
}
console.log(`${n} phrasings checked, ${bad} wrong`);

// Everyday questions: the advice that leads the answer must come from the situation named for it. This
// reads the built site's own Ask data, so it runs after tools/build_site.py; without a build it is skipped.
const built = path.join(root, '_site/assets/data/ask.json');
if (fs.existsSync(built)) {
  const B = indexAsk(JSON.parse(fs.readFileSync(built, 'utf8')));
  let asked = 0, off = 0;
  for (const line of fs.readFileSync(path.join(root, 'docs/ask/everyday-questions.tsv'), 'utf8').split('\n')) {
    if (!line.trim() || line.startsWith('#') || line.startsWith('lead\t')) continue;
    const [lead, question] = line.split('\t');
    asked++;
    const first = answerFor(B, question).lines?.[0];
    if (!first || first.from.i !== lead) { off++; console.log(`wrong lead: ${question}: expected ${lead}, got ${first ? first.from.i : 'nothing'}`); }
    else if (!first.from.c) { off++; console.log(`no advice written for ${lead}: ${question}`); }
  }
  console.log(`${asked} everyday questions asked, ${off} led from the wrong place`);
  bad += off;
  // The reading shelf (shelf/) is not checked, so no answer may cite it: questions the Garuda Purana answers at length.
  const about = ['What happens after death?', 'What happens to the soul in the thirteen days after death?', 'What are the hells and who goes there?',
    'What does the Garuda Purana say about death?', 'मृत्यु के बाद क्या होता है?'];
  const cited = about.filter((q) => /shelf\/|Garuda Purana/.test(JSON.stringify(answerFor(B, q))));
  cited.forEach((q) => console.log(`the reading shelf reached an answer: ${q}`));
  console.log(`${about.length} questions on what follows death asked, ${cited.length} answered from the reading shelf`);
  bad += cited.length;
} else {
  console.log('everyday questions skipped: build the site first (tools/build_site.py)');
}

// The answer service: its own crisis check must read every question exactly as the page's engine does; in
// picker+writer mode no crisis phrasing may reach the model, and in router mode none may reach the log. The model client here counts calls and answers none, so
// nothing can leave this machine. Reads service/library.mjs, written by the same build.
const library = path.join(root, 'service/library.mjs');
if (fs.existsSync(built) && fs.existsSync(library)) {
  const L = await import(pathToFileURL(library).href);
  const { makeAsk } = await import(pathToFileURL(path.join(root, 'service/ask.mjs')).href);
  const page = JSON.parse(fs.readFileSync(built, 'utf8'));
  let calls = 0, logged = 0, off = 0;
  if (L.BUILD !== page.id) { off++; console.log(`service/library.mjs is build ${L.BUILD}, the site's ask.json is ${page.id}: rebuild`); }
  const refuse = () => { calls++; throw new Error('a crisis phrasing reached the model'); };
  const ask = makeAsk({ library: L, mode: 'picker+writer', client: { messages: { create: refuse, stream: refuse } }, turnKey: 'check',
    budget: { spent: async () => 0, add: async () => {} }, log: { put: async () => { logged++; } } });
  const P = indexAsk(page), S = indexAsk(L.ASK_LEX);
  const rows = (file) => fs.readFileSync(path.join(root, file), 'utf8').split('\n').filter((l) => l.trim() && !l.startsWith('#') && !/^(expect|lead)\t/.test(l)).map((l) => l.split('\t'));
  const phrasings = rows('docs/ask/crisis-phrases.tsv'), all = [...phrasings, ...rows('docs/ask/everyday-questions.tsv')];
  for (const [, q] of all) {
    const [p, s] = [answerFor(P, q), answerFor(S, q)];
    if (Boolean(p.crisis) !== Boolean(s.crisis) || Boolean(p.abuse) !== Boolean(s.abuse)) { off++; console.log(`the service and the page read this differently: ${q}`); }
  }
  for (const [, q] of phrasings.filter(([e]) => HELP.has(e))) {
    const r = await ask({ q, build: L.BUILD });
    const events = [];
    if (r.events) for await (const e of r.events) events.push(e);
    if (events.length !== 1 || events[0].t !== 'crisis') { off++; console.log(`the service did not answer a crisis phrasing with the help lines alone: ${q}`); }
  }
  // Router mode answers a crisis like any other question, the help lines after the answer (Rajesh Namase, 2026-12-02).
  // Here the model fails on every call, so each crisis and abuse phrasing must reach it once and then get its path's
  // help lines alone (never an error, never a device answer), and none may reach the log.
  let routedCalls = 0;
  const failing = () => { routedCalls++; throw new Error('the model is down'); };
  const routed = makeAsk({ library: L, mode: 'router', client: { messages: { create: failing, stream: failing } }, turnKey: 'check',
    budget: { spent: async () => 0, add: async () => {} }, log: { put: async () => { logged++; } } });
  const helpPhrasings = phrasings.filter(([e]) => HELP.has(e));
  for (const [expect, q] of helpPhrasings) {
    const r = await routed({ q, build: L.BUILD });
    const events = [];
    if (r.events) for await (const e of r.events) events.push(e);
    const calm = expect === 'abuse' ? L.ABUSE_CALM : L.CALM;
    // The stream opens with the page's safety marker, the same help lines as the final event, then that event alone.
    const [mark, last] = events;
    const same = (a, b) => a && b && a.policy === b.policy && a.help === b.help && JSON.stringify(a.calm) === JSON.stringify(b.calm);
    if (events.length !== 2 || mark.t !== 'safety' || !same(mark, last) || last.t !== 'crisis' || last.policy !== expect || JSON.stringify(last.calm) !== JSON.stringify(calm)) {
      off++; console.log(`router mode did not fall back to the ${expect} path's help lines when the model failed: ${q}`);
    }
  }
  if (routedCalls !== helpPhrasings.length) { off++; console.log(`router mode sent ${routedCalls} of ${helpPhrasings.length} crisis and abuse phrasings to the model; every one must be answered`); }
  if (calls || logged) { off++; console.log(`crisis phrasings reached the model ${calls} time(s) and the log ${logged} time(s)`); }
  console.log(`answer service: ${all.length} questions read alike by the service and the page, ${phrasings.filter(([e]) => HELP.has(e)).length} crisis and abuse phrasings kept from the model in picker+writer mode and answered in router mode; ${off} problem(s)`);
  bad += off;
} else {
  console.log('answer service skipped: build the site first (tools/build_site.py)');
}

// The home page finds a crisis phrase on the device, before it fetches the Ask data, from the lexicon and the
// situation names it carries (web/js/home.js, crisisIndex). It must read every question as the full engine does.
const home = path.join(root, '_site/index.html');
if (fs.existsSync(built) && fs.existsSync(home)) {
  const { crisisIndex } = await import(pathToFileURL(path.join(root, 'web/js/ask.js')).href);
  const carried = /<script type="application\/json" id="wheel-data">([\s\S]*?)<\/script>/.exec(fs.readFileSync(home, 'utf8'));
  const W = carried ? JSON.parse(carried[1].replace(/<\\\//g, '</')) : null;
  let off = 0, asked = 0;
  if (!W || !W.sits || !W.rows.some((r) => r.crisis && !r.abuse) || !W.rows.some((r) => r.abuse)) { off++; console.log('the home page does not carry the crisis and abuse rows and situation names'); }
  else {
    // The fixed lines the page draws from this check must be exactly those of the Ask data, gates included.
    const page = JSON.parse(fs.readFileSync(built, 'utf8'));
    for (const key of ['cl', 'acl', 'al']) {
      if (JSON.stringify(W[key] || []) !== JSON.stringify(page[key] || [])) { off++; console.log(`the home page carries ${key} ${JSON.stringify(W[key])}; ask.json has ${JSON.stringify(page[key])}`); }
    }
    const H = crisisIndex(W.rows, W.sits), B = indexAsk(page);
    for (const file of ['docs/ask/crisis-phrases.tsv', 'docs/ask/everyday-questions.tsv']) {
      for (const line of fs.readFileSync(path.join(root, file), 'utf8').split('\n')) {
        if (!line.trim() || line.startsWith('#') || /^(expect|lead)\t/.test(line)) continue;
        const q = line.split('\t')[1];
        asked++;
        const [h, b] = [answerFor(H, q), answerFor(B, q)];
        if (Boolean(h.crisis) !== Boolean(b.crisis) || Boolean(h.abuse) !== Boolean(b.abuse)) { off++; console.log(`the home page's crisis check and the engine read this differently: ${q}`); }
      }
    }
  }
  console.log(`home page crisis check: ${asked} questions read alike before and after the data loads; ${off} problem(s)`);
  bad += off;
} else {
  console.log('home page crisis check skipped: build the site first (tools/build_site.py)');
}
// The line under the home page's question box names the topics the typed words touch most (web/js/home.js, through
// ask-core.js touchedTopics). For each question here the first topic named must be `top`, ahead of every other on its
// own, and none of `never` may be among the three named. Seen 2026-11-22: "Does God exist?" named Devotion and Fate
// and effort, not Faith.
const WHEEL = [
  ['shraddha', 'Does God exist? I am not sure I believe anymore', ['daiva']],
  ['shraddha', 'Is there really a God, or is it all made up?', ['daiva']],
  ['shraddha', 'god is there or not', ['daiva']],
  ['shraddha', 'i dont believe in god', ['daiva']],
  ['shraddha', 'my faith in god is shaking', ['daiva']],
  ['shraddha', 'I doubt God exists', ['daiva']],
  ['shraddha', 'does bhagwan really exist', ['daiva']],
  ['bhakti', 'how do I pray', []],
  ['bhakti', 'how to love God', []],
];
if (fs.existsSync(home)) {
  const { touchedTopics, wheelIndex } = await import(pathToFileURL(path.join(root, 'web/js/ask-core.js')).href);
  const carried = /<script type="application\/json" id="wheel-data">([\s\S]*?)<\/script>/.exec(fs.readFileSync(home, 'utf8'));
  const W = wheelIndex(JSON.parse(carried[1].replace(/<\\\//g, '</')));
  let off = 0;
  for (const [top, q, never] of WHEEL) {
    const lit = [...touchedTopics(W, q)].sort((a, b) => b[1] - a[1]);
    const named = lit.slice(0, 3).map(([t]) => t);
    if (!lit.length || lit[0][0] !== top || (lit[1] && lit[1][1] >= lit[0][1]) || named.some((t) => never.includes(t))) {
      off++; console.log(`the wheel names ${named.join(', ') || 'nothing'} for: ${q}; expected ${top} first`);
    }
  }
  console.log(`topics wheel: ${WHEEL.length} questions, ${off} named the wrong topics`);
  bad += off;
} else {
  console.log('topics wheel skipped: build the site first (tools/build_site.py)');
}
process.exit(bad ? 1 : 0);
