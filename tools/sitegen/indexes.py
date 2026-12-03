"""Data files the browser loads on first use. `ask.json` holds everything the Ask engine reads: the
everyday-word lexicon, the situations with their lines, the topics with theirs, and each reachable
verse once; `answer-text.json`, fetched beside it, holds the longer answers and the next steps. Only lines fit for guidance are written, so the engine cannot offer any other.

Lists keep the graph's own order, because the engine breaks ties by the order it meets things in.

`pack` writes the same guidance content as plain text for the answer service: the model reads it and may
point at a line only by its number, which is the line's place in `ask.json`, so the page draws every quote
from checked text. `build_id` names the content, so the page and the service can tell they hold the same
numbers.
"""
import hashlib
import json
import os
import re
import unicodedata

from . import components as C
from . import texts, urls
from .model import BuildError, tsv_rows

NO_MATCH = 'v:Gita 4.34'   # "learn it by asking": shown when nothing matches the question


CRISIS_LINES = os.path.join('docs', 'ask', 'crisis-lines.tsv')
# The abuse reply's fixed lines (row 1: the emergency number 112 with 181, 14490 and 1098 in the same sentence; the
# separate 181 and 1098 rows are folded into it and findahelpline.com is left to the reply's helpline paragraph,
# Rajesh Namase, 2026-11-21), in the same format and under the same gates (Rajesh
# Namase, 2026-11-21: the router's abuse path shows only lines the owner approved and that were reviewed, by a
# counselor or the owner-accepted guideline review). Until one is ready, the service shows its one hard-coded floor,
# the emergency number.
ABUSE_LINES = os.path.join('docs', 'ask', 'abuse-lines.tsv')
# The abuse reply's comforting lines, drawn first (before the 112 line), under the same gates (Rajesh Namase,
# 2026-11-21): the answer service's abuse and danger-note events carry them, and the page draws them for an abuse
# phrasing its own crisis check finds.
ABUSE_CALM_LINES = os.path.join('docs', 'ask', 'abuse-comfort-lines.tsv')


def fixed_lines(root, rel, most, what):
    """The fixed lines a safety reply shows, from a table of approved, reviewed, line, status: only rows the owner
    approved and a qualified counselor reviewed (`approved` and `reviewed` both yes), in the file's order. None
    ready gives []. A placeholder marked yes, a malformed row or more than `most` approved rows fails the build, so
    unwritten or unreviewed text can never ship."""
    path = os.path.join(root, rel)
    if not os.path.exists(path):
        return []
    rows = [r for r in open(path, encoding='utf-8').read().split('\n') if r.strip() and not r.startswith('#')]
    if not rows or rows[0].split('\t') != ['approved', 'reviewed', 'line', 'status']:
        raise BuildError(f'{rel}: the header must be approved, reviewed, line, status')
    out, approved = [], 0
    for n, row in enumerate(rows[1:], 1):
        cells = row.split('\t')
        if len(cells) != 4 or cells[0] not in ('yes', 'no') or cells[1] not in ('yes', 'no'):
            raise BuildError(f'{rel}: line {n} under the header needs four columns, with yes or no under approved and reviewed')
        line = ' '.join(cells[2].split())
        if 'yes' in cells[:2] and (not line or line.upper().startswith('PLACEHOLDER')):
            raise BuildError(f'{rel}: line {n} under the header is marked yes but holds no written line')
        approved += cells[0] == 'yes'
        if cells[0] == cells[1] == 'yes':
            out.append(line)
    if approved > most:
        raise BuildError(f'{rel}: {approved} lines are approved; {what} shows at most {most}')
    return out


def crisis_lines(root):
    """The fixed comforting lines a crisis reply shows under the helplines (at most three); none ready gives [], and
    the page shows the helplines alone."""
    return fixed_lines(root, CRISIS_LINES, 3, 'a crisis reply')


def abuse_lines(root):
    """The fixed helplines the router's abuse reply shows (at most four); none ready gives [], and the service shows
    its floor line alone."""
    return fixed_lines(root, ABUSE_LINES, 4, 'an abuse reply')


