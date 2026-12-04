// A line as a picture, to share. It is drawn here in the browser, on a square of the cover's ink: the
// text's pigment along the top edge, the red thread with its knot, the reference in red, the Sanskrit in
// the cover's yellow with its dandas in red, our meaning, and the library's name. Nothing is sent
// anywhere; the picture exists on this device until the reader shares or saves it.
//
// The colors and the two typefaces are read from the page's own tokens, so the picture never drifts
// from the site. The Sanskrit is taken from the page as stored, line for line; no character is changed.

import { el } from './dom.js';

const SIZE = 1080;
const LEFT = 176, RIGHT = 96, WIDTH = SIZE - LEFT - RIGHT;   // the text column
const THREAD_X = 118;
const TOP = 104, FOOT = 936;                                 // the text sits between these; the name stands under FOOT

// What a verse's row of buttons says about it. The quote is `reference: "Sanskrit" (meaning)`.
function parts(button) {
  const row = button.parentElement;
  const quote = row.querySelector('.copy-quote').dataset.quote;
  const open = quote.indexOf(': "'), close = quote.indexOf('" (', open);
  if (open < 0 || close < 0) throw new Error('a quote in a form the picture does not know');
  const ref = quote.slice(0, open), joined = quote.slice(open + 3, close), en = quote.slice(close + 3, -1);
  // The stored lines are on the page, in the nearest block that holds this verse.
  let box = row.parentElement;
  while (box && box !== document.body && !box.querySelector('.sa')) box = box.parentElement;
  let lines = box ? [...box.querySelectorAll('.sa')].map((p) => [...p.querySelectorAll('.sa-line')].map((l) => l.textContent))
    .find((ls) => ls.join(' ') === joined) : null;
  if (!lines) lines = joined.split(/(?<=।)\s+/);   // not found whole on the page: break after each single danda
  const wears = (box && box.querySelector('.pig[data-pig]')) || button.closest('[data-pig]');
  // The verse's language, from its own lang mark on the page: Sanskrit unless it says Marathi.
  const own = box && box.querySelector('.sa');
  const language = own && own.lang === 'mr' ? 'Marathi' : 'Sanskrit';
  return { ref, en, lines, language, pig: wears ? getComputedStyle(wears).getPropertyValue('--pig').trim() : '' };
}

// The cover's colors, resolved from the tokens by a probe that wears the cover surface.
function palette() {
  const probe = el('span', { class: 'surface-cover' });
  probe.style.cssText = 'position:absolute;visibility:hidden';
  document.body.append(probe);
  const read = (token) => { probe.style.color = `var(${token})`; return getComputedStyle(probe).color; };
  const colors = { bg: read('--s-bg'), text: read('--s-text'), muted: read('--s-muted'), sanskrit: read('--s-sanskrit'),
    red: read('--s-thread'), line: read('--s-thread-line') };
  const style = getComputedStyle(probe);
  const fonts = { read: style.getPropertyValue('--font-read').trim(), ui: style.getPropertyValue('--font-ui').trim() };
  probe.remove();
  return { colors, fonts };
}

// Words wrapped to a width, measured in the font the context has now.
function wrap(ctx, text, width) {
  const out = [];
  let line = '';
  for (const word of text.split(/\s+/).filter(Boolean)) {
    const next = line ? line + ' ' + word : word;
    if (line && ctx.measureText(next).width > width) { out.push(line); line = word; } else line = next;
  }
  if (line) out.push(line);
  return out;
}

