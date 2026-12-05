// Runs before the first paint (a plain blocking script in the head, never a module): marks the page as having
// JavaScript and applies a saved light or dark theme, so a saved choice never flashes the other palette. It is a
// file and not an inline script so the site's Content-Security-Policy can refuse every inline script.
document.documentElement.classList.add('js');
try { var t = localStorage.getItem('theme'); if (t === 'dark' || t === 'light') document.documentElement.dataset.theme = t; } catch (e) {}
// The first view of a page in a visit plays its one-time flourishes (web/css/motion.css, html.first); a second view of
// the same page in that visit rests. The pages seen are kept for the visit only, in this tab. Where the browser keeps
// nothing, no page is marked and every page simply rests.
try {
  var seen = (sessionStorage.getItem('seen') || '').split('\n'), here = location.pathname;
  if (seen.indexOf(here) < 0) {
    document.documentElement.classList.add('first');
    sessionStorage.setItem('seen', seen.concat(here).slice(-200).join('\n'));
  }
} catch (e) {}
// The scroll effect on trial (motion.css): ?scroll=a, b, c or off in the address chooses one for this visit, kept in
// this tab so it holds from page to page. With nothing chosen, nothing is set.
try {
  var pick = /[?&]scroll=(a|b|c|off)(&|$)/.exec(location.search), scroll = pick && pick[1];
  try { if (scroll) sessionStorage.setItem('scroll', scroll); else scroll = sessionStorage.getItem('scroll'); } catch (e) {}
  if (scroll) document.documentElement.dataset.scroll = scroll;
} catch (e) {}
// From a cover into its page: when the fade between pages runs, the one cover on a shelf that leads to the page being
// opened (or that the reader is coming back from) is named, so the browser moves it into the painting on the text's
// own page and back (motion.css, "cover"). A page that has a painting of its own names nothing, so no name is used twice.
function coverFor(url) {
  if (!url || document.querySelector('.cover-plate')) return null;
  var want = String(url).split('#')[0], links = document.querySelectorAll('.book h3 a');
  for (var i = 0; i < links.length; i++) if (links[i].href === want) return links[i].closest('.book');
  return null;
}
function nameCover(url, transition) {
  var book = coverFor(url);
  if (!book) return;
  book.style.viewTransitionName = 'cover';
  var clear = function () { book.style.viewTransitionName = ''; };
  transition.finished.then(clear, clear);
  addEventListener('pageshow', clear, { once: true });   // a page kept by the browser and shown again starts unnamed
}
addEventListener('pageswap', function (e) {
  if (e.viewTransition && e.activation && e.activation.entry) nameCover(e.activation.entry.url, e.viewTransition);
});
// A page that arrives through the fade between pages is faded in already, so it skips its own load fade
// (web/css/base.css, page-in) and the content does not dip twice. pagereveal fires before the first frame.
addEventListener('pagereveal', function (e) {
  if (!e.viewTransition) return;
  document.documentElement.classList.add('vt-in');
  var from = window.navigation && navigation.activation && navigation.activation.from;
  if (from) nameCover(from.url, e.viewTransition);
});
