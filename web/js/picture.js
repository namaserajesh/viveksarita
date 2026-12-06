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
  let lines = box ? [...box.querySelectorAll('.sa')].map((p) => [...p.querySelectorAll('.sa-line')].map((l) => l.dataset.stored ?? l.textContent))
    .find((ls) => ls.join(' ') === joined) : null;
  if (!lines) lines = joined.split(/(?<=।)\s+/);   // not found whole on the page: break after each single danda
  const wears = (box && box.querySelector('.pig[data-pig]')) || button.closest('[data-pig]');
  // The verse's language, from its own lang mark on the page: Sanskrit unless it says Marathi.
  const own = box && box.querySelector('.sa');
  const language = own && (own.dataset.lang || own.lang) === 'mr' ? 'Marathi' : 'Sanskrit';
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

const face = (weight, size, family) => `${weight} ${size}px ${family}`;

// The two web fonts are asked for by their own names before anything is measured (the page has them already,
// unless it is still loading). Only the first name of each stack is asked for: the stand-in faces after it are
// fonts on the device, which some browsers refuse to load on request. The wait is short and never open-ended;
// if a font cannot be had, the stack's next face draws.
async function ready(fonts, sanskrit, en, refs) {
  const first = (stack) => stack.split(',')[0].trim();
  await Promise.race([
    Promise.allSettled([document.fonts.load(face(400, 60, first(fonts.read)), sanskrit), document.fonts.load(face(400, 40, first(fonts.read)), en),
      document.fonts.load(face(600, 30, first(fonts.ui)), refs)]),
    new Promise((done) => { setTimeout(done, 1500); })]);
}

// A line of the original, its dandas rubricated, as on the page.
function original(ctx, line, x, y, colors) {
  for (const piece of line.split(/( ?[।॥]+)/).filter(Boolean)) {
    ctx.fillStyle = /[।॥]/.test(piece) ? colors.red : colors.sanskrit;
    ctx.fillText(piece, x, y);
    x += ctx.measureText(piece).width;
  }
}

// The knot, where a line is tied to the thread: beside its reference.
function knot(ctx, colors, y) {
  ctx.beginPath();
  ctx.arc(THREAD_X, y - 10, 11, 0, Math.PI * 2);
  ctx.fillStyle = colors.bg; ctx.fill();
  ctx.lineWidth = 4; ctx.strokeStyle = colors.text; ctx.stroke();
}

// The library's name under the lines: the mark, a ring on a thread, then the words; and the address at the right,
// so whoever receives the picture can find the site (a reader took it for a page from a book).
function signature(ctx, colors, fonts, base, width) {
  ctx.fillStyle = colors.line; ctx.fillRect(LEFT, base - 13, 54, 3);
  ctx.beginPath(); ctx.arc(LEFT + 27, base - 11.5, 10, 0, Math.PI * 2);
  ctx.fillStyle = colors.bg; ctx.fill(); ctx.lineWidth = 3.5; ctx.strokeStyle = colors.text; ctx.stroke();
  ctx.font = face(400, 32, fonts.read);
  ctx.fillStyle = colors.muted;
  ctx.fillText('Vivek Sarita', LEFT + 72, base);
  ctx.textAlign = 'right';
  ctx.fillText('viveksarita.com', width - RIGHT, base);
  ctx.textAlign = 'left';
}

// The picture twice over: as a file, to share, copy or save; and as an address that holds the picture itself,
// which an image element can show on any host.
async function output(canvas) {
  const blob = await new Promise((done, fail) => canvas.toBlob((b) => (b ? done(b) : fail(new Error('no picture came back'))), 'image/png'));
  return { blob, shown: canvas.toDataURL('image/png') };
}


// ------------------------------------------------------------------ the text's painting, when it has one
// The painted scene of the line's text (the covers' paintings) across the top of the picture, faded into the night
// below it, so the picture carries the same image as the text's cover. Which painting goes with a line is read from the build's map
// (assets/data/paint.json, covers.picture_map) by the start of its reference. A text with no painting, a map or an
// image that will not load, or a line too long for the room left under the band: the plain picture, as before.
const BAND = 400;            // the painting's height on the square picture
const PAINT_TOP = BAND - 24; // the text starts just under it

let paintMap = null;
async function paintingFor(ref) {
  const late = (ms) => new Promise((_, fail) => { setTimeout(() => fail(new Error('slow')), ms); });
  try {
    paintMap ??= fetch(new URL('../data/paint.json', import.meta.url)).then((r) => (r.ok ? r.json() : [])).catch(() => []);
    const map = await Promise.race([paintMap, late(1500)]);   // a stalled map never holds up the plain picture
    const hit = map.filter(([start]) => ref.startsWith(start)).sort((a, b) => b[0].length - a[0].length)[0];
    if (!hit) return null;
    const img = new Image();
    img.decoding = 'async';
    img.src = new URL('../img/covers/' + hit[1], import.meta.url).href;
    await Promise.race([img.decode(), late(2500)]);
    return { img, fy: hit[2] };
  } catch (e) {
    return null;   // the plain picture
  }
}

