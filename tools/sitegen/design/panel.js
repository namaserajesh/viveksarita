// The Design control: a floating panel on a build made for judging open design choices. One row per
// choice, Live or Upgraded; a row's name goes to the block; Desktop or Phone width; Copy choices hands
// every switch's state back as text. It is never part of a published site (tools/sitegen/design.py).

const CHOICES = [
/*CHOICES*/
];
const STAMP = 'Wisdom Library /*STAMP*/, memorable design pass';
const framed = window.name === 'dz-phone';   // this copy of the page is the one shown inside the phone frame
const html = document.documentElement;
const main = document.getElementById('main');
const root = main?.dataset.root || '';
const explicit = Boolean(main?.hasAttribute('data-explicit'));

const store = {
  get(key, fallback) { try { return localStorage.getItem(key) ?? fallback; } catch (e) { return fallback; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* not remembered */ } },
};
// A stored set of picks belongs to one list of choices: when a choice is added, the old picks are forgotten once, so the new one shows.
const SHAPE = CHOICES.map((c) => c.key).join(' ');
if (store.get('design-shape', '') !== SHAPE) { store.set('design-shape', SHAPE); store.set('design-live', ''); }

const live = () => new Set((html.dataset.live || '').split(' ').filter(Boolean));
function setLive(set) {
  const value = CHOICES.map((c) => c.key).filter((k) => set.has(k)).join(' ');
  if (value) html.dataset.live = value; else delete html.dataset.live;
  store.set('design-live', value);
  document.querySelector('.dz-frame')?.contentWindow?.postMessage({ dzLive: value }, '*');
  paint();
}

if (framed) {
  // Inside the phone frame: no panel of its own; it follows the panel outside.
  addEventListener('message', (e) => {
    if (e.source !== parent || typeof e.data?.dzLive !== 'string') return;
    if (e.data.dzLive) html.dataset.live = e.data.dzLive; else delete html.dataset.live;
  });
  parent.postMessage({ dzAt: location.href }, '*');
}

const el = (tag, attrs = {}, ...kids) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) { if (k === 'text') node.textContent = v; else if (v !== false && v != null) node.setAttribute(k, v === true ? '' : v); }
  node.append(...kids.filter((k) => k != null));
  return node;
};

let panel = null, frameAt = '';
const rows = new Map();
function paint() {
  const off = live();
  for (const [key, row] of rows) {
    row.querySelector('[data-set="live"]').setAttribute('aria-pressed', String(off.has(key)));
    row.querySelector('[data-set="up"]').setAttribute('aria-pressed', String(!off.has(key)));
  }
  if (!panel) return;
  const phone = html.hasAttribute('data-phone');
  panel.querySelector('[data-width="desktop"]').setAttribute('aria-pressed', String(!phone));
  panel.querySelector('[data-width="phone"]').setAttribute('aria-pressed', String(phone));
}

