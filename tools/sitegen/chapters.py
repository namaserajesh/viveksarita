"""Chapters: the files of each text in reading order, and each file's title taken apart for the page."""
import json
import os
import re

from . import texts, urls
from .model import BuildError

DEVA = re.compile(r'[ऀ-ॿ]')
VEDIC_ORDER = ['rigveda', 'yajurveda', 'atharvaveda', 'aitareya-brahmana', 'upanishads']


def data(lib):
    if not hasattr(lib, '_chapters'):
        lib._chapters = json.load(open(os.path.join(lib.root, 'docs', 'chapters.json'), encoding='utf-8'))
    return lib._chapters


def files(lib, text_id):
    """A text's files in the order they are read. Numbered chapters sort by number; episodes by the
    book and chapter in their names (story order); the Vedic collections in the traditional order."""
    found = sorted({v['file'] for v in lib.verses if v['text'] == text_id})

    def key(f):
        stem = os.path.splitext(os.path.basename(f))[0]
        if stem in VEDIC_ORDER:
            return (0, [VEDIC_ORDER.index(stem)], stem)
        return (1, [int(n) for n in re.findall(r'\d+', stem)], stem)
    return sorted(found, key=key)


def title(lib, file):
    """A file's title in parts: `name` (the heading), `short` (in a list under its text), `place`
    (where it sits in the larger work, or a gloss), and `sa` (its own Sanskrit name, when the title has one)."""
    ch = data(lib).get(file)
    if not ch:
        raise BuildError(f'no chapter data for {file}; run tools/build_graph.py')
    full = ch['title']
    head, sep, tail = full.rpartition(': ')
    sa = place = ''
    if sep and DEVA.match(tail):
        sa = re.match(r'[ऀ-ॿ\u200c\u200d\s]+', tail).group(0).strip()   # joiners belong to the word
        place = tail[len(sa):].strip().strip('()')
    elif sep:
        place = tail
    else:
        head = full
    name, _, inner = head.partition(' (')
    if inner:
        place = inner.rstrip(')') + (', ' + place if place else '')
    text_name = lib.nodes['t:' + ch['text']]['label'].replace(' selection', '')
    short = name[len(text_name) + 2:] if name.startswith(text_name + ', ') else name
    return {'name': name.strip(), 'short': short[0].upper() + short[1:], 'place': place, 'sa': sa}


def path(lib, file):
    return urls.chapter(lib.by_file[file][0])
