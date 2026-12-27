// Site chrome: the menu of life areas, the notice, the theme choice, the header search, copying a
// verse, and links to pages a partial build has not written yet.

import { markIntent } from './intent.js';
import { reminderIcs, parseTime } from './ics.js';

const menu = document.getElementById('site-menu');
const toggles = [...document.querySelectorAll('.menu-toggle, .menu-open')];
// Below this width the menu is a full screen sheet (modal); above it, a panel under the header.
const wide = matchMedia('(min-width: 56.0625rem)');
let opener = null;

const setExpanded = (on) => toggles.forEach((b) => b.setAttribute('aria-expanded', String(on)));

function openMenu(from) {
  if (menu.open) return;
  opener = from;
  if (wide.matches) menu.show(); else menu.showModal();
  setExpanded(true);
  if (wide.matches) menu.querySelector('a').focus();
}
const closeMenu = () => { if (menu.open) menu.close(); };

if (menu) {
  toggles.forEach((b) => b.addEventListener('click', () => {
    // A panel the pointer opened stays open when its button is pressed: the press says "I want this", and focus goes into it.
    if (menu.open && 'hover' in menu.dataset) { delete menu.dataset.hover; opener = b; menu.querySelector('a').focus(); return; }
    if (menu.open) closeMenu(); else openMenu(b);
  }));
  menu.querySelector('.menu-close').addEventListener('click', closeMenu);
  menu.addEventListener('close', () => { setExpanded(false); if (opener) opener.focus(); opener = null; });
  menu.addEventListener('click', (e) => { if (e.target === menu) closeMenu(); });   // a tap on the backdrop
  document.addEventListener('pointerdown', (e) => {
    if (menu.open && wide.matches && !menu.contains(e.target) && !toggles.some((b) => b.contains(e.target))) closeMenu();
  });
  menu.addEventListener('focusout', (e) => {
    if (menu.open && wide.matches && e.relatedTarget && !menu.contains(e.relatedTarget) && !toggles.includes(e.relatedTarget)) {
      opener = null;   // focus has moved on by itself; do not pull it back
      closeMenu();
    }
  });
  wide.addEventListener('change', closeMenu);

  // With a mouse on a wide screen the panel also opens when the pointer rests on "Life", and closes a moment
  // after the pointer has left both the name and the panel. A short wait each way keeps a pointer that is only
  // passing through from opening it, and lets the pointer travel from the name down to the panel. Opened this
  // way the panel does not take focus: nothing was pressed. Click, keyboard and touch work as before.
  const hover = matchMedia('(hover: hover) and (pointer: fine)');
  const life = document.querySelector('.site-nav .menu-toggle')?.closest('li') ?? null;
  let waitOpen = 0, waitClose = 0;
  const hoverOpen = () => {
    clearTimeout(waitClose);
    if (menu.open || !wide.matches || !hover.matches) return;
    waitOpen = setTimeout(() => {
      if (menu.open) return;
      const was = document.activeElement;
      menu.show();   // a dialog puts focus on its first link when it opens; a pointer resting on a word did not ask for that
      if (was && was !== document.body) was.focus({ preventScroll: true }); else document.activeElement?.blur();
      setExpanded(true);
      menu.dataset.hover = '';
    }, 120);
  };
  const hoverClose = () => {
    clearTimeout(waitOpen);
    if (!menu.open || !('hover' in menu.dataset)) return;
    waitClose = setTimeout(() => { if (!menu.contains(document.activeElement)) closeMenu(); }, 250);
  };
  for (const el of [life, menu]) {
    el?.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') (el === menu ? clearTimeout(waitClose) : hoverOpen()); });
    el?.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') hoverClose(); });
  }
  menu.addEventListener('close', () => { delete menu.dataset.hover; });
}

// One notice at a time. It stays until it is dismissed (its button, or Escape) or replaced: nothing
// on this site disappears on a timer. Its box is hidden until it is needed, and a status inside a hidden
// box is not reliably read out the first time, so the words are said through the page's standing status line.
const notice = document.querySelector('.notice');
const noticeText = document.getElementById('notice-text');
export function note(text, href, label) {
  if (!notice) return;
  notice.hidden = false;
  noticeText.textContent = text;
  requestAnimationFrame(() => document.documentElement.style.setProperty('--notice-h', notice.offsetHeight + 'px'));   // the back-to-top button sits above it, however many lines it takes
  announce(text);
  if (href) {
    const a = document.createElement('a');
    a.href = href;
    a.textContent = label;
    noticeText.append(' ', a);
  }
}
const dismiss = () => { if (notice && !notice.hidden) { noticeText.textContent = ''; notice.hidden = true; return true; } return false; };
notice?.querySelector('.notice-close').addEventListener('click', dismiss);

