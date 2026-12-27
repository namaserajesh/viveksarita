// The order search shows verses in, kept apart from search.js (which needs the page) so a test can import it.
//
// Book order would put a verse that only carries a word inside a longer word, or in its reference, ahead of the
// ones that say it. So a meaning with every word whole comes first, then a meaning with the word inside another,
// then the rest. Within each of those, a line that may be offered as guidance (`g` in search.json, the library's
// guide_ok) comes before a line that only holds the words. The sort is stable, so each group
// stays in reading order.

const escape = (w) => w.replace(/[.+]/g, '\\$&');

// `words` are the folded search words; `v.en` is the folded meaning, `v.g` is 1 for a guide line.
export function orderVerses(verses, words) {
  const whole = words.map((w) => new RegExp('(?:^|[^\\p{L}\\p{N}])' + escape(w) + '(?:$|[^\\p{L}\\p{N}])', 'u'));
  const match = (v) => (whole.every((r) => r.test(v.en)) ? 0 : words.every((w) => v.en.includes(w)) ? 1 : 2);
  return verses.map((v) => [match(v) * 2 + (v.g ? 0 : 1), v]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
}

// An idea's term (dharma, karma, moksha; the topic's `term`, already normalized) matches a query word whole, or as its
// prefix of four letters or more (krodh, dharm), never inside another word: "harm" must not reach Right conduct through
// dharma, nor "him" Non-harm through ahimsa.
// A search word matches a word in a line whole ("son" finds "son", never "person" or "reason"), or as the start of a
// word when it has four letters or more ("verse" finds "verses", "anger" finds "angered"). Built once per search.
export function wordIn(w) {
  const r = new RegExp('(?:^|[^\\p{L}\\p{M}\\p{N}])' + escape(w) + (w.length >= 4 ? '' : '(?:$|[^\\p{L}\\p{M}\\p{N}])'), 'u');
  return (hay) => r.test(hay);
}

export const termHit = (x, w) => Boolean(x.term) && (x.term === w || (w.length >= 4 && x.term.startsWith(w)));
