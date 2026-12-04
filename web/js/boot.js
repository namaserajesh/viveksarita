// Runs before the first paint (a plain blocking script in the head, never a module): marks the page as having
// JavaScript and applies a saved light or dark theme, so a saved choice never flashes the other palette. It is a
// file and not an inline script so the site's Content-Security-Policy can refuse every inline script.
document.documentElement.classList.add('js');
try { var t = localStorage.getItem('theme'); if (t === 'dark' || t === 'light') document.documentElement.dataset.theme = t; } catch (e) {}
// A page that arrives through the fade between pages is faded in already, so it skips its own load fade
// (web/css/base.css, page-in) and the content does not dip twice. pagereveal fires before the first frame.
addEventListener('pagereveal', function (e) { if (e.viewTransition) document.documentElement.classList.add('vt-in'); });
