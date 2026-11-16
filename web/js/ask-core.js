// Word handling shared by everything that reads a question: the home page's topics wheel now, the
// Ask engine next. Moved unchanged from the explorer page (docs/index.html).

// Words that carry no topic. "should" and "not" stay out of single-word matching but still count inside
// phrase cues such as "should i" and "do not want to live", which are matched on the whole sentence.
export const STOP = new Set(('i im ive me my mine myself we our us you your he him his she her it its they them their a an the and or but if so of to in on at for with ' +
  'about from by as is am are was were be been being have has had do does did not no nor very really just can cant could would should will wont shall may might must ' +
  'this that these those there here what which who whom how why when where all any some more most such than too also only own same into over under again then once ' +
  'up out off get got feel feels feeling felt keep keeps know like make going go want much many even still ever every something anything nothing everything one way ' +
  // Verbs and fillers of a "how to" question. They say nothing about its subject, and matched on their own they
  // pulled answers from situations that merely share the word ("deal with my wife", "dealing falsely").
  'deal dealing dealt handle handling raise raised raising better become becoming became improve improving need needs thing things person good reach reaching reached').split(' '));

export function stem(w) {
  w = w.replace(/'s$/, '').replace(/'/g, '');
  if (w.length > 4 && /ies$|ied$/.test(w)) return w.slice(0, -3) + 'y';
  if (w.length > 6 && w.endsWith('ful')) w = w.slice(0, -3);   // successful, peaceful
  if (w.length > 5 && w.endsWith('ing')) w = w.slice(0, -3);
  else if (w.length > 4 && w.endsWith('ed')) w = w.slice(0, -2);
  else if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss')) w = w.slice(0, -1);
  return w.length > 3 ? w.replace(/e$/, '') : w;
}

export const cleanText = (t) => ' ' + t.toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' -]+/g, ' ').replace(/-/g, ' ').replace(/\s+/g, ' ').trim() + ' ';

// True when two words differ by one letter changed, added, dropped, or two neighbors swapped.
export function oneSlip(a, b) {
  if (a === b || Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (i < a.length && i < b.length && a[i] === b[i]) i++;
  const rest = (x, y) => a.slice(i + x) === b.slice(i + y);
  if (a.length === b.length) return rest(1, 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && rest(2, 2));
  return a.length > b.length ? rest(1, 0) : rest(0, 1);
}

export const stems = (t) => new Set(cleanText(t).split(' ').filter((w) => w && !STOP.has(w.replace(/'/g, ''))).map(stem));