// Where the choice's block is: on this page (or in the phone frame), or on another page the row names.
const turn = new Map();
function go(choice) {
  const doc = html.hasAttribute('data-phone') ? document.querySelector('.dz-frame')?.contentDocument : document;
  const visible = (n) => { const r = n.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const found = doc ? [...doc.querySelectorAll(choice.at)].filter((n) => !n.closest('.dz') && visible(n)) : [];
  // The way back to the top shows only well down a long page: on one, the page is moved down first, so it can be seen.
  const view = doc?.defaultView;
  if (choice.key === 'top' && !found.length && view && doc.documentElement.scrollHeight > view.innerHeight * 3 && view.scrollY < view.innerHeight * 1.5) {
    view.scrollTo(0, view.innerHeight * 2);
    setTimeout(() => go(choice), 450);
    return;
  }
  if (!found.length) {
    const page = root + choice.page + (explicit && choice.page.endsWith('/') ? 'index.html' : '');
    if (html.hasAttribute('data-phone')) document.querySelector('.dz-frame').src = page; else location.href = page;
    return;
  }
  const n = (turn.get(choice.key) ?? -1) + 1;   // a block that appears more than once: each press goes to the next
  turn.set(choice.key, n);
  const target = found[n % found.length];
  target.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  target.classList.add('dz-here');
  setTimeout(() => target.classList.remove('dz-here'), 1800);
}

function choicesText() {
  const off = live();
  const lines = CHOICES.map((c) => `${c.name}: ${off.has(c.key) ? 'Live' : 'Upgraded'}`);
  for (const n of document.querySelectorAll('[data-choice]')) lines.push(`${n.dataset.choice}: ${n.dataset.value || n.value || ''}`);
  return [STAMP, ...lines].join('\n');
}

function setWidth(phone) {
  if (phone === html.hasAttribute('data-phone')) return;
  if (phone) {
    html.setAttribute('data-phone', '');
    const frame = el('iframe', { class: 'dz-frame', name: 'dz-phone', title: 'This page at phone width', src: location.href });
    frame.addEventListener('load', () => frame.contentWindow?.postMessage({ dzLive: html.dataset.live || '' }, '*'));
    document.body.append(el('div', { class: 'dz-phone' }, frame));
  } else {
    html.removeAttribute('data-phone');
    document.querySelector('.dz-phone')?.remove();
    if (frameAt && frameAt !== location.href) { location.href = frameAt; return; }   // the page reached inside the frame is the page to show
  }
  store.set('design-phone', phone ? '1' : '');
  paint();
}
addEventListener('message', (e) => {
  if (e.source === document.querySelector('.dz-frame')?.contentWindow && typeof e.data?.dzAt === 'string') frameAt = e.data.dzAt;
});
// A frame the host refuses to load says so, instead of showing an empty box.
document.addEventListener('securitypolicyviolation', (e) => {
  if (!/frame/.test(e.violatedDirective) || !html.hasAttribute('data-phone')) return;
  setWidth(false);
  panel.querySelector('.dz-note').textContent = 'This host does not allow the phone frame. Narrow the window to see the phone layout.';
});

function build() {
  const list = el('div', { class: 'dz-rows' });
  for (const c of CHOICES) {
    const row = el('div', { class: 'dz-row' },
      el('button', { class: 'dz-name', type: 'button', 'data-go': c.key, title: c.what + ' Press to go to it.', text: c.name }),
      el('span', { class: 'dz-opts', role: 'group', 'aria-label': c.name },
        el('button', { type: 'button', 'data-set': 'live', 'data-key': c.key, text: 'Live' }),
        el('button', { type: 'button', 'data-set': 'up', 'data-key': c.key, text: 'Upgraded' })));
    rows.set(c.key, row);
    list.append(row);
  }
  const out = el('textarea', { class: 'dz-out', readonly: true, rows: String(CHOICES.length + 1), 'aria-label': 'Your choices, as text', hidden: true });
  panel = el('aside', { class: 'dz', 'aria-label': 'Design control' },
    el('div', { class: 'dz-top' }, el('h2', { text: 'Design control' }), el('button', { class: 'dz-hide', type: 'button', 'aria-expanded': 'true', text: 'Hide' })),
    el('div', { class: 'dz-body' },
      el('div', { class: 'dz-all' },
        el('button', { type: 'button', 'data-all': 'live', text: 'All live' }), el('button', { type: 'button', 'data-all': 'up', text: 'All upgraded' })),
      list,
      el('div', { class: 'dz-row dz-width' }, el('span', { class: 'dz-label', text: 'Width' }),
        el('span', { class: 'dz-opts', role: 'group', 'aria-label': 'Width' },
          el('button', { type: 'button', 'data-width': 'desktop', text: 'Desktop' }), el('button', { type: 'button', 'data-width': 'phone', text: 'Phone' }))),
      el('p', { class: 'dz-note', role: 'status' }),
      el('button', { class: 'dz-copy', type: 'button', text: 'Copy choices' }),
      out,
      el('details', { class: 'dz-about' }, el('summary', { text: 'About this version' }),
        el('p', { text: 'Decided and in place: the site as it stands on the main branch (the thread, the covers, the answer).' }),
        el('p', { text: 'Open: the six rows above. Live is the site as it is today; Upgraded is the new version. Nothing is settled until the text from Copy choices comes back.' }),
        el('p', { text: 'Also in this build, with no switch because they are repairs: the verse rail of a chapter no longer runs over the footer, and a page prints as a clean leaf.' }),
        el('p', { text: 'Every verse, count and name on these pages comes from the library’s own data. ' + STAMP + '.' }))));
  document.body.append(panel);

  panel.addEventListener('click', async (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.set) { const off = live(); if (b.dataset.set === 'live') off.add(b.dataset.key); else off.delete(b.dataset.key); setLive(off); }
    else if (b.dataset.all) setLive(new Set(b.dataset.all === 'live' ? CHOICES.map((c) => c.key) : []));
    else if (b.dataset.go) go(CHOICES.find((c) => c.key === b.dataset.go));
    else if (b.dataset.width) setWidth(b.dataset.width === 'phone');
    else if (b.classList.contains('dz-hide')) {
      const hide = !panel.classList.contains('is-hidden');
      panel.classList.toggle('is-hidden', hide);
      b.textContent = hide ? 'Design control' : 'Hide';
      b.setAttribute('aria-expanded', String(!hide));
      store.set('design-hidden', hide ? '1' : '');
    } else if (b.classList.contains('dz-copy')) {
      const text = choicesText();
      out.value = text;
      out.hidden = false;
      let said = 'Copied. Paste it in the chat.';
      try { await navigator.clipboard.writeText(text); } catch (err) { said = 'Copying is blocked here. Select the text below and copy it.'; out.select(); }
      panel.querySelector('.dz-note').textContent = said;
    }
  });
  // Folded when it was left folded, and on a narrow screen until it is asked for: there it would cover the page.
  const folded = store.get('design-hidden', matchMedia('(max-width: 43.99rem)').matches ? '1' : '');
  if (folded === '1') panel.querySelector('.dz-hide').click();
  paint();
  if (store.get('design-phone', '') === '1') setWidth(true);
}

if (!framed) build();
