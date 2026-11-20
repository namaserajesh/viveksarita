// Lines to live by: the filters narrow the wall, say how many lines match, and never offer a choice
// that would leave nothing. The wall opens thirty lines at a time, so a long list is not one long scroll.
const items = [...document.querySelectorAll('#wall > li')];
const area = document.getElementById('wall-area');
const topic = document.getElementById('wall-topic');
const text = document.getElementById('wall-text');
const share = document.getElementById('wall-share');
const count = document.getElementById('wall-count');
const none = document.getElementById('wall-none');
const more = document.getElementById('wall-more');
const reset = document.getElementById('wall-reset');
const why = document.getElementById('wall-share-why');
const STEP = 30;
let open = STEP;

const rows = items.map((li) => ({ li, areas: li.dataset.areas.split(' '), topics: li.dataset.topics.split(' '), text: li.dataset.text, share: li.dataset.share === '1' }));
// Does a line pass the filters, with one of them swapped for a value being tried?
const pass = (r, f) => (!f.area || r.areas.includes(f.area)) && (!f.topic || r.topics.includes(f.topic)) && (!f.text || r.text === f.text) && (!f.share || r.share);
const chosen = () => ({ area: area.value, topic: topic.value, text: text.value, share: share.checked });

function apply() {
  const f = chosen();
  const match = rows.filter((r) => pass(r, f));
  rows.forEach((r) => { r.li.hidden = true; });
  match.slice(0, open).forEach((r) => { r.li.hidden = false; });
  // A choice that would leave no line is grayed out, so the wall cannot be filtered down to nothing by accident.
  for (const [select, key] of [[area, 'area'], [topic, 'topic'], [text, 'text']]) {
    for (const o of select.options) o.disabled = Boolean(o.value) && o.value !== select.value && !rows.some((r) => pass(r, { ...f, [key]: o.value }));
  }
  // The same for the tick box: where no line of the present choice is marked for forwarding, it cannot be ticked,
  // and a short line says why.
  const dead = !share.checked && !rows.some((r) => pass(r, { ...f, share: true }));
  share.disabled = dead;
  why.hidden = !dead;
  const all = match.length === rows.length;
  count.textContent = !match.length ? '' : all ? `All ${rows.length} lines` : `${match.length} of ${rows.length} lines match`;
  none.hidden = match.length > 0;
  const left = match.length - Math.min(open, match.length);
  more.hidden = left === 0;
  more.textContent = left > STEP ? `Show ${STEP} more lines (${left} left)` : `Show the last ${left} ${left === 1 ? 'line' : 'lines'}`;
}
// The choices are kept in the # part of the address (which a browser never sends to a server), so a reload,
// a shared link or Back brings the same wall.
const KEYS = [[area, 'area'], [topic, 'topic'], [text, 'text']];
function keep() {
  const f = chosen(), parts = KEYS.filter(([c]) => c.value).map(([c, k]) => k + '=' + encodeURIComponent(c.value));
  if (f.share) parts.push('share=1');
  history.replaceState(null, '', parts.length ? '#' + parts.join('&') : location.pathname + location.search);
}
function fromAddress() {
  if (!/^#(?:area|topic|text|share)=/.test(location.hash)) return false;
  const got = new URLSearchParams(location.hash.slice(1));
  for (const [c, k] of KEYS) { const v = got.get(k) || ''; c.value = [...c.options].some((o) => o.value === v) ? v : ''; }
  share.checked = got.get('share') === '1';
  return true;
}
[area, topic, text, share].forEach((c) => c.addEventListener('change', () => { open = STEP; apply(); keep(); }));
more.addEventListener('click', () => {
  const first = rows.filter((r) => pass(r, chosen()))[open];
  open += STEP;
  apply();
  // Focus goes to the first newly shown line, so a keyboard reader carries on from there instead of from the button.
  const a = first && first.li.querySelector('a');
  if (a) a.focus();
});
reset.addEventListener('click', () => { area.value = ''; topic.value = ''; text.value = ''; share.checked = false; open = STEP; apply(); keep(); area.focus(); });
fromAddress();
apply();
// Coming back to the page (Back, or a restored tab), the browser may put the controls back after this script
// ran: the wall is drawn again from what they show, or from the address when it names the choices.
addEventListener('pageshow', () => { fromAddress(); apply(); });
addEventListener('hashchange', () => { if (fromAddress()) { open = STEP; apply(); } });