def abuse_comfort_lines(root):
    """The fixed comforting lines an abuse reply shows first (at most three); none ready gives [], and the reply
    opens with its opening sentence instead."""
    return fixed_lines(root, ABUSE_CALM_LINES, 3, 'an abuse reply\'s comfort')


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
            if texts.lang(v['text']) != 'sa':   # the verse's language tag, written only when it is not Sanskrit
                verses[-1]['l'] = texts.lang(v['text'])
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
            # the longer answer and the next steps are in answer-text.json (see `answer_text`)
            # one verified saying from another tradition, quoted in the answer beside the lines
            for y in lib.out(s['id'], 'mixed'):
                if lib.nodes[y].get('verified'):
                    if y not in said:
                        said[y] = len(says)
                        says.append(pages_life.saying_for_answer(lib, y))
                    situations[-1]['y'] = said[y]
                    break
    topics = [{'i': t['id'], 'l': t['label'], 'sa': t['sa'], 'u': urls.topic(lib, t['id']), 'v': refs(lib.into(t['id'], 'teaches')),
               **({'c': list(t['counsel_parts'])} if t['counsel'] else {})}
              for t in (n for n in lib.nodes.values() if n['type'] == 'concept')]
    themes = {t: {'l': lib.theme_name[t], 'u': urls.theme(lib, t)} for t in sorted(lib.themes)}
    none = ref(NO_MATCH)
    data = {'lex': lib.meta['ask_lexicon'], 's': situations, 'k': topics, 'th': themes, 'v': verses, 'none': none,
            'y': says,
            'gl': [[lib.glossary[i]['word'], lib.glossary[i]['gloss']] for i in sorted(gl, key=gl.get)],
            'built': sorted(site.paths), 'status': C.STATUS, 'pig': {t['id']: t['pig'] for t in texts.TEXTS}, 'about': {'checked': 'about/how-lines-are-checked/', 'share': 'life/quoting-a-line/'}}
    calm = crisis_lines(lib.root)
    if calm:   # written only once the owner has approved lines, so the data is unchanged until then
        data['cl'] = calm
    # The device's own crisis check, on an abuse phrasing, draws the abuse reply's comforting lines and its fixed
    # lines (the 112 line first), each only once approved and reviewed.
    for key, ready in (('acl', abuse_comfort_lines(lib.root)), ('al', abuse_lines(lib.root))):
        if ready:
            data[key] = ready
    data['id'] = build_id(data)
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)


def explain_map(site):
    """{id: paragraphs}: the longer answer of every situation and topic that has one, for the answer service's GUIDE."""
    return {n['id']: list(n['explain']) for n in site.lib.nodes.values()
            if n['type'] in ('situation', 'concept') and n['counsel'] and n['explain']}


def answer_text(site):
    """`answer-text.json`: the longer answer (`x`, its paragraphs) and the two steps after today's (`n`) of every
    situation and topic that has them, by id. The page fetches it beside ask.json and adds them to the items.
    They are kept out of ask.json on purpose: the build id is a hash of ask.json's guidance content and is the
    first line of the answer service's pack, so text the engine and the model never read would otherwise change
    the pack's bytes (and void its prompt cache) whenever a longer answer or a step is edited."""
    out = {}
    for n in sorted((n for n in site.lib.nodes.values() if n['type'] in ('situation', 'concept') and n['counsel']), key=lambda n: n['id']):
        row = {**({'x': n['explain']} if n['explain'] else {}), **({'n': n['next']} if n['next'] else {})}
        if row:
            out[n['id']] = row
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'), sort_keys=True)


