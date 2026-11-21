"""The content audit and the build manifest every build writes (_site/build-manifest.json).

The audit counts what the library holds, from docs/graph.json and the registry: verses by text and status, how
many are fit for guidance, how many wait on review, which texts are released, verses by source edition, and two
counts that must be 0: verses whose source edition (their own Edition line, else their text's first edition) is
not in docs/editions.json, and broken relationships (an edge or a ladder step that points at
no node). tools/check_site.py --strict fails when either is not 0.

The manifest says what the build was made from and what it made: the git trees of the content (scriptures/,
docs/, sayings/, MAP.md) and of the code (tools/, web/), whether either had uncommitted changes, the build's
options, the audit, and a sha256 for every file written, the answer service's pack.txt and library.mjs included. Nothing in it reads the clock, so two builds of the same
inputs give the same bytes.
"""
import collections
import hashlib
import json
import os
import subprocess

from . import texts

CONTENT = ('scriptures', 'docs', 'sayings', 'MAP.md')
CODE = ('tools', 'web')
PENDING = ('doubtful', 'single-source')    # statuses that wait on review
STATUS_ORDER = ('print-checked', 'witness-checked', 'single-source', 'doubtful')
NAME = 'build-manifest.json'
SERVICE = ('library.mjs', 'pack.txt')   # written beside the site, for the answer service


def _git(root, *args):
    try:
        out = subprocess.run(['git', '-C', root, *args], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.strip()


def revision(root, paths):
    """The git object of each path at HEAD, and whether any of them has uncommitted changes (None without git)."""
    out = {p: _git(root, 'rev-parse', f'HEAD:{p}') for p in paths}
    status = _git(root, 'status', '--porcelain', '--', *paths)
    out['uncommitted'] = None if status is None else bool(status)
    return out


def audit(root):
    """The content audit, from the whole graph (released or not) and the registry."""
    graph = json.load(open(os.path.join(root, 'docs', 'graph.json'), encoding='utf-8'))
    ids = {n['id'] for n in graph['nodes']}
    verses = [n for n in graph['nodes'] if n['type'] == 'verse']
    eds = texts.registry.editions()
    first = {r['id']: (r['editions'] or [None])[0] for r in texts.RECORDS}

    def resolved(v):
        """A verse's source edition: its own Edition line, else its text's first edition (None for an unknown text)."""
        return v.get('edition') or first.get(v['text'])
    by_text = {}
    for r in texts.RECORDS:
        mine = [v for v in verses if v['text'] == r['id']]
        status = collections.Counter(v['status'] for v in mine)
        by_text[r['id']] = {'released': r['released'], 'layer': r['layer'], 'editions': r['editions'], 'verses': len(mine),
                            'status': {s: status[s] for s in STATUS_ORDER if status[s]},
                            'guide_eligible': sum(1 for v in mine if v['guide_ok']),
                            'guide_set': sum(1 for v in mine if 'guide_set' in v),
                            'by_edition': dict(sorted(collections.Counter(resolved(v) for v in mine).items())),
                            'pending_review': sum(status[s] for s in PENDING)}
    broken = [f"edge {e['s']} -> {e['t']} ({e['type']})" for e in graph['edges'] if e['s'] not in ids or e['t'] not in ids]
    broken += [f"{n['id']} step {st['v']}" for n in graph['nodes'] for st in n.get('steps', []) if st['v'] not in ids]
    stray = sorted({v['text'] for v in verses} - set(by_text))
    broken += [f'verses of {t}, a text the registry does not list' for t in stray]
    total = collections.Counter(v['status'] for v in verses)
    return {'texts': by_text,
            'totals': {'texts': len(by_text), 'released': sum(1 for r in texts.RECORDS if r['released']), 'verses': len(verses),
                       'status': {s: total[s] for s in STATUS_ORDER if total[s]},
                       'guide_eligible': sum(1 for v in verses if v['guide_ok']),
                       'pending_review': sum(total[s] for s in PENDING)},
            'must_be_zero': {'missing_base_edition': sum(1 for v in verses if resolved(v) not in eds),
                             'broken_relationships': len(broken)},
            'broken': broken[:20]}


def public(a, shown):
    """The audit as the manifest carries it: the texts this build shows and totals over them, so a public build names
    no unreleased text; the must-be-0 counts cover the whole library (counts only, no names)."""
    rows = {tid: row for tid, row in a['texts'].items() if tid in shown}
    status = collections.Counter()
    for row in rows.values():
        status.update(row['status'])
    return {'texts': rows,
            'totals': {'texts': len(rows), 'verses': sum(r['verses'] for r in rows.values()),
                       'status': {s: status[s] for s in STATUS_ORDER if status[s]},
                       'guide_eligible': sum(r['guide_eligible'] for r in rows.values()),
                       'pending_review': sum(r['pending_review'] for r in rows.values())},
            'must_be_zero': a['must_be_zero']}


def report(a):
    """The audit as the build prints it."""
    rows = [f"{'Text':<16}{'verses':>7}{'guide':>7}{'review':>8}  status", '-' * 72]
    for tid, t in a['texts'].items():
        mark = '' if t['released'] else '  (unreleased)'
        status = ', '.join(f'{k} {v:,}' for k, v in t['status'].items())
        rows.append(f"{tid:<16}{t['verses']:>7,}{t['guide_eligible']:>7,}{t['pending_review']:>8,}  {status}{mark}")
    tot = a['totals']
    rows += ['-' * 72, f"{'All':<16}{tot['verses']:>7,}{tot['guide_eligible']:>7,}{tot['pending_review']:>8,}  "
             + ', '.join(f'{k} {v:,}' for k, v in tot['status'].items()),
             f"{tot['released']} of {tot['texts']} texts released; guide = fit for guidance, review = doubtful or single-source",
             f"missing base edition: {a['must_be_zero']['missing_base_edition']} (must be 0); "
             f"broken relationships: {a['must_be_zero']['broken_relationships']} (must be 0)"]
    rows += [f'  broken: {b}' for b in a['broken']]
    return '\n'.join(rows)


def files(out):
    """{path: sha256} of every file under out but the manifest itself, sorted."""
    found = {}
    for folder, _, names in os.walk(out):
        for name in names:
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, out).replace(os.sep, '/')
            if rel != NAME:
                with open(path, 'rb') as f:
                    found[rel] = hashlib.sha256(f.read()).hexdigest()
    return dict(sorted(found.items()))


def service_files(folder):
    """{name: sha256} of the answer service's copy of the library that a build writes (pack.txt, library.mjs)."""
    found = {}
    for name in SERVICE:
        with open(os.path.join(folder, name), 'rb') as f:
            found[name] = hashlib.sha256(f.read()).hexdigest()
    return found


def manifest(root, out, options, a, service):
    """The manifest; `a` is the public audit, `service` the folder the build wrote the service's files to."""
    return json.dumps({'built_by': 'tools/build_site.py', 'content': revision(root, CONTENT), 'code': revision(root, CODE),
                       'options': options, 'shown': [t['id'] for t in texts.TEXTS], 'audit': a, 'files': files(out),
                       'service': service_files(service)},
                      ensure_ascii=False, indent=1, sort_keys=True) + '\n'
