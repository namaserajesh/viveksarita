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
  // A choice that would leave no line is greyed out, so the wall cannot be filtered down to nothing by accident.
  for (const [select, key] of [[area, 'area'], [topic, 'topic'], [text, 'text']]) {
    for (const o of select.options) o.disabled = Boolean(o.value) && o.value !== select.value && !rows.some((r) => pass(r, { ...f, [key]: o.value }));
  }
  const all = match.length === rows.length;
  count.textContent = !match.length ? 'No line matches these choices' : all ? `All ${rows.length} lines` : `${match.length} of ${rows.length} lines match`;
  none.hidden = match.length > 0;
  const left = match.length - Math.min(open, match.length);
  more.hidden = left === 0;
  more.textContent = left > STEP ? `Show ${STEP} more lines (${left} left)` : `Show the last ${left} ${left === 1 ? 'line' : 'lines'}`;
}
[area, topic, text, share].forEach((c) => c.addEventListener('change', () => { open = STEP; apply(); }));
more.addEventListener('click', () => {
  const first = rows.filter((r) => pass(r, chosen()))[open];
  open += STEP;
  apply();
  // Focus goes to the first newly shown line, so a keyboard reader carries on from there instead of from the button.
  const a = first && first.li.querySelector('a');
  if (a) a.focus();
});
reset.addEventListener('click', () => { area.value = ''; topic.value = ''; text.value = ''; share.checked = false; open = STEP; apply(); area.focus(); });
apply();   // a reload may bring back the browser's remembered choices
