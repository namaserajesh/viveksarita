#!/usr/bin/env python3
"""Concept tags: prepare the inputs, plant decoys, and adjudicate (Phase 2 of the graph).

The review follows the VedAnvaya write-up's propose, attack, adjudicate courtroom (2026-11-15;
Rajesh Namase, 2026-11-15: "Phase 1 + Phase 2"):

1. prepare     writes one input file per chunk of verses (id, Sanskrit, our meaning).
2. Proposers   (one model agent per chunk) suggest up to three ideas per verse from
               docs/concepts/vocabulary.tsv, each with the Sanskrit word that carries it.
3. attack      mixes every proposal with planted decoys (a wrong idea on a real verse), shuffles
               them, and writes one file per chunk for a separate attacker agent, which never sees
               which rows are decoys. The key stays outside the repo.
4. adjudicate  applies a fixed rule. A tag is accepted only if the attacker accepted it, its
               evidence word (3 or more letters) occurs in the verse, the idea is in the vocabulary,
               and the chunk's attacker gave a verdict on every row and accepted no more than
               DECOY_LIMIT of the decoys (a chunk with no decoys, missing verdicts or a higher rate is
               withheld). A stricter recheck round (verdicts/<chunk>.recheck.tsv) must pass the same
               control, and a tag then needs both rounds' accept. A sampled tag any audit judged wrong is
               refused. Writes docs/concepts/tags.tsv and docs/concepts/review.json.
5. audit       scores an independent auditor's judgments of a random sample (with hard decoys) and
               records the result, with the SHA-256 of tags.tsv, in review.json; build_graph.py ships
               tags only while that audit passed and the file is unchanged.

No step lets a model write a tag straight into the graph; build_graph.py reads only accepted rows.

Append passes (2026-11-16, Rajesh Namase: tag new verses in the same pull request). A later pass over
newly added verses cannot rerun the full adjudication, because that rebuilds tags.tsv from every earlier
chunk's work files. An append pass instead keeps every existing row unchanged, judges only its own
chunk with the same rule, and records the SHA-256 of the file it appended to. Its audit carries the
earlier audit results forward as recorded in review.json and passes only if (a) those passed, (b) the
file appended to is the one they audited, (c) the existing rows are still byte for byte the same, and
(d) the new pass's own sample passes. So every shipped tag stays covered by a passed audit.

Idea passes (2026-11-21, Rajesh Namase: Moksha in depth, six new ideas). An append pass may instead bring
new ideas to verses that already carry tags: IDEA_PASSES names the ideas it may use. Its base is every row
of an idea outside the pass (all existing rows, since the ideas are new), its proposals may name only the
pass's ideas, and its decoys draw on the same ideas. The append rule and the audit chain are unchanged.

Pair rows (2026-11-29, for the newtexts pass). A verse pass may also re-tag named (verse, idea) pairs on verses
that already carry other tags, such as a tag withdrawn after a print check whose verse keeps its other tags. The
ids file then lists such a verse as "<verse id><TAB><idea>,<idea>", and in/<pass>.tsv carries those ideas in a
fourth column, only_ideas. The pass owns every row on its plain (untagged) verses and only the named pairs on the
others; its first run refuses a plain verse that is already tagged or a named pair already in tags.tsv; proposals
on a pair verse may name only its listed ideas; and a decoy never repeats an existing tag. The base is every
other row, so the append rule and the audit chain are unchanged.

Usage: concept_review.py prepare <workdir>
       concept_review.py prepare-pass <workdir> <pass> <file of verse ids, one per line; a pair row is "<id><TAB><idea>,<idea>">
       concept_review.py attack <workdir> [chunk ...]
       concept_review.py adjudicate <workdir> [--append <pass>]
       concept_review.py audit <workdir> [--append <pass>]   score the independent audit and record it
       concept_review.py repair <verse id> <concept> <new evidence> <reason>   mend one tag's evidence word after a re-based reading
       concept_review.py withdraw <verse id> <concept> <reason>   remove one tag whose evidence left its verse after a text change
"""
import csv, glob, hashlib, importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOCAB = os.path.join(ROOT, 'docs', 'concepts', 'vocabulary.tsv')
GRAPH = os.path.join(ROOT, 'docs', 'graph.json')
DECOY_SHARE = 0.12   # decoys planted per proposal
DECOY_LIMIT = 0.10   # a chunk whose attacker accepts more than this share of decoys is withheld
AUDIT_MIN = 0.90     # tags ship only if an independent audit of a random sample finds this precision
CHUNKS = [  # (name, text, first ref, last ref) by file order; None means the whole text
    ('gita', 'Gita', None, None), ('uddhava-1', 'Uddhava', None, '11.17'), ('uddhava-2', 'Uddhava', '11.18', None),
    ('chanakya-vedic', 'Chanakya', None, None), ('vidura', 'Vidura', None, None),
    ('krishna', 'Krishna Niti', None, None), ('ramayana', 'Ramayana', None, None),
    ('supplement', None, None, None),  # cross-text pass for ideas added later; its verses are listed in in/supplement.tsv
    ('astrology', None, None, None),   # append pass, 2026-11-16: verses on astrology, prediction, fate and effort
    ('moksha', None, None, None),      # idea pass, 2026-11-21: six new ideas for the Moksha area on existing verses
    ('newtexts', None, None, None),    # append pass, 2026-11-29: the untagged texts plus three re-tagged Chanakya pairs
    ('vidura-print', None, None, None),  # append pass, 2026-12-31: pairs withdrawn when Vidura Niti moved to the 1907 print
]
APPEND_PASSES = ('astrology', 'moksha', 'newtexts', 'vidura-print')  # passes judged with adjudicate --append; their verses are listed in in/<pass>.tsv
IDEA_PASSES = {'moksha': ('atmajnana', 'dhyana', 'tyaga', 'guru', 'sthitaprajna', 'moksha')}  # new ideas on tagged verses
HARD_DECOYS = ('supplement', 'astrology', 'moksha', 'newtexts', 'vidura-print')  # chunks whose decoys reuse a proposer's real evidence word (the 2026-11-15 main run used a random word)
SUPPLEMENT_IDEAS = ('bhaya', 'shoka', 'manas', 'svadharma')  # added 2026-11-15 for life guidance
SUPPLEMENT_HINT = re.compile(r'fear|afraid|dread|terr|grie|sorrow|mourn|lament|weep|tears|mind|thought|restless|own duty|own path|own nature|one.s own', re.I)


