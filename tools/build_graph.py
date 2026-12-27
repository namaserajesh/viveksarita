#!/usr/bin/env python3
"""Build the Wisdom Library graph (docs/graph.json), its diagrams page (docs/README.md) and the
chapter data the site's reader uses (docs/chapters.json).

Every node and edge is read from our own Markdown files; nothing is guessed. Each edge
carries a basis, after the VedAnvaya write-up's epistemic layers (2026-11-15; Rajesh
Namase, 2026-11-15: "Phase 1 + Phase 2"):

  text       the files' own structure: a verse belongs to a text
  derived    computed by a fixed rule anyone can rerun: the same Sanskrit line in two places
  editorial  our curated choices: MAP.md rows, feelings, chains, arcs, index entries
  reviewed   concept tags that passed the propose, attack and adjudicate review (docs/concepts/)

No language model writes an edge here. Concept tags reach the graph only from
docs/concepts/tags.tsv rows whose verdict is "accepted".

Usage: python3 tools/build_graph.py           write the three files
       python3 tools/build_graph.py --check   exit 1 if any of them is out of date
"""
import difflib, glob, hashlib, json, os, random, re, sys, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location('check_index', os.path.join(ROOT, 'tools', 'check_index.py'))
CI = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(CI)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from sitegen.tsv import BuildError, tsv_rows  # noqa: E402
from sitegen import prints  # noqa: E402

TEXT_NAMES = {t['id']: t['name'] for t in CI.RECORDS}  # display names, from docs/texts.json; Vedic verses all belong to one node
HEADED = {t['id'] for t in CI.RECORDS if t.get('parts')}  # texts whose verses are keyed by their full heading
SAYING_LINE = ('Reference', 'Proverb', 'कहावत', 'म्हण', 'Line', 'His line (as published)')
SAYING_MEANING = ('Meaning', 'Literal meaning')
SAYING_FITS = ('Fits', 'Situation', 'Use', 'Sarcastic use in the group')
SAYING_SKIP = ('README.md', 'misattributed.md')
MIN_LINE = 16        # shortest normalized half-line compared for parallels (characters)
REFRAIN = 6          # a line in more verses than this is a refrain: no pairwise edges
NEAR = 0.6           # 4-gram Jaccard threshold: every pair at 0.6 or above was a true variant on
                     # 2026-11-15, and no random pair reached 0.5
CONTROL_PAIRS = 200000
ERRORS = []
# A flagged verse gets idea edges only when its whole flag is one of these reasons, which concern who may
# hear the line (a mixed group, a named person), not what it says (Rajesh Namase, 2026-11-15: life guidance is the main aim).
# Every other flag (caste, gender, birth, threats, insults, accusations, and Check lines barring Index A)
# keeps the verse out of the ideas, so such lines are never offered as guidance.
KEEP_TAGS = re.compile(r'religion-specific\.|devotional[^;]*|private counsel only(?:\.|: aimed at [^;]*'
                       r'|\s*\((?:aimed at|in a dispute)[^;)]*\)\.?)', re.I)


# A verse's explicit guide line (added 2026-11-21, plan v2: curated promotion kept apart from status and caution).
GUIDE_WORDS = {'yes': True, 'no': False}
LAYER = {t['id']: t['layer'] for t in CI.RECORDS}
# A verse's source edition (added 2026-11-21): its own "Edition: <id>" line, else its text's first edition. An id must
# be in docs/editions.json and in its text's list, so the Sources page names every edition a verse rests on.
EDITIONS = CI.REGISTRY.editions()
TEXT_EDITIONS = {t['id']: [e for e in t['editions'] if e in EDITIONS] for t in CI.RECORDS}


def guide_eligible(v):
    """May this verse be offered as guidance? A caution decides first: a verse whose flag is not one of the
    KEEP_TAGS reasons (caste, gender, birth, threats, insults, accusations, a Check line barring Index A) is never
    guidance, and a "Guide: yes" on it is an error. Otherwise an explicit "Guide: no" or "Guide: yes" line wins;
    without one, a text in the guide layer offers the verse and a text in the reading layer does not."""
    cautioned = v['flag'] and not KEEP_TAGS.fullmatch(v.get('why', '').strip())
    if cautioned:
        if v.get('guide_set') is True:
            fail(f"{v['file']}:{v['line']}: \"Guide: yes\" on {v['label']}, whose caution keeps it out of guidance; settle the caution first")
        return False
    if 'guide_set' in v:
        return v['guide_set']
    return LAYER[v['text']] == 'guide'


def rel(p):
    return os.path.relpath(p, ROOT)


def fail(msg):
    ERRORS.append(msg)


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:60]


def cells(row):
    return [c.strip() for c in row.strip().strip('|').split('|')]


def is_sep(row):
    return set(row.strip()) <= set('|-: ')


# ---------------------------------------------------------------- verses

def group_of(text):
    return CI.NAMES.get(text, text)


