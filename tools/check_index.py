#!/usr/bin/env python3
"""Check that every index row's quoted Sanskrit line appears in the verse it cites.

Catches numbering drift and copy slips in README index tables. Idea from the
GitaViswa repo review (2026-11-15, "anchor assertions"); this code is our own.

Also checks MAP.md (added 2026-11-15):
- every citation written as  Gita 2.63 (A): "..."  (prefixes Gita, Uddhava,
  Chanakya, Vidura, Krishna Niti, Ramayana, Arthashastra, Yoga Vasistha, Dasbodh, and the
  Vedic texts by full name such as Rigveda, Isha Upanishad or Vedanga Jyotisha;
  tag A, B or file) quotes words that occur in the
  cited verse;
- tag A means the reference is in that text's Index A (the Gita's debate index
  counts as its Index A) and the verse carries no "Do not use in groups" flag;
  tag B means it is in Index B;
- no Devanagari quote outside a sayings cell is left without such a citation;
- a quoted saying occurs verbatim in the sayings file the cell links to, on a
  row marked Verified and not marked Avoid;
- the Group-safe? cell reads Yes exactly when the Best line is tagged A,
  Private when it is tagged B or file, and n/a when it cites no scripture.

Also checks status words (added 2026-11-15, from the VedAnvaya review; Rajesh
Namase, 2026-11-15: adopt fixed status words): every verse block carries exactly
one `Status:` line from STATUSES (definitions in scriptures/README.md), and a
line in Index A, or tagged (A) in MAP.md, must be witness-checked or
print-checked.

Usage: python3 tools/check_index.py [README.md|MAP.md ...]
       (default: every README under scriptures/, then MAP.md if present)
"""
import re, sys, glob, os, difflib, importlib.util

_spec = importlib.util.spec_from_file_location('known', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'known.py'))
KNOWN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(KNOWN)
SEEN = set()

def report(key, msg):
    """Print a finding; a known one is shown with its reason and not counted."""
    if key in KNOWN.INDEX:
        SEEN.add(key); print(f'known: {msg} ({KNOWN.INDEX[key]})'); return 0
    print(msg); return 1

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

_spec = importlib.util.spec_from_file_location('registry', os.path.join(ROOT, 'tools', 'registry.py'))
REGISTRY = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(REGISTRY)
# Which texts exist, and where their files are, comes from the registry (docs/texts.json, added 2026-11-21).
# A text whose verses are keyed by their full heading (the Vedic selection: "Rigveda 10.191.2") lists the names a
# citation may begin with as its parts, so a citation's text name is part of the reference (added 2026-11-15).
RECORDS = REGISTRY.load()
NAMES = REGISTRY.citation_names(RECORDS)            # citation name -> text id
FOLDER = {t['id']: t['folder'] for t in RECORDS}
TEXTS = {name: FOLDER[tid] for name, tid in NAMES.items()}
VEDIC = [p for t in RECORDS for p in t.get('parts') or []]
STATUSES = ('doubtful', 'single-source', 'witness-checked', 'print-checked')  # lowest to highest
GROUP_OK = {'witness-checked', 'print-checked'}
# Longest name first, so a name that begins another can never take its place.
CITE = re.compile(r'(' + '|'.join(re.escape(n) for n in sorted(NAMES, key=lambda n: (-len(n), n))) + r') (\d+(?:\.\d+){0,3}(?:, verse \d+)?(?: \(peace chant\))?) \((A|B|file)\): "([^"]+)"')

def key(head):
    """Verse key from a heading: the number for numbered texts, else the full heading without ' (excerpt)'."""
    head = head.strip()
    return head.split()[0] if head[:1].isdigit() else head.replace(' (excerpt)', '')

def lookup_ref(text, ref):
    return f'{text} {ref}' if text in VEDIC else ref
QUOTE = re.compile(r'"([^"]+)"')
DEVA = re.compile(r'[ऀ-ॿ]{4,}')

def norm(s):
    s = re.sub(r'॥.*?॥', '', s)
    s = re.sub(r'\(both lines\)', '', s)
    return re.sub(r'[^ऀ-ॿ]|[।॥ऽ‌‍]', '', s)

