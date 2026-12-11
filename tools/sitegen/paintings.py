"""The paintings set into reading pages (Rajesh Namase, 2026-12-11): one beside a verse that has its own painting,
one at the head of a chapter, a Wisdom Map story, a life area and a situation that has one. tools/make_site_paintings.py
writes the files in web/img/paintings/ and their list, docs/paintings.json; a page with no painting is unchanged.

Keys follow the social kit's painting_key: a graph id with every run of characters other than letters, digits and
dots as one '-' ("v:Gita 2.47" -> "v-Gita-2.47", "s:L2:failed-despite-trying-my-best" -> "s-L2-failed-..."). A
chapter's key is "ch-<pigment>-<file stem>"; a Wisdom Map story's "map-<slug>"; a life area's "life-<area id>"."""
import json
import os
import re
from html import escape as E

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'docs', 'paintings.json')
_ALL = None


def all_paintings():
    global _ALL
    if _ALL is None:
        _ALL = {}
        if os.path.exists(DATA):
            with open(DATA, encoding='utf-8') as f:
                _ALL = json.load(f)
    return _ALL


def key(node_id):
    return re.sub(r'[^A-Za-z0-9.]+', '-', node_id)


def chapter_key(pig, file):
    """A chapter file's key: its text's pigment and the file name without its folder and .md ('ch-gita-1' for the
    Gita's chapter-01.md, 'ch-ramayana-aranya-3-37-39-maricha')."""
    stem = os.path.basename(file)[:-3]
    m = re.fullmatch(r'chapter-0*(\d+)', stem)
    return f'ch-{pig}-{m.group(1) if m else stem}'


def _srcset(up, p):
    """Every size of a painting, for the browser to choose by the room it has and the screen's density."""
    return ', '.join(f'{up}assets/img/paintings/{E(f["file"])} {f["w"]}w' for f in p.get('files') or [p])


def figure(depth, k, cls, sizes='(min-width: 48rem) 40rem, 92vw'):
    """The painting `k` as a figure, or '' when it has none. Lazy, with its own size set so nothing moves when it
    arrives, and its alt text from the list."""
    p = all_paintings().get(k)
    if not p:
        return ''
    up = '../' * depth
    return (f'<figure class="paint {cls}"><img src="{up}assets/img/paintings/{E(p["file"])}" srcset="{_srcset(up, p)}" sizes="{sizes}" '
            f'width="{p["w"]}" height="{p["h"]}" alt="{E(p["alt"])}" loading="lazy" decoding="async"></figure>')


def plate(depth, k, fy=0.5):
    """The painting `k` as the plate in a page's opening band (components.cover `art`), or '' when it has none: in
    the empty right side of a chapter's title band (Rajesh Namase, 2026-12-11). Shown whole, unscaled (the
    `cover-paint-band` class), so the full-width file stays sharp; loaded at once, since it is the first thing seen."""
    p = all_paintings().get(k)
    if not p:
        return ''
    up = '../' * depth
    return (f'<img class="cover-paint cover-paint-band" src="{up}assets/img/paintings/{E(p["file"])}" srcset="{_srcset(up, p)}" '
            f'sizes="(min-width: 64rem) 34rem, 92vw" width="{p["w"]}" height="{p["h"]}" alt="{E(p["alt"])}" style="--fy:{fy}" decoding="async">')