def verse_blocks():
    """Yield one dict per verse block in every chapter file."""
    folders = {}
    for name, folder in CI.TEXTS.items():
        folders.setdefault(folder, group_of(name))
    for folder, group in sorted(folders.items()):
        for p in sorted(glob.glob(os.path.join(ROOT, folder, '*.md'))):
            if p.endswith('README.md'):
                continue
            cur = None
            for n, raw in enumerate(open(p, encoding='utf-8'), 1):
                line = raw.rstrip()
                if line.startswith('## '):
                    if cur:
                        yield cur
                    head = line[3:].strip()
                    cur = {'group': group, 'key': CI.key(head), 'head': head, 'file': rel(p), 'line': n,
                           'sa': [], 'en': '', 'status': None, 'flag': False, 'why': '', 'guide': None, 'edition': None}
                elif cur is None or line.startswith('#'):
                    continue
                elif line.startswith('EN'):
                    cur['en'] = line.split(':', 1)[1].strip() if ':' in line else line
                elif line.startswith('Status:'):
                    cur['status'] = line[len('Status:'):].strip()
                elif line.startswith('Edition:'):
                    if cur['edition'] is not None:
                        fail(f'{rel(p)}:{n}: a verse takes at most one "Edition:" line')
                    cur['edition'] = line[len('Edition:'):].strip()
                elif line.startswith('Guide:'):
                    word = line[len('Guide:'):].strip()
                    if word not in GUIDE_WORDS or cur['guide'] is not None:
                        fail(f'{rel(p)}:{n}: a verse takes at most one guide line, "Guide: yes" or "Guide: no"')
                    cur['guide'] = GUIDE_WORDS.get(word)
                elif line.startswith('**Do not use in groups') or (
                        line.startswith('Check:') and re.search(r'never (use )?(for|in) Index A', line)):
                    cur['flag'] = True
                    if line.startswith('**Do not use in groups'):
                        cur['why'] = re.sub(r'^\*\*Do not use in groups:?\*\*:?\s*', '', line).strip()
                elif line.startswith(('Check:', '*', '**')) or not line.strip():
                    continue
                elif re.search(r'[ऀ-ॿ]', line) and not re.search(r'[A-Za-z]{3,}', re.sub(r'॥[^॥]*॥', '', line)):
                    cur['sa'].append(line.strip())
            if cur:
                yield cur


# ---------------------------------------------------------------- chapters (for the site's reader)

def chapter_files():
    folders = {}
    for name, folder in CI.TEXTS.items():
        folders.setdefault(folder, group_of(name))
    for folder, group in sorted(folders.items()):
        for p in sorted(glob.glob(os.path.join(ROOT, folder, '*.md'))):
            if not p.endswith('README.md'):
                yield p, group


def build_chapters():
    """What a chapter page needs beyond its verses, which `verse_blocks()` leaves out on purpose: the
    file's title, the paragraphs before the first verse, section headings, and per verse the speaker
    line, the check note and any note on quoting part of it. Keyed by file, then by the line number of
    the verse heading (the same `line` a verse node carries). Text is copied as written; a verse whose Check line
    names an Internet Archive print and its leaf also gets `print_url`, that leaf's address."""
    found = prints.Prints(ROOT)
    prints.self_test(ROOT)
    out = {}
    for p, group in chapter_files():
        ch = {'text': group, 'title': '', 'intro': [], 'sections': [], 'verses': {}}
        cur, para = None, []
        for n, raw in enumerate(open(p, encoding='utf-8'), 1):
            line = raw.rstrip()
            if line.startswith('## '):
                if para:
                    ch['intro'].append(' '.join(para)); para = []
                cur = ch['verses'].setdefault(str(n), {})
            elif line.startswith('### '):
                ch['sections'].append({'line': n, 'title': line[4:].strip()})
            elif line.startswith('# '):
                ch['title'] = line[2:].strip()
            elif cur is None:
                if line.strip():
                    para.append(line.strip())
                elif para:
                    ch['intro'].append(' '.join(para)); para = []
            elif line.startswith('Check:'):
                cur['check'] = line[len('Check:'):].strip()
                url = found.url(rel(p), cur['check'])   # the leaf of the print it names, when certain (sitegen/prints.py)
                if url:
                    cur['print_url'] = url
            elif line.startswith('**Groups:'):
                cur['part'] = line.replace('**', '').strip()
            elif line.startswith('*') and not line.startswith('**'):
                cur['speaker'] = line.strip().strip('*').strip()
        if para:
            ch['intro'].append(' '.join(para))
        ch['verses'] = {k: v for k, v in ch['verses'].items() if v}
        out[rel(p)] = ch
    return json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n'


def verse_id(group, key):
    return f'v:{key}' if group in HEADED else f'v:{group} {key}'


def build_verses(nodes):
    """Verse nodes keyed by id; plus a per-text map from heading key to id."""
    by_text = {}
    for b in verse_blocks():
        if b['status'] is None:
            continue  # not a verse block (an episode note)
        vid = verse_id(b['group'], b['key'])
        label = b['key'] if b['group'] in HEADED else f"{b['group']} {b['key']}"
        nodes[vid] = {'id': vid, 'type': 'verse', 'label': label, 'text': b['group'], 'ref': b['key'],
                      'file': b['file'], 'line': b['line'], 'sa': '\n'.join(re.sub(r'\s*॥[^॥]*॥\s*$', '॥', s) for s in b['sa']),
                      'en': b['en'], 'status': b['status'], 'flag': b['flag'], **({'why': b['why']} if b['why'] else {}),
                      **({'guide_set': b['guide']} if b['guide'] is not None else {}),
                      **({'edition': b['edition']} if b['edition'] is not None else {})}
        if b['edition'] is not None and b['edition'] not in TEXT_EDITIONS[b['group']]:
            fail(f"{b['file']}:{b['line']}: Edition: {b['edition']} is not one of {b['group']}'s editions in docs/texts.json "
                 f"({', '.join(TEXT_EDITIONS[b['group']])}); add the edition to docs/editions.json and to the text's record")
        by_text.setdefault(b['group'], {})[b['key']] = vid
    return by_text