// Escape closes the menu if it is open, otherwise the notice.
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  if (menu && menu.open) { e.preventDefault(); closeMenu(); } else dismiss();
});

// A starting point on another page is a link to the home page with the question after #q=: following it is a
// deliberate ask, so the question is marked for home.js, once (intent.js). Nothing is marked for a link opened in a new
// tab or window, which the reader then asks with a press.
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[href*="#q="]');
  if (!a || a.hasAttribute('data-soon') || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || (a.target && a.target !== '_self')) return;
  markIntent(a.href, new URL((document.getElementById('main')?.dataset.root || '') || './', location.href).href, () => sessionStorage);
});

// A link to a page this build does not include yet says so, instead of opening a missing page.
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[data-soon]');
  if (!a) return;
  e.preventDefault();
  note('That page is not built yet. It arrives in the next step.');
});

// The header search carries no name and no action, so nothing typed is ever sent to a server. It opens
// the search page with the words after the # sign; a verse reference goes straight to the verse from there.
const main = document.getElementById('main');
for (const form of document.querySelectorAll('.site-search, form[data-search]')) {   // the header's box, and the one on the not-found page
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const q = form.querySelector('input').value.trim();
    const page = (main?.dataset.root || '') + 'search/' + (main?.hasAttribute('data-explicit') ? 'index.html' : '');
    location.href = page + (q ? '#q=' + encodeURIComponent(q) + '&go=1' : '');
  });
}
// "/" puts the cursor in the page's own box, from anywhere outside a text field: the question box on the home
// page, the search box everywhere else.
document.addEventListener('keydown', (e) => {
  if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || e.target.closest('input, textarea, select, [contenteditable]')) return;
  const box = document.getElementById('ask-q') || document.getElementById('search-q') || document.getElementById('site-q');
  if (!box || box.offsetParent === null) return;
  e.preventDefault();
  box.focus();
});

// Ctrl K (the Command key and K on a Mac) puts the cursor in the header's search field from anywhere, a text
// field included; it is a combination, so it never takes a letter typed as text. Where the field is not shown
// (a narrow screen) it goes to the page's own search box, or opens the search page. The hint inside the field
// says the Mac's sign on a Mac.
const mac = /Mac|iPhone|iPad/.test(navigator.userAgentData?.platform || navigator.platform || '');
if (mac) for (const k of document.querySelectorAll('.site-search-key')) k.textContent = '⌘K';
document.addEventListener('keydown', (e) => {
  if (e.key.toLowerCase() !== 'k' || e.altKey || e.shiftKey || !(mac ? e.metaKey && !e.ctrlKey : e.ctrlKey && !e.metaKey)) return;
  const box = [document.getElementById('site-q'), document.getElementById('search-q')].find((b) => b && b.offsetParent !== null);
  const way = document.querySelector('.site-header a.only-narrow[href]');
  if (!box && !way) return;
  e.preventDefault();
  if (box) { box.focus(); box.select(); } else way.click();
});

// Theme: System follows the device; Light and Dark are remembered on this device only. The footer's three
// options hold the choice; the header's button sets Light or Dark there, and its name always says what a press
// will do, also when the device changes its own setting while System is chosen.
const theme = document.getElementById('theme');
const toggle = document.querySelector('.theme-toggle');
const deviceDark = matchMedia('(prefers-color-scheme: dark)');
const options = theme ? [...theme.querySelectorAll('input[name="theme"]')] : [];
const isDark = () => (document.documentElement.dataset.theme || (deviceDark.matches ? 'dark' : 'light')) === 'dark';
const nameToggle = () => toggle?.setAttribute('aria-label', isDark() ? 'Switch to the light theme' : 'Switch to the dark theme');
function setTheme(v) {
  if (v === 'system') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = v;
  try { if (v === 'system') localStorage.removeItem('theme'); else localStorage.setItem('theme', v); } catch (e) { /* not remembered */ }
  options.forEach((o) => { o.checked = o.value === v; });
  nameToggle();
}
{
  let saved = 'system';
  try { saved = localStorage.getItem('theme') || 'system'; } catch (e) { /* storage is off: the device setting applies */ }
  // With storage off the boot script set nothing, so the page follows the device and System is the truth.
  const choice = ['light', 'dark'].includes(saved) ? saved : 'system';
  options.forEach((o) => { o.checked = o.value === choice; });
  nameToggle();
}
theme?.addEventListener('change', () => setTheme(options.find((o) => o.checked)?.value || 'system'));
toggle?.addEventListener('click', () => setTheme(isDark() ? 'light' : 'dark'));
deviceDark.addEventListener('change', nameToggle);