def norm(s):
    return re.sub(r'[^ऀ-ॿ]|[।॥ऽ‌‍]', '', s)


def vocab():
    rows = list(csv.reader(open(VOCAB, encoding='utf-8'), delimiter='\t'))[1:]
    return {r[0]: {'sa': r[1], 'en': r[2], 'stems': [norm(x) for x in r[4].split(',') if norm(x)]} for r in rows}


def verses():
    data = json.load(open(GRAPH, encoding='utf-8'))
    return [n for n in data['nodes'] if n['type'] == 'verse']


def chapter_of(ref):
    m = re.match(r'(\d+\.\d+)', ref)
    return tuple(int(x) for x in m.group(1).split('.')) if m else None


def chunk_of(v):
    for name, text, lo, hi in CHUNKS:
        if name == 'chanakya-vedic' and v['text'] == 'Vedic':
            return name
        if text is None or v['text'] != text:
            continue
        c = chapter_of(v['ref'])
        if lo and (not c or c < chapter_of(lo)):
            continue
        if hi and c and c > chapter_of(hi):
            continue
        return name
    return None


def rng(seed):
    """A small deterministic generator (same numbers on every Python)."""
    x = seed & 0xFFFFFFFF
    while True:
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        yield x


def seed_of(name):
    return sum((i + 1) * ord(c) for i, c in enumerate(name))


def read_tsv(p):
    return list(csv.reader(open(p, encoding='utf-8'), delimiter='\t')) if os.path.exists(p) else []


def prepare(work):
    os.makedirs(os.path.join(work, 'in'), exist_ok=True)
    buckets = {}
    for v in sorted(verses(), key=lambda v: (v['file'], v['line'])):
        buckets.setdefault(chunk_of(v), []).append(v)
    for name, vs in buckets.items():
        with open(os.path.join(work, 'in', f'{name}.tsv'), 'w', encoding='utf-8') as f:
            f.write('verse_id\tsanskrit\tour_meaning\n')
            for v in vs:
                f.write(f"{v['id']}\t{v['sa'].replace(chr(10), ' / ')}\t{v['en']}\n")
        print(f'{name}: {len(vs)} verses')
    V = vocab()
    sup = [v for v in sorted(verses(), key=lambda v: (v['file'], v['line']))
           if SUPPLEMENT_HINT.search(v['en']) or any(s in norm(v['sa']) for c in SUPPLEMENT_IDEAS for s in V[c]['stems'])]
    with open(os.path.join(work, 'in', 'supplement.tsv'), 'w', encoding='utf-8') as f:
        f.write('verse_id\tsanskrit\tour_meaning\n')
        for v in sup:
            f.write(f"{v['id']}\t{v['sa'].replace(chr(10), ' / ')}\t{v['en']}\n")
    print(f'supplement: {len(sup)} candidate verses for {", ".join(SUPPLEMENT_IDEAS)}')


def prepare_pass(work, name, ids_file):
    """Input file for an append pass: the listed verses only, in file order."""
    if name not in APPEND_PASSES:
        sys.exit(f'{name} is not an append pass; add it to APPEND_PASSES and CHUNKS first')
    want, only = set(), {}
    for l in open(ids_file, encoding='utf-8'):
        vid, _, ideas = l.rstrip('\n').partition('\t')
        if vid.strip():
            want.add(vid.strip())
            if ideas.strip():   # a pair row: only these ideas on an already tagged verse
                only[vid.strip()] = ','.join(sorted({i.strip() for i in ideas.split(',') if i.strip()}))
    unknown = sorted({i for v in only.values() for i in v.split(',')} - set(vocab()))
    if unknown:
        sys.exit('ideas not in the vocabulary: ' + ', '.join(unknown))
    vs = [v for v in sorted(verses(), key=lambda v: (v['file'], v['line'])) if v['id'] in want]
    missing = sorted(want - {v['id'] for v in vs})
    if missing:
        sys.exit('not in docs/graph.json (run build_graph.py first): ' + ', '.join(missing))
    os.makedirs(os.path.join(work, 'in'), exist_ok=True)
    with open(os.path.join(work, 'in', f'{name}.tsv'), 'w', encoding='utf-8') as f:
        f.write('verse_id\tsanskrit\tour_meaning' + ('\tonly_ideas\n' if only else '\n'))
        for v in vs:
            tail = f"\t{only.get(v['id'], '')}" if only else ''
            f.write(f"{v['id']}\t{v['sa'].replace(chr(10), ' / ')}\t{v['en']}{tail}\n")
    print(f'{name}: {len(vs)} verses')


