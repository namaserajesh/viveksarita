"""Where everything lives. One function per kind of page, so an address is decided in one place."""
import os
import re

from . import texts
from .model import BuildError, slug

# Each text's section and folder name on the site, from the registry (docs/texts.json).
TEXT_HOME = texts.HOME


def chapter(verse):
    """The chapter page a verse sits on, from its source file: chapter-02.md becomes 2."""
    stem = os.path.splitext(os.path.basename(verse['file']))[0]
    m = re.fullmatch(r'chapter-0*(\d+)', stem)
    return f"{TEXT_HOME[verse['text']]}/{m.group(1) if m else slug(stem)}/"


def anchor(verse):
    """A verse's anchor on its chapter page: the whole reference, never shortened."""
    return 'v' + slug(verse['ref'])


def anchor_id(v):
    """A verse's name in an address: its text and its anchor, as the connection map reads them."""
    from urllib.parse import quote
    return quote(v['id'][2:], safe='')


def verse(v):
    return f'{chapter(v)}#{anchor(v)}'


def area(a):
    return f"life/{a['slug']}/"


def theme(lib, theme_id):
    return f"{area(lib.area_by_id[lib.theme_area[theme_id]])}{slug(lib.theme_name[theme_id])}/"


def situation_anchor(s):
    """A situation's place on its theme page, from the name a reader sees (design review 2026-12-12: the map's
    working wording, cut mid-word, was showing in shared links)."""
    return slug(s['label'])


def situation_old_anchor(s):
    """The anchor a situation had before 2026-12-12, kept on the page so links already shared still land."""
    parts = s['id'].split(':', 2)
    if len(parts) != 3:
        raise BuildError(f'unexpected situation id {s["id"]}')
    return parts[2]


def situation(lib, s):
    situation_old_anchor(s)   # a malformed id still fails the build
    return f"{theme(lib, s['theme'])}#{situation_anchor(s)}"


def topic(lib, topic_id):
    return f'topics/{lib.topic_slug(topic_id)}/'
