"""The library's registry of texts, docs/texts.json: one record per text, read by every tool that needs to
know which texts exist (check_index.py, build_graph.py, build_layout.py, make_covers.py and the site
builder). Adding a text is one record there plus its files; nothing else keeps a list of texts.

docs/editions.json lists each source edition a text was copied from (`editions()` below): its title, host
and address, the revision ids of the pages fetched, the license and the attribution it requires, the
witnesses it was checked against, the changes we made and where they are logged. The Sources page renders
it, and the build's audit counts any text without a base edition.

A record's fields:

  id         the text's id everywhere: graph node `t:<id>`, verse ids, chart and cover keys
  name       its display name in the graph ('Bhagavad Gita', 'Ramayana selection')
  short      the short name on tags and covers ('Gita')
  nav        its label in the header's second row of links, or null to leave it out of that row
  in_sentence how a sentence names it ('the Bhagavad Gita', 'Chanakya Niti'), as search's "no such verse" note does
  sa         its own title in Devanagari, copied from `attested` (never typed from memory), or null
  attested   the repo file that holds `sa`, or null. For a collection we named ourselves (Krishna Niti) it is the
             collection's README, whose line says the name is ours
  lang       the HTML language tag of its verses: 'sa' (Sanskrit) or 'mr' (Marathi)
  shelf      'scriptures', 'niti' or 'short' (a short selection: a few passages)
  folder     its verse files in the repo ('scriptures/gita/bhagavad-gita')
  url        its home on the site, without the trailing slash ('scriptures/gita')
  pigment    its color key on covers, tags and charts
  icon       the name of its drawn mark (tools/sitegen/icons.py), or null for the site's plain sign
  unit       what its parts are called on the site ('chapters', 'episodes', 'samasas')
  numbering  how its verse numbers are read, for its Sources entry
  plus_numbers  optional, true when some verses are numbered after a critical-edition verse with a plus (5.33.15+2):
             the reader explains such a number where it is met, and stops the build for a text without this flag
  blurb      one sentence on the shelf
  part_of    optional: where the text sits in a larger work, in our words ('Mahabharata, Udyoga Parva, chapters 33
             to 40'), shown in the text's "At a glance"; given only with part_of_from
  part_of_from  the repo file whose words state part_of (its README, which names the source it rests on); the build
             stops when one comes without the other or the file is missing, so no placement is written from memory
  aliases    names a reader may type before a verse number in search ('bg', 'gita')
  own_chapters  optional: a text that is a run of chapters inside a larger work, numbered there, and also cited by
             its own chapter count ({"book": 5, "first": 33, "count": 8}: Vidura 1.5 is Mahabharata 5.33.5)
  parts      for a text whose verses are keyed by their full heading (the Vedic selection), the names a
             citation may begin with ('Rigveda', 'Isha Upanishad'); absent for the others
  layer      'guide' (its lines may be offered as guidance unless a caution or a `Guide: no` line says
             otherwise) or 'reading' (readable only: a line is offered as guidance only with `Guide: yes`)
  released   true to build it into the public site; false to build it only with build_site.py --preview
  editions   the ids of its source editions in docs/editions.json (at least one: the base text it was copied from)
  cover      the painted cover's inputs for make_covers.py: master file, ground line, framing, focus, alt
             text, and for a short selection its square close-up; or null for a text with no painting, which
             keeps the drawing the builder makes from its numbers (tools/sitegen/covers.py)

Standard library only.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'docs', 'texts.json')
SHELVES = ('scriptures', 'niti', 'short')
LAYERS = ('guide', 'reading')
LANGS = ('sa', 'mr')
REQUIRED = ('id', 'name', 'short', 'nav', 'in_sentence', 'sa', 'attested', 'lang', 'shelf', 'folder', 'url', 'pigment', 'icon',
            'unit', 'numbering', 'blurb', 'aliases', 'layer', 'released', 'editions', 'cover')
EDITIONS = os.path.join(ROOT, 'docs', 'editions.json')
EDITION_FIELDS = ('id', 'title', 'host', 'url', 'permalink', 'revisions', 'retrieved', 'license', 'license_url', 'attribution',
                  'witnesses', 'changes', 'log')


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
        if not isinstance(t['editions'], list):
            raise RegistryError(f'{where}: editions must be a list of edition ids')
        if bool(t['sa']) != bool(t['attested']):
            raise RegistryError(f'{where}: sa and attested go together')
        if bool(t.get('part_of')) != bool(t.get('part_of_from')):
            raise RegistryError(f'{where}: part_of and part_of_from go together')
        if t.get('part_of_from') and (os.path.isabs(t['part_of_from']) or os.path.normpath(t['part_of_from']).startswith('..')
                                      or not os.path.isfile(os.path.join(ROOT, t['part_of_from']))):
            raise RegistryError(f'{where}: part_of_from {t["part_of_from"]!r} is not a file in the repo')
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


def editions(path=EDITIONS):
    """The source editions, {id: record}, checked for shape: a page revision needs an address to reach it, a
    license other than the public domain needs its link, and the log it names must exist."""
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    rows = data.get('editions') if isinstance(data, dict) else None
    if not isinstance(rows, list) or not rows:
        raise RegistryError(f'{os.path.relpath(path, ROOT)}: expected {{"editions": [...]}} with at least one record')
    out = {}
    for e in rows:
        where = f"{os.path.relpath(path, ROOT)}: {e.get('id', '?')}"
        missing = [k for k in EDITION_FIELDS if k not in e]
        if missing:
            raise RegistryError(f'{where}: missing {", ".join(missing)}')
        if e['id'] in out:
            raise RegistryError(f'{where}: listed twice')
        if e['revisions'] and '{rev}' not in (e['permalink'] or ''):
            raise RegistryError(f'{where}: revisions need a permalink with {{rev}} in it')
        if not e['license_url'] and e['license'] != 'Public domain':
            raise RegistryError(f'{where}: the license {e["license"]!r} needs its link')
        if not os.path.isfile(os.path.join(ROOT, e['log'].partition('#')[0])):
            raise RegistryError(f'{where}: the log {e["log"]} is not a file in the repo')
        out[e['id']] = e
    return out


def unsourced(texts, eds):
    """The ids of texts that name no edition, or an edition the manifest does not list: must be none."""
    return sorted(t['id'] for t in texts if not t['editions'] or any(i not in eds for i in t['editions']))
