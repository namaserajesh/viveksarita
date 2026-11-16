// Site chrome: the menu of life areas, the notice, the theme choice, the header search, copying a
// verse, and links to pages a partial build has not written yet.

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
const searchForm = document.querySelector('.site-search');
searchForm?.addEventListener('submit', (e) => {
  e.preventDefault();
  const q = document.getElementById('site-q').value.trim();
  const page = (main?.dataset.root || '') + 'search/' + (main?.hasAttribute('data-explicit') ? 'index.html' : '');
  location.href = page + (q ? '#q=' + encodeURIComponent(q) + '&go=1' : '');
});
// "/" puts the cursor in the search box, from anywhere outside a text field.
document.addEventListener('keydown', (e) => {
  if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || e.target.closest('input, textarea, select, [contenteditable]')) return;
  const box = document.getElementById('search-q') || document.getElementById('site-q');
  if (!box || box.offsetParent === null) return;
  e.preventDefault();
  box.focus();
});

// Theme: System follows the device; Light and Dark are remembered on this device only.
const theme = document.getElementById('theme');
if (theme) {
  let saved = 'system';
  try { saved = localStorage.getItem('theme') || 'system'; } catch (e) { /* storage is off: the device setting applies */ }
  theme.value = ['light', 'dark'].includes(saved) ? saved : 'system';
  theme.addEventListener('change', () => {
    const v = theme.value;
    if (v === 'system') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = v;
    try { if (v === 'system') localStorage.removeItem('theme'); else localStorage.setItem('theme', v); } catch (e) { /* not remembered */ }
  });
}

// Copy a verse in the library's citing format: the reference, the Sanskrit as given, our meaning.
document.addEventListener('click', async (e) => {
  const b = e.target.closest('.copy-quote');
  if (!b) return;
  // One line on the page says what happened, beside the button that was pressed; an earlier one is cleared.
  // A screen reader hears it from the page's single status region, not from one region per verse.
  const status = b.parentElement.querySelector('.copy-status');
  const live = document.getElementById('copy-live');
  let said;
  try {
    await navigator.clipboard.writeText(b.dataset.quote);
    said = 'Copied: the Sanskrit, the reference and the meaning.';
  } catch (err) {
    said = 'Copying is blocked in this browser. Select the verse and copy it by hand.';
  }
  for (const s of document.querySelectorAll('.copy-status')) s.textContent = '';
  if (status) status.textContent = said;
  if (live) { live.textContent = ''; live.textContent = said; }
});

// A table wider than its box scrolls sideways inside it. The box says so: the edge it runs past fades,
// and one line under it tells a first-time reader to slide it.
for (const box of document.querySelectorAll('.chart-scroll')) {
  const hint = document.createElement('p');
  hint.className = 'chart-hint';
  hint.textContent = 'Slide the table sideways to see the rest.';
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
function markKept() {
  const mine = new Set(kept());
  for (const b of document.querySelectorAll('.keep-line')) {
    const on = mine.has(b.dataset.u);
    b.setAttribute('aria-pressed', String(on));
    b.textContent = on ? 'Saved' : 'Save';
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
  for (const s of document.querySelectorAll('.copy-status')) s.textContent = '';
  const status = b.parentElement.querySelector('.copy-status');
  if (status) status.textContent = said;
  if (!ok) { announce(said); return; }
  markKept();
  // The first time ever, a notice says where kept lines are listed. It is itself announced, so the short line is not said twice.
  let told = true;
  try { told = Boolean(localStorage.getItem('kept-told')); if (!told) localStorage.setItem('kept-told', '1'); } catch (err) { /* storage went away: say nothing more */ }
  if (adding && !told) note('Your first saved line. Saved lines stay on this device and are listed on their own page.', page('life/kept/'), 'See saved lines');
  else announce(said);
  document.dispatchEvent(new Event('kept'));
});

// Continue reading: the reader notes the chapter and verse last read; the shelf of texts offers the way back.
for (const slot of document.querySelectorAll('[data-continue]')) {
  let place = null;
  try { place = JSON.parse(localStorage.getItem('reader-place') || 'null'); } catch (e) { /* storage is off */ }
  // The stored address must be folders of this site and nothing else: no empty segment, so it can never name another host.
  if (!place || typeof place.u !== 'string' || typeof place.name !== 'string' || !/^(?:[a-z0-9-]+\/)+$/.test(place.u) || !/^[\w-]*$/.test(place.a || '')) continue;
  const a = document.createElement('a');
  a.href = page(place.u + (place.a ? '#' + place.a : ''));
  a.textContent = place.name + (place.ref ? ', from verse ' + place.ref : '');
  slot.append('Continue reading: ', a);
  slot.hidden = false;
}
