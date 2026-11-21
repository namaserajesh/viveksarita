"""The library's registry of texts, docs/texts.json: one record per text, read by every tool that needs to
know which texts exist (check_index.py, build_graph.py, build_layout.py, make_covers.py and the site
builder). Adding a text is one record there plus its files; nothing else keeps a list of texts.

A record's fields:

  id         the text's id everywhere: graph node `t:<id>`, verse ids, chart and cover keys
  name       its display name in the graph ('Bhagavad Gita', 'Ramayana selection')
  short      the short name on tags and covers ('Gita')
  nav        its label in the header's second row of links, or null to leave it out of that row
  sa         its own title in Devanagari, copied from `attested` (never typed from memory), or null
  attested   the repo file that holds `sa`, or null
  lang       the HTML language tag of its verses: 'sa' (Sanskrit) or 'mr' (Marathi)
  shelf      'scriptures', 'niti' or 'short' (a short selection: a few passages)
  folder     its verse files in the repo ('scriptures/gita/bhagavad-gita')
  url        its home on the site, without the trailing slash ('scriptures/gita')
  pigment    its color key on covers, tags and charts
  icon       the name of its drawn mark (tools/sitegen/icons.py), or null for the site's plain sign
  unit       what its parts are called on the site ('chapters', 'episodes', 'samasas')
  numbering  how its verse numbers are read, for its Sources entry
  blurb      one sentence on the shelf
  aliases    names a reader may type before a verse number in search ('bg', 'gita')
  parts      for a text whose verses are keyed by their full heading (the Vedic selection), the names a
             citation may begin with ('Rigveda', 'Isha Upanishad'); absent for the others
  layer      'guide' (its lines may be offered as guidance unless a caution or a `Guide: no` line says
             otherwise) or 'reading' (readable only: a line is offered as guidance only with `Guide: yes`)
  released   true to build it into the public site; false to build it only with build_site.py --preview
  cover      the painted cover's inputs for make_covers.py: master file, ground line, framing, focus, alt
             text, and for a short selection its square close-up

Standard library only.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'docs', 'texts.json')
SHELVES = ('scriptures', 'niti', 'short')
LAYERS = ('guide', 'reading')
LANGS = ('sa', 'mr')
REQUIRED = ('id', 'name', 'short', 'nav', 'sa', 'attested', 'lang', 'shelf', 'folder', 'url', 'pigment', 'icon',
            'unit', 'numbering', 'blurb', 'aliases', 'layer', 'released', 'cover')


class RegistryError(ValueError):
    """docs/texts.json is malformed: the tools stop rather than guess."""


def load(path=PATH):
    """The records in shelf order, checked for shape and for clashes."""
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    texts = data.get('texts') if isinstance(data, dict) else None
    if not isinstance(texts, list) or not texts:
        raise RegistryError(f'{os.path.relpath(path, ROOT)}: expected {{"texts": [...]}} with at least one record')
    seen = {key: set() for key in ('id', 'pigment', 'url', 'folder')}
    for t in texts:
        where = f"{os.path.relpath(path, ROOT)}: {t.get('id', '?')}"
        missing = [k for k in REQUIRED if k not in t]
        if missing:
            raise RegistryError(f'{where}: missing {", ".join(missing)}')
        if t['shelf'] not in SHELVES:
            raise RegistryError(f'{where}: shelf must be one of {SHELVES}')
        if t['layer'] not in LAYERS:
            raise RegistryError(f'{where}: layer must be one of {LAYERS}')
        if t['lang'] not in LANGS:
            raise RegistryError(f'{where}: lang must be one of {LANGS}')
        if not isinstance(t['released'], bool):
            raise RegistryError(f'{where}: released must be true or false')
        if bool(t['sa']) != bool(t['attested']):
            raise RegistryError(f'{where}: sa and attested go together')
        for key in seen:
            if t[key] in seen[key]:
                raise RegistryError(f'{where}: another text already uses {key} {t[key]!r}')
            seen[key].add(t[key])
    return texts


def citation_names(texts):
    """{name a citation begins with: the text id it belongs to}: a text's id, or each of its parts."""
    out = {}
    for t in texts:
        for name in t.get('parts') or [t['id']]:
            if name in out:
                raise RegistryError(f'docs/texts.json: the citation name {name!r} belongs to two texts')
            out[name] = t['id']
    return out
