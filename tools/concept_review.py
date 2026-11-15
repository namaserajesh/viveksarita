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
               evidence word occurs in the verse, the idea is in the vocabulary, and the chunk's
               attacker accepted no more than DECOY_LIMIT of the decoys (otherwise every tag in
               the chunk is withheld). Writes docs/concepts/tags.tsv and docs/concepts/review.json.

No step lets a model write a tag straight into the graph; build_graph.py reads only accepted rows.

Usage: concept_review.py prepare <workdir>
       concept_review.py attack <workdir> [chunk ...]
       concept_review.py adjudicate <workdir>
       concept_review.py audit <workdir>       score the independent audit and record it
"""
import csv, json, os, re, sys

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
]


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
        if v['text'] != text:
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
        ids_all = sorted(v['id'] for v in text.values() if chunk_of(v) == name)
        want = max(5, round(len(props) * DECOY_SHARE))
        tries = 0
        while sum(1 for r in rows if r[0] == 'd') < want and tries < want * 50:
            tries += 1
            vid = ids_all[next(R) % len(ids_all)]
            cid = sorted(V)[next(R) % len(V)]
            body = norm(text[vid]['sa'])
            # a decoy is an idea nobody proposed for the verse whose keywords are absent from it
            if (vid, cid) in proposed or any(s in body for s in V[cid]['stems']):
                continue
            words = [w for w in re.split(r'[\s/।॥]+', text[vid]['sa']) if len(norm(w)) >= 3]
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


def adjudicate(work):
    V = vocab(); text = {v['id']: v for v in verses()}
    out, report = [], {'decoy_limit': DECOY_LIMIT, 'chunks': {}}
    for name, *_ in CHUNKS:
        props = [r for r in read_tsv(os.path.join(work, 'proposed', f'{name}.tsv'))[1:] if len(r) >= 3]
        att = read_tsv(os.path.join(work, 'attack', f'{name}.tsv'))[1:]
        key = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'key', f'{name}.tsv'))[1:])
        verdict = {r[0]: (r[1].strip().lower(), r[2] if len(r) > 2 else '') for r in read_tsv(os.path.join(work, 'verdicts', f'{name}.tsv'))[1:] if len(r) >= 2}
        if not props:
            continue
        decoys = [r[0] for r in att if key.get(r[0]) == 'd']
        missing = [r[0] for r in att if r[0] not in verdict]
        fooled = sum(1 for d in decoys if verdict.get(d, ('',))[0] == 'accept')
        rate = fooled / len(decoys) if decoys else 1.0
        passed = not missing and rate <= DECOY_LIMIT
        by_pair = {(r[1], r[2]): r[0] for r in att if key.get(r[0]) == 'p'}
        counts = {'accepted': 0, 'refused': 0, 'withheld': 0}
        for r in props:
            vid, cid, ev, why = r[0], r[1], r[2], (r[3] if len(r) > 3 else '')
            row = by_pair.get((vid, cid))
            v_ok, v_why = verdict.get(row, ('', 'no verdict'))
            if vid not in text or cid not in V:
                res, reason = 'refused', 'unknown verse or idea'
            elif not norm(ev) or norm(ev) not in norm(text[vid]['sa']):
                res, reason = 'refused', 'evidence word not in the verse'
            elif not passed:
                res, reason = 'withheld', f'attacker failed the decoy control ({fooled}/{len(decoys)})' if not missing else 'attacker left rows without a verdict'
            elif v_ok == 'accept':
                res, reason = 'accepted', v_why
            else:
                res, reason = 'refused', v_why or 'attacker rejected'
            counts[res] += 1
            out.append((vid, cid, ev, res, why, reason))
        report['chunks'][name] = {'proposals': len(props), 'decoys': len(decoys), 'decoys_accepted': fooled,
                                  'decoy_rate': round(rate, 3), 'passed': passed, 'missing_verdicts': len(missing), **counts}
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


def audit(work):
    """Score an independent audit (audit/judgments.tsv against audit/key.tsv: s = a sampled accepted tag,
    d = a hard decoy keeping a real word of the verse with a far idea) and record it in review.json."""
    key = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'audit', 'key.tsv'))[1:])
    jud = dict((r[0], r[1]) for r in read_tsv(os.path.join(work, 'audit', 'judgments.tsv'))[1:])
    s = [k for k, v in key.items() if v == 's']; d = [k for k, v in key.items() if v == 'd']
    ok = sum(jud.get(k) == 'correct' for k in s); caught = sum(jud.get(k) == 'wrong' for k in d)
    p = ok / len(s); se = (p * (1 - p) / len(s)) ** 0.5
    path = os.path.join(ROOT, 'docs', 'concepts', 'review.json')
    report = json.load(open(path, encoding='utf-8'))
    report['audit'] = {'sample_size': len(s), 'sample_correct': ok, 'precision': round(p, 3),
                       'ci95': [round(p - 1.96 * se, 3), round(p + 1.96 * se, 3)], 'hard_decoys': len(d),
                       'hard_decoys_caught': caught, 'threshold': AUDIT_MIN, 'passed': p >= AUDIT_MIN and caught == len(d)}
    json.dump(report, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(report['audit']))


if __name__ == '__main__':
    cmd, work = sys.argv[1], os.path.abspath(sys.argv[2])
    if cmd == 'attack':
        attack(work, tuple(sys.argv[3:]))
    else:
        {'prepare': prepare, 'adjudicate': adjudicate, 'audit': audit}[cmd](work)