def attack(work, only=()):
    V = vocab(); text = {v['id']: v for v in verses()}
    os.makedirs(os.path.join(work, 'attack'), exist_ok=True); os.makedirs(os.path.join(work, 'key'), exist_ok=True)
    for name, *_ in CHUNKS:
        if only and name not in only:
            continue
        props = [r for r in read_tsv(os.path.join(work, 'proposed', f'{name}.tsv'))[1:] if len(r) >= 3]
        if not props:
            print(f'{name}: no proposals yet'); continue
        R = rng(seed_of(name))
        rows = [('p', r[0], r[1], r[2]) for r in props]
        proposed = {(r[0], r[1]) for r in props}
        ids = sorted({r[0] for r in props if r[0] in text})
        ids_all = sorted(r[0] for r in read_tsv(os.path.join(work, 'in', f'{name}.tsv'))[1:])
        # On a pair verse (one that keeps other tags) a decoy must not repeat a tag it already carries.
        held = ({(r[0], r[1]) for r in read_tsv(TAGS)[1:] if len(r) > 1}
                if name in APPEND_PASSES and _pass_pairs(work, name) else set())
        want = max(5, round(len(props) * DECOY_SHARE))
        tries = 0
        while sum(1 for r in rows if r[0] == 'd') < want and tries < want * 50:
            tries += 1
            vid = ids_all[next(R) % len(ids_all)]
            pool = (sorted(SUPPLEMENT_IDEAS) if name == 'supplement' else sorted(IDEA_PASSES[name]) if name in IDEA_PASSES
                    else sorted(V))  # decoys use the same ideas as the real rows
            cid = pool[next(R) % len(pool)]
            body = norm(text[vid]['sa'])
            # a decoy is an idea nobody proposed for the verse whose keywords are absent from it
            if (vid, cid) in proposed or (vid, cid) in held or any(s in body for s in V[cid]['stems']):
                continue
            words = [w for w in re.split(r'[\s/।॥]+', text[vid]['sa']) if len(norm(w)) >= 3]
            if name in HARD_DECOYS:  # a real carrying word from a proposal on this verse, paired with the wrong idea
                words = [r[2] for r in props if r[0] == vid] or []
            if not words:
                continue
            rows.append(('d', vid, cid, words[next(R) % len(words)]))
            proposed.add((vid, cid))
        order = sorted(range(len(rows)), key=lambda i: next(R))
        with open(os.path.join(work, 'attack', f'{name}.tsv'), 'w', encoding='utf-8') as fa, \
             open(os.path.join(work, 'key', f'{name}.tsv'), 'w', encoding='utf-8') as fk:
            fa.write('row\tverse_id\tconcept\tevidence\n'); fk.write('row\tkind\n')
            for n, i in enumerate(order, 1):
                kind, vid, cid, ev = rows[i]
                fa.write(f'{n}\t{vid}\t{cid}\t{ev}\n'); fk.write(f'{n}\t{kind}\n')
        print(f'{name}: {len(props)} proposals, {sum(1 for r in rows if r[0] == "d")} decoys')


def audit_refusals(work):
    """Sampled tags an independent audit judged wrong: (verse, idea) -> reason. A known error is refused
    even though the audit that found it is then no longer an estimate for the remaining tags."""
    out = {}
    for k in sorted(glob.glob(os.path.join(work, 'key', 'audit*-key.tsv'))):
        name = os.path.basename(k)[:-len('-key.tsv')]
        rows = {r[0]: (r[1], r[2]) for r in read_tsv(os.path.join(work, name, 'audit.tsv'))[1:]}
        jud = {r[0]: r for r in read_tsv(os.path.join(work, name, 'judgments.tsv'))[1:]}
        for r in read_tsv(k)[1:]:
            if r[1] == 's' and r[0] in jud and jud[r[0]][1] == 'wrong':
                out[rows[r[0]]] = f'judged wrong by {name}: ' + (jud[r[0]][2] if len(jud[r[0]]) > 2 else '')
    return out


