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

Usage: concept_review.py prepare <workdir>
       concept_review.py attack <workdir> [chunk ...]
       concept_review.py adjudicate <workdir>
       concept_review.py audit <workdir>       score the independent audit and record it
"""
import csv, glob, hashlib, json, os, re, sys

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
]
HARD_DECOYS = ('supplement',)  # chunks whose decoys reuse a proposer's real evidence word (the 2026-11-15 main run used a random word)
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
        want = max(5, round(len(props) * DECOY_SHARE))
        tries = 0
        while sum(1 for r in rows if r[0] == 'd') < want and tries < want * 50:
            tries += 1
            vid = ids_all[next(R) % len(ids_all)]
            pool = sorted(SUPPLEMENT_IDEAS) if name == 'supplement' else sorted(V)  # decoys use the same ideas as the real rows
            cid = pool[next(R) % len(pool)]
            body = norm(text[vid]['sa'])
            # a decoy is an idea nobody proposed for the verse whose keywords are absent from it
            if (vid, cid) in proposed or any(s in body for s in V[cid]['stems']):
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


def adjudicate(work):
    V = vocab(); text = {v['id']: v for v in verses()}
    out, report = [], {'decoy_limit': DECOY_LIMIT, 'chunks': {}}
    refuse = audit_refusals(work)
    for name, *_ in CHUNKS:
        props = [r for r in read_tsv(os.path.join(work, 'proposed', f'{name}.tsv'))[1:] if len(r) >= 3]
        att = read_tsv(os.path.join(work, 'attack', f'{name}.tsv'))[1:]
        key = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'key', f'{name}.tsv'))[1:])
        if not props:
            continue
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
        report['chunks'][name] = {'proposals': len(props), 'decoys': len(decoys), 'decoys_accepted': fooled,
                                  'decoy_rate': round(rate, 3), 'passed': passed, 'missing_verdicts': len(missing),
                                  'rounds': {k: {'decoys_accepted': r[2], 'missing_verdicts': len(r[1]), 'passed': r[4]} for k, r in rounds.items()},
                                  **counts}
    # Keyword baseline (VedAnvaya's "dumb baseline"): ideas whose stems occur in the verse.
    base = {(vid, cid) for vid, v in text.items() for cid, c in V.items() if any(s in norm(v['sa']) for s in c['stems'])}
    acc = {(r[0], r[1]) for r in out if r[3] == 'accepted'}
    report['baseline'] = {'baseline_tags': len(base), 'accepted_tags': len(acc), 'accepted_also_in_baseline': len(acc & base),
                          'accepted_not_in_baseline': len(acc - base)}
    out.sort(key=lambda r: (r[0], r[1]))
    clean = lambda s: re.sub(r'[\t\n]+', ' ', s).strip()
    with open(os.path.join(ROOT, 'docs', 'concepts', 'tags.tsv'), 'w', encoding='utf-8') as f:
        f.write('verse_id\tconcept\tevidence\tverdict\tproposer_reason\tadjudication\n')
        for r in out:
            f.write('\t'.join(clean(x) for x in r) + '\n')
    json.dump(report, open(os.path.join(ROOT, 'docs', 'concepts', 'review.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(report, ensure_ascii=False, indent=1))


AUDITS = ('audit', 'audit-supplement-2')  # one sample per tagging pass; every one must pass
SUPERSEDED = {  # failed audits stay on record in review.json, with what was done about them
    'audit-supplement': 'below the threshold (fear tags were often an aside); the supplement was re-attacked under a '
                        'stricter brief, the rows judged wrong were refused, and a fresh sample was audited',
}


def audit(work):
    """Score each independent audit: <work>/<name>/audit.tsv holds the rows shown to the auditor,
    <name>/judgments.tsv its verdicts, and key/<name>-key.tsv (kept out of the auditor's folder) marks
    each row s = a sampled accepted tag or d = a hard decoy (a real word of the verse with a far idea).
    Records every result and the SHA-256 of tags.tsv in review.json; passes only if each sample reaches
    AUDIT_MIN, catches every decoy, and every sampled tag is still accepted in tags.tsv."""
    tags_path = os.path.join(ROOT, 'docs', 'concepts', 'tags.tsv')
    live = {(r[0], r[1]) for r in read_tsv(tags_path)[1:] if len(r) > 3 and r[3] == 'accepted'}
    samples = {}
    for name in AUDITS + tuple(SUPERSEDED):
        rows = {r[0]: (r[1], r[2]) for r in read_tsv(os.path.join(work, name, 'audit.tsv'))[1:]}
        key = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'key', f'{name}-key.tsv'))[1:])
        jud = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, name, 'judgments.tsv'))[1:])
        s = [k for k, v in key.items() if v == 's']; d = [k for k, v in key.items() if v == 'd']
        stale = [k for k in s if jud.get(k) == 'correct' and rows[k] not in live]  # wrong ones are refused on purpose
        ok = sum(jud.get(k) == 'correct' for k in s); caught = sum(jud.get(k) == 'wrong' for k in d)
        p = ok / len(s); se = (p * (1 - p) / len(s)) ** 0.5
        samples[name] = {'sample_size': len(s), 'sample_correct': ok, 'precision': round(p, 3),
                         'ci95': [round(p - 1.96 * se, 3), round(p + 1.96 * se, 3)], 'hard_decoys': len(d),
                         'hard_decoys_caught': caught, 'unjudged': sum(k not in jud for k in key), 'stale': len(stale),
                         'passed': p >= AUDIT_MIN and caught == len(d) and not stale and all(k in jud for k in key)}
    path = os.path.join(ROOT, 'docs', 'concepts', 'review.json')
    report = json.load(open(path, encoding='utf-8'))
    report['audit'] = {'tags_sha256': hashlib.sha256(open(tags_path, 'rb').read()).hexdigest(), 'threshold': AUDIT_MIN,
                       'samples': {k: v for k, v in samples.items() if k in AUDITS},
                       'superseded': {k: dict(samples[k], action=SUPERSEDED[k]) for k in SUPERSEDED},
                       'passed': all(samples[k]['passed'] for k in AUDITS)}
    json.dump(report, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(report['audit'], indent=1))

if __name__ == '__main__':
    cmd, work = sys.argv[1], os.path.realpath(sys.argv[2])
    if work == ROOT or work.startswith(ROOT + os.sep):
        sys.exit('the work directory holds the decoy key: keep it outside the repository')
    if cmd == 'attack':
        attack(work, tuple(sys.argv[3:]))
    else:
        {'prepare': prepare, 'adjudicate': adjudicate, 'audit': audit}[cmd](work)