def holds(nodes, vid, quote):
    """How well a verse block holds a quote: 2 = a fragment occurs exactly, 1 = only as a sandhi or
    spelling form (similarity 0.85 or more, check_index's rule), 0 = not at all."""
    body = CI.norm(nodes[vid]['sa'])
    frags = [f for f in (CI.norm(x) for x in re.split(r'\.\.\.|…|/|।|॥', quote)) if len(f) >= 4]
    if any(f in body for f in frags):
        return 2
    for f in frags:
        if max((difflib.SequenceMatcher(None, f, body[i:i + len(f)]).ratio() for i in range(max(1, len(body) - len(f) + 1))), default=0) >= 0.85:
            return 1
    return 0


def resolve(by_text, nodes, text, ref, quote=None, where=''):
    """Verse ids for a citation. Candidates are the block headed by the reference and every block whose
    heading covers it (5.93.47cd+48ab covers 5.93.48). With a quote, only the candidates that hold it are
    returned, all of them when the quote spans two blocks; none holding it is an error. Without a quote,
    the exact block, else every covering block."""
    return resolve_key(by_text, nodes, group_of(text), CI.lookup_ref(text, ref), quote, where or f'{text} {ref}')


def resolve_key(by_text, nodes, group, key, quote=None, where=''):
    table = by_text.get(group, {})
    cands = ([table[key]] if key in table else []) + [v for k, v in sorted(table.items()) if k != key and CI.covers(k, key)]
    if not cands:
        fail(f'{where}: {key} has no verse block'); return []
    if quote is None:
        if key in table or len(cands) == 1:
            return cands[:1]
        head, verse = key.rsplit('.', 1)
        def first_half(k):  # does block k hold the verse's opening half? ('8.49.50ab', '5.93.47cd+48ab')
            return k.startswith(head + '.') and any(re.fullmatch(re.escape(verse) + r'(?:a[a-z]*)?', part)
                                                    for part in k[len(head) + 1:].split('+'))
        starts = [v for k, v in sorted(table.items()) if k != key and CI.covers(k, key) and first_half(k)]
        if len(starts) == 1:
            return starts  # the block holding the verse's first half: 8.49.50ab, not 8.49.49cd+50cd
        fail(f'{where}: {key} is split across blocks {[nodes[v]["label"] for v in cands]}; cite the block (e.g. {key}ab)'); return []
    score = {v: holds(nodes, v, quote) for v in cands}
    best = max(score.values())
    if best == 0:
        fail(f'{where}: {key}: no block holds the quoted line'); return []
    return [v for v in cands if score[v] == best]


def apply_indexes(nodes, by_text):
    """Mark each verse listed in a README's Index A or B, with the row's situation as its note."""
    for name, folder in sorted(set((group_of(n), f) for n, f in CI.TEXTS.items())):
        readme = os.path.join(ROOT, folder, 'README.md')
        section = None
        for n, line in enumerate(open(readme, encoding='utf-8'), 1):
            if line.startswith('## '):
                h = line.lower()
                section = 'A' if ('index a' in h or 'debate index' in h) else 'B' if 'index b' in h else None
                continue
            if not section or not line.startswith('|') or is_sep(line):
                continue
            row = cells(line)
            # A text numbered by verse alone (the Niti and Vairagya Shatakas) is cited by a bare bold number, as in check_index.py.
            refs = (re.findall(r'\*\*(\d+(?:\.\d+){1,3})\*\*', line) or [r for r in re.findall(r'\*\*(\d+)\*\*', line) if r in by_text.get(name, {})]
                    or [c for c in row if c in by_text.get(name, {}) and not c[:1].isdigit()])
            quote = next((c for c in row if re.search(r'[ऀ-ॿ]{4,}', c)), None)
            if not refs:
                if quote:
                    fail(f'{rel(readme)}:{n}: index row quotes Sanskrit but names no reference')
                continue
            where = f'{rel(readme)}:{n}'
            # The first reference must hold the quoted line; in Index B, the row's other bold references
            # (a range of verses on the same counsel) are marked private counsel too.
            vids = resolve_key(by_text, nodes, name, refs[0], quote, where)
            if section == 'B':
                for r in refs[1:]:
                    vids += resolve_key(by_text, nodes, name, r, None, where)
            for vid in vids:
                v = nodes[vid]
                if v.get('idx') == 'A' and section == 'B':
                    continue  # a verse in both indexes keeps A
                v['idx'] = section
                v['note'] = re.sub(r'\*\*', '', row[0])
                v['idx_src'] = where
    for v in nodes.values():
        if v['type'] == 'verse':
            v['group_ok'] = v.get('idx') == 'A' and not v['flag'] and v['status'] in CI.GROUP_OK


# ---------------------------------------------------------------- sayings