def _judge(work, name, V, text, refuse):
    """Apply the fixed rule to one chunk: (rows, report entry), or None when it has no proposals."""
    props = [r for r in read_tsv(os.path.join(work, 'proposed', f'{name}.tsv'))[1:] if len(r) >= 3]
    att = read_tsv(os.path.join(work, 'attack', f'{name}.tsv'))[1:]
    key = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'key', f'{name}.tsv'))[1:])
    if not props:
        return None
    decoys = [r[0] for r in att if key.get(r[0]) == 'd']
    # Every attack round on the chunk (the first, then any stricter recheck) must pass its own decoy
    # control, and a tag ships only if every round accepted it.
    rounds = {}
    for rname in ('', '.recheck'):
        path = os.path.join(work, 'verdicts', f'{name}{rname}.tsv')
        if rname and not os.path.exists(path):
            continue
        verdict = {r[0]: (r[1].strip().lower(), r[2] if len(r) > 2 else '') for r in read_tsv(path)[1:] if len(r) >= 2}
        missing = [r[0] for r in att if r[0] not in verdict]
        fooled = sum(1 for d in decoys if verdict.get(d, ('',))[0] == 'accept')
        rate = fooled / len(decoys) if decoys else 1.0
        rounds[rname or 'first'] = (verdict, missing, fooled, rate, not missing and rate <= DECOY_LIMIT)
    passed = all(r[4] for r in rounds.values())
    missing = [m for r in rounds.values() for m in r[1]]
    fooled = max(r[2] for r in rounds.values()); rate = max(r[3] for r in rounds.values())
    by_pair = {(r[1], r[2]): r[0] for r in att if key.get(r[0]) == 'p'}
    counts = {'accepted': 0, 'refused': 0, 'withheld': 0}
    out = []
    for r in props:
        vid, cid, ev, why = r[0], r[1], r[2], (r[3] if len(r) > 3 else '')
        row = by_pair.get((vid, cid))
        seen = [r[0].get(row, ('', 'no verdict')) for r in rounds.values()]
        v_ok = 'accept' if all(v[0] == 'accept' for v in seen) else 'reject'
        v_why = next((v[1] for v in reversed(seen) if v[0] != 'accept'), seen[-1][1])
        if vid not in text or cid not in V:
            res, reason = 'refused', 'unknown verse or idea'
        elif len(norm(ev)) < 3 or norm(ev) not in norm(text[vid]['sa']):
            res, reason = 'refused', 'evidence word not in the verse'
        elif not passed:
            res, reason = 'withheld', f'attacker failed the decoy control ({fooled}/{len(decoys)})' if not missing else 'attacker left rows without a verdict'
        elif (vid, cid) in refuse:
            res, reason = 'refused', refuse[(vid, cid)]
        elif v_ok == 'accept':
            res, reason = 'accepted', v_why
        else:
            res, reason = 'refused', v_why or 'attacker rejected'
        counts[res] += 1
        out.append((vid, cid, ev, res, why, reason))
    entry = {'proposals': len(props), 'decoys': len(decoys), 'decoys_accepted': fooled,
             'decoy_rate': round(rate, 3), 'passed': passed, 'missing_verdicts': len(missing),
             'rounds': {k: {'decoys_accepted': r[2], 'missing_verdicts': len(r[1]), 'passed': r[4]} for k, r in rounds.items()},
             **counts}
    return out, entry


def _baseline(V, text, accepted):
    """Keyword baseline (VedAnvaya's "dumb baseline"): ideas whose stems occur in the verse."""
    base = {(vid, cid) for vid, v in text.items() for cid, c in V.items() if any(s in norm(v['sa']) for s in c['stems'])}
    return {'baseline_tags': len(base), 'accepted_tags': len(accepted), 'accepted_also_in_baseline': len(accepted & base),
            'accepted_not_in_baseline': len(accepted - base)}


TAGS = os.path.join(ROOT, 'docs', 'concepts', 'tags.tsv')
REVIEW = os.path.join(ROOT, 'docs', 'concepts', 'review.json')
HEADER = 'verse_id\tconcept\tevidence\tverdict\tproposer_reason\tadjudication\n'
clean = lambda s: re.sub(r'[\t\n]+', ' ', s).strip()


def _sha(data):
    return hashlib.sha256(data.encode('utf-8') if isinstance(data, str) else data).hexdigest()


def _pass_ids(work, name):
    return {r[0] for r in read_tsv(os.path.join(work, 'in', f'{name}.tsv'))[1:] if r}


def _pass_pairs(work, name):
    """A pass's pair rows: verse -> the only ideas it may re-tag there (in/<pass>.tsv, fourth column)."""
    return {r[0]: set(r[3].split(',')) for r in read_tsv(os.path.join(work, 'in', f'{name}.tsv'))[1:]
            if len(r) > 3 and r[3].strip()}


def _own_rows(name, work):
    """Which rows a pass owns: a verse pass's are those on its verses; an idea pass's are those on its verses with
    one of its ideas."""
    ids = _pass_ids(work, name)
    if not ids:
        sys.exit(f'no in/{name}.tsv in the work directory; run prepare-pass first')
    ideas = IDEA_PASSES.get(name)
    if ideas:
        return lambda f: f[0] in ids and f[1] in ideas
    pairs = _pass_pairs(work, name)
    return lambda f: f[0] in ids and (f[0] not in pairs or f[1] in pairs[f[0]])


def _base_of(text, own):
    """A tags.tsv text without the rows `own` selects: (rows, text)."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0] != HEADER:
        sys.exit('tags.tsv header changed; refusing to append')
    base = [l for l in lines[1:] if not own(l.split('\t', 2))]
    return base, HEADER + ''.join(base)


def _split_base(name, work):
    """tags.tsv without the pass's own rows: the file the pass appends to, rebuilt exactly."""
    return _base_of(open(TAGS, encoding='utf-8').read(), _own_rows(name, work))