async function draw(v) {
  const { colors, fonts } = palette();
  const face = (weight, size, family) => `${weight} ${size}px ${family}`;
  // The two web fonts are asked for by their own names before anything is measured (the page has them already,
  // unless it is still loading). Only the first name of each stack is asked for: the stand-in faces after it are
  // fonts on the device, which some browsers refuse to load on request. The wait is short and never open-ended;
  // if a font cannot be had, the stack's next face draws.
  const first = (stack) => stack.split(',')[0].trim();
  await Promise.race([
    Promise.allSettled([document.fonts.load(face(400, 60, first(fonts.read)), v.lines.join(' ')), document.fonts.load(face(400, 40, first(fonts.read)), v.en),
      document.fonts.load(face(600, 30, first(fonts.ui)), v.ref)]),
    new Promise((done) => { setTimeout(done, 1500); })]);
  const canvas = el('canvas', { width: SIZE, height: SIZE });
  const ctx = canvas.getContext('2d');
  ctx.textBaseline = 'alphabetic';

  // Sizes: the Sanskrit as large as its longest line allows, then both step down together until the block fits.
  let sa = 68, en = 40, saLines, enLines, height;
  const measure = () => {
    ctx.font = face(400, sa, fonts.read);
    saLines = v.lines.flatMap((line) => (ctx.measureText(line).width <= WIDTH ? [line] : wrap(ctx, line, WIDTH)));
    ctx.font = face(400, en, fonts.read);
    enLines = wrap(ctx, v.en, WIDTH);
    height = 30 + 34 + saLines.length * sa * 1.5 + 30 + enLines.length * en * 1.42;
  };
  ctx.font = face(400, sa, fonts.read);
  while (sa > 40 && v.lines.some((line) => ctx.measureText(line).width > WIDTH)) { sa -= 2; ctx.font = face(400, sa, fonts.read); }
  measure();
  while (height > FOOT - TOP && (sa > 30 || en > 28)) { sa = Math.max(30, sa - 2); en = Math.max(28, en - 1); measure(); }

  ctx.fillStyle = colors.bg;
  ctx.fillRect(0, 0, SIZE, SIZE);
  if (v.pig) { ctx.fillStyle = v.pig; ctx.fillRect(0, 0, SIZE, 16); }   // the text wears its pigment along the top edge
  ctx.fillStyle = colors.line;
  ctx.fillRect(THREAD_X - 2, v.pig ? 16 : 0, 4, SIZE);                   // the thread

  let y = Math.max(TOP, TOP + (FOOT - TOP - height) / 2) + 30;
  // The knot, where the line is tied to the thread: beside its reference.
  ctx.beginPath();
  ctx.arc(THREAD_X, y - 10, 11, 0, Math.PI * 2);
  ctx.fillStyle = colors.bg; ctx.fill();
  ctx.lineWidth = 4; ctx.strokeStyle = colors.text; ctx.stroke();
  ctx.font = face(600, 30, fonts.ui);
  ctx.fillStyle = colors.red;
  ctx.fillText(v.ref, LEFT, y);
  y += 34;

  ctx.font = face(400, sa, fonts.read);
  for (const line of saLines) {
    y += sa * 1.5;
    let x = LEFT;
    for (const piece of line.split(/( ?[।॥]+)/).filter(Boolean)) {   // the dandas are rubricated, as on the page
      ctx.fillStyle = /[।॥]/.test(piece) ? colors.red : colors.sanskrit;
      ctx.fillText(piece, x, y - sa * 0.36);
      x += ctx.measureText(piece).width;
    }
  }
  y += 30;
  ctx.font = face(400, en, fonts.read);
  ctx.fillStyle = colors.text;
  for (const line of enLines) { y += en * 1.42; ctx.fillText(line, LEFT, y - en * 0.36); }

  // The library's name under the line: the mark, a ring on a thread, then the words.
  const base = 1000;
  ctx.fillStyle = colors.line; ctx.fillRect(LEFT, base - 13, 54, 3);
  ctx.beginPath(); ctx.arc(LEFT + 27, base - 11.5, 10, 0, Math.PI * 2);
  ctx.fillStyle = colors.bg; ctx.fill(); ctx.lineWidth = 3.5; ctx.strokeStyle = colors.text; ctx.stroke();
  ctx.font = face(400, 32, fonts.read);
  ctx.fillStyle = colors.muted;
  ctx.fillText('Vivek Sarita', LEFT + 72, base);
  // The address, so whoever receives the picture can find the site (a reader took it for a page from a book).
  ctx.textAlign = 'right';
  ctx.fillText('viveksarita.com', SIZE - RIGHT, base);
  ctx.textAlign = 'left';
  // The picture twice over: as a file, to share, copy or save; and as an address that holds the picture itself,
  // which an image element can show on any host.
  const blob = await new Promise((done, fail) => canvas.toBlob((b) => (b ? done(b) : fail(new Error('no picture came back'))), 'image/png'));
  return { blob, shown: canvas.toDataURL('image/png') };
}

let dialog = null;
function frame() {
  if (dialog) return dialog;
  dialog = el('dialog', { class: 'pic surface-page', 'aria-labelledby': 'pic-title' },
    el('div', { class: 'pic-in' },
      el('h2', { id: 'pic-title', text: 'This line as a picture' }),
      el('img', { class: 'pic-img', width: SIZE, height: SIZE, alt: '' }),
      el('p', { class: 'pic-actions' },
        el('button', { class: 'btn pic-share', type: 'button', text: 'Share' }),
        el('a', { class: 'btn pic-save', text: 'Save the picture' }),
        el('button', { class: 'btn btn-quiet pic-copy', type: 'button', text: 'Copy the picture' }),
        el('button', { class: 'btn btn-quiet pic-close', type: 'button', text: 'Close' })),
      el('p', { class: 'pic-status', role: 'status' })));
  document.body.append(dialog);
  dialog.querySelector('.pic-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (e) => { if (e.target === dialog) dialog.close(); });   // a press on the backdrop
  dialog.addEventListener('close', () => { dialog.querySelector('.pic-img').removeAttribute('src'); dialog.querySelector('.pic-save').removeAttribute('href'); });
  return dialog;
}

export async function show(button) {
  const v = parts(button);
  const { blob, shown } = await draw(v);
  const d = frame();
  const name = v.ref.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') + '.png';
  const file = new File([blob], name, { type: 'image/png' });
  const img = d.querySelector('.pic-img'), status = d.querySelector('.pic-status');
  const share = d.querySelector('.pic-share'), save = d.querySelector('.pic-save'), copy = d.querySelector('.pic-copy');
  img.src = shown;
  img.alt = `${v.ref}, in ${v.language}, with its meaning: ${v.en}`;
  status.textContent = '';
  save.href = shown;
  save.download = name;
  // One main action: sharing where the device can share a picture, saving where it cannot.
  const canShare = Boolean(navigator.canShare && navigator.canShare({ files: [file] }));
  share.hidden = !canShare;
  save.classList.toggle('btn-quiet', canShare);
  copy.hidden = !(navigator.clipboard && window.ClipboardItem);
  share.onclick = async () => {
    try { await navigator.share({ files: [file], title: v.ref }); } catch (err) {
      if (err.name !== 'AbortError') status.textContent = 'Sharing did not work here. Save the picture, then share it from your pictures.';
    }
  };
  copy.onclick = async () => {
    try { await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]); status.textContent = 'Copied the picture.'; } catch (err) {
      status.textContent = 'This browser will not copy a picture. Save it instead.';
    }
  };
  d.showModal();
}
