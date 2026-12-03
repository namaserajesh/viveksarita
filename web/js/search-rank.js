// The order search shows verses in, kept apart from search.js (which needs the page) so a test can import it.
//
// Book order would put a verse that only carries a word inside a longer word, or in its reference, ahead of the
// ones that say it. So a meaning with every word whole comes first, then a meaning with the word inside another,
// then the rest. Within each of those, a line offered as guidance (`g` in search.json: fit for the Ask page, the
// life pages and today's verse) comes before a line that only holds the words. The sort is stable, so each group
// stays in reading order.

const escape = (w) => w.replace(/[.+]/g, '\\$&');

// `words` are the folded search words; `v.en` is the folded meaning, `v.g` is 1 for a guide line.
export function orderVerses(verses, words) {
  const whole = words.map((w) => new RegExp('(?:^|[^\\p{L}\\p{N}])' + escape(w) + '(?:$|[^\\p{L}\\p{N}])', 'u'));
  const match = (v) => (whole.every((r) => r.test(v.en)) ? 0 : words.every((w) => v.en.includes(w)) ? 1 : 2);
  return verses.map((v) => [match(v) * 2 + (v.g ? 0 : 1), v]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
}
