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

from . import components as C
from . import texts, urls
from .model import BuildError

NO_MATCH = 'v:Gita 4.34'   # "learn it by asking": shown when nothing matches the question


CRISIS_LINES = os.path.join('docs', 'ask', 'crisis-lines.tsv')


def crisis_lines(root):
    """The fixed comforting lines a crisis reply shows under the helplines: only rows the owner approved and a
    qualified counselor reviewed (`approved` and `reviewed` both yes), in the file's order. None ready gives [],
    and the page shows the helplines alone. A placeholder marked yes, a malformed row or more than three
    approved rows fails the build, so unwritten or unreviewed text can never ship."""
    path = os.path.join(root, CRISIS_LINES)
    if not os.path.exists(path):
        return []
    rows = [r for r in open(path, encoding='utf-8').read().split('\n') if r.strip() and not r.startswith('#')]
    if not rows or rows[0].split('\t') != ['approved', 'reviewed', 'line', 'status']:
        raise BuildError(f'{CRISIS_LINES}: the header must be approved, reviewed, line, status')
    out, approved = [], 0
    for n, row in enumerate(rows[1:], 1):
        cells = row.split('\t')
        if len(cells) != 4 or cells[0] not in ('yes', 'no') or cells[1] not in ('yes', 'no'):
            raise BuildError(f'{CRISIS_LINES}: line {n} under the header needs four columns, with yes or no under approved and reviewed')
        line = ' '.join(cells[2].split())
        if 'yes' in cells[:2] and (not line or line.upper().startswith('PLACEHOLDER')):
            raise BuildError(f'{CRISIS_LINES}: line {n} under the header is marked yes but holds no written line')
        approved += cells[0] == 'yes'
        if cells[0] == cells[1] == 'yes':
            out.append(line)
    if approved > 3:
        raise BuildError(f'{CRISIS_LINES}: {approved} lines are approved; a crisis reply shows at most three')
    return out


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
    data['id'] = build_id(data)
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)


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


def service_module(ask_json, pack_text, rules_doc, picker_doc, sanskrit):
    """`service/library.mjs`: what the answer service reads, as one plain JavaScript module, so the local
    server, the tests and the Cloudflare function all import it the same way. The crisis check is given the
    very lexicon and situation names the page's engine reads, so both read a question alike."""
    d = json.loads(ask_json)
    lex = {'lex': d['lex'], 's': [{'i': s['i'], 'l': s['l'], 'th': s['th'], 'life': s['life'], 'b': [], 'o': []} for s in d['s']],
           'k': [{'i': k['i'], 'l': k['l'], 'v': []} for k in d['k']], 'th': {}, 'v': []}
    js = lambda value: json.dumps(value, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
    check_prompt(model_text(rules_doc), model_text(picker_doc), pack_text)
    return ('// Written by tools/build_site.py from the same data as assets/data/ask.json. Do not edit; rebuild.\n'
            f'export const BUILD = {js(d["id"])};\n'
            f'export const RULES = {js(model_text(rules_doc))};\n'
            f'export const PICKER = {js(model_text(picker_doc))};\n'
            f'export const PACK = {js(pack_text)};\n'
            f'export const ASK_LEX = {js(lex)};\n'
            f'export const SANSKRIT = {js(' '.join(sanskrit))};\n')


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
    names = {'Gita': ['bhagavad gita', 'bhagavadgita', 'gita', 'bg'], 'Uddhava': ['uddhava gita', 'uddhava', 'bhagavatam', 'bhagavata', 'ug'],
             'Ramayana': ['ramayana', 'ram'], 'Chanakya': ['chanakya niti', 'chanakya', 'cn'], 'Vidura': ['vidura niti', 'vidura', 'vn'],
             'Krishna Niti': ['krishna niti', 'krishna', 'kn'], 'Arthashastra': ['arthashastra', 'kautilya'],
             'Yoga Vasistha': ['yoga vasistha', 'yogavasistha', 'vasistha', 'yv'], 'Dasbodh': ['dasbodh', 'dasbodha', 'dasabodh']}
    alias = sorted(((name, text) for text, group in names.items() for name in group), key=lambda x: (-len(x[0]), x[0]))
    data = {'v': verses, 's': situations, 'k': topics, 'th': themes, 'y': sayings, 'alias': alias, 'built': sorted(site.paths),
            'pig': {t['id']: t['pig'] for t in texts.TEXTS}}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True)