def verses(folder):
    out = {}
    for p in glob.glob(f'{folder}/*.md'):
        if p.endswith('README.md'):
            continue
        ref, buf = None, []
        for line in open(p, encoding='utf-8'):
            if line.startswith('## '):
                if ref: out[ref] = ''.join(buf)
                ref, buf = key(line[3:]), []
            elif ref and not line.startswith(('EN', 'Check', 'Status', 'Guide:', 'Edition:', '**')):
                buf.append(line)
        if ref: out[ref] = ''.join(buf)
    return out

def flagged(folder):
    """Headings whose block carries a 'Do not use in groups' line, or a Check line barring Index A."""
    out = set()
    for p in glob.glob(f'{folder}/*.md'):
        if p.endswith('README.md'):
            continue
        ref = None
        for line in open(p, encoding='utf-8'):
            if line.startswith('## '):
                ref = key(line[3:])
            elif ref and (line.startswith('**Do not use in groups') or
                          (line.startswith('Check:') and re.search(r'never (use )?(for|in) Index A', line))):
                out.add(ref)
    return out

def statuses(folder):
    """Heading -> list of status words found in that verse block."""
    out = {}
    for p in glob.glob(f'{folder}/*.md'):
        if p.endswith('README.md'):
            continue
        ref = None
        for line in open(p, encoding='utf-8'):
            if line.startswith('## '):
                ref = key(line[3:])  # also 'Not in the critical edition (after ...)'
                out.setdefault(ref, [])
            elif ref and line.startswith('Status:'):
                out[ref].append(line[len('Status:'):].strip())
    return out

def check_statuses(folder):
    problems, S = 0, statuses(folder)
    rel = os.path.relpath(folder, ROOT)
    for ref, words in S.items():
        if len(words) != 1 or words[0] not in STATUSES:
            problems += 1; print(f'{rel}: {ref} needs exactly one status from {STATUSES}, has {words}')
    return problems

def check_shape(folder):
    """Block shape: inside a verse block every line is a heading, speaker, flag, Sanskrit, EN, Status or
    Check line (added 2026-11-15 after a stray translation line survived after a Status line)."""
    problems, rel = 0, os.path.relpath(folder, ROOT)
    for p in sorted(glob.glob(f'{folder}/*.md')):
        if p.endswith('README.md'):
            continue
        inblock = False
        for n, line in enumerate(open(p, encoding='utf-8'), 1):
            line = line.rstrip('\n')
            if line.startswith('## '):
                inblock = True; continue
            if not inblock or not line.strip() or line.startswith(('#', 'EN', 'Status:', 'Check:', 'Guide:', 'Edition:', '*')):
                continue
            body = re.sub(r'॥[^॥]*॥', '', line)
            if re.search(r'[ऀ-ॿ]', body) and not re.search(r'[A-Za-z]{3,}', body):
                continue
            problems += 1; print(f'{os.path.relpath(p, ROOT)}:{n}: line of unknown kind inside a verse block: {line[:80]}')
    return problems

def status_of(S, ref):
    """The lowest status among the blocks that hold ref (a verse can span blocks)."""
    words = S.get(ref) or [w for h, ws in S.items() if covers(h, ref) for w in ws]
    return min(words, key=STATUSES.index) if words and all(w in STATUSES for w in words) else None

def covers(heading, ref):
    """True if a heading such as 5.93.47cd+48ab covers ref 5.93.48."""
    parts = ref.split('.')
    prefix = '.'.join(parts[:-1]) + '.'
    if not heading.startswith(prefix):
        return False
    return parts[-1] in re.findall(r'\d+', heading[len(prefix):])

def verse_text(V, refs):
    return ''.join(V.get(r, '') for r in refs) or ''.join(v for k, v in V.items() if any(covers(k, r) for r in refs))

def check_quote(where, ref, quote, text):
    """Print and count the fragments of a quote that do not occur in the verse text."""
    problems = 0
    for frag in re.split(r'\.\.\.|…|/', quote):
        f = norm(frag)
        if len(f) < 4 or f in norm(text):
            continue
        best = max((difflib.SequenceMatcher(None, f, norm(text)[i:i + len(f)]).ratio() for i in range(0, max(1, len(norm(text)) - len(f) + 1))), default=0)
        kind = 'sandhi or spelling form' if best >= 0.85 else 'NOT FOUND'
        problems += report(f'{ref} ' + ('sandhi' if best >= 0.85 else 'missing'), f'{where}: {ref} {kind} ({best:.2f}): {frag.strip()}')
    return problems