def build_id(data):
    """Twelve hex digits naming the guidance content alone (situations, topics, lines, sayings), so a preview
    build and a full build of the same content share one id."""
    core = json.dumps([data['s'], data['k'], data['v'], data['y']], ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    return hashlib.sha256(core.encode('utf-8')).hexdigest()[:12]


# The pack's ceiling, in characters. The model's price rises fivefold above 100,000 prompt tokens; at a
# pessimistic three characters a token this is 80,000, which leaves room for the rules and the question.
PACK_LIMIT = 240_000
# The ceiling the pack's own limit exists for: the longest prompt the service can send (the rules, the pack, the
# picker's rules, two earlier turns and the question) must stay under 100,000 tokens, counted at three
# characters a token. The variable part uses service/ask.mjs's own caps (MAX_QUESTION 600, MAX_REPLY 3000,
# MAX_TURNS 2); change both or neither. service/test/ask.test.mjs holds SERVICE_CAPS to the service's own.
PROMPT_TOKENS, CHARS_PER_TOKEN = 100_000, 3
SERVICE_CAPS = {'MAX_QUESTION': 600, 'MAX_REPLY': 3000, 'MAX_TURNS': 2}
ASKED_MAX = SERVICE_CAPS['MAX_QUESTION'] + SERVICE_CAPS['MAX_TURNS'] * (SERVICE_CAPS['MAX_QUESTION'] + SERVICE_CAPS['MAX_REPLY'])


def check_prompt(rules, picker, pack_text):
    """Raises ValueError, with every part's size, when the longest prompt passes PROMPT_TOKENS."""
    parts = {'rules': len(rules), 'pack': len(pack_text), 'picker rules': len(picker), 'question and earlier turns': ASKED_MAX}
    total, limit = sum(parts.values()), PROMPT_TOKENS * CHARS_PER_TOKEN
    if total > limit:
        sizes = ', '.join(f'{k} {v:,}' for k, v in parts.items())
        raise ValueError(f'the answer service\'s longest prompt comes to {total:,} characters ({sizes}), over {limit:,} '
                         f'({PROMPT_TOKENS:,} tokens at {CHARS_PER_TOKEN} characters a token), above which the model\'s price '
                         f'rises fivefold: shorten the rules or lower PACK_LIMIT')
    return total


def pack(ask_json):
    """The library as the answer model reads it, from the very data the page loads. Every situation and
    every line a situation cites goes in; lines that only a topic cites follow, one from each topic in turn,
    until the ceiling. Raises ValueError when the cited lines alone pass the ceiling."""
    d = json.loads(ask_json)
    one = lambda text: ' '.join(str(text).split())   # one line each: a row must never break
    cited = {i for s in d['s'] for i in s['b'] + s['o']} | ({d['none']} if d['none'] is not None else set())
    line = lambda i: f"{i} | {d['v'][i]['r']} | {one(d['v'][i]['e'])}"

    # What the model is told a saying means. An English saying's own words are its plain meaning (the English
    # proverbs table has no meaning column); a saying in another language with no meaning written is left
    # out, with its mentions, since the model would see a number and nothing else.
    said = {n: one(y['m'] or ('' if y.get('g') else y['q'])) for n, y in enumerate(d['y'])}

    def situation(s):
        row = [one(s['d']), f"{s['a']} > {d['th'][s['th']]['l']}", 'lines ' + ', '.join(map(str, s['b'] + s['o']))]
        if 'y' in s and said[s['y']]:
            row.append(f"saying s{s['y']}")
        if 'c' in s:
            row.append('our advice: ' + one(' '.join(s['c'])))
        return '- ' + ' | '.join(row)

    sayings = [f"s{n} | {one(y['w'])} | {said[n]}" for n, y in enumerate(d['y']) if said[n]]
    listed = {}   # a line's number is written once in the list of every topic that has it
    for k in d['k']:
        for i in set(k['v']):
            listed[i] = listed.get(i, 0) + 1
    cost = lambda i: len(line(i)) + 1 + listed.get(i, 0) * (len(str(i)) + 2)
    head = ['SITUATIONS: name | area > theme | its lines, best first | a saying, if one fits | the advice we wrote for it',
            'TOPICS: name | its lines', 'LINES: number | reference | meaning', 'SAYINGS FROM OTHER TRADITIONS: number | who | meaning']
    size = (len(f"BUILD {d['id']}") + 2 + sum(len(h) + 2 for h in head) + sum(len(situation(s)) + 1 for s in d['s'])
            + sum(len(r) + 1 for r in sayings) + sum(len(f"- {one(k['l'])} | lines ") + 1 for k in d['k']) + sum(map(cost, cited)))
    if size > PACK_LIMIT:
        raise ValueError(f'the answer pack is {size:,} characters before any topic line, over its ceiling of {PACK_LIMIT:,}')
    chosen, queues = set(cited), [[i for i in k['v'] if i not in cited] for k in d['k']]
    while any(queues):   # one line from each topic in turn, so no topic is left bare when the ceiling comes
        for q in queues:
            while q and q[0] in chosen:
                q.pop(0)
            if not q:
                continue
            if size + cost(q[0]) > PACK_LIMIT:
                queues = []
                break
            size += cost(q[0])
            chosen.add(q.pop(0))
    # The Sanskrit term of a topic is left out: the model is to see no Sanskrit it could copy.
    topics = [f"- {one(k['l'])} | lines " + ', '.join(str(i) for i in k['v'] if i in chosen) for k in d['k']]
    text = '\n'.join([f"BUILD {d['id']}", '', head[0], *map(situation, d['s']), '', head[1], *topics, '',
                      head[2], *(line(i) for i in sorted(chosen)), '', head[3], *sayings, ''])
    if len(text) > PACK_LIMIT:
        raise ValueError(f'the answer pack came to {len(text):,} characters, over its ceiling of {PACK_LIMIT:,}')
    return text


# The router's index, in characters: the areas, every situation's name with a one-line gist, and the topic names.
# The router model reads it whole for every question (cached), so it must stay small; it grows with the number of
# situations, never with the number of lines. Past this the build fails: the index then needs another layer
# (area first, then situation) before the library grows further.
INDEX_LIMIT = 30_000
GIST_MAX = 110   # characters of a situation's gist: the first sentence of its advice, cut on a word


def _gist(counsel):
    """The first sentence of a situation's advice, which says in "you" words what the person is living through."""
    text = ' '.join(str(counsel[0]).split()) if counsel else ''
    m = re.match(r'(.+?[.!?])(?:\s|$)', text)
    first = m.group(1) if m else text
    if len(first) > GIST_MAX:
        first = first[:GIST_MAX].rsplit(' ', 1)[0].rstrip(',;:') + '...'
    return first


def router_index(ask_json):
    """The index the router model reads (plan v2 section 5.1): the eight areas, then every situation under its area
    and theme as `- name: gist`, then the topic names. Names are copied from the same data the page loads, so a
    name the router writes back is matched against the guide data by code. Raises ValueError past INDEX_LIMIT."""
    d = json.loads(ask_json)
    one = lambda text: ' '.join(str(text).split())
    areas = list(dict.fromkeys(s['a'] for s in d['s']))
    rows = [f"BUILD {d['id']}", '', 'AREAS: ' + ', '.join(areas), '',
            'SITUATIONS, under their area and theme, as name: what the person is living through']
    head = None
    for s in d['s']:
        here = f"{s['a']} > {d['th'][s['th']]['l']}"
        if here != head:
            rows.append(f'## {here}')
            head = here
        gist = _gist(s.get('c'))
        rows.append(f"- {one(s['d'])}" + (f': {gist}' if gist else ''))
    rows += ['', 'TOPICS: ' + '; '.join(one(k['l']) for k in d['k']), '']
    text = '\n'.join(rows)
    if len(text) > INDEX_LIMIT:
        raise ValueError(f'the router index came to {len(text):,} characters, over its ceiling of {INDEX_LIMIT:,}: '
                         'give the router a second layer (area first) before adding more situations')
    return text


def guide_data(ask_json, explain=None, frames=None):
    """Everything the answer service's evidence step reads, with no ceiling on size: every situation (name, area,
    theme, lines best first, saying, advice), every topic (name, all its lines, advice), every line fit for guidance
    (reference, meaning, and a caution word when its text rests on one source or its reading is doubtful) and every
    saying with a meaning. Line numbers are places in ask.json, as in the pack, so a mark means the same line in
    both. No Sanskrit: the model is to see none it could copy. EXPLAIN is {id: paragraphs} from docs/explain.tsv: a
    situation or topic that has the longer answer carries it as `x`, so the writer can tell why the lines hold (it is
    kept out of ask.json, so the build id does not move when it is edited). FRAMES is {id: frame} from
    docs/ask/frames.tsv (`read_frames`), carried as `f` only when the table has a row, so an empty table leaves the
    module as it was; like EXPLAIN it stays out of ask.json."""
    d = json.loads(ask_json)
    one = lambda text: ' '.join(str(text).split())
    caution = {'single-source': 'one source only', 'doubtful': 'reading doubtful'}
    said = [one(y['m'] or ('' if y.get('g') else y['q'])) for y in d['y']]
    lines = [{'r': v['r'], 'e': one(v['e']), **({'w': caution[v['t']]} if v['t'] in caution else {})} for v in d['v']]
    situations = [{'i': s['i'], 'n': one(s['d']), 'a': s['a'], 't': d['th'][s['th']]['l'], 'l': s['b'] + s['o'],
                   **({'y': s['y']} if 'y' in s and said[s['y']] else {}), **({'c': one(' '.join(s['c']))} if 'c' in s else {}),
                   **({'x': one(' '.join(explain[s['i']]))} if explain and explain.get(s['i']) else {})}
                  for s in d['s']]
    topics = [{'i': k['i'], 'n': one(k['l']), 'l': k['v'], **({'c': one(' '.join(k['c']))} if 'c' in k else {}),
               **({'x': one(' '.join(explain[k['i']]))} if explain and explain.get(k['i']) else {})} for k in d['k']]
    sayings = [{'w': one(y['w']), 'm': said[n]} if said[n] else None for n, y in enumerate(d['y'])]
    return {'s': situations, 'k': topics, 'v': lines, 'y': sayings, 'none': d['none'], **({'f': frames} if frames else {})}


# Answer frames (plan step 3, approved by Rajesh Namase, 2026-12-03): our own outline of a good answer to a big
# question, each point tied to stored lines, which the writer follows in its own words. A table of its own, because
# tsv_rows allows no optional column: five more columns on docs/explain.tsv would touch every one of its rows.
FRAMES = os.path.join('docs', 'ask', 'frames.tsv')
FRAME_HEADER = ['id', 'on', 'reframe', 'sides', 'points', 'example']
FRAME_SPLIT = ' ¶ '
FRAME_DASH = re.compile('[\u2013\u2014\u2015]')   # en dash, em dash, horizontal bar: the site's prose uses none
FRAME_DEVA = re.compile('[\u0900-\u097F]')         # the writer is to see no Sanskrit it could copy
FRAME_POINT = re.compile(r'(.*?)\s*\[([^\[\]]*)\]')   # a point's words, then its references in one pair of brackets
_CI = []


def _citations():
    """tools/check_index.py, loaded once: the repo's own reading of a citation (its text names, the key a heading is
    stored under, and which block covers a verse split across blocks), so a frame cites a line as MAP.md does."""
    if not _CI:
        import importlib.util
        spec = importlib.util.spec_from_file_location('check_index', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'check_index.py'))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _CI.append(mod)
    return _CI[0]