def _unrepaired(text, repairs):
    """tags.tsv text as it stood before the logged repairs: each repaired row's evidence put back and each withdrawn
    row (kind "withdraw", logged with its full text and line) put back where it stood, newest first."""
    import bisect
    lines = text.splitlines(keepends=True)
    for r in reversed(repairs):
        if r.get('kind') == 'withdraw':
            # Back into its sorted place (tags.tsv is sorted and unique by verse and idea), not by its old line
            # number, which is wrong in a pass's base and after later changes.
            keys = [tuple(l.split('\t', 2)[:2]) for l in lines[1:]]
            if keys != sorted(keys):
                sys.exit('tags.tsv is not sorted by verse and idea; a withdrawn row cannot be put back')
            lines.insert(1 + bisect.bisect_left(keys, (r['verse'], r['concept'])), r['row'])
            continue
        for i, line in enumerate(lines):
            f = line.rstrip('\n').split('\t')
            if f[:2] == [r['verse'], r['concept']] and len(f) > 2 and f[2] == r['new_evidence']:
                f[2] = r['old_evidence']
                lines[i] = '\t'.join(f) + '\n'
    return ''.join(lines)


def _base_matches(recorded, report, name, work):
    """A pass's base is unchanged if it hashes to what the pass recorded, or does once the newest logged repairs
    (which change one evidence word each, never a verdict) and withdrawals (which remove one row each) are undone.
    The undo runs on the whole file and the pass's own rows are split off after it, so a withdrawn row goes back
    where it belongs even when it was one of the pass's own; only a suffix of the history is undone, since changes
    logged before the pass recorded its base are already in that base."""
    repairs = report.get('audit', {}).get('repairs', [])
    whole, own = open(TAGS, encoding='utf-8').read(), _own_rows(name, work)
    return any(_sha(_base_of(_unrepaired(whole, repairs[k:]), own)[1]) == recorded for k in range(len(repairs), -1, -1))


def _distance(a, b):
    """Levenshtein distance between two short words."""
    row = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, cb in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (ca != cb))
    return row[-1]