def also_in(V, refs, quote):
    """Negative control: other verses of the same text that contain a quoted fragment."""
    hits = set()
    for frag in re.split(r'\.\.\.|…|/', quote):
        f = norm(frag)
        if len(f) < 10:
            continue
        hits |= {k for k, t in V.items() if f in norm(t) and k not in refs and not any(covers(k, r) for r in refs)}
    return sorted(hits)

def name_of(folder):
    """Display name for a text folder (Vedic refs already carry their name)."""
    rel = os.path.relpath(folder, ROOT)
    return next((k for k, f in TEXTS.items() if f == rel and k not in VEDIC), '')

def check_readme(readme):
    problems = 0
    V = verses(os.path.dirname(readme))
    name = name_of(os.path.dirname(readme))
    S = statuses(os.path.dirname(readme))
    F = flagged(os.path.dirname(readme))
    section = None
    for row in open(readme, encoding='utf-8'):
        if row.startswith('## '):
            h = row.lower()
            section = 'A' if ('index a' in h or 'debate index' in h) else None
        if not row.startswith('|'):
            continue
        # A text numbered by verse alone (the Niti and Vairagya Shatakas: **31**) is cited by a bare bold number; it counts
        # only where the folder has a verse with that key, so a bold number in another README stays text.
        refs = (re.findall(r'\*\*(\d+(?:\.\d+){1,3})\*\*', row) or [r for r in re.findall(r'\*\*(\d+)\*\*', row) if r in V]
                or [c.strip() for c in row.split('|') if c.strip() in V and not c.strip()[:1].isdigit()])
        cells = [c for c in row.split('|') if re.search(r'[ऀ-ॿ]{4,}', c)]
        if not refs or not cells:
            continue
        text = verse_text(V, refs)
        if not text:
            problems += 1; print(f'{os.path.relpath(readme, ROOT)}: {refs} not found in chapter files'); continue
        label = f'{name} {refs[0]}'.strip()
        problems += check_quote(os.path.relpath(readme, ROOT), label, cells[0], text)
        dup = also_in(V, refs, cells[0])
        if dup:
            problems += report(f'{label} ambiguous', f'{os.path.relpath(readme, ROOT)}: {label} quote also occurs in {dup} (negative control)')
        if section == 'A' and any(h == refs[0] or covers(h, refs[0]) for h in F):
            problems += report(f'{label} flagged', f'{os.path.relpath(readme, ROOT)}: Index A row {label} is flagged "Do not use in groups" or barred from Index A by its Check line')
        if section == 'A' and S:
            st = status_of(S, refs[0])
            if st not in GROUP_OK:
                problems += 1; print(f'{os.path.relpath(readme, ROOT)}: Index A row {refs[0]} has status {st}; Index A needs witness-checked or print-checked')
    return problems

def index_refs(readme):
    """References in a README's Index A (or the Gita's debate index) and Index B."""
    V = verses(os.path.dirname(readme))
    names = {k for k in V if not k[:1].isdigit()}
    out, section = {'A': set(), 'B': set()}, None
    for line in open(readme, encoding='utf-8'):
        if line.startswith('## '):
            h = line.lower()
            section = 'A' if ('index a' in h or 'debate index' in h) else 'B' if 'index b' in h else None
        elif section and line.startswith('|'):
            out[section].update(re.findall(r'\*\*(\d+(?:\.\d+){1,3})\*\*', line))
            out[section].update(r for r in re.findall(r'\*\*(\d+)\*\*', line) if r in V)
            out[section].update(c.strip() for c in line.split('|') if c.strip() in names)
    return out

def split_cells(row):
    return [c.strip() for c in row.strip().strip('|').split('|')]

