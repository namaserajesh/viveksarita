// Reads the guide's reply into parts the page can draw. The reply's shape is set in docs/ask/guide-rules.md
// (Format): labeled lines, paragraphs, and marks such as [[412]] (a line) and [[s12]] (a saying), each a
// place in the Ask data. Nothing here trusts the reply: a mark is only a number until the page finds that
// line in its own data, and every word is later set as text, never as markup.

const KINDS = new Set(['answer', 'crisis', 'unclear', 'off-topic']);
const MARK = /\[\[\s*(s?)(\d{1,5})\s*\]\]/g;

// Returns { kind, reading, parts: [{ p } | { v } | { s }], do: [], help, read: [], next: [], ask, say }.
// `do` is what to do: the first item for today, the others for this week. A STEP line, the shape before DO,
// gives one item. `read` holds line numbers to read on, each once, at most three; the page links each to
// its chapter and draws no quote for it. Every label but KIND may be missing, and they may come in any order.
// A reply that names no known kind comes back with kind '' and is to be treated as no reply at all.
export function parseGuide(text) {
  const g = { kind: '', reading: '', parts: [], do: [], help: '', read: [], next: [], ask: '', say: '' };
  let para = [];
  const flush = () => { if (para.length) g.parts.push({ p: para.join(' ') }); para = []; };
  for (const raw of String(text).split('\n')) {
    const line = raw.trim();
    const label = /^(KIND|READING|READ|DO|STEP|HELP|NEXT|ASK|SAY):\s*(.*)$/.exec(line);
    if (label) {
      flush();
      const value = label[2].trim();
      if (label[1] === 'KIND') g.kind = KINDS.has(value.toLowerCase()) ? value.toLowerCase() : '';
      else if (label[1] === 'NEXT') g.next = value.split('|').map((q) => q.trim()).filter(Boolean).slice(0, 3);
      else if (label[1] === 'DO') g.do = value.split('|').map((q) => q.trim()).filter(Boolean).slice(0, 3);
      else if (label[1] === 'STEP') { if (!g.do.length && value) g.do = [value]; }
      else if (label[1] === 'READ') {
        for (const m of value.matchAll(MARK)) if (!m[1] && !g.read.includes(Number(m[2])) && g.read.length < 3) g.read.push(Number(m[2]));
      } else g[label[1].toLowerCase()] = value;
    } else if (!line || /^```/.test(line)) {
      flush();
    } else {
      // A mark belongs on its own line, but one written inside a sentence still becomes a quote in place.
      let at = 0;
      for (const m of line.matchAll(MARK)) {
        const before = line.slice(at, m.index).trim();
        if (before) para.push(before);
        flush();
        g.parts.push(m[1] ? { s: Number(m[2]) } : { v: Number(m[2]) });
        at = m.index + m[0].length;
      }
      const rest = line.slice(at).trim();
      if (rest) para.push(rest);
    }
  }
  flush();
  return g;
}