def adjudicate(work, append=None):
    V = vocab(); text = {v['id']: v for v in verses()}
    refuse = audit_refusals(work)
    if append:
        if append not in APPEND_PASSES:
            sys.exit(f'{append} is not an append pass')
        base_lines, base_text = _split_base(append, work)
        report = json.load(open(REVIEW, encoding='utf-8'))
        rec = report.setdefault('append', {}).get(append, {})
        base_sha = _sha(base_text)
        ids = _pass_ids(work, append)
        if rec and not _base_matches(rec.get('base_tags_sha256'), report, append, work):
            sys.exit('the rows this pass appends to changed since its first run; refusing to append')
        prior = rec.get('prior_audit') or report.get('audit', {})
        ideas = IDEA_PASSES.get(append)
        if not rec:
            rows_now = [l.split('\t', 2) for l in open(TAGS, encoding='utf-8').readlines()[1:]]
            if ideas:   # an idea pass brings new ideas: no row may carry them yet
                tagged = sorted({f[1] for f in rows_now if f[1] in ideas})
                if tagged:
                    sys.exit(f'idea passes take new ideas only; already in tags.tsv: {", ".join(tagged)}')
            else:
                pairs = _pass_pairs(work, append)
                tagged = sorted((ids - set(pairs)) & {f[0] for f in rows_now})
                if tagged:
                    sys.exit(f'append passes take new verses only; already tagged: {", ".join(tagged[:5])}')
                held = sorted(f'{f[0]} {f[1]}' for f in rows_now if f[0] in pairs and f[1] in pairs[f[0]])
                if held:
                    sys.exit(f'pair rows re-tag absent pairs only; already in tags.tsv: {", ".join(held[:5])}')
            if prior.get('passed') is not True or prior.get('tags_sha256') != base_sha:
                sys.exit('tags.tsv is not a file whose last audit passed; append only onto an audited file')
        judged = _judge(work, append, V, text, refuse)
        if judged is None:
            sys.exit(f'{append}: no proposals yet')
        rows, entry = judged
        stray = sorted({r[0] for r in rows} - ids)  # written rows outside the pass would be read as base later
        if stray:
            sys.exit(f'proposals name verses outside in/{append}.tsv; fix proposed/{append}.tsv: {", ".join(stray[:5])}')
        pairs = _pass_pairs(work, append)
        offpair = sorted(f'{r[0]} {r[1]}' for r in rows if r[0] in pairs and r[1] not in pairs[r[0]])
        if offpair:
            sys.exit(f'proposals on pair verses name ideas not listed for them; fix proposed/{append}.tsv: {", ".join(offpair[:5])}')
        foreign = sorted({r[1] for r in rows} - set(ideas)) if ideas else []
        if foreign:
            sys.exit(f'proposals name ideas outside the pass ({", ".join(ideas)}); fix proposed/{append}.tsv: {", ".join(foreign)}')
        clash = {(r[0], r[1]) for r in rows} & {tuple(l.split('\t', 2)[:2]) for l in base_lines}
        if clash:
            sys.exit(f'{len(clash)} new rows repeat an existing (verse, idea) pair: {sorted(clash)[:3]}')
        new_lines = ['\t'.join(clean(x) for x in r) + '\n' for r in rows]
        merged = sorted(base_lines + new_lines, key=lambda l: tuple(l.split('\t', 2)[:2]))
        open(TAGS, 'w', encoding='utf-8').write(HEADER + ''.join(merged))
        report.setdefault('chunks', {})[append] = entry
        # A rerun keeps the first run's base: the base its audit covered, which _base_matches compares against.
        report['append'][append] = {'base_tags_sha256': rec.get('base_tags_sha256', base_sha),
                                    'base_rows': rec.get('base_rows', len(base_lines)),
                                    'new_rows': len(new_lines), 'prior_audit': prior}
        acc = {tuple(l.split('\t', 4)[:2]) for l in merged if l.split('\t', 4)[3] == 'accepted'}
        report['baseline'] = _baseline(V, text, acc)
        json.dump(report, open(REVIEW, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        print(json.dumps({'chunk': entry, 'append': {k: v for k, v in report['append'][append].items() if k != 'prior_audit'}},
                         ensure_ascii=False, indent=1))
        return
    out, report = [], {'decoy_limit': DECOY_LIMIT, 'chunks': {}}
    for name, *_ in CHUNKS:
        judged = _judge(work, name, V, text, refuse)
        if judged is None:
            continue
        rows, entry = judged
        out.extend(rows)
        report['chunks'][name] = entry
    report['baseline'] = _baseline(V, text, {(r[0], r[1]) for r in out if r[3] == 'accepted'})
    out.sort(key=lambda r: (clean(r[0]), clean(r[1])))   # sorted as written, so the file is sorted by verse and idea
    with open(TAGS, 'w', encoding='utf-8') as f:
        f.write(HEADER)
        for r in out:
            f.write('\t'.join(clean(x) for x in r) + '\n')
    json.dump(report, open(REVIEW, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(report, ensure_ascii=False, indent=1))


AUDITS = ('audit', 'audit-supplement-2')  # one sample per tagging pass of the full run; every one must pass
SUPERSEDED = {  # failed audits stay on record in review.json, with what was done about them
    'audit-supplement': 'below the threshold (fear tags were often an aside); the supplement was re-attacked under a '
                        'stricter brief, the rows judged wrong were refused, and a fresh sample was audited',
}


def _score(work, name, live):
    """Score one independent audit sample from <work>/<name>/ and key/<name>-key.tsv."""
    rows = {r[0]: (r[1], r[2]) for r in read_tsv(os.path.join(work, name, 'audit.tsv'))[1:]}
    key = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'key', f'{name}-key.tsv'))[1:])
    jud = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, name, 'judgments.tsv'))[1:])
    s = [k for k, v in key.items() if v == 's']; d = [k for k, v in key.items() if v == 'd']
    if not s:
        sys.exit(f'{name}: no sampled rows found in {os.path.join(work, "key", name + "-key.tsv")}')
    # A tag withdrawn after its verse's text changed (logged in audit.repairs) is gone on purpose, like a refused one:
    # it is reported, not counted as stale.
    gone = {(r['verse'], r['concept']) for r in json.load(open(REVIEW, encoding='utf-8')).get('audit', {}).get('repairs', [])
            if r.get('kind') == 'withdraw'} if os.path.exists(REVIEW) else set()
    stale = [k for k in s if jud.get(k) == 'correct' and rows[k] not in live and rows[k] not in gone]  # wrong ones are refused on purpose
    withdrawn = [k for k in s if rows[k] not in live and rows[k] in gone]
    ok = sum(jud.get(k) == 'correct' for k in s); caught = sum(jud.get(k) == 'wrong' for k in d)
    p = ok / len(s); se = (p * (1 - p) / len(s)) ** 0.5
    return {'sample_size': len(s), 'sample_correct': ok, 'precision': round(p, 3),
            'ci95': [round(p - 1.96 * se, 3), round(p + 1.96 * se, 3)], 'hard_decoys': len(d),
            'hard_decoys_caught': caught, 'unjudged': sum(k not in jud for k in key), 'stale': len(stale),
            'withdrawn': len(withdrawn),
            'passed': p >= AUDIT_MIN and caught == len(d) and not stale and all(k in jud for k in key)}


