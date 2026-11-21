// The one-shot ask marker, shared by site.js (every page sets it) and home.js (which reads it). Kept apart from the
// answer code so a page that only follows a link loads nothing more.
//
// A link inside the site to the home page with a question (#q=) is a starting point the reader pressed: site.js keeps
// the question in sessionStorage as it is followed, and home.js asks it as a deliberate ask only when the question it
// finds in the address is that one, removing the marker at once. A reload, Back, Forward, or a typed or shared address
// carries no marker, so its question is never sent on its own. A flag in the address would travel with a shared link.
export const INTENT = 'ask-intent';

// `href` is the link's resolved address; `home` the home page's (both absolute). True when the marker was set.
export function markIntent(href, home, storage) {
  let to, at;
  try { to = new URL(href); at = new URL(home); } catch (e) { return false; }
  const m = /^#q=([^&]*)/.exec(to.hash);
  if (!m || to.origin !== at.origin || (to.pathname !== at.pathname && to.pathname !== at.pathname + 'index.html')) return false;
  let question;
  try { question = decodeURIComponent(m[1]).slice(0, 500).trim(); } catch (e) { return false; }
  if (!question) return false;
  try { storage().setItem(INTENT, question); return true; } catch (e) { return false; }   // storage off: the question waits for a press
}

// True when `question` is the one a starting point marked. The marker is removed either way, so it is used once.
export function takeIntent(question, storage) {
  let marked = null;
  try { const s = storage(); marked = s.getItem(INTENT); s.removeItem(INTENT); } catch (e) { return false; }
  return marked !== null && marked === question;
}
