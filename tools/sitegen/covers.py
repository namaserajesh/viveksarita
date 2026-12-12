"""The drawing on each book cover, made by the builder from the text's own numbers.

Every mark stands for something the library counts: a verse, a chapter (or book, episode, collection,
samasa), and the verses the map gives as answers to a situation (`lib.curated`). Three figures:

- `radial` (the Gita, the Uddhava Gita, the Ramayana, the Vedic selection): one ray for each verse around a
  ring, a gap between chapters, and on the rim a yellow arc for each chapter as long as the share of its
  verses the map uses. The ring in the middle is the text itself, the one center its chapters come from.
- `rows` (Chanakya, Vidura, Krishna Niti): one row for each chapter, one tick for each verse, all on one
  scale, and under a row a yellow line as long as the verses of it the map uses.
- `thread` (the short selections): one tick for each verse on the red thread, a gap between passages, and a
  verse the map uses ticked in yellow.

The rays and ticks are drawn as dashes along one stroke per chapter (`pathLength` is the chapter's verse
count, so one dash is one verse), which keeps a cover of 1,040 verses to a few hundred bytes. Numbers are
written with fixed decimals, so two builds give the same bytes. The drawing is decoration to a screen reader
(`aria-hidden`): the count line beside it says the same in words.
"""
import math

from . import chapters, texts

def _style(text_id):
    """A cover's drawing by shelf (docs/texts.json): the scriptures radial, the Niti texts in rows, the short ones a thread."""
    return {'scriptures': 'radial', 'niti': 'rows'}.get(texts.SHELF[text_id], 'thread')


def _n(x):
    """A coordinate with at most two decimals and no trailing zeros: '12.5', '-3', '0.25'."""
    s = f'{x:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def counts(lib, text_id):
    """Per chapter, in reading order: (verses, verses the map uses, positions of those verses in the chapter)."""
    out = []
    for f in chapters.files(lib, text_id):
        verses = lib.by_file[f]
        used = [i for i, v in enumerate(verses) if v['id'] in lib.curated]
        out.append((len(verses), len(used), used))
    return out


def _svg(cls, view, inner, extra=''):
    return f'<svg class="art {cls}" viewBox="{view}" aria-hidden="true" focusable="false"{extra}>{inner}</svg>'


def radial(ch):
    """Rays around a ring: one per verse, a gap between chapters, the map's share of each chapter on the rim."""
    total, n = sum(c[0] for c in ch), len(ch)
    gap = min(0.12, 1.1 / n) if n > 1 else 0.12
    per = (2 * math.pi - gap * n) / total
    r_mid, r_rim = 60, 93            # the rays run from radius 34 to 86: a stroke 52 wide on the circle of radius 60
    # One dash per verse, a fraction of the verse's slot: thin rays where there is room, a fine weave where there is not.
    ray = {600: 0.55, 200: 0.8, 40: 1.3}
    width = next((w for k, w in ray.items() if total > k), 2.6)
    dash = min(0.6, width / (r_mid * per))
    pt = lambda r, a: f'{_n(math.cos(a) * r)} {_n(math.sin(a) * r)}'
    a = -math.pi / 2 + gap / 2
    rays, arcs = [], []
    for v, m, _ in ch:
        a0, a1 = a, a + per * v
        big = 1 if a1 - a0 > math.pi else 0
        rays.append(f'<path d="M{pt(r_mid, a0)}A{r_mid} {r_mid} 0 {big} 1 {pt(r_mid, a1)}" pathLength="{v}"/>')
        if m:
            e = a0 + per * m
            arcs.append(f'M{pt(r_rim, a0)}A{r_rim} {r_rim} 0 {1 if e - a0 > math.pi else 0} 1 {pt(r_rim, e)}')
        a = a1 + gap
    inner = (f'<g class="art-ray" fill="none" stroke-width="52" stroke-dasharray="{_n(dash)} {_n(1 - dash)}" '
             f'stroke-dashoffset="{_n(-(1 - dash) / 2)}">{"".join(rays)}</g>'
             + (f'<path class="art-map" d="{"".join(arcs)}" fill="none" stroke-width="3" stroke-linecap="round"/>' if arcs else '')
             + '<circle class="art-hub" r="12" stroke-width="2"/>')
    return _svg('art-radial', '-100 -100 200 200', inner)


def rows(ch):
    """A row per chapter, a tick per verse on one scale, and under a row the verses of it the map uses."""
    n, widest = len(ch), max(c[0] for c in ch)
    h, sx = 100 / n, 300 / widest
    # A tick about 1.6 units wide on a short scale and 0.9 on a long one (a unit is close to a pixel on a cover).
    dash = min(0.55, (0.9 if widest > 60 else 1.6) / sx)
    ticks, bars = [], []
    for r, (v, m, _) in enumerate(ch):
        ticks.append(f'<path d="M0 {_n(r * h + 0.38 * h)}H{_n(v * sx)}" pathLength="{v}"/>')
        if m:
            bars.append(f'M0 {_n(r * h + 0.84 * h)}H{_n(m * sx)}')
    inner = (f'<g class="art-ray" fill="none" stroke-width="{_n(0.56 * h)}" stroke-dasharray="{_n(dash)} {_n(1 - dash)}" '
             f'stroke-dashoffset="{_n(-(1 - dash) / 2)}">{"".join(ticks)}</g>'
             + (f'<path class="art-map" d="{"".join(bars)}" fill="none" stroke-width="1.5" vector-effect="non-scaling-stroke"/>' if bars else ''))
    return _svg('art-rows', '0 0 300 100', inner, ' preserveAspectRatio="none"')


