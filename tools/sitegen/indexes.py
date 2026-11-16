"""Data files the browser loads on first use. `ask.json` holds everything the Ask engine reads: the
everyday-word lexicon, the situations with their lines, the topics with theirs, and each reachable
verse once. Only lines fit for guidance are written, so the engine cannot offer any other.

Lists keep the graph's own order, because the engine breaks ties by the order it meets things in.
"""
import json

from . import components as C
from . import texts, urls

NO_MATCH = 'v:Gita 4.34'   # "learn it by asking": shown when nothing matches the question


def ask(site):
    lib = site.lib
    verses, index = [], {}

    from . import pages_life
    says, said = [], {}   # sayings an answer may quote, and each one's place in the list sent
    gl = {}   # glossary rows in use, by row, to their place in the list sent

    def ref(vid):
        v = lib.nodes[vid]
        if not v.get('guide_ok'):
            return None
        if vid not in index:
            index[vid] = len(verses)
            verses.append({'r': C.reference(lib, v), 's': v['sa'], 'e': v['en'], 'c': int(v['status'] in ('print-checked', 'witness-checked')),
                           't': v['status'], 'g': int(bool(v.get('group_ok'))), 'u': urls.verse(v), 'p': v['text']})
            if v['gloss']:   # the names and Sanskrit words its meaning keeps, as places in `gl`
                verses[-1]['n'] = [gl.setdefault(i, len(gl)) for i in v['gloss'][:3]]
        return index[vid]

    refs = lambda ids: [i for i in map(ref, ids) if i is not None]
    situations = []
    for s in (n for n in lib.nodes.values() if n['type'] == 'situation'):   # the graph's order
        area = lib.area_by_id[lib.theme_area[s['theme']]]
        # `l` is MAP.md's label, which the engine matches a question against; `d` is the name the site shows.
        best, also = refs(lib.out(s['id'], 'best')), refs(lib.out(s['id'], 'also'))
        if not best and also:   # the map's best line is not fit for guidance: its first fit line answers in its place, at full weight
            best, also = also[:1], also[1:]
        situations.append({'i': s['id'], 'l': s['map_label'], 'd': s['label'], 'th': s['theme'], 'life': int(lib.themes[s['theme']]['part'] == 'life'),
                           'u': urls.situation(lib, s), 'a': area['name'], 'b': best, 'o': also})
        if s['counsel']:
            situations[-1]['c'] = list(s['counsel_parts'])   # what its lines advise, then the step to take: an answer opens with it
            if s['explain']:
                situations[-1]['x'] = s['explain']           # the longer answer to what is being asked, set between the lines quoted
            # one verified saying from another tradition, quoted in the answer beside the lines
            for y in lib.out(s['id'], 'mixed'):
                if lib.nodes[y].get('verified'):
                    if y not in said:
                        said[y] = len(says)
                        says.append(pages_life.saying_for_answer(lib, y))
                    situations[-1]['y'] = said[y]
                    break
    topics = [{'i': t['id'], 'l': t['label'], 'sa': t['sa'], 'u': urls.topic(lib, t['id']), 'v': refs(lib.into(t['id'], 'teaches')),
               **({'c': list(t['counsel_parts'])} if t['counsel'] else {}), **({'x': t['explain']} if t['counsel'] and t['explain'] else {})}
              for t in (n for n in lib.nodes.values() if n['type'] == 'concept')]
    themes = {t: {'l': lib.theme_name[t], 'u': urls.theme(lib, t)} for t in sorted(lib.themes)}
    none = ref(NO_MATCH)
    data = {'lex': lib.meta['ask_lexicon'], 's': situations, 'k': topics, 'th': themes, 'v': verses, 'none': none,
            'y': says,
            'gl': [[lib.glossary[i]['word'], lib.glossary[i]['gloss']] for i in sorted(gl, key=gl.get)],
            'built': sorted(site.paths), 'status': C.STATUS, 'pig': {t['id']: t['pig'] for t in texts.TEXTS}, 'about': {'checked': 'about/how-lines-are-checked/', 'share': 'life/quoting-a-line/'}}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)


def search(site):
    """`search.json`: every verse, situation, topic, theme and verified saying, for the search page.
    A hard verse is included, since finding is not guidance, and is marked so the result can say so."""
    from . import pages_life
    from .pages_reader import hard
    lib = site.lib
    verses = [{'r': C.reference(lib, v), 'n': v['ref'], 'x': v['text'], 's': v['sa'], 'e': v['en'], 'u': urls.verse(v), 'c': int(hard(v))}
              for v in lib.verses]
    situations = [{'l': s['label'], 'u': urls.situation(lib, s), 'a': lib.area_by_id[lib.theme_area[s['theme']]]['name']}
                  for s in lib.of_type('situation')]
    topics = [{'l': t['label'], 'sa': t['sa'], 'g': t['gloss'], 'u': urls.topic(lib, t['id']), 'n': lib.topic_lines[t['id']]} for t in lib.topics]
    themes = [{'l': lib.theme_name[t], 'u': urls.theme(lib, t), 'a': lib.area_by_id[lib.theme_area[t]]['name']} for t in sorted(lib.themes)]
    sayings = [{'l': y['label'], 'm': y['meaning'], 't': y['tradition'], 'u': f'life/sayings/{slug}/'}
               for slug, group in sorted(pages_life.traditions(lib).items()) for y in group]
    # Names a reader may type before a verse number, longest first so "bhagavad gita" wins over "gita".
    names = {'Gita': ['bhagavad gita', 'bhagavadgita', 'gita', 'bg'], 'Uddhava': ['uddhava gita', 'uddhava', 'bhagavatam', 'bhagavata', 'ug'],
             'Ramayana': ['ramayana', 'ram'], 'Chanakya': ['chanakya niti', 'chanakya', 'cn'], 'Vidura': ['vidura niti', 'vidura', 'vn'],
             'Krishna Niti': ['krishna niti', 'krishna', 'kn'], 'Arthashastra': ['arthashastra', 'kautilya'],
             'Yoga Vasistha': ['yoga vasistha', 'yogavasistha', 'vasistha', 'yv']}
    alias = sorted(((name, text) for text, group in names.items() for name in group), key=lambda x: (-len(x[0]), x[0]))
    data = {'v': verses, 's': situations, 'k': topics, 'th': themes, 'y': sayings, 'alias': alias, 'built': sorted(site.paths),
            'pig': {t['id']: t['pig'] for t in texts.TEXTS}}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
