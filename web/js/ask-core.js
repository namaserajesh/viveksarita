// Word handling shared by everything that reads a question: the home page's topics wheel now, the
// Ask engine next. Moved unchanged from the explorer page (docs/index.html).

// Words that carry no topic. "should" and "not" stay out of single-word matching but still count inside
// phrase cues such as "should i" and "do not want to live", which are matched on the whole sentence.
export const STOP = new Set(('i im ive me my mine myself we our us you your he him his she her it its they them their a an the and or but if so of to in on at for with ' +
  'about from by as is am are was were be been being have has had do does did not no nor very really just can cant could would should will wont shall may might must ' +
  'this that these those there here what which who whom how why when where all any some more most such than too also only own same into over under again then once ' +
  'up out off get got feel feels feeling felt keep keeps know like make going go want much many even still ever every something anything nothing everything one way').split(' '));

export function stem(w) {
  w = w.replace(/'s$/, '').replace(/'/g, '');
  if (w.length > 4 && /ies$|ied$/.test(w)) return w.slice(0, -3) + 'y';
  if (w.length > 5 && w.endsWith('ing')) w = w.slice(0, -3);
  else if (w.length > 4 && w.endsWith('ed')) w = w.slice(0, -2);
  else if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss')) w = w.slice(0, -1);
  return w.length > 3 ? w.replace(/e$/, '') : w;
}

export const cleanText = (t) => ' ' + t.toLowerCase().replace(/[’‘]/g, "'").replace(/[^a-z0-9' -]+/g, ' ').replace(/-/g, ' ').replace(/\s+/g, ' ').trim() + ' ';

export const stems = (t) => new Set(cleanText(t).split(' ').filter((w) => w && !STOP.has(w.replace(/'/g, ''))).map(stem));