def frame_line(lib, numbers, cite):
    """The ask.json line number of one frame reference, written as MAP.md writes a citation without its tag and quote
    ("Gita 8.5", "Isha Upanishad 1", "Krishna Niti 11.25.41abcd"), or an error message. The block headed by the
    reference wins; else the one block that covers it (as tools/build_graph.py resolves a citation without a quote).
    NUMBERS is {verse url: line number} from ask.json, which holds only lines fit for guidance."""
    CI = _citations()
    name = next((n for n in sorted(CI.NAMES, key=lambda n: (-len(n), n)) if cite.startswith(n + ' ')), None)
    if name is None:
        return None, f'{cite!r} names no text the library holds (write it as MAP.md does, such as Gita 8.5)'
    text = CI.NAMES[name]
    key = CI.lookup_ref(name, cite[len(name) + 1:].strip())
    vid = f'v:{key}' if text in texts.HEADED else f'v:{text} {key}'   # tools/build_graph.py verse_id
    node = lib.nodes.get(vid)
    if node is None or node['type'] != 'verse':
        covering = [n for n in lib.nodes.values() if n['type'] == 'verse' and n['text'] == text and CI.covers(n['ref'], key)]
        if len(covering) > 1:
            return None, f'{cite} is split across blocks ({", ".join(n["label"] for n in covering)}); cite the block'
        node = covering[0] if covering else None
    if node is None:
        return None, f'{cite} is no verse the library holds'
    n = numbers.get(urls.verse(node))
    if n is None:
        return None, f'{cite} is not a line in the guidance data (ask.json holds only lines fit for guidance that a situation or topic cites)'
    return n, ''