def audit(work, append=None):
    """Score each independent audit: <work>/<name>/audit.tsv holds the rows shown to the auditor,
    <name>/judgments.tsv its verdicts, and key/<name>-key.tsv (kept out of the auditor's folder) marks
    each row s = a sampled accepted tag or d = a hard decoy (a real word of the verse with a far idea).
    Records every result and the SHA-256 of tags.tsv in review.json; passes only if each sample reaches
    AUDIT_MIN, catches every decoy, and every sampled tag is still accepted in tags.tsv.
    With --append, earlier samples are carried forward from review.json and only audit-<pass> is scored."""
    live = {(r[0], r[1]) for r in read_tsv(TAGS)[1:] if len(r) > 3 and r[3] == 'accepted'}
    report = json.load(open(REVIEW, encoding='utf-8'))
    if append:
        rec = report.get('append', {}).get(append)
        if not rec:
            sys.exit(f'run adjudicate --append {append} first')
        prior = rec['prior_audit']
        name = f'audit-{append}'
        new = _score(work, name, live)
        checks = {'prior_audit_passed': prior.get('passed') is True,
                  'appended_to_audited_file': prior.get('tags_sha256') == rec['base_tags_sha256'],
                  'existing_rows_unchanged': _base_matches(rec['base_tags_sha256'], report, append, work)}
        superseded = dict(prior.get('superseded', {}))
        for k, v in report.get('audit', {}).get('superseded', {}).items():  # failed append audits recorded earlier
            superseded.setdefault(k, v)
        last = report.get('audit', {}).get('samples', {}).get(name)
        if last and last.get('passed') is False:  # a failed run of this pass stays on record, as audit-supplement did
            n = sum(1 for k in superseded if k.startswith(f'{name}-failed')) + 1
            superseded[f'{name}-failed-{n}'] = dict(last, action='failed append audit; rows judged wrong were refused '
                                                                  'and the pass re-adjudicated before this run')
        report['audit'] = {'tags_sha256': _sha(open(TAGS, 'rb').read()), 'threshold': AUDIT_MIN,
                           'samples': dict(prior.get('samples', {}), **{name: new}),
                           'superseded': superseded,
                           'carried_forward': sorted(prior.get('samples', {})), 'append_checks': checks,
                           'repairs': report.get('audit', {}).get('repairs', []),
                           'passed': all(checks.values()) and new['passed']}
    else:
        samples = {name: _score(work, name, live) for name in AUDITS + tuple(SUPERSEDED)}
        report['audit'] = {'tags_sha256': _sha(open(TAGS, 'rb').read()), 'threshold': AUDIT_MIN,
                           'samples': {k: v for k, v in samples.items() if k in AUDITS},
                           'superseded': {k: dict(samples[k], action=SUPERSEDED[k]) for k in SUPERSEDED},
                           'repairs': report.get('audit', {}).get('repairs', []),   # history; this audit covers the file as it is
                           'passed': all(samples[k]['passed'] for k in AUDITS)}
    json.dump(report, open(REVIEW, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(report['audit'], indent=1))


STALE_EVIDENCE = 'no longer occurs in'   # build_graph.py's message for an accepted tag whose evidence left its verse


def _verse_texts():
    """Verse id -> stored text, built from the source files by build_graph.py itself (not from docs/graph.json, which
    cannot be rebuilt while a tag's evidence has left its verse). Any build problem other than such stale evidence
    stops the caller: a repair or withdrawal must start from an otherwise sound library."""
    spec = importlib.util.spec_from_file_location('build_graph', os.path.join(ROOT, 'tools', 'build_graph.py'))
    bg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bg)
    _, nodes, _ = bg.build()
    other = [e for e in bg.ERRORS if not (e.startswith('docs/concepts/tags.tsv:') and STALE_EVIDENCE in e)]
    if other:
        sys.exit('the library has other build problems; fix them first:\n' + '\n'.join(other[:10]))
    nodes = nodes.values() if isinstance(nodes, dict) else nodes
    return {n['id']: n.get('sa', '') for n in nodes if n.get('type') == 'verse'}


def _audited_tags(report):
    """The bytes of tags.tsv, refusing unless they are the file the last passed audit (or repair) recorded."""
    before = open(TAGS, 'rb').read()
    audit_rec = report.get('audit', {})
    if audit_rec.get('passed') is not True or audit_rec.get('tags_sha256') != _sha(before):
        sys.exit('tags.tsv is not the file the last passed audit recorded; a repair cannot start from it')
    return before, audit_rec


