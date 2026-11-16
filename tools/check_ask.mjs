// Checks that every phrasing in docs/ask/crisis-phrases.tsv is routed as it must be: a crisis phrasing
// to the helplines alone, an ordinary one to verses. Runs the site's own Ask engine on the lexicon.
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

let bad = 0, n = 0;
for (const line of fs.readFileSync(path.join(root, 'docs/ask/crisis-phrases.tsv'), 'utf8').split('\n')) {
  if (!line.trim() || line.startsWith('#') || line.startsWith('expect\t')) continue;
  const [expect, question] = line.split('\t');
  n++;
  if (Boolean(answerFor(A, question).crisis) !== (expect === 'crisis')) { bad++; console.log(`wrong: expected ${expect}: ${question}`); }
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
} else {
  console.log('everyday questions skipped: build the site first (tools/build_site.py)');
}
process.exit(bad ? 1 : 0);