// Copy a verse in the library's citing format: the reference, the Sanskrit as given, our meaning.
// Clears every status line beside a line's actions. A failure is marked data-error, so it reads as a failure
// (an icon and bold text, as the Ask error does) and never looks like "Copied" or "Saved".
function clearStatus() {
  for (const s of document.querySelectorAll('.copy-status')) { s.textContent = ''; s.removeAttribute('data-error'); }
}

document.addEventListener('click', async (e) => {
  const b = e.target.closest('.copy-quote');
  if (!b) return;
  // One line on the page says what happened, beside the button that was pressed; an earlier one is cleared.
  // A screen reader hears it from the page's single status region, not from one region per verse.
  const status = b.parentElement.querySelector('.copy-status');
  const live = document.getElementById('copy-live');
  let said, failed = false;
  try {
    await navigator.clipboard.writeText(b.dataset.quote);
    said = 'Copied: the verse, the reference and the meaning.';
  } catch (err) {
    said = 'Copying is blocked in this browser. Select the verse and copy it by hand.';
    failed = true;
  }
  clearStatus();
  if (status) { status.textContent = said; status.toggleAttribute('data-error', failed); }
  if (live) { live.textContent = ''; live.textContent = said; }
});

// A table wider than its box scrolls sideways inside it. The box says so: the edge it runs past fades,
// and one line under it tells a first-time reader to slide it.
for (const box of document.querySelectorAll('.chart-scroll')) {
  const hint = document.createElement('p');
  hint.className = 'chart-hint';
  hint.textContent = 'Scroll the table sideways to see the rest.';
  hint.hidden = true;
  box.after(hint);
  const mark = () => {
    const wide = box.scrollWidth > box.clientWidth + 1;
    box.classList.toggle('can-right', wide && box.scrollLeft + box.clientWidth < box.scrollWidth - 1);
    box.classList.toggle('can-left', wide && box.scrollLeft > 1);
    hint.hidden = !wide;
  };
  box.addEventListener('scroll', mark, { passive: true });
  addEventListener('resize', mark);
  mark();
}

// On a phone the section bar is one sliding row: bring the current page's item into view.
const current = document.querySelector('.section-bar [aria-current]');
const strip = current?.closest('ul');
if (strip && strip.scrollWidth > strip.clientWidth) {
  const at = current.getBoundingClientRect().left - strip.getBoundingClientRect().left + strip.scrollLeft;   // measured from the row itself, whatever it is positioned in
  strip.scrollLeft = Math.max(0, at - strip.clientWidth / 2 + current.offsetWidth / 2);
}
// The sliding row fades only at an edge that has more items past it, as a wide table does.
for (const row of document.querySelectorAll('.section-bar:not(.section-bar-az) ul')) {
  const box = row.closest('.wrap') || row.parentElement;
  const mark = () => {
    const wide = row.scrollWidth > row.clientWidth + 1;
    box.classList.toggle('can-right', wide && row.scrollLeft + row.clientWidth < row.scrollWidth - 1);
    box.classList.toggle('can-left', wide && row.scrollLeft > 1);
  };
  row.addEventListener('scroll', mark, { passive: true });
  addEventListener('resize', mark);
  mark();
}