// The painting fills the width, cut around its focus, then a fade from clear to the night so the text below reads.
function band(ctx, paint, bg, top) {
  const { img, fy } = paint;
  const scale = SIZE / img.naturalWidth, drawn = img.naturalHeight * scale;
  const y = Math.min(0, Math.max(BAND - drawn, BAND / 2 - fy * drawn));
  ctx.save();
  ctx.beginPath(); ctx.rect(0, top, SIZE, BAND - top); ctx.clip();
  ctx.drawImage(img, 0, y, SIZE, drawn);
  ctx.restore();
  const fade = ctx.createLinearGradient(0, BAND * 0.45, 0, BAND);
  fade.addColorStop(0, 'rgba(0,0,0,0)');
  fade.addColorStop(1, bg);
  ctx.fillStyle = fade;
  ctx.fillRect(0, top, SIZE, BAND - top);
}

async function draw(v) {
  const { colors, fonts } = palette();
  const [, paint] = await Promise.all([ready(fonts, v.lines.join(' '), v.en, v.ref), paintingFor(v.ref)]);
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
  // With a painting the text has the room under its band; if the line will not fit there, the painting is left out.
  let top = TOP;
  if (paint) {
    const keep = [sa, en];
    while (height > FOOT - PAINT_TOP && (sa > 30 || en > 28)) { sa = Math.max(30, sa - 2); en = Math.max(28, en - 1); measure(); }
    if (height <= FOOT - PAINT_TOP) top = PAINT_TOP; else { [sa, en] = keep; measure(); }
  }
  while (height > FOOT - top && (sa > 30 || en > 28)) { sa = Math.max(30, sa - 2); en = Math.max(28, en - 1); measure(); }

  ctx.fillStyle = colors.bg;
  ctx.fillRect(0, 0, SIZE, SIZE);
  if (top !== TOP) band(ctx, paint, colors.bg, v.pig ? 16 : 0);      // the text's painting under its pigment
  if (v.pig) { ctx.fillStyle = v.pig; ctx.fillRect(0, 0, SIZE, 16); }   // the text wears its pigment along the top edge
  ctx.fillStyle = colors.line;
  ctx.fillRect(THREAD_X - 2, v.pig ? 16 : 0, 4, SIZE);                   // the thread

  let y = Math.max(top, top + (FOOT - top - height) / 2) + 30;
  knot(ctx, colors, y);
  ctx.font = face(600, 30, fonts.ui);
  ctx.fillStyle = colors.red;
  ctx.fillText(v.ref, LEFT, y);
  y += 34;

  ctx.font = face(400, sa, fonts.read);
  for (const line of saLines) {
    y += sa * 1.5;
    original(ctx, line, LEFT, y - sa * 0.36, colors);
  }
  y += 30;
  ctx.font = face(400, en, fonts.read);
  ctx.fillStyle = colors.text;
  for (const line of enLines) { y += en * 1.42; ctx.fillText(line, LEFT, y - en * 0.36); }

  signature(ctx, colors, fonts, 1000, SIZE);
  return output(canvas);
}

// ------------------------------------------------------------------ up to four lines on one tall picture
// The same night, thread, type and name as the single picture, taller: each line tied to the one thread with its
// own knot at its reference, in the order given, and along the top edge the pigments of the texts they come from,
// one after another. The width stays 1080, so it reads at the same size on a phone; the height grows with the
// lines, from 1350 (four by five) to 1920 (a phone's screen), and past that only when four long lines need it.
const TALL_MIN = 1350, TALL_MAX = 1920, TALL_FOOT = 144, GAP = 64;

// A text's pigment, resolved from the tokens by a probe that wears the text's own mark.
function pigment(name) {
  if (!name) return '';
  const probe = el('span', { 'data-pig': name });
  probe.style.cssText = 'position:absolute;visibility:hidden';
  document.body.append(probe);
  const color = getComputedStyle(probe).getPropertyValue('--pig').trim();
  probe.remove();
  return color;
}