def build_sayings(nodes):
    lines_by_file = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'sayings', '*.md'))):
        base = os.path.basename(p)
        if base in SAYING_SKIP:
            continue
        title = next((l[2:].strip() for l in open(p, encoding='utf-8') if l.startswith('# ')), base)
        header, rows = None, []
        for n, line in enumerate(open(p, encoding='utf-8'), 1):
            if not line.startswith('|'):
                header = None; continue
            if header is None:
                header = cells(line); continue
            if is_sep(line):
                continue
            row = cells(line)
            if len(row) != len(header):
                continue
            col = dict(zip(header, row))
            said = next((col[h] for h in SAYING_LINE if h in col), row[0])
            said = re.sub(r'\*+', '', said)
            meaning = next((col[h] for h in SAYING_MEANING if h in col), '')
            fits = next((col[h] for h in SAYING_FITS if h in col and col[h] != said), '')
            status_cell = next((c for h, c in col.items() if h.startswith('Status')), '')
            verified = 'Verified' in status_cell and 'Not verified' not in status_cell and '**Avoid' not in line
            if base == 'rajesh-own-lines.md':
                verified = True  # his own published lines; the file gives each its source
            sid = f'y:{base[:-3]}:{n}'
            nodes[sid] = {'id': sid, 'type': 'saying', 'label': said, 'meaning': meaning, 'fits': fits,
                          'tradition': title, 'file': rel(p), 'line': n, 'verified': verified}
            rows.append((line, sid))
        lines_by_file[rel(p)] = rows
    return lines_by_file


def saying_ids(cell, sayings, where):
    """Each quoted saying belongs to the sayings file linked after it (else the last link before it).
    A quote not on a row of that file is a title inside the reference and is skipped when another quote
    in the same reference matched."""
    out = []
    links = [(m.start(), m.group(1)) for m in re.finditer(r'\]\((sayings/[^)#]+)\)', cell)]
    if not links:
        return out
    for m in CI.QUOTE.finditer(cell):
        after = [f for pos, f in links if pos > m.end()]
        before = [f for pos, f in links if pos < m.start()]
        f = after[0] if after else before[-1]
        hit = [sid for line, sid in sayings.get(f, []) if m.group(1) in line]
        if hit and hit[0] not in out:
            out.append(hit[0])
    if not out and CI.QUOTE.search(cell):
        fail(f'{where}: no quoted saying in this cell occurs in its linked file')
    return out


# ---------------------------------------------------------------- MAP.md

def build_map(nodes, edges, by_text, sayings):
    path = os.path.join(ROOT, 'MAP.md')
    lines = open(path, encoding='utf-8').read().splitlines()
    theme, section, header, feelings = None, None, None, []
    situations = {}  # (theme anchor, label) -> id

    def add_edge(s, t, typ, basis, n, **kw):
        edges.append({'s': s, 't': t, 'type': typ, 'basis': basis, 'src': f'MAP.md:{n}', **kw})

    def cite_ids(cell, n):
        out = []
        for text, ref, tag, quote in CI.CITE.findall(cell):
            out.append([(vid, tag, quote) for vid in resolve(by_text, nodes, text, ref, quote, f'MAP.md:{n}')])
        return [c for c in out if c]

    for n, line in enumerate(lines, 1):
        if line.startswith('## '):
            title = line[3:].strip()
            m = re.match(r'(L?)(\d+)\. (.+)', title)
            section = 'theme' if m else slug(title)
            header = None
            if m:
                anchor = '#' + slug(title)
                life = m.group(1) == 'L'
                theme = f'th:{m.group(1)}{m.group(2)}'
                nodes[theme] = {'id': theme, 'type': 'theme', 'label': m.group(3), 'anchor': anchor,
                                'part': 'life' if life else 'group', 'order': int(m.group(2)) + (0 if life else 100)}
            continue
        if not line.startswith('|'):
            header = None; continue
        if header is None:
            header = cells(line); continue
        if is_sep(line):
            continue
        row = cells(line)
        if section == 'theme' and 'Group-safe?' in header:
            label = re.sub(r'\*\*', '', row[0])
            sid = f's:{theme[3:]}:{slug(label)}'
            if sid in nodes:
                fail(f'MAP.md:{n}: two entries share the id {sid}')
            nodes[sid] = {'id': sid, 'type': 'situation', 'label': label, 'theme': theme, 'safe': row[-1], 'src': f'MAP.md:{n}'}
            situations[(nodes[theme]['anchor'], label)] = sid
            add_edge(theme, sid, 'has', 'editorial', n)
            best_cell, also_cell, mixed_cell = row[1], row[2], row[3]
            for i, cite in enumerate(cite_ids(best_cell, n)):
                for vid, tag, quote in cite:
                    add_edge(sid, vid, 'best' if i == 0 else 'also', 'editorial', n, tag=tag, quote=quote)
            for cite in cite_ids(also_cell, n):
                for vid, tag, quote in cite:
                    add_edge(sid, vid, 'also', 'editorial', n, tag=tag, quote=quote)
            for c in (best_cell, also_cell, mixed_cell):
                if 'sayings/' in c:
                    for y in saying_ids(c, sayings, f'MAP.md:{n}'):
                        add_edge(sid, y, 'mixed' if c is mixed_cell else 'also', 'editorial', n)
        elif section in ('how-do-you-feel', 'what-are-you-facing'):
            feelings.append((n, row, 'life' if section == 'what-are-you-facing' else 'group'))
        elif section == 'cause-and-effect-chains':
            label = re.sub(r'\*\*', '', row[0])
            cid = f'c:{slug(label.split(" (")[0])}'
            steps = []
            for part in row[1].split(' → '):
                found = cite_ids(part, n)
                gloss = re.findall(r'"[^"]+" \(([^)]+)\)', part)
                for vid, tag, quote in (found[0][:1] if found else []):
                    steps.append({'v': vid, 'tag': tag, 'quote': quote, 'gloss': gloss[0] if gloss else ''})
            if cid in nodes:
                fail(f'MAP.md:{n}: two entries share the id {cid}')
            nodes[cid] = {'id': cid, 'type': 'chain', 'label': label, 'steps': steps, 'src': f'MAP.md:{n}'}
            for i, st in enumerate(steps):
                add_edge(cid, st['v'], 'step', 'editorial', n, order=i + 1)
                if i:
                    add_edge(steps[i - 1]['v'], st['v'], 'leads_to', 'editorial', n, chain=cid) if steps[i - 1]['v'] != st['v'] else None
        elif section == 'dialogue-arcs':
            label = re.sub(r'\*\*', '', row[0])
            text = next((t for t in sorted(CI.TEXTS, key=len, reverse=True) if f'({t}' in label), None)
            aid = f'a:{slug(label.split(" (")[0])}'
            steps = []
            found = re.findall(r'([^()→;]+?)\s*\((\d+(?:\.\d+){2,3})(?:, private)?\)', row[1])
            if not text or len(found) != len(re.findall(r'\(\d', row[1])):
                fail(f'MAP.md:{n}: arc has a step reference the builder cannot read (expected "(k.s.v)", "(k.h.s.v)" or the same with ", private")')
            for gloss, ref in found:
                for vid in resolve(by_text, nodes, text, ref, None, f'MAP.md:{n}'):
                    steps.append({'v': vid, 'gloss': gloss.strip(' ,')})
            if aid in nodes:
                fail(f'MAP.md:{n}: two entries share the id {aid}')
            nodes[aid] = {'id': aid, 'type': 'arc', 'label': label, 'steps': steps, 'src': f'MAP.md:{n}'}
            for i, st in enumerate(steps):
                add_edge(aid, st['v'], 'step', 'editorial', n, order=i + 1)

    for i, (n, row, part) in enumerate(feelings, 1):
        fid = f'f:{i}'
        nodes[fid] = {'id': fid, 'type': 'feeling', 'label': row[0], 'order': i, 'part': part, 'src': f'MAP.md:{n}'}
        for seg in re.split(r'; (?=\[)', row[1]):
            m = re.match(r'\[[^\]]+\]\((#[^)]+)\)', seg)
            if not m:
                fail(f'MAP.md:{n}: feeling segment without a theme link: {seg[:40]}'); continue
            for q in CI.QUOTE.findall(seg):
                sid = situations.get((m.group(1), q)) or next(
                    (v for (a, lab), v in situations.items() if a == m.group(1) and (lab.startswith(q) or q in lab)), None)
                if not sid:
                    fail(f'MAP.md:{n}: feeling points to an unknown situation {m.group(1)} "{q}"'); continue
                add_edge(fid, sid, 'opens', 'editorial', n)