// ------------------------------------------------------------------ kept lines and the reading place
// Both live on this device only, in the browser's own storage; nothing is sent anywhere. With storage
// off, Keep says so and Continue reading is not offered.
const top = main?.dataset.root || '';
const page = (path) => top + path.replace(/(^|\/)(#|$)/, (m, slash, rest) => slash + (main?.hasAttribute('data-explicit') ? 'index.html' : '') + rest);
export function kept() {
  try { const list = JSON.parse(localStorage.getItem('kept') || '[]'); return Array.isArray(list) ? list.filter((u) => typeof u === 'string') : []; } catch (e) { return []; }
}
export function setKept(list) {
  try { localStorage.setItem('kept', JSON.stringify(list.slice(-300))); return true; } catch (e) { return false; }
}
function announce(text) {
  const live = document.getElementById('copy-live');
  if (live) { live.textContent = ''; live.textContent = text; }
}
// The line a button acts on, by its reference (from the copy button's quote), so a screen reader that lists the
// page's buttons hears "Save Bhagavad Gita 2.62", not fourteen of "Save" (design review 2026-12-12).
function refOf(b) {
  const copy = b.classList.contains('copy-quote') ? b : b.parentElement?.querySelector('.copy-quote');
  return copy ? (copy.dataset.quote || '').split(': "')[0] : '';
}
function markKept() {
  const mine = new Set(kept());
  for (const b of document.querySelectorAll('.keep-line')) {
    const on = mine.has(b.dataset.u);
    b.setAttribute('aria-pressed', String(on));
    const ref = refOf(b);
    if (ref) b.setAttribute('aria-label', `Save ${ref}`);   // a fixed name: aria-pressed says whether it is saved, so the state is heard once
  }
}
markKept();
document.addEventListener('leaves', markKept);
document.addEventListener('click', (e) => {
  const b = e.target.closest('.keep-line');
  if (!b) return;
  const list = kept(), at = list.indexOf(b.dataset.u), adding = at < 0;
  if (adding) list.push(b.dataset.u); else list.splice(at, 1);
  const ok = setKept(list);
  const said = ok ? (adding ? 'Saved on this device.' : 'No longer saved.')
    : adding ? 'This browser has storage switched off, so the line cannot be kept. Copy it instead.'
      : 'This browser has storage switched off, so the change could not be saved.';
  clearStatus();
  const status = b.parentElement.querySelector('.copy-status');
  if (status) { status.textContent = said; status.toggleAttribute('data-error', !ok); }
  if (!ok) { announce(said); return; }
  markKept();
  // The press that saves a line pulls its tick tight like a knot (motion.css); a line found saved on a page load rests.
  b.classList.remove('tied');
  if (adding) { void b.offsetWidth; b.classList.add('tied'); }
  // The first time ever, a notice says where kept lines are listed. It is itself announced, so the short line is not said twice.
  let told = true;
  try { told = Boolean(localStorage.getItem('kept-told')); if (!told) localStorage.setItem('kept-told', '1'); } catch (err) { /* storage went away: say nothing more */ }
  // The saved lines page itself needs no pointer to itself.
  if (adding && !told && !document.getElementById('kept')) note('Your first saved line. Saved lines stay on this device and are listed on their own page.', page('life/kept/'), 'See saved lines');
  else announce(said);
  document.dispatchEvent(new Event('kept'));
});

// Continue reading: the reader notes the chapter and verse last read; the shelf of texts (and the home page's
// card) offers the way back. Returns { href, name, ref } or null when nothing usable is kept.
export function readingPlace() {
  let place = null;
  try { place = JSON.parse(localStorage.getItem('reader-place') || 'null'); } catch (e) { /* storage is off */ }
  // The stored address must be folders of this site and nothing else: no empty segment, so it can never name another host.
  if (!place || typeof place.u !== 'string' || typeof place.name !== 'string' || !/^(?:[a-z0-9-]+\/)+$/.test(place.u) || !/^[\w-]*$/.test(place.a || '')) return null;
  return { href: page(place.u + (place.a ? '#' + place.a : '')), path: place.u, name: place.name, ref: typeof place.ref === 'string' ? place.ref : '' };
}

// Reading plans: which plans this reader started and the days marked read, as { "<plan id>": { "read": [1, 2] } }
// under the key "reading-plans". A plan with an entry is started. readPlans() is null when storage is off, so a page
// can say so instead of promising to keep a place.
// shortcut: progress is kept by day number only, so a plan whose days are cut again (docs/plans.tsv) keeps its ticks
// on the new days; store a signature of the cut with the progress once a published plan's days ever change.
const folders = (u) => typeof u === 'string' && /^(?:[a-z0-9-]+\/)+$/.test(u);
export function readPlans() {
  try {
    const all = JSON.parse(localStorage.getItem('reading-plans') || '{}');
    return all && typeof all === 'object' && !Array.isArray(all) ? all : {};
  } catch (e) { return null; }
}
// The days marked read in one plan of `of` days: an array, undefined when the plan is not started, null without storage.
export function planDays(id, of) {
  const all = readPlans();
  if (all === null) return null;
  const mine = all[id];
  if (!mine || !Array.isArray(mine.read)) return undefined;
  return mine.read.filter((d) => Number.isInteger(d) && d > 0 && (!of || d <= of));
}
// Saves the days read in one plan; null stops the plan (its entry goes). False when the browser refused.
export function setPlanDays(id, days) {
  const all = readPlans();
  if (all === null) return false;
  if (days === null) delete all[id]; else all[id] = { read: [...new Set(days)].sort((a, b) => a - b) };
  try { localStorage.setItem('reading-plans', JSON.stringify(all)); return true; } catch (e) { return false; }
}
// A plan page notes, for this tab only, which day's link was followed and where every day of the plan starts and
// ends, so the chapter can offer to mark the day read and lead on to the next one. Returns the day's own place
// ({ u, a, last }), the next day's address, and the plan page's address, or null when nothing usable is noted.
export function planArrival() {
  let a = null;
  try { a = JSON.parse(sessionStorage.getItem('plan-arrival') || 'null'); } catch (e) { return null; }
  const anchor = (x) => typeof x === 'string' && /^[\w-]*$/.test(x);
  if (!a || typeof a.p !== 'string' || !/^[a-z0-9-]+$/.test(a.p) || typeof a.name !== 'string' || !folders(a.back)
      || !Array.isArray(a.days) || !Number.isInteger(a.d) || a.d < 1 || a.d > a.days.length) return null;
  if (!a.days.every((x) => Array.isArray(x) && folders(x[0]) && anchor(x[1]) && anchor(x[2]))) return null;
  const [u, first, last] = a.days[a.d - 1], next = a.days[a.d];
  return { p: a.p, d: a.d, of: a.days.length, name: a.name, u, first, last, days: a.days, back: a.back, fresh: a.fresh === 1,
           backHref: page(a.back), nextHref: next ? page(next[0] + (next[1] ? '#' + next[1] : '')) : '' };
}
// Notes another day of the same plan. `fresh` marks a day just chosen by a plan link (the plan page, or the bar's
// Next): the chapter it opens shows the bar once and clears the mark, so the same chapter reached later from search
// or the text's own page shows nothing.
export function planArriveAt(arrival, d, fresh = false) {
  try { sessionStorage.setItem('plan-arrival', JSON.stringify({ p: arrival.p, d, name: arrival.name, back: arrival.back, days: arrival.days, ...(fresh ? { fresh: 1 } : {}) })); }
  catch (e) { /* storage is off: the next chapter simply opens */ }
}
export function planArriveNext(arrival) { planArriveAt(arrival, arrival.d + 1, true); }
export { announce };

for (const slot of document.querySelectorAll('[data-continue]')) {
  const place = readingPlace();
  if (!place) continue;
  const a = document.createElement('a');
  a.href = place.href;
  a.textContent = place.name + (place.ref ? ', from verse ' + place.ref : '');
  slot.append('Continue reading: ', a);
  slot.hidden = false;
}

// ------------------------------------------------------------------ a line as a picture
// Every verse that can be copied as a quote can also be made into a picture to share. The button is added
// here, beside the others, because the picture is drawn in the browser and needs this script anyway; the
// drawing code is fetched the first time a button is pressed.
function addPictures() {
  for (const copy of document.querySelectorAll('.copy-quote')) {
    const row = copy.parentElement;
    if (row.querySelector('.leaf-pic')) { addSend(copy, row.querySelector('.leaf-pic')); continue; }   // an answer kept from before the link existed
    // A fragment's meaning carries the editor's own notes (an opening "...", a remark in square brackets): right
    // on the page, beside its record, and wrong on a picture that travels alone. Such a line is copied, not pictured.
    const quote = copy.dataset.quote || '', meaning = quote.slice(quote.indexOf('" (') + 3);
    if (meaning.startsWith('...') || meaning.startsWith('…') || meaning.includes('[')) continue;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = copy.className.replace('copy-quote', 'leaf-pic');
    b.textContent = 'Share as a picture';
    const ref = refOf(copy);
    if (ref) { b.setAttribute('aria-label', `Share as a picture: ${ref}`); if (!copy.hasAttribute('aria-label')) copy.setAttribute('aria-label', `Copy as a quote: ${ref}`); }
    (row.querySelector('.keep-line, .kept-remove') || copy).after(b);
    addSend(copy, b);
  }
}

// ------------------------------------------------------------------ a line sent on WhatsApp
// "Send this to someone who needs it" (the owner's ask, 2026-12-05; DESIGN.md names it): one link beside the picture opens WhatsApp with
// the line, its meaning and the way back to it, so a reader forwards the line itself and not only a screenshot of
// it. It is a plain link to WhatsApp's own address for a message: this site sends nothing, and the reader picks the
// person and presses send in WhatsApp. On a phone it opens the app; on a computer, WhatsApp Web.
function sendText(copy) {
  const q = copy.dataset.quote || '';
  const i = q.indexOf(': "'), j = q.indexOf('" (', i + 3);   // split as picture.js parts() splits it
  if (i < 0 || j <= i) return '';
  const ref = q.slice(0, i), original = q.slice(i + 3, j), meaning = q.slice(j + 3).replace(/\)$/, '');
  const u = copy.parentElement.querySelector('.keep-line, .kept-remove')?.dataset.u;
  let link = '';
  try { if (u) link = new URL(page(u), location.href).href; } catch (e) { /* no address: the line goes without one */ }
  if (!/^https:/.test(link)) link = '';   // a copy opened from disk has no address worth sending
  // WhatsApp shows *words* in bold: the reference heads the message.
  return `*${ref}*\n${original}\n\n${meaning}` + (link ? `\n\n${link}` : '');
}
function addSend(copy, after) {
  const row = copy.parentElement;
  if (row.querySelector('.leaf-send')) return;
  // Only a line marked fine to forward (the owner's decision, 2026-12-06): one tap puts it in a family or society group,
  // so a line kept for your own reading is pictured and copied, never offered there.
  if (!copy.hasAttribute('data-forward')) return;
  const text = sendText(copy);
  if (!text) return;
  const a = document.createElement('a');
  a.className = copy.className.replace('copy-quote', 'leaf-send');
  a.href = 'https://wa.me/?text=' + encodeURIComponent(text);
  a.target = '_blank';
  a.rel = 'noopener';
  a.textContent = 'Send on WhatsApp';
  const ref = (copy.dataset.quote || '').split(': "')[0];
  if (ref) a.setAttribute('aria-label', `Send on WhatsApp: ${ref} (opens in a new tab)`);   // the visible words first
  after.after(a);
}
addPictures();
document.addEventListener('leaves', addPictures);
// "Report a problem" at the end of the same row (report.js): fetched only where a line can be reported.
const addReports = () => { if (document.querySelector('.copy-quote')) import('./report.js').then((m) => m.addReports()).catch(() => {}); };
addReports();
document.addEventListener('leaves', addReports);
document.addEventListener('click', async (e) => {
  const b = e.target.closest('.leaf-pic');
  if (!b) return;
  if (b.getAttribute('aria-busy') === 'true') return;   // one picture at a time, however fast the presses
  const status = b.parentElement.querySelector('.copy-status');
  const say = (text, failed = false) => { clearStatus(); if (status) { status.textContent = text; status.toggleAttribute('data-error', failed); } };
  b.setAttribute('aria-busy', 'true');
  const slow = setTimeout(() => say('Making the picture…'), 300);   // said only if it takes long enough to wonder
  try {
    // Never an open-ended wait: a picture that has not come in ten seconds is not coming.
    const late = new Promise((done, fail) => { setTimeout(() => fail(new Error('the picture took too long')), 10000); });
    const { show } = await Promise.race([import('./picture.js'), late]);
    await Promise.race([show(b), late]);
    say('');
  } catch (err) {
    console.error('Vivek Sarita: the picture could not be made', err);
    const said = 'The picture could not be made here. Copy the line as a quote instead.';
    say(said, true);
    announce(said);
  } finally {
    clearTimeout(slow);
    b.removeAttribute('aria-busy');
  }
});

// ------------------------------------------------------------------ back to the top
// On a long page a small knot on a thread waits at the corner once the reader is well down the page, and
// takes them back to the top. It is the site's mark turned upright: the ring, the red thread, and the way up.
if (main) {
  const up = document.createElement('button');
  up.type = 'button';
  up.className = 'to-top surface-cover';
  up.hidden = true;
  up.setAttribute('aria-label', 'Back to the top of the page');
  up.innerHTML = '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path class="to-top-thread" d="M12 5.5v10.2"/>'
    + '<path d="m5.5 10.5 6.5-6.5 6.5 6.5" fill="none" stroke="currentColor" stroke-width="2"/>'
    + '<circle cx="12" cy="19" r="3.4" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
  main.after(up);   // it follows the content in the tab order, ahead of the footer; from a keyboard the Home key is the short way up
  let waiting = false;
  const place = () => { waiting = false; up.hidden = scrollY < innerHeight * 1.5; };
  addEventListener('scroll', () => { if (!waiting) { waiting = true; requestAnimationFrame(place); } }, { passive: true });
  place();
  up.addEventListener('click', () => {
    scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    // The button is about to go: focus moves to the top of the content, so the next Tab starts from there.
    main.tabIndex = -1;
    main.focus({ preventScroll: true });
  });
}

// A folded book in an area's opening prints whole: on paper a fold would leave only its name. Folds opened for the
// print close again afterwards, so the page is as the reader left it.
addEventListener('beforeprint', () => {
  for (const d of document.querySelectorAll('details.book-fold:not([open])')) { d.open = true; d.dataset.printOpened = ''; }
});
addEventListener('afterprint', () => {
  for (const d of document.querySelectorAll('details[data-print-opened]')) { d.open = false; delete d.dataset.printOpened; }
});

// The Disclaimer page's "Answer every question on this device" setting: the same stored key the home page reads
// (ask-service.js choiceStore, 'answer-mode'). Ticked stores 'device'; unticked removes it, so the home page asks the
// guide again wherever the service runs. With storage off nothing could be kept, so the box stays hidden and a note says
// the browser cannot keep the setting, rather than a tick that looks saved and is not.
const deviceBox = document.getElementById('answer-device');
const canKeep = () => { try { localStorage.setItem('answer-mode-test', '1'); localStorage.removeItem('answer-mode-test'); return true; } catch (e) { return false; } };
if (deviceBox && !canKeep()) document.getElementById('device-setting-off').hidden = false;
else if (deviceBox) {
  const read = () => { try { return localStorage.getItem('answer-mode'); } catch (e) { return null; } };
  deviceBox.checked = read() === 'device';
  deviceBox.addEventListener('change', () => {
    try { if (deviceBox.checked) localStorage.setItem('answer-mode', 'device'); else localStorage.removeItem('answer-mode'); } catch (e) { /* not remembered */ }
  });
  addEventListener('storage', () => { deviceBox.checked = read() === 'device'; });
  document.getElementById('device-setting').hidden = false;
}

// ------------------------------------------------------------------ install as an app
// The footer's "Install as an app" shows only where the browser can install the site: navigator.install() where it
// exists, else the beforeinstallprompt event Chrome and Edge fire once the site qualifies. Safari and Firefox fire
// neither, so they never see the button; their own menus still install it (Add to Home Screen). The browser always
// asks the reader itself: this button only opens that question.
{
  const box = document.querySelector('.foot-install');
  const button = document.getElementById('install-app');
  const said = document.getElementById('install-status');
  const supportsWebInstall = typeof Navigator !== 'undefined' && typeof Navigator.prototype.install === 'function';
  const standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  let deferred = null;
  const tell = (text) => { if (said) said.textContent = text; announce(text); };
  if (box && button && !standalone) {
    if (supportsWebInstall) box.hidden = false;
    addEventListener('beforeinstallprompt', (e) => {
      e.preventDefault();   // no banner of the browser's own: the footer button asks when the reader wants it
      deferred = e;
      if (!supportsWebInstall) { box.hidden = false; button.hidden = false; }
    });
    // Only the button goes once the outcome is known: the line beside it stays, so the reader sees what happened.
    addEventListener('appinstalled', () => { deferred = null; button.hidden = true; });
    button.addEventListener('click', async () => {
      if (button.getAttribute('aria-disabled') === 'true') return;
      button.setAttribute('aria-disabled', 'true');   // not disabled: focus stays on the button
      try {
        if (supportsWebInstall) {
          await navigator.install();   // called straight from the press, as the browser requires
          tell('Vivek Sarita is installed. Open it from your home screen or app list.');
          button.hidden = true;
        } else if (deferred) {
          const ask = deferred;
          deferred = null;   // the event answers once
          await ask.prompt();
          const { outcome } = await ask.userChoice;
          if (outcome === 'accepted') { tell('Vivek Sarita is installed. Open it from your home screen or app list.'); button.hidden = true; }
          else { tell('Not installed.'); button.hidden = !deferred; }   // the browser may offer again later, with a new event
        }
      } catch (err) {
        if (err && err.name === 'AbortError') tell('Not installed. The button stays here if you change your mind.');
        else { tell('This browser could not install the site. Its own menu may offer Install or Add to Home Screen.'); console.error('Vivek Sarita: install failed', err); }
      } finally {
        button.removeAttribute('aria-disabled');
      }
    });
  }
}

// ------------------------------------------------------------------ a daily reminder
// The footer's "Add a daily reminder" saves a calendar file made here, on the reader's device: one event that repeats
// every day at the time picked and opens today's verse (web/js/ics.js). Nothing is sent and nothing is stored; the
// calendar the reader opens the file in keeps the event. Shown only where a made file can be saved.
{
  const box = document.getElementById('remind');
  const field = document.getElementById('remind-time');
  const save = document.getElementById('remind-save');
  const said = document.getElementById('remind-status');
  const canSave = typeof Blob === 'function' && typeof URL.createObjectURL === 'function' && 'download' in HTMLAnchorElement.prototype;
  const tell = (text, failed = false) => {
    if (said) { said.textContent = text; said.toggleAttribute('data-error', failed); }
    announce(text);
  };
  if (box && field && save && canSave) {
    box.hidden = false;
    // Today's verse lives in the home page's "Read today" band; the address is the site's own, from wherever the file is made.
    const main = document.getElementById('main');
    const home = (main?.dataset.root || '') + (main?.hasAttribute('data-explicit') ? 'index.html' : '');
    const today = new URL(home + '#read', location.href);
    field.addEventListener('input', () => {   // a fixed time clears the error, quietly
      field.removeAttribute('aria-invalid');
      if (said?.hasAttribute('data-error')) { said.textContent = ''; said.removeAttribute('data-error'); }
    });
    save.addEventListener('click', () => {
      if (!parseTime(field.value)) {
        field.setAttribute('aria-invalid', 'true');
        tell('Pick a time first, such as 07:00.', true);
        field.focus();
        return;
      }
      let href = null;
      try {
        const id = (globalThis.crypto?.randomUUID ? crypto.randomUUID() : `${Date.now()}-${Math.random().toString(36).slice(2)}`) + '@' + (today.hostname || 'viveksarita.com');
        const file = reminderIcs({ time: field.value, now: new Date(), url: today.href, uid: id });
        href = URL.createObjectURL(new Blob([file], { type: 'text/calendar;charset=utf-8' }));
        const a = document.createElement('a');
        a.href = href;
        a.download = 'vivek-sarita-daily-reminder.ics';
        a.hidden = true;
        document.body.append(a);
        a.click();
        a.remove();
        tell('Reminder file saved. Open it to add it to your calendar.');
      } catch (err) {
        console.error('Vivek Sarita: the reminder file was not made', err);
        tell(`This browser could not save the file. Add a daily event in your calendar yourself, at ${field.value}, with this address: ${today.href}`, true);
      } finally {
        // Some browsers start the download only after this press returns, so the address is let go a little later.
        if (href) setTimeout(() => URL.revokeObjectURL(href), 30000);
      }
    });
  }
}

// The week on today's card (home page): the filled knot is a bead on the week's thread, and it slides to the day
// chosen (motion.css). This only watches which knot is pressed, however it came to be pressed (a click, a key), and
// moves the bead there; the knots themselves are built and switched by the home page's own script.
const week = document.getElementById('today-week');
if (week) {
  let bead = null, last = null;
  const place = () => {
    const list = week.querySelector('ol');
    if (!list) return;
    if (!bead) {
      bead = document.createElement('li');
      bead.className = 'week-bead';
      bead.setAttribute('aria-hidden', 'true');
      list.prepend(bead);   // first, so the last knot stays the list's last child and its thread still ends there
      list.classList.add('has-bead');
    }
    const on = list.querySelector('.week-knot[aria-pressed="true"]');
    bead.classList.toggle('is-away', !on);
    // A day on another row (the week wraps on a narrow card or at a large text size): the bead does not slide across
    // the labels; it fades out and comes up at the new knot (motion.css, .is-jump).
    const jump = Boolean(on && last && on !== last && on.offsetTop !== last.offsetTop);
    bead.classList.remove('is-jump');
    if (jump) { void bead.offsetWidth; bead.classList.add('is-jump'); }
    if (on) bead.style.transform = `translate(${on.offsetLeft + on.offsetWidth / 2}px, ${on.offsetTop}px)`;
    if (on && last && on !== last) {   // a new day: its knot is pulled tight as the bead lands
      for (const knot of list.querySelectorAll('.tying')) knot.classList.remove('tying');
      void on.offsetWidth;
      on.classList.add('tying');
    }
    if (on) last = on;
    if (!bead.classList.contains('is-live')) requestAnimationFrame(() => bead.classList.add('is-live'));   // the first placing does not travel
  };
  new MutationObserver(place).observe(week, { subtree: true, childList: true, attributes: true, attributeFilter: ['aria-pressed', 'hidden'] });
  new ResizeObserver(() => place()).observe(week);   // a reflow (the window, the text size, the fonts arriving) moves the knots
  place();
}

// A verse the page jumps to inside itself (Go to verse, a link to a line on the same page) is reached by a smooth
// scroll, and a long glide can outlast the wash's hold (motion.css). When the scroll ends the verse is marked
// .arrived, which starts the wash again where the reader can see it. A page opened at a verse lands at once and
// keeps the wash as it is.
{
  let timer = 0;
  const arrive = () => {
    clearTimeout(timer);
    for (const v of document.querySelectorAll('.rv.arrived')) v.classList.remove('arrived');
    let v = null;
    try { v = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null; } catch (e) { v = null; }
    if (!v || !v.classList.contains('rv')) return;
    const done = () => { clearTimeout(timer); removeEventListener('scrollend', done); v.classList.add('arrived'); };
    addEventListener('scrollend', done, { once: true });
    timer = setTimeout(done, 1500);   // a browser without scrollend, or a jump that needed no scroll
  };
  addEventListener('hashchange', arrive);
}