def withdraw(verse_id, concept, reason):
    """Remove one accepted tag whose audited evidence has left its verse (a print check or re-base changed the words),
    without a new audit. Removing a tag only narrows what the audit covered: every remaining row stays byte for byte
    as audited. Allowed only from the file the last passed audit (or repair) recorded, for exactly one accepted row,
    and only when its evidence no longer occurs in the verse; a tag whose evidence is still there is a judgment for a
    retag pass, not for this. The new SHA-256 and the withdrawal are written to the audit record."""
    report = json.load(open(REVIEW, encoding='utf-8'))
    before, audit_rec = _audited_tags(report)
    text = _verse_texts().get(verse_id)
    if text is None:
        sys.exit(f'unknown verse {verse_id!r}')
    lines = before.decode('utf-8').splitlines(keepends=True)
    hits = [i for i, l in enumerate(lines[1:], 1) if l.split('\t')[:2] == [verse_id, concept]]
    if len(hits) != 1:
        sys.exit(f'{len(hits)} rows for {verse_id} / {concept}; a withdrawal removes exactly one')
    i = hits[0]
    f = lines[i].rstrip('\n').split('\t')
    if len(f) < 4 or f[3] != 'accepted':
        sys.exit(f'line {i + 1} is not an accepted tag')
    if norm(f[2]) in norm(text):
        sys.exit(f'the audited evidence {f[2]!r} still occurs in the verse; a withdrawal is only for evidence that left it')
    removed = lines.pop(i)
    after = ''.join(lines).encode('utf-8')
    if after.count(b'\n') != before.count(b'\n') - 1 or before.decode('utf-8').replace(removed, '', 1).encode('utf-8') != after:
        sys.exit('the withdrawal would change more than one row; nothing written')
    open(TAGS, 'wb').write(after)
    # Logged with the repairs, in one ordered history that every audit carries forward, so an append pass's
    # "existing rows unchanged" check can undo it (_unrepaired puts the row back where it stood).
    audit_rec.setdefault('repairs', []).append({
        'kind': 'withdraw', 'line': i + 1, 'verse': verse_id, 'concept': concept, 'evidence': f[2], 'row': removed,
        'from_sha256': _sha(before), 'to_sha256': _sha(after), 'reason': reason})
    audit_rec['tags_sha256'] = _sha(after)
    report['audit'] = audit_rec
    json.dump(report, open(REVIEW, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(f'line {i + 1}: withdrew {verse_id} / {concept}; audit now records {_sha(after)[:12]}')


def repair(verse_id, concept, evidence, reason):
    """Mend one accepted tag after its verse's stored text changed (a re-based reading), without a new audit.
    Only the evidence word may change: the same verse, the same idea, the same verdict and every other byte of
    tags.tsv stay as audited. Allowed only when the file is the one the last passed audit (or repair) recorded,
    the old word no longer occurs in the verse, and the new word (3 or more letters) does. The new SHA-256 is
    written to the audit with the repair on record, so build_graph.py keeps shipping tags. A rerun of an earlier
    append pass's audit would now see a changed base row; the record names the repair for that reader."""
    report = json.load(open(REVIEW, encoding='utf-8'))
    before, audit_rec = _audited_tags(report)
    text = _verse_texts().get(verse_id)   # read from the source files, so a stale tag cannot block its own repair
    if text is None:
        sys.exit(f'unknown verse {verse_id!r}')
    lines = before.decode('utf-8').splitlines(keepends=True)
    hits = [i for i, l in enumerate(lines[1:], 1) if l.split('\t')[:2] == [verse_id, concept]]
    if len(hits) != 1:
        sys.exit(f'{len(hits)} rows for {verse_id} / {concept}; a repair mends exactly one')
    i = hits[0]
    f = lines[i].rstrip('\n').split('\t')
    if f[3] != 'accepted':
        sys.exit(f'line {i + 1} is {f[3]!r}, not an accepted tag')
    old, new = f[2], evidence.strip()
    if new != clean(new) or not re.fullmatch(r'[\u0900-\u097f]+', new):   # no tab, newline, space or other script
        sys.exit('the new evidence must be one Devanagari word, as written in the verse')
    if _distance(norm(old), norm(new)) > 1:   # a repair follows a changed reading (one sign); it does not pick a new word
        sys.exit(f'{new!r} is not a small change from {old!r}; retag the verse instead')
    if len(norm(new)) < 3 or norm(new) not in norm(text):
        sys.exit(f'{new!r} does not occur in the stored text of {verse_id}')
    if norm(old) in norm(text):
        sys.exit(f'the audited word {old!r} still occurs in the verse; nothing to repair')
    kept = f[:2] + f[3:]
    f[2] = new
    lines[i] = '\t'.join(f) + '\n'
    after = ''.join(lines).encode('utf-8')
    g = lines[i].rstrip('\n').split('\t')
    if len(g) != len(f) or g[:2] + g[3:] != kept or after.count(b'\n') != before.count(b'\n'):
        sys.exit('the repair would change more than one evidence word; nothing written')
    open(TAGS, 'wb').write(after)
    audit_rec.setdefault('repairs', []).append({
        'line': i + 1, 'verse': verse_id, 'concept': concept, 'old_evidence': old, 'new_evidence': new,
        'from_sha256': _sha(before), 'to_sha256': _sha(after), 'reason': reason})
    audit_rec['tags_sha256'] = _sha(after)
    report['audit'] = audit_rec
    json.dump(report, open(REVIEW, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(f'line {i + 1}: {old} -> {new}; audit now records {_sha(after)[:12]}')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'repair':   # needs no work directory: it reads the repo's own files
        if len(sys.argv) != 6:
            sys.exit('usage: concept_review.py repair <verse id> <concept> <new evidence> <reason>')
        repair(*sys.argv[2:6])
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == 'withdraw':
        if len(sys.argv) != 5:
            sys.exit('usage: concept_review.py withdraw <verse id> <concept> <reason>')
        withdraw(*sys.argv[2:5])
        sys.exit(0)
    cmd, work = sys.argv[1], os.path.realpath(sys.argv[2])
    if work == ROOT or work.startswith(ROOT + os.sep):
        sys.exit('the work directory holds the decoy key: keep it outside the repository')
    rest = sys.argv[3:]
    if '--append' in rest and rest.index('--append') + 1 >= len(rest):
        sys.exit('--append needs a pass name')
    append = rest[rest.index('--append') + 1] if '--append' in rest else None  # one append pass at a time
    if cmd == 'attack':
        attack(work, tuple(rest))
    elif cmd == 'prepare-pass':
        prepare_pass(work, rest[0], rest[1])
    elif cmd in ('adjudicate', 'audit'):
        {'adjudicate': adjudicate, 'audit': audit}[cmd](work, append)
    else:
        {'prepare': prepare}[cmd](work)