# ---------------------------------------------------------------- parallels

def grams(s, k=4):
    return {s[i:i + k] for i in range(len(s) - k + 1)}


def build_parallels(nodes, edges):
    """Same or near-identical Sanskrit half-lines in two different verse blocks (basis: derived).

    One edge per verse pair: same_line if any half-line is identical after normalization, else
    near_line if a pair of half-lines reaches the 4-gram Jaccard threshold; the edge keeps the best
    score and how many lines matched. Two negative controls (after VedAnvaya's Gate C), both
    deterministic so CI reproduces them: CONTROL_PAIRS fixed pseudo-random line pairs from different
    verses, and each near pair's first line re-scored against the verse after its partner. A sound
    threshold passes almost none of either."""
    verses = sorted((v for v in nodes.values() if v['type'] == 'verse'), key=lambda v: (v['file'], v['line']))
    units, nxt = [], {}
    for i, v in enumerate(verses):
        if i + 1 < len(verses) and verses[i + 1]['file'] == v['file']:
            nxt[v['id']] = verses[i + 1]['id']
        for line in v['sa'].split('\n'):
            u = CI.norm(line)
            if len(u) >= MIN_LINE:
                units.append((v['id'], u))
    holders = {}
    for vid, u in units:
        holders.setdefault(u, set()).add(vid)
    refrains = {u for u, vs in holders.items() if len(vs) > REFRAIN}
    pairs = {}  # (a, b) -> [best score, lines matched]

    def note(a, b, score, ua, ub, same):
        key, lines = ((a, b), (ua, ub)) if a < b else ((b, a), (ub, ua))
        cur = pairs.setdefault(key, [0.0, 0, False, lines])
        if score > cur[0]:
            cur[0], cur[3] = score, lines
        cur[1] += 1; cur[2] = cur[2] or same

    G = [(vid, u, grams(u)) for vid, u in units if u not in refrains]
    index = {}
    for i, (_, _, g) in enumerate(G):
        for x in g:
            index.setdefault(x, []).append(i)
    for i, (va, ua, ga) in enumerate(G):
        counts = {}
        for x in ga:
            for j in index[x]:
                if j > i:
                    counts[j] = counts.get(j, 0) + 1
        for j, c in counts.items():
            vb, ub, gb = G[j]
            if vb == va:
                continue
            score = 1.0 if ua == ub else c / len(ga | gb)
            if score >= NEAR:
                note(va, vb, round(score, 3), ua, ub, ua == ub)
    lines_of = {}
    for vid, u in units:
        lines_of.setdefault(vid, []).append(grams(u))
    exact = near = ctrl_n = ctrl_pass = 0
    for (a, b), (score, k, same, (la, lb)) in sorted(pairs.items()):
        typ = 'same_line' if same else 'near_line'  # identical text only; a 1.0 overlap of differing text is near
        edges.append({'s': a, 't': b, 'type': typ, 'basis': 'derived', 'score': score, 'lines': k})
        if typ == 'same_line':
            exact += 1; continue
        near += 1
        ctrl = nxt.get(b)
        if ctrl and ctrl != a:
            ctrl_n += 1
            ga = grams(la)  # the line that matched, re-scored against the verse after its partner
            ctrl_pass += max((len(ga & g) / len(ga | g) for g in lines_of.get(ctrl, [])), default=0) >= NEAR
    # Random control: CONTROL_PAIRS distinct line pairs from different verses, drawn with a fixed seed
    # (random.Random's integer seeding and randrange give the same sequence on every Python 3).
    rand_pass, n, R, drawn = 0, len(G), random.Random(0), set()
    while len(drawn) < min(CONTROL_PAIRS, n * (n - 1) // 4):
        i, j = R.randrange(n), R.randrange(n)
        if G[i][0] == G[j][0] or (min(i, j), max(i, j)) in drawn:
            continue
        drawn.add((min(i, j), max(i, j)))
        a, b = G[i], G[j]
        if len(a[2] & b[2]) / len(a[2] | b[2]) >= NEAR:
            rand_pass += 1
    for vid in sorted({v for u in refrains for v in holders[u]}):
        nodes[vid]['refrain'] = True
    return {'same_line_pairs': exact, 'near_line_pairs': near, 'refrain_lines': len(refrains),
            'control': {'random_line_pairs': len(drawn), 'random_passed': rand_pass,
                        'neighbor_pairs': ctrl_n, 'neighbor_passed': ctrl_pass},
            'thresholds': {'min_line_chars': MIN_LINE, 'near_jaccard_4gram': NEAR, 'refrain_over_verses': REFRAIN}}


# ---------------------------------------------------------------- concepts (Phase 2)

def build_lexicon(nodes):
    """docs/ask/lexicon.tsv: everyday words that route a question to a theme or an idea. Not an edge;
    every target must exist, so a renamed theme or idea fails the build instead of going quiet."""
    path = os.path.join(ROOT, 'docs', 'ask', 'lexicon.tsv')
    out = []
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        if line.startswith('#') or not line.strip() or line.startswith('target\t'):
            continue
        target, _, cues = line.rstrip('\n').partition('\t')
        cues = [c.strip().lower() for c in cues.split(',') if c.strip()]
        if target not in ('crisis', 'abuse', 'exempt', 'exempt-old', 'exempt-bored', 'exempt-unless') and target not in nodes:
            fail(f'docs/ask/lexicon.tsv:{n}: unknown target {target}')
        elif target == 'exempt' and any(' ' not in c for c in cues):
            fail(f'docs/ask/lexicon.tsv:{n}: an exempt cue must be a phrase, never a single word')
        elif not cues:
            fail(f'docs/ask/lexicon.tsv:{n}: no cues')
        else:
            out.append({'target': target, 'cues': cues})
    return out


def _evidence_norm(s):
    """Devanagari letters only, without dandas, avagraha or joiners: how concept_review.py compares evidence with a verse."""
    return re.sub(r'[^\u0900-\u097f]|[\u0964\u0965\u093d\u200c\u200d]', '', s)


def build_concepts(nodes, edges, by_text):
    vocab = os.path.join(ROOT, 'docs', 'concepts', 'vocabulary.tsv')
    tags = os.path.join(ROOT, 'docs', 'concepts', 'tags.tsv')
    if not os.path.exists(vocab):
        return {'concepts': 0, 'accepted_tags': 0}
    try:   # baseline_stems is the tagging pass's own column; the graph does not read it
        rows = tsv_rows(vocab, ['id', 'sanskrit', 'english', 'gloss', 'baseline_stems'])
    except BuildError as e:
        fail(f'docs/concepts/{e}')
        return {'concepts': 0, 'accepted_tags': 0}
    for n, (cid, sa, en, gloss, _) in rows:
        nodes[f'k:{cid}'] = {'id': f'k:{cid}', 'type': 'concept', 'label': en, 'sa': sa, 'gloss': gloss,
                             'src': f'docs/concepts/vocabulary.tsv:{n}'}
    accepted = skipped = 0
    review = os.path.join(ROOT, 'docs', 'concepts', 'review.json')
    audit = json.load(open(review, encoding='utf-8')).get('audit', {}) if os.path.exists(review) else {}
    sha = hashlib.sha256(open(tags, 'rb').read()).hexdigest() if os.path.exists(tags) else ''
    audited = audit.get('passed') is True and audit.get('tags_sha256') == sha  # an edit after the audit closes the gate
    if os.path.exists(tags) and audited:  # no tag ships until an independent audit has passed
        for n, line in enumerate(open(tags, encoding='utf-8'), 1):
            if n == 1 or not line.strip():
                continue
            f = line.rstrip('\n').split('\t')
            if len(f) < 4 or f[3] != 'accepted':
                continue
            vid, cid = f[0], f'k:{f[1]}'
            if vid not in nodes or cid not in nodes:
                fail(f'docs/concepts/tags.tsv:{n}: unknown verse or concept: {f[0]} {f[1]}'); continue
            # The audited evidence must still be in the verse: a later change of the text (a print check, a re-base)
            # that drops it leaves a tag nobody has judged against the new words. Mend it with concept_review.py
            # repair (one changed sign) or withdraw it (concept_review.py withdraw), then retag if it still fits.
            if len(f) < 3 or _evidence_norm(f[2]) not in _evidence_norm(nodes[vid].get('sa', '')):
                fail(f'docs/concepts/tags.tsv:{n}: the evidence {f[2]!r} for {f[1]} no longer occurs in {f[0]}; '
                     'repair or withdraw the tag (tools/concept_review.py)'); continue
            if not nodes[vid]['guide_ok']:
                skipped += 1; continue  # never offer a line flagged for caste, gender, threats or insult as guidance
            edges.append({'s': vid, 't': cid, 'type': 'teaches', 'basis': 'reviewed', 'src': f'docs/concepts/tags.tsv:{n}'})
            accepted += 1
    return {'concepts': sum(1 for v in nodes.values() if v['type'] == 'concept'), 'accepted_tags': accepted,
            'skipped_flagged': skipped, 'keep_flag_rule': KEEP_TAGS.pattern}


# ---------------------------------------------------------------- output

def build():
    nodes, edges = {}, []
    by_text = build_verses(nodes)
    apply_indexes(nodes, by_text)
    for g, name in TEXT_NAMES.items():
        tid = f't:{g}'
        nodes[tid] = {'id': tid, 'type': 'text', 'label': name, 'readme': f'{CI.FOLDER[g]}/README.md'}
    for v in list(nodes.values()):
        if v['type'] == 'verse':
            edges.append({'s': v['id'], 't': f"t:{v['text']}", 'type': 'in_text', 'basis': 'text'})
    for v in nodes.values():  # may this line be offered as guidance? (the same rule gates idea tags)
        if v['type'] == 'verse':
            v['guide_ok'] = guide_eligible(v)
    sayings = build_sayings(nodes)
    build_map(nodes, edges, by_text, sayings)
    parallels = build_parallels(nodes, edges)
    concepts = build_concepts(nodes, edges, by_text)
    lexicon = build_lexicon(nodes)
    seen_e, uniq = set(), []
    for e in edges:
        k = (e['s'], e['t'], e['type'], e.get('src', ''), e.get('order', 0))
        if k not in seen_e:
            seen_e.add(k); uniq.append(e)
    edges = uniq
    edges.sort(key=lambda e: (e['type'], e['s'], e['t'], e.get('src', ''), e.get('order', 0)))
    counts = {}
    for v in nodes.values():
        counts[v['type']] = counts.get(v['type'], 0) + 1
    by_basis = {}
    for e in edges:
        by_basis[e['basis']] = by_basis.get(e['basis'], 0) + 1
    ver = next((m.group(1) for m in re.finditer(r'^## \[(\d+\.\d+\.\d+)\]', open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read(), re.M)), '')
    meta = {'built_by': 'tools/build_graph.py', 'schema': 1, 'library_version': ver,
            'nodes': dict(sorted(counts.items())), 'edges': len(edges), 'edges_by_basis': dict(sorted(by_basis.items())),
            'parallels': parallels, 'concepts': concepts, 'ask_lexicon': lexicon,
            'basis': {'text': 'the files\' own structure', 'derived': 'a fixed rule anyone can rerun',
                      'editorial': 'our curated choices in MAP.md and the indexes',
                      'reviewed': 'concept tags accepted after propose, attack and adjudicate review'}}
    return meta, [nodes[k] for k in sorted(nodes)], edges


def dump_json(meta, nodes, edges):
    j = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True)
    return ('{"meta": ' + j(meta) + ',\n"nodes": [\n' + ',\n'.join(j(n) for n in nodes) +
            '\n],\n"edges": [\n' + ',\n'.join(j(e) for e in edges) + '\n]}\n')