def check_saying_cell(where, cell):
    problems = 0
    links = re.findall(r'\]\((sayings/[^)#]+)\)', cell)
    bodies = []
    for l in links:
        p = os.path.join(ROOT, l)
        if not os.path.exists(p):
            problems += 1; print(f'{where}: link {l} does not exist'); continue
        bodies.append(open(p, encoding='utf-8').read().splitlines())
    for q in QUOTE.findall(cell):
        hit = [ln for lines in bodies for ln in lines if q in ln]
        if not hit:
            problems += 1; print(f'{where}: saying not found verbatim in {links}: {q[:60]}'); continue
        if not any('Verified' in ln and 'Not verified' not in ln and '**Avoid' not in ln for ln in hit):
            problems += 1; print(f'{where}: saying is on a row not marked Verified (or marked Avoid): {q[:60]}')
    return problems

def check_map(path):
    rel = os.path.relpath(path, ROOT)
    V = {k: verses(os.path.join(ROOT, f)) for k, f in TEXTS.items()}
    F = {k: flagged(os.path.join(ROOT, f)) for k, f in TEXTS.items()}
    I = {k: index_refs(os.path.join(ROOT, f, 'README.md')) for k, f in TEXTS.items()}
    S = {k: statuses(os.path.join(ROOT, f)) for k, f in TEXTS.items()}
    problems, header, cites = 0, None, 0
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        where = f'{rel}:{n}'
        is_row = line.startswith('|')
        if is_row and 'Group-safe?' in line:
            header = split_cells(line); continue
        if not is_row:
            header = None
        cells = split_cells(line) if is_row else [line]
        for cell in cells:
            if 'sayings/' in cell:
                problems += check_saying_cell(where, cell)
                continue
            found = CITE.findall(cell)
            for text, ref, tag, quote in found:
                cites += 1
                label = f'{text} {ref}'
                ref = lookup_ref(text, ref)
                t = verse_text(V[text], [ref])
                if not t:
                    problems += 1; print(f'{where}: {label} not found in {TEXTS[text]}'); continue
                problems += check_quote(where, f'{label}', quote, t)
                dup = also_in(V[text], [ref], quote)
                if dup:
                    problems += report(f'{label} ambiguous', f'{where}: {label} quote also occurs in {dup} (negative control)')
                if tag in ('A', 'B') and ref not in I[text][tag]:
                    problems += 1; print(f'{where}: {label} tagged ({tag}) but not in its Index {tag}')
                if tag == 'A' and any(h == ref or covers(h, ref) for h in F[text]):
                    problems += 1; print(f'{where}: {label} tagged (A) but its verse is flagged "Do not use in groups"')
                if tag == 'A' and status_of(S[text], ref) not in GROUP_OK:
                    problems += 1; print(f'{where}: {label} tagged (A) but its status is {status_of(S[text], ref)}')
            cited = {q for *_, q in found}
            for q in QUOTE.findall(cell):
                if DEVA.search(q) and q not in cited:
                    problems += 1; print(f'{where}: Devanagari quote without a resolvable citation: {q[:60]}')
        if header and is_row and not set(line.strip()) <= set('|-: '):
            if len(cells) != len(header):
                problems += 1; print(f'{where}: {len(cells)} cells, header has {len(header)}'); continue
            best = cells[header.index('Best line')] if 'Best line' in header else cells[1]
            safe = cells[header.index('Group-safe?')]
            first = CITE.search(best)
            want = 'n/a' if not first else 'Yes' if first.group(3) == 'A' else 'Private'
            if not safe.startswith(want):
                problems += 1; print(f'{where}: Group-safe? says "{safe}", expected "{want}"')
    print(f'{rel}: {cites} scripture citation(s) checked', file=sys.stderr)
    return problems

def main(paths):
    if not paths:
        paths = sorted(glob.glob(f'{ROOT}/scriptures/**/README.md', recursive=True))
        if os.path.exists(f'{ROOT}/MAP.md'):
            paths.append(f'{ROOT}/MAP.md')
    problems = 0
    if not sys.argv[1:]:
        for f in sorted(set(TEXTS.values())):
            problems += check_statuses(os.path.join(ROOT, f))
            problems += check_shape(os.path.join(ROOT, f))
    for p in paths:
        p = os.path.abspath(p)
        problems += check_map(p) if os.path.basename(p) == 'MAP.md' else check_readme(p)
    if not sys.argv[1:]:
        for key in sorted(set(KNOWN.INDEX) - SEEN):
            problems += 1; print(f'stale known warning (no longer occurs; remove it from tools/known.py): {key}')
    print(f'{problems} problem(s)', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
