// Checks that every phrasing in docs/ask/crisis-phrases.tsv is routed as it must be: a crisis phrasing
// to the helplines alone, an ordinary one to verses. Uses the site's own word handling.
//   node tools/check_ask.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const { cleanText, stem, stems } = await import(pathToFileURL(path.join(root, 'web/js/ask-core.js')).href);
const lexicon = JSON.parse(fs.readFileSync(path.join(root, 'docs/graph.json'), 'utf8')).meta.ask_lexicon;
const crisis = lexicon.find((r) => r.target === 'crisis');
const phrases = crisis.cues.filter((c) => c.includes(' ')).map((c) => ' ' + cleanText(c).trim() + ' ');
const words = crisis.cues.filter((c) => !c.includes(' ')).map(stem);
const isCrisis = (q) => { const text = cleanText(q), set = stems(q); return phrases.some((p) => text.includes(p)) || words.some((w) => set.has(w)); };

let bad = 0, n = 0;
for (const line of fs.readFileSync(path.join(root, 'docs/ask/crisis-phrases.tsv'), 'utf8').split('\n')) {
  if (!line.trim() || line.startsWith('#') || line.startsWith('expect\t')) continue;
  const [expect, question] = line.split('\t');
  n++;
  if (isCrisis(question) !== (expect === 'crisis')) { bad++; console.log(`wrong: expected ${expect}: ${question}`); }
}
console.log(`${n} phrasings checked, ${bad} wrong`);
process.exit(bad ? 1 : 0);