def read_frames(path, lib, ask_json):
    """docs/ask/frames.tsv as {id: frame} for GUIDE: `on` (only true reaches visitors), `r` the reframe, `s` the
    sides, `p` the points as {t: words, l: line numbers}, `e` the example, empty ones left out. Line numbers are
    places in ask.json, as a situation's `l` are. A wrong header or column count, an `on` other than yes or no, an
    unknown, adviceless or repeated id, fewer than two or more than three points, a point with no reference or more
    than three, a reference that is not a guidance line, a single side, or a dash or Devanagari in any field fails
    the build, naming the row. An empty table gives {}."""
    d = json.loads(ask_json)
    advised = {s['i'] for s in d['s'] if 'c' in s} | {k['i'] for k in d['k'] if 'c' in k}
    numbers = {v['u']: n for n, v in enumerate(d['v'])}
    name = os.path.basename(path)
    out = {}
    for n, cells in tsv_rows(path, FRAME_HEADER):
        fid, on, reframe, sides, points, example = (' '.join(c.split()) for c in cells)

        def fail(msg):
            raise BuildError(f'{name} line {n}: {fid or "(no id)"}: {msg}')
        if on not in ('yes', 'no'):
            fail(f'on must be yes or no, not {on!r}')
        if fid not in advised:
            fail('not a situation or topic id that has advice in the guidance data')
        if fid in out:
            fail('listed twice')
        for col, text in zip(FRAME_HEADER[2:], (reframe, sides, points, example)):
            if FRAME_DASH.search(text):
                fail(f'{col} holds a dash glyph; use a comma, a colon or a full stop')
            if FRAME_DEVA.search(text):
                fail(f'{col} holds Devanagari; a frame is written in English')
        side_list = [s.strip() for s in sides.split(FRAME_SPLIT)] if sides else []
        if len(side_list) == 1 or not all(side_list):
            fail('sides is empty or two or more entries joined by " ¶ "')
        point_list = [p.strip() for p in points.split(FRAME_SPLIT)] if points else []
        if not 2 <= len(point_list) <= 3:
            fail(f'{len(point_list)} point(s); a frame has two or three, joined by " ¶ "')
        parsed = []
        for i, point in enumerate(point_list, 1):
            m = FRAME_POINT.fullmatch(point)
            if not m or not m.group(1) or '[' in m.group(1) or ']' in m.group(1):
                fail(f'point {i} needs its words, then its references in square brackets at its end: {point!r}')
            cites = [c.strip() for c in m.group(2).split(';')]
            if not 1 <= len(cites) <= 3 or not all(cites):
                fail(f'point {i} has {len([c for c in cites if c])} reference(s); a point has one to three, joined by ";"')
            lines = []
            for cite in cites:
                num, why = frame_line(lib, numbers, cite)
                if why:
                    fail(f'point {i}: {why}')
                if num in lines:
                    fail(f'point {i} cites {cite} twice')
                lines.append(num)
            parsed.append({'t': m.group(1), 'l': lines})
        out[fid] = {'on': on == 'yes', 'p': parsed, **({'r': reframe} if reframe else {}), **({'s': side_list} if side_list else {}),
                    **({'e': example} if example else {})}
    return out