def mm(s, limit=60):
    s = re.sub(r'\s+', ' ', s).strip()
    s = s if len(s) <= limit else s[:limit - 1].rsplit(' ', 1)[0] + '…'
    return s.replace('"', '#quot;')


def diagrams(meta, nodes, edges):
    N = {n['id']: n for n in nodes}
    out = ['# Wisdom Library graph', '', f"Counts for library version {meta['library_version']}." if meta['library_version'] else '', '',
           'Generated by `tools/build_graph.py` from MAP.md, the verse files, the indexes and the sayings; do not edit',
           'by hand. The full graph is [`graph.json`](graph.json); the site built from it by `tools/build_site.py` is the',
           'way to explore it.', '',
           'Every edge says how we know it:', '',
           '| Basis | Meaning | Edges |', '|---|---|---|']
    for b, d in meta['basis'].items():
        out.append(f"| `{b}` | {d} | {meta['edges_by_basis'].get(b, 0):,} |")
    out += ['', '| Node type | Count |', '|---|---|']
    out += [f'| {k} | {v:,} |' for k, v in meta['nodes'].items()]
    p = meta['parallels']
    c = p['control']
    out += ['', f"**Repeated lines (derived):** {p['same_line_pairs']:,} verse pairs share an identical half-line and {p['near_line_pairs']:,} share a",
            f"near-identical one (4-gram overlap of at least {p['thresholds']['near_jaccard_4gram']}). Negative controls: {c['random_passed']} of",
            f"{c['random_line_pairs']:,} fixed pseudo-random line pairs and {c['neighbor_passed']} of {c['neighbor_pairs']} near pairs re-scored against the",
            "next verse reached the threshold.",
            '', 'Green nodes are lines fit for a group that shares the tradition (Index A, not flagged, witness-checked or better);',
            'gray nodes are private counsel. Each verse label carries our meaning; open the verse file before quoting.', '']

    def vlabel(vid, gloss=''):
        v = N[vid]
        return mm(f"{v['label']}: {gloss or v['en']}", 70)

    feel = sorted((n for n in nodes if n['type'] == 'feeling'), key=lambda n: n['order'])
    for part, title, intro in (('life', 'What are you facing?', 'Life guidance: start from what you face; each opens the MAP.md situations named there.'),
                               ('group', 'Replying in a group: how do you feel?', 'For a reply in a group thread; each opens the MAP.md situations named there.')):
      out += [f'## {title}', '', intro, '']
      for f in (x for x in feel if x.get('part') == part):
        targets = [e['t'] for e in edges if e['s'] == f['id'] and e['type'] == 'opens']
        out += [f"### {f['label']}", '', '```mermaid', 'flowchart LR', f'  F["{mm(f["label"])}"]']
        for i, t in enumerate(targets):
            out.append(f'  F --> S{i}["{mm(N[t]["label"])}"]')
            best = next((e['t'] for e in edges if e['s'] == t and e['type'] == 'best'), None)
            if best:
                out.append(f'  S{i} --> V{i}["{vlabel(best)}"]')
                out.append(f"  class V{i} {'safe' if N[best].get('group_ok') else 'private'}")
        out += ['  classDef safe fill:#e3f4e1,stroke:#2f7d32,color:#1f1d1a', '  classDef private fill:#eeeeee,stroke:#5c5c5c,color:#1f1d1a', '```', '']
    out += ['## Cause and effect chains', '']
    for c in (n for n in nodes if n['type'] == 'chain'):
        out += [f"### {c['label']}", '', '```mermaid', 'flowchart TD']
        for i, st in enumerate(c['steps']):
            out.append(f'  C{i}["{vlabel(st["v"], st["gloss"])}"]')
            if i:
                out.append(f'  C{i - 1} --> C{i}')
        out += ['```', '']
    out += ['## Dialogue arcs', '']
    for a in (n for n in nodes if n['type'] == 'arc'):
        out += [f"### {a['label']}", '', '```mermaid', 'flowchart TD']
        for i, st in enumerate(a['steps']):
            out.append(f'  A{i}["{vlabel(st["v"], st["gloss"])}"]')
            if i:
                out.append(f'  A{i - 1} --> A{i}')
        out += ['```', '']
    cross = [e for e in edges if e['type'] in ('same_line', 'near_line') and N[e['s']]['text'] != N[e['t']]['text']]
    out += ['## The same line in two texts', '',
            f'{len(cross)} pairs cross from one text to another (derived; the full list, within-text repeats included, is in `graph.json`).', '',
            '| Verse | Also in | Match |', '|---|---|---|']
    for e in cross:
        out.append(f"| [{N[e['s']]['label']}](../{N[e['s']]['file']}#L{N[e['s']]['line']}) | [{N[e['t']]['label']}](../{N[e['t']]['file']}#L{N[e['t']]['line']}) | {'identical' if e['type'] == 'same_line' else 'near, ' + str(e['score'])} |")
    concepts = [n for n in nodes if n['type'] == 'concept']
    if concepts:
        out += ['', '## Ideas', '', 'Concept tags accepted after review (docs/concepts/README.md explains the review).', '',
                '| Idea | Sanskrit | Verses |', '|---|---|---|']
        for c in sorted(concepts, key=lambda n: n['label']):
            k = sum(1 for e in edges if e['t'] == c['id'] and e['type'] == 'teaches')
            out.append(f"| {c['label']} | {c['sa']} | {k} |")
    return '\n'.join(out) + '\n'


def main():
    meta, nodes, edges = build()
    if ERRORS:
        print('\n'.join(ERRORS)); print(f'{len(ERRORS)} problem(s)', file=sys.stderr); sys.exit(1)
    outputs = {os.path.join(ROOT, 'docs', 'graph.json'): dump_json(meta, nodes, edges),
               os.path.join(ROOT, 'docs', 'README.md'): diagrams(meta, nodes, edges),
               os.path.join(ROOT, 'docs', 'chapters.json'): build_chapters()}
    if '--check' in sys.argv:
        stale = [rel(p) for p, s in outputs.items() if not os.path.exists(p) or open(p, encoding='utf-8').read() != s]
        if stale:
            print(f'out of date: {", ".join(stale)}; run python3 tools/build_graph.py and commit'); sys.exit(1)
        print('graph up to date', file=sys.stderr); return
    os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
    for p, s in outputs.items():
        open(p, 'w', encoding='utf-8').write(s)
    print(json.dumps({k: meta[k] for k in ('nodes', 'edges', 'edges_by_basis')}, ensure_ascii=False))
    print(json.dumps(meta['parallels'], ensure_ascii=False))


if __name__ == '__main__':
    main()
