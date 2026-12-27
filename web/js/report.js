// "Report a problem" on every verse and every verse in an answer (issue #95 item 4): a quiet button at the end of a
// line's actions opens a short form, and the report goes to the correction queue (/api/report, service/report.mjs).
// The button appears only once the service has said it is there, so a copy of the site without it (a local build, a
// mirror) never offers a form that cannot send. What is sent is what the form shows: the kind of problem, the note, the
// line's reference and its page. Nothing else, and nothing about the reader.

import { el } from './dom.js';

const ENDPOINT = new URL('/api/report', location.origin).href;
const KINDS = [
  ['word', 'A wrong word in the original'],
  ['meaning', 'The meaning is wrong or unclear'],
  ['source', 'The source or reference is wrong'],
  ['other', 'Something else'],
];

let here = null;   // the probe's promise: whether reports can be sent from this page
function probe() {
  if (here) return here;
  if (!/^https?:$/.test(location.protocol)) return (here = Promise.resolve(false));
  here = fetch(ENDPOINT + '?probe=1', { credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer' })
    .then((r) => (r.ok ? r.json() : {})).then((j) => j.service === 'report').catch(() => false);
  return here;
}

// The line a button belongs to: its reference, its page, and whether it sits in an answer.
function lineOf(button) {
  const row = button.parentElement;
  const copy = row.querySelector('.copy-quote');
  const ref = copy ? (copy.dataset.quote || '').split(': "')[0] : '';
  const u = row.querySelector('.keep-line, .kept-remove')?.dataset.u || '';
  const where = '/' + u.replace(/^\/+/, '');
  return { ref, where: /^\/(?:[a-z0-9-]+\/)*(?:#[a-z0-9-]{1,60})?$/.test(where) ? where : location.pathname, context: button.closest('.is-answered') ? 'answer' : 'verse' };
}

let dialog = null, current = null;
function frame() {
  if (dialog) return dialog;
  const kinds = el('fieldset', { class: 'rp-kinds' }, el('legend', { text: 'What is wrong?' }),
    ...KINDS.map(([v, label], i) => el('label', { class: 'rp-kind' },
      el('input', { type: 'radio', name: 'kind', value: v, required: true, autofocus: i === 0 }), ' ', label)));
  dialog = el('dialog', { class: 'pic rp surface-page', 'aria-labelledby': 'rp-title', 'aria-describedby': 'rp-keep' },
    el('form', { class: 'pic-in rp-in', method: 'dialog' },
      el('h2', { id: 'rp-title', text: 'Report a problem' }),
      el('p', { class: 'rp-line', id: 'rp-line' }),
      kinds,
      el('label', { class: 'rp-note-label', for: 'rp-note', text: 'Tell us more' }),
      el('textarea', { id: 'rp-note', name: 'note', rows: '4', maxlength: '1000', 'aria-describedby': 'rp-note-help' }),
      el('p', { class: 'rp-help', id: 'rp-note-help', text: 'The right reading and where you saw it help most. Needed for "Something else".' }),
      // a field no person fills in: robots fill every field (service/report.mjs drops a report that fills it)
      el('p', { class: 'rp-trap', 'aria-hidden': 'true' }, el('label', {}, 'Leave empty ', el('input', { name: 'website', tabindex: '-1', autocomplete: 'off' }))),
      el('p', { class: 'rp-help', id: 'rp-keep', text: 'We keep only what you write here and the line it is about: no name, no address. An editor checks every report against the source.' }),
      el('p', { class: 'pic-actions' },
        el('button', { class: 'btn rp-send', type: 'submit', value: 'send', text: 'Send report' }),
        el('button', { class: 'btn btn-quiet', type: 'submit', value: 'cancel', formnovalidate: true, text: 'Cancel' })),
      el('p', { class: 'pic-status rp-status', role: 'status' })));
  document.body.append(dialog);
  const form = dialog.querySelector('form'), status = dialog.querySelector('.rp-status'), send = dialog.querySelector('.rp-send');
  const note = dialog.querySelector('#rp-note');
  form.addEventListener('change', () => { note.required = form.elements.kind.value === 'other'; });
  form.addEventListener('submit', async (e) => {
    if (e.submitter?.value !== 'send') return;   // Cancel closes the dialog (method="dialog")
    e.preventDefault();
    if (send.getAttribute('aria-busy') === 'true') return;
    send.setAttribute('aria-busy', 'true');
    status.textContent = 'Sending…';
    // The line this send is about. The reader may close the form and open another line's before the answer comes, so
    // the answer marks only this line's button, and touches the form only while it still shows this line.
    const sent = current;
    const mine = () => current === sent && dialog.open;
    try {
      const r = await fetch(ENDPOINT, {
        method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ kind: form.elements.kind.value, note: note.value, website: form.elements.website.value, ref: sent.ref, where: sent.where, context: sent.context }),
      });
      if (r.ok) {
        sent.button.textContent = 'Reported, thank you';
        sent.button.disabled = true;
        if (mine()) { form.reset(); status.textContent = ''; dialog.close(); }
      } else if (mine()) {
        status.textContent = r.status === 429 ? 'Many reports came in today. Please try again tomorrow.' : 'The report did not go through. Please try again in a while.';
      }
    } catch (err) {
      if (mine()) status.textContent = 'The report did not go through. Check the connection and try again.';
    } finally { send.removeAttribute('aria-busy'); }
  });
  return dialog;
}

function open(button) {
  const d = frame(), line = lineOf(button);
  if (current && current.button !== button) d.querySelector('form').reset();
  current = { ...line, button };
  d.querySelector('#rp-line').textContent = line.ref ? `About ${line.ref}` : '';
  d.querySelector('.rp-status').textContent = '';
  d.showModal();
}

export async function addReports() {
  const rows = [...document.querySelectorAll('.copy-quote')].map((c) => c.parentElement).filter((r) => !r.querySelector('.rp-open'));
  if (!rows.length || !(await probe())) return;
  for (const row of rows) {
    if (row.querySelector('.rp-open')) continue;
    const copy = row.querySelector('.copy-quote');
    const b = el('button', { class: copy.className.replace('copy-quote', 'rp-open'), type: 'button', text: 'Report a problem' });
    const ref = (copy.dataset.quote || '').split(': "')[0];
    if (ref) b.setAttribute('aria-label', `Report a problem: ${ref}`);
    row.append(b);
  }
}

document.addEventListener('click', (e) => {
  const b = e.target.closest('.rp-open');
  if (b && !b.disabled) open(b);
});
