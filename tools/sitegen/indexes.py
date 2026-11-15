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

    def ref(vid):
        v = lib.nodes[vid]
        if not v.get('guide_ok'):
            return None
        if vid not in index:
            index[vid] = len(verses)
            verses.append({'r': C.reference(lib, v), 's': v['sa'], 'e': v['en'], 'c': int(v['status'] in ('print-checked', 'witness-checked')),
                           't': v['status'], 'g': int(bool(v.get('group_ok'))), 'u': urls.verse(v), 'p': v['text']})
        return index[vid]

    refs = lambda ids: [i for i in map(ref, ids) if i is not None]
    situations = []
    for s in (n for n in lib.nodes.values() if n['type'] == 'situation'):   # the graph's order
        area = lib.area_by_id[lib.theme_area[s['theme']]]
        situations.append({'i': s['id'], 'l': s['label'], 'th': s['theme'], 'life': int(lib.themes[s['theme']]['part'] == 'life'),
                           'u': urls.situation(lib, s), 'a': area['name'], 'b': refs(lib.out(s['id'], 'best')), 'o': refs(lib.out(s['id'], 'also'))})
    topics = [{'i': t['id'], 'l': t['label'], 'sa': t['sa'], 'u': urls.topic(lib, t['id']), 'v': refs(lib.into(t['id'], 'teaches'))}
              for t in (n for n in lib.nodes.values() if n['type'] == 'concept')]
    themes = {t: {'l': lib.theme_name[t], 'u': urls.theme(lib, t)} for t in sorted(lib.themes)}
    data = {'lex': lib.meta['ask_lexicon'], 's': situations, 'k': topics, 'th': themes, 'v': verses, 'none': ref(NO_MATCH),
            'built': sorted(site.paths), 'status': C.STATUS, 'pig': {t['id']: t['pig'] for t in texts.TEXTS}, 'about': {'checked': 'about/how-lines-are-checked/', 'share': 'life/quoting-a-line/'}}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