def frames(site, ask_json):
    """The build's frames: docs/ask/frames.tsv read against this build's library and ask.json (`read_frames`)."""
    return read_frames(os.path.join(site.lib.root, FRAMES), site.lib, ask_json)


POLICY_NOTES = os.path.join('docs', 'ask', 'policy-notes.tsv')
POLICY_KEYS = {'policy': ('crisis', 'abuse', 'health', 'legal', 'money', 'ordinary'), 'intent': ('practical', 'emotional', 'spiritual', 'factual')}


def policy_notes(text):
    """docs/ask/policy-notes.tsv as {kind: {name: note}}: the one-line notes the writer reads in router mode for
    the answer's policy class and the router's intent. Every class and intent the service can send must have its
    row, so a missing one fails the build instead of reaching the writer as nothing."""
    rows = [r for r in text.split('\n') if r.strip() and not r.startswith('#')]
    if not rows or rows[0].split('\t') != ['kind', 'name', 'note']:
        raise ValueError(f'{POLICY_NOTES}: the header must be kind, name, note')
    out = {k: {} for k in POLICY_KEYS}
    for n, row in enumerate(rows[1:], 1):
        cells = row.split('\t')
        if len(cells) != 3 or cells[0] not in POLICY_KEYS or cells[1] not in POLICY_KEYS[cells[0]] or not cells[2].strip():
            raise ValueError(f'{POLICY_NOTES}: line {n} under the header needs kind (policy or intent), a known name and a note')
        out[cells[0]][cells[1]] = ' '.join(cells[2].split())
    missing = [f'{k} {n}' for k, names in POLICY_KEYS.items() for n in names if n not in out[k]]
    if missing:
        raise ValueError(f'{POLICY_NOTES}: no note for ' + ', '.join(missing))
    return out


def model_text(doc):
    """What a rules file gives the model: everything below its first `---` line, as written."""
    head, sep, body = doc.partition('\n---\n')
    if not sep:
        raise ValueError('a rules file for the answer service has no --- line above the text the model reads')
    return body.strip() + '\n'


# Devanagari to plain Roman letters, the way the texts are commonly typed without marks (sh for both
# sibilants, ch for the aspirated c). Written as code points: the table is the script's alphabet, not text.
_VOWELS = {0x0905: 'a', 0x0906: 'a', 0x0907: 'i', 0x0908: 'i', 0x0909: 'u', 0x090A: 'u', 0x090B: 'ri', 0x0960: 'ri',
           0x090C: 'li', 0x0961: 'li', 0x090F: 'e', 0x0910: 'ai', 0x0913: 'o', 0x0914: 'au'}
_SIGNS = {0x093E: 'a', 0x093F: 'i', 0x0940: 'i', 0x0941: 'u', 0x0942: 'u', 0x0943: 'ri', 0x0944: 'ri', 0x0962: 'li',
          0x0963: 'li', 0x0947: 'e', 0x0948: 'ai', 0x094B: 'o', 0x094C: 'au'}