async function drawMany(lines) {
  const { colors, fonts } = palette();
  await ready(fonts, lines.map((v) => v.lines.join(' ')).join(' '), lines.map((v) => v.en).join(' '), lines.map((v) => v.ref).join(' '));
  const canvas = el('canvas', { width: SIZE, height: TALL_MIN });
  const ctx = canvas.getContext('2d');
  ctx.textBaseline = 'alphabetic';

  // Sizes: one Sanskrit size and one meaning size for every line, so the lines read as one page. The Sanskrit steps
  // down until its longest line fits the column (a longer one wraps), then both step down until the page fits.
  let sa = 54, en = 34, blocks, height;
  const measure = () => {
    blocks = lines.map((v) => {
      ctx.font = face(400, sa, fonts.read);
      const saLines = v.lines.flatMap((line) => (ctx.measureText(line).width <= WIDTH ? [line] : wrap(ctx, line, WIDTH)));
      ctx.font = face(400, en, fonts.read);
      const enLines = wrap(ctx, v.en, WIDTH);
      return { v, saLines, enLines, h: 30 + 26 + saLines.length * sa * 1.5 + 24 + enLines.length * en * 1.42 };
    });
    height = blocks.reduce((sum, b) => sum + b.h, 0) + GAP * (blocks.length - 1);
  };
  ctx.font = face(400, sa, fonts.read);
  while (sa > 36 && lines.some((v) => v.lines.some((line) => ctx.measureText(line).width > WIDTH))) { sa -= 2; ctx.font = face(400, sa, fonts.read); }
  measure();
  while (height > TALL_MAX - TOP - TALL_FOOT && (sa > 30 || en > 26)) { sa = Math.max(30, sa - 2); en = Math.max(26, en - 1); measure(); }
  const H = Math.ceil(Math.max(TALL_MIN, TOP + height + TALL_FOOT));
  canvas.height = H;   // a new height clears the canvas and its settings, so drawing starts after it
  ctx.textBaseline = 'alphabetic';

  ctx.fillStyle = colors.bg;
  ctx.fillRect(0, 0, SIZE, H);
  // Along the top edge, the pigment of each line's text in turn; two lines from one text share one stretch.
  const pigs = lines.map((v) => v.pig).filter((p, i, all) => p && p !== all[i - 1]);
  pigs.forEach((p, i) => { ctx.fillStyle = p; ctx.fillRect(Math.round((SIZE * i) / pigs.length), 0, Math.ceil(SIZE / pigs.length), 16); });
  ctx.fillStyle = colors.line;
  ctx.fillRect(THREAD_X - 2, pigs.length ? 16 : 0, 4, H);   // the thread

  let y = TOP + Math.max(0, (H - TOP - TALL_FOOT - height) / 2);
  for (const [i, b] of blocks.entries()) {
    if (i) y += GAP;
    y += 30;
    knot(ctx, colors, y);
    ctx.font = face(600, 30, fonts.ui);
    ctx.fillStyle = colors.red;
    ctx.fillText(b.v.ref, LEFT, y);
    y += 26;
    ctx.font = face(400, sa, fonts.read);
    for (const line of b.saLines) { y += sa * 1.5; original(ctx, line, LEFT, y - sa * 0.36, colors); }
    y += 24;
    ctx.font = face(400, en, fonts.read);
    ctx.fillStyle = colors.text;
    for (const line of b.enLines) { y += en * 1.42; ctx.fillText(line, LEFT, y - en * 0.36); }
  }

  signature(ctx, colors, fonts, H - 80, SIZE);
  return { ...(await output(canvas)), height: H };
}

// ------------------------------------------------------------------ the dialog the picture is shown in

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

// Shows a drawn picture with what can be done with it. One main action: sharing where the device can share a
// picture, saving where it cannot.
function present({ blob, shown, height = SIZE }, { title, name, alt, shareTitle }) {
  const d = frame();
  const file = new File([blob], name, { type: 'image/png' });
  const img = d.querySelector('.pic-img'), status = d.querySelector('.pic-status');
  const share = d.querySelector('.pic-share'), save = d.querySelector('.pic-save'), copy = d.querySelector('.pic-copy');
  d.querySelector('#pic-title').textContent = title;
  img.height = height;
  img.classList.toggle('pic-img-tall', height !== SIZE);
  img.src = shown;
  img.alt = alt;
  status.textContent = '';
  save.href = shown;
  save.download = name;
  const canShare = Boolean(navigator.canShare && navigator.canShare({ files: [file] }));
  share.hidden = !canShare;
  save.classList.toggle('btn-quiet', canShare);
  copy.hidden = !(navigator.clipboard && window.ClipboardItem);
  share.onclick = async () => {
    try { await navigator.share({ files: [file], title: shareTitle }); } catch (err) {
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

export async function show(button) {
  const v = parts(button);
  const name = v.ref.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') + '.png';
  present(await draw(v), { title: 'This line as a picture', name, alt: `${v.ref}, in ${v.language}, with its meaning: ${v.en}`, shareTitle: v.ref });
}

// My book: up to four saved lines on one picture. Each line is { ref, en, lines, language, pig }, `pig` being the
// name of its text's pigment (search.json's pig map), in the order they are to be drawn.
export async function showMany(list) {
  const lines = list.slice(0, 4).map((v) => ({ ...v, pig: pigment(v.pig) }));
  if (!lines.length) throw new Error('no lines to draw');
  const languages = [...new Set(lines.map((v) => v.language))].join(' or ');
  const alt = `${lines.length === 1 ? 'One saved line' : `${lines.length} saved lines`}, each in ${languages} with its meaning. `
    + lines.map((v) => `${v.ref}: ${v.en}`).join(' ');
  present(await drawMany(lines), { title: lines.length === 1 ? 'Your line as a picture' : 'Your lines as one picture', name: 'my-book.png', alt, shareTitle: 'My book' });
}