def thread(ch):
    """A tick per verse hanging on the thread, a gap between passages, the map's verses ticked in yellow."""
    total, n = sum(c[0] for c in ch), len(ch)
    W, gap = 120, 6
    slot = min(9, (W - 8 - gap * (n - 1)) / total)
    tick = min(2, slot * 0.5)
    x, ticks, used = 4, [], []
    for v, m, where in ch:
        ticks.append(f'<path d="M{_n(x)} 10H{_n(x + v * slot)}" pathLength="{v}"/>')
        used += [f'M{_n(x + (i + 0.5) * slot)} 2V16' for i in where]
        x += v * slot + gap
    d = tick / slot
    inner = ('<path class="art-thread" d="M0 16H120" fill="none" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
             f'<g class="art-ray" fill="none" stroke-width="12" stroke-dasharray="{_n(d)} {_n(1 - d)}" stroke-dashoffset="{_n(-(1 - d) / 2)}">{"".join(ticks)}</g>'
             + (f'<path class="art-map" d="{"".join(used)}" fill="none" stroke-width="{_n(tick)}"/>' if used else ''))
    return _svg('art-thread-fig', '0 0 120 20', inner, ' preserveAspectRatio="xMinYMid meet"')


def drawing(lib, text_id):
    ch = counts(lib, text_id)
    if _style(text_id) == 'radial':
        return radial(ch)
    if _style(text_id) == 'rows':
        return rows(ch)
    return thread(ch)


# What a mark stands for, said once on the first cover of a shelf, beside a sample of the yellow.
KEY = {
    'radial': 'One ray for each verse, a gap between {unit}; <i></i>the share of a {one}’s verses the map gives as answers.',
    'rows': 'One row for each {one}, one tick for each verse; <i></i>how many of its verses the map gives as answers.',
    'thread': 'One tick for each verse on the thread, a gap between {unit}; <i></i>a verse the map gives as an answer.',
}


def key(text_id):
    unit = texts.BY_ID[text_id]['unit']
    kind = _style(text_id)
    return KEY[kind].format(unit=unit, one=unit[:-1])


# ---------------------------------------------------------------- painted covers
# A text may have a painted scene (Rajesh Namase, 2026-11-20: painted, after seeing both on the real shelf).
# tools/make_covers.py makes the files in web/img/covers/ and writes docs/covers.json; a text without a
# painting keeps the drawing above.
_PAINT = None


def paintings():
    global _PAINT
    if _PAINT is None:
        import json, os
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'docs', 'covers.json')
        try:
            with open(path, encoding='utf-8') as f:
                _PAINT = json.load(f)
        except FileNotFoundError:
            _PAINT = {}
    return _PAINT


def paint(text_id):
    return paintings().get(text_id)


def _img(up, files, alt, cls, sizes, lazy=True, style=''):
    from html import escape as E
    big = files[-1]
    srcset = ', '.join(f'{up}assets/img/covers/{x["file"]} {x["w"]}w' for x in files)
    return (f'<img class="{cls}" src="{up}assets/img/covers/{files[0]["file"]}" srcset="{srcset}" sizes="{sizes}" width="{big["w"]}" height="{big["h"]}" '
            f'alt="{E(alt)}"{" style=" + chr(34) + style + chr(34) if style else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""} decoding="async">')


def painting(up, text_id, *, sizes, cls='book-paint', square=False, lazy=True, style=''):
    """The painted scene of a text as an image: the tall painting, or its square close-up for a slim cover."""
    p = paint(text_id)
    return _img(up, p['square']['files'] if square else p['files'], p['alt'], cls, sizes, lazy, style)


def wear(text_id, *, big=False, square=False):
    """The inline custom properties a painted cover needs: where the scene's ground line is, how much of the
    picture shows above it, and the picture's own edge colors, which the cover's ground continues."""
    p = paint(text_id)
    if square:
        q = p['square']
        return f'--fx:{q["fx"]};--fy:{q["fy"]};--pside:{q["side"]}'
    return f'--base:{p["base"]};--show:{p["show_big"] if big else p["show"]};--fy:{p["fy"]};--ptop:{p["top"]};--pfloor:{p["floor"]}'


def picture_map(lib):
    """For the picture of a line (web/js/picture.js): which painting goes with a reference. Each entry is the start
    of a reference as the site cites it (the text's full name, or a headed line's whole heading), the painting's
    larger file, and where its focus sits from the top (0 to 1). Texts without a painting are left out, and their
    lines keep the plain picture. Sorted, so the file is the same bytes every build."""
    from . import components as C   # here, not at the top: components imports this module's neighbors
    import json
    from . import texts
    out = []
    for t in texts.TEXTS:
        p = paint(t['id'])
        if not p or 't:' + t['id'] not in lib.nodes:
            continue
        big = p['files'][-1]['file']
        if t['id'] in texts.HEADED:
            out += [[v['label'], big, p['fy']] for v in lib.verses if v['text'] == t['id']]
        else:
            out.append([C.cite_name(lib, t['id']) + ' ', big, p['fy']])   # as a line's reference starts (picture.js)
    return json.dumps(sorted(out), ensure_ascii=False, separators=(',', ':')) + '\n'