_CONSONANTS = dict(zip(range(0x0915, 0x093A), ['k', 'kh', 'g', 'gh', 'n', 'c', 'ch', 'j', 'jh', 'n', 't', 'th', 'd', 'dh', 'n',
                                              't', 'th', 'd', 'dh', 'n', 'n', 'p', 'ph', 'b', 'bh', 'm', 'y', 'r', 'r', 'l',
                                              'l', 'l', 'v', 'sh', 'sh', 's', 'h']))
_MARKS = {0x0901: 'm', 0x0902: 'm', 0x0903: 'h'}   # candrabindu, anusvara, visarga


def plain_roman(sa):
    out, bare = [], False   # `bare`: the last letter is a consonant still holding its inherent a
    for ch in sa:
        c = ord(ch)
        if c in _CONSONANTS:
            out += [_CONSONANTS[c], 'a']
            bare = True
            continue
        if c in _SIGNS and bare:
            out[-1] = _SIGNS[c]
        elif c == 0x094D and bare:   # virama: the consonant stands without a vowel
            out.pop()
        elif c in _VOWELS:
            out.append(_VOWELS[c])
        elif c in _MARKS:
            out.append(_MARKS[c])
        elif c != 0x093C:            # nukta changes nothing here; anything else ends a word
            out.append(' ')
        bare = False
    return ''.join(out)


def fold_roman(word):
    """One spelling for the many ways a Sanskrit word is typed in plain letters. service/ask.mjs (foldRoman)
    folds the same way, step for step; change both or neither."""
    w = re.sub(r'[^a-z]', '', word.lower())
    for a, b in (('chh', 'ch'), ('ch', 'c'), ('sh', 's'), ('ri', 'r'), ('w', 'v'), ('ee', 'i'), ('oo', 'u')):
        w = w.replace(a, b)
    return re.sub(r'(.)\1+', r'\1', w)


def sanskrit_words(lib):
    """Every word of five letters or more in the library's Sanskrit, typed plainly and folded: the service
    drops a line written in these words (a verse typed in Roman letters without its marks)."""
    return sorted({f for v in lib.verses for w in plain_roman(v['sa']).split() if len(f := fold_roman(w)) >= 5})


# The library's verses in Devanagari, as runs of two and three words and long words alone, held in a Bloom filter: a reply in Hindi or
# Marathi may use Devanagari, but a line that repeats such a run is a verse typed out and is dropped (service/ask.mjs,
# verseLike). The service hashes the same way, step for step; change both or neither.
DEVA_WORD = re.compile(r'[\u0900-\u0963\u0970-\u097F]+')
DEVA_FALSE_RATE = 0.001


def _fnv(s):
    h = 0x811c9dc5
    for b in s.encode('utf-8'):
        h = ((h ^ b) * 0x01000193) & 0xffffffff
    return h


DEVA_LONG = 7   # letters and signs in a word long enough to count alone (Sanskrit joins words into long compounds)


def deva_runs(text):
    """The two- and three-word runs of a text's Devanagari words, each tagged with its length, and its long words
    alone (tag 1)."""
    w = DEVA_WORD.findall(unicodedata.normalize('NFC', text))
    runs = {f'{n}|' + ' '.join(w[i:i + n]) for n in (2, 3) for i in range(len(w) - n + 1)}
    return runs | {'1|' + x for x in w if len(x) >= DEVA_LONG}


def deva_filter(lib):
    """{m, k, bits}: a Bloom filter (bits as base64) over every verse's Devanagari runs."""
    import base64
    import math
    runs = set()
    for v in lib.verses:
        runs |= deva_runs(v['sa'])
    n = max(len(runs), 1)
    m = int(math.ceil(-n * math.log(DEVA_FALSE_RATE) / (math.log(2) ** 2) / 8)) * 8
    k = max(1, round(m / n * math.log(2)))
    bits = bytearray(m // 8)
    for r in sorted(runs):
        h1, h2 = _fnv(r), _fnv(r + '#') | 1
        for i in range(k):
            j = (h1 + i * h2) % m
            bits[j >> 3] |= 1 << (j & 7)
    return {'m': m, 'k': k, 'bits': base64.b64encode(bytes(bits)).decode('ascii')}


def service_module(ask_json, pack_text, rules_doc, picker_doc, sanskrit, router_doc='', policy_tsv='', calm=(), abuse=(), abuse_calm=(), deva=None, explain=None, frames=None):
    """`service/library.mjs`: what the answer service reads, as one plain JavaScript module, so the local
    server, the tests and the Cloudflare function all import it the same way. The crisis check is given the
    very lexicon and situation names the page's engine reads, so both read a question alike.

    `pack_text` is None when the library has outgrown the pack's ceiling: the module then carries a pack of its
    build line alone, the service refuses the two modes that read the pack, and router mode, which reads INDEX and
    GUIDE instead, is unaffected. CALM is the crisis reply's comforting lines, ABUSE the abuse reply's fixed lines and
    ABUSE_CALM its comforting lines, each approved and reviewed (`crisis_lines`, `abuse_lines`, `abuse_comfort_lines`).
    EXPLAIN is {id: paragraphs}, the longer answers (`explain_map`), and FRAMES {id: frame}, the answer frames
    (`frames`), both carried into GUIDE."""
    d = json.loads(ask_json)
    lex = {'lex': d['lex'], 's': [{'i': s['i'], 'l': s['l'], 'th': s['th'], 'life': s['life'], 'b': [], 'o': []} for s in d['s']],
           'k': [{'i': k['i'], 'l': k['l'], 'v': []} for k in d['k']], 'th': {}, 'v': []}
    js = lambda value: json.dumps(value, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    if pack_text is not None:
        check_prompt(model_text(rules_doc), model_text(picker_doc), pack_text)
    else:
        pack_text = f"BUILD {d['id']}\n"
    return ('// Written by tools/build_site.py from the same data as assets/data/ask.json. Do not edit; rebuild.\n'
            f'export const BUILD = {js(d["id"])};\n'
            f'export const RULES = {js(model_text(rules_doc))};\n'
            f'export const PICKER = {js(model_text(picker_doc))};\n'
            f'export const PACK = {js(pack_text)};\n'
            f'export const ASK_LEX = {js(lex)};\n'
            f'export const SANSKRIT = {js(' '.join(sanskrit))};\n'
            f'export const ROUTER = {js(model_text(router_doc) if router_doc else "")};\n'
            f'export const INDEX = {js(router_index(ask_json))};\n'
            f'export const GUIDE = {js(guide_data(ask_json, explain, frames))};\n'
            f'export const POLICY = {js(policy_notes(policy_tsv) if policy_tsv else {})};\n'
            f'export const CALM = {js(list(calm))};\n'
            f'export const ABUSE = {js(list(abuse))};\n'
            f'export const ABUSE_CALM = {js(list(abuse_calm))};\n'
            f'export const DEVA = {js(deva or {})};\n')


def search(site):
    """`search.json`: every verse, situation, topic, theme and verified saying, for the search page.
    A hard verse is included, since finding is not guidance, and is marked so the result can say so."""
    from . import pages_life
    from .pages_reader import hard
    lib = site.lib
    verses = [{'r': C.reference(lib, v), 'n': v['ref'], 'x': v['text'], 's': v['sa'], 'e': v['en'], 'u': urls.verse(v), 'c': int(hard(v)),
               **({'l': texts.lang(v['text'])} if texts.lang(v['text']) != 'sa' else {})}   # a language tag only when it is not Sanskrit
              for v in lib.verses]
    situations = [{'l': s['label'], 'u': urls.situation(lib, s), 'a': lib.area_by_id[lib.theme_area[s['theme']]]['name']}
                  for s in lib.of_type('situation')]
    topics = [{'l': t['label'], 'sa': t['sa'], 'g': t['gloss'], 'u': urls.topic(lib, t['id']), 'n': lib.topic_lines[t['id']]} for t in lib.topics]
    themes = [{'l': lib.theme_name[t], 'u': urls.theme(lib, t), 'a': lib.area_by_id[lib.theme_area[t]]['name']} for t in sorted(lib.themes)]
    sayings = [{'l': y['label'], 'm': y['meaning'], 't': y['tradition'], 'u': f'life/sayings/{slug}/'}
               for slug, group in sorted(pages_life.traditions(lib).items()) for y in group]
    # Names a reader may type before a verse number, longest first so "bhagavad gita" wins over "gita".
    names = {t['id']: texts.ALIASES[t['id']] for t in texts.TEXTS}   # from the registry (docs/texts.json)
    alias = sorted(((name, text) for text, group in names.items() for name in group), key=lambda x: (-len(x[0]), x[0]))
    data = {'v': verses, 's': situations, 'k': topics, 'th': themes, 'y': sayings, 'alias': alias, 'built': sorted(site.paths),
            'pig': {t['id']: t['pig'] for t in texts.TEXTS},
            'label': {t['id']: texts.IN_SENTENCE[t['id']] for t in texts.TEXTS},   # how a sentence names each text
            'own': {tid: c for tid, c in texts.OWN_CHAPTERS.items() if tid in texts.shown()}}   # Vidura 1.5 is Mahabharata 5.33.5
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
