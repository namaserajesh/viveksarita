"""The print a verse's Check line names, as a link to that leaf on the Internet Archive ("See the printed page").

A Check line says which print a verse was compared against, often with the scan leaf: "Dev print, printed
p. 415 (leaf n526)", "base Kale 1917, printed p. 7 (archive.org leaf n42)", "archive.org `wg1064` ...".
A link is made only when both the item and the leaf are certain and belong to the same print:

- the item is an identifier the line gives itself (archive.org `id`, or a backticked id the repository names
  as an archive.org item elsewhere), or a short name listed for that text in docs/prints.tsv, whose
  identifier is copied from the text's own README;
- the leaf is written "leaf n123" (archive.org's page index), or a bare "scan leaf 123" for an item whose
  row says its bare leaves are the same index;
- the leaf follows that print's name in the same clause: no semicolon, no new sentence and no other print
  between them, and nothing that says the print is in copyright;
- the item is not an edition docs/editions.json records as neither public domain nor openly licensed (Kosambi
  1948 is in copyright until 2027), whatever the Check line says.

The first print named in the line that has its own leaf is linked. Anything less certain gets no link.
"""
import fnmatch
import glob
import os
import re

from .tsv import BuildError, tsv_rows

HEADER = ['text', 'files', 'name', 'archive', 'leaves', 'source']
LEAVES = {'n', 'n bare', 'none'}
ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]*[A-Za-z0-9]')
URL = 'https://archive.org/details/{id}/page/n{leaf}/mode/1up'
# How the repository names an archive.org item: archive.org `id`, archive.org item `id`, archive.org/details/id,
# or a bare id after "archive.org" with a dot, an underscore or a digit in it (so "archive.org was searched" is no id).
NAMED = (re.compile(r'archive\.org(?: items?)? `([^`]+)`'),
         re.compile(r'archive\.org/details/([A-Za-z0-9._-]+)'),
         re.compile(r'archive\.org(?: items?)? ((?=[A-Za-z0-9._-]*[._0-9])[A-Za-z0-9][A-Za-z0-9._-]*[A-Za-z0-9])'))
LEAF_N = re.compile(r'\b(?:scan )?(?:leaf|leaves) n(\d+)\b')
LEAF_BARE = re.compile(r'\b(?:scan )?(?:leaf|leaves) (\d+)\b')
BREAK = re.compile(r';|[.!?] [A-Z]|in copyright')
NEAR = 200  # the most characters between a print's name and its leaf


def known_ids(root):
    """Every identifier the repository names as an archive.org item: in the texts' files and READMEs and in
    docs/editions.json. A backticked word in a Check line is taken for an item only if it is one of these."""
    found = set()
    paths = glob.glob(os.path.join(root, 'scriptures', '**', '*.md'), recursive=True) + [os.path.join(root, 'docs', 'editions.json')]
    for p in paths:
        s = open(p, encoding='utf-8').read()
        for rx in NAMED:
            found.update(m.group(1) for m in rx.finditer(s))
    return {i for i in found if ID.fullmatch(i)}


def restricted_ids(root):
    """The archive.org items of every edition docs/editions.json records under a license that is neither public
    domain nor a Creative Commons one: never linked, whatever a Check line says (Codex review, PR #82)."""
    import json
    data = json.load(open(os.path.join(root, 'docs', 'editions.json'), encoding='utf-8'))
    rows = data['editions'] if isinstance(data, dict) else data
    rows = rows.values() if isinstance(rows, dict) else rows
    out = set()
    for e in rows:
        lic = str(e.get('license', ''))
        if lic == 'Public domain' or lic.startswith('CC '):
            continue
        for key in ('url', 'license_url'):
            m = NAMED[1].search(str(e.get(key) or ''))
            if m:
                out.add(m.group(1))
    return out


def load(root):
    """The rows of docs/prints.tsv, each checked against the file it cites."""
    rows = []
    for n, (text, files, name, archive, leaves, source) in tsv_rows(os.path.join(root, 'docs', 'prints.tsv'), HEADER):
        where = f'prints.tsv line {n}'
        if leaves not in LEAVES:
            raise BuildError(f'{where}: leaves is "{leaves}"; use one of {", ".join(sorted(LEAVES))}')
        if not ID.fullmatch(archive):
            raise BuildError(f'{where}: "{archive}" is not an Internet Archive identifier')
        if text != '*' and not os.path.isdir(os.path.join(root, 'scriptures', text)):
            raise BuildError(f'{where}: no text folder scriptures/{text}')
        src = os.path.join(root, source)
        if not os.path.isfile(src) or archive not in open(src, encoding='utf-8').read():
            raise BuildError(f'{where}: {source} does not name {archive}; copy the identifier from the file that states it')
        rows.append({'text': text, 'files': files.split(), 'name': name, 'archive': archive, 'leaves': leaves})
    return rows


class Prints:
    def __init__(self, root, rows=None, ids=None, restricted=None):
        self.rows = load(root) if rows is None else rows
        self.ids = known_ids(root) if ids is None else ids
        self.restricted = restricted_ids(root) if restricted is None else restricted
        self.leaves = {}
        for r in self.rows:
            if self.leaves.setdefault(r['archive'], r['leaves']) != r['leaves']:
                raise BuildError(f'prints.tsv: {r["archive"]} is given two different leaves values')

    def mentions(self, rel, line):
        """The prints named in a Check line, as (start, end, identifier), in order. `rel` is the file's path
        under the repository root (scriptures/<text>/<file>.md)."""
        folder, name = os.path.split(os.path.relpath(rel, 'scriptures'))
        out = []
        for r in self.rows:
            if not r['name'] or (r['text'] != '*' and r['text'] != folder):
                continue
            if not any(fnmatch.fnmatch(name, f) for f in r['files']):
                continue
            for m in re.finditer(r'(?<![A-Za-z])' + re.escape(r['name']) + r'(?![A-Za-z])', line, re.I):
                out.append((m.start(), m.end(), r['archive']))
        for m in re.finditer(r'`([^`]+)`', line):
            if m.group(1) in self.ids:
                out.append((m.start(), m.end(), m.group(1)))
        for m in NAMED[2].finditer(line):   # an id written without backticks after "archive.org"
            if m.group(1) in self.ids:
                out.append((m.start(1), m.end(1), m.group(1)))
        return sorted(set(out))

    def leaf_after(self, line, start, stop, archive):
        """The leaf written for the print named just before `start`, if the clause gives one before `stop`."""
        kind = self.leaves.get(archive, 'n')
        if kind == 'none':
            return None
        rxs = (LEAF_N, LEAF_BARE) if kind == 'n bare' else (LEAF_N,)
        best = None
        for rx in rxs:
            m = rx.search(line, start, min(stop, start + NEAR))
            if m and (best is None or m.start() < best.start()):
                best = m
        if best is None or BREAK.search(line[start:best.start()]):
            return None
        return int(best.group(1))

    def url(self, rel, check):
        """The archive.org address of the leaf a Check line names, or None."""
        found = self.mentions(rel, check)
        for i, (s, e, archive) in enumerate(found):
            if archive in self.restricted:
                continue
            stop = next((s2 for s2, _, a2 in found[i + 1:] if a2 != archive), len(check))
            leaf = self.leaf_after(check, e, stop, archive)
            if leaf is not None:
                return URL.format(id=archive, leaf=leaf)
        return None


def self_test(root):
    """Real Check lines (shortened) and the link each must give, run by tools/build_graph.py on every build."""
    p = Prints(root)
    cases = [
        ('scriptures/marathi-saints/dasbodh/samas-11-5.md',
         'Dev print, printed p. 415 (leaf n526), page image read twice, independently, on 2026-11-20: both reads agree. 1915 print, printed p. 268: reads धरलेंचि for धरिलेंचि.',
         'https://archive.org/details/ksu.k1776.shrimatdasbodhap0000unse/page/n526/mode/1up'),
        ('scriptures/kavya/kumarasambhava/canto-1.md',
         'base Kale 1917, printed p. 7 (archive.org leaf n42), page image read once on 2026-11-29; GRETIL Ks_1.12 agrees.',
         'https://archive.org/details/in.ernet.dli.2015.53790/page/n42/mode/1up'),
        ('scriptures/vedanta/yoga-vasistha/vairagya-1.md',
         'Base print, Nirnaya Sagar 1937 (archive.org `dli.ernet.383737`), printed p. 30, leaf n44, read from the page image on 2026-11-29, same number.',
         'https://archive.org/details/dli.ernet.383737/page/n44/mode/1up'),
        ('scriptures/niti/krishna-niti/sabha.md',
         'Print check 2026-11-22: the Kumbakonam print (Sabha 15.19, `in.gov.ignca.9003` leaf n34) has no त् after प्रत्य',
         'https://archive.org/details/in.gov.ignca.9003/page/n34/mode/1up'),
        ('scriptures/niti/niti-shataka/section-01.md',
         "base Telang's 1874 print, printed p. 1 (scan leaf 50), page image read twice independently on 2026-11-22 with matching results; 1922 Nirnaya Sagar print (Pansikar), its verse 1 (scan image q0011): differs",
         'https://archive.org/details/dli.granth.78136_202305/page/n50/mode/1up'),
        # Two prints: the first, Shama Sastri 1919, is a Commons scan with no leaf; the 1909 print has its own id and leaf.
        ('scriptures/niti/arthashastra/book-1.md',
         'Shama Sastri 1919 (printed p. 351; PDF p. 377 of the Commons scan) and 1909 (archive.org `kautaliyaarthasastravisnuguptashamasastrir.universityofmysore371909`, leaf n373, printed p. 349), page images read twice independently',
         'https://archive.org/details/kautaliyaarthasastravisnuguptashamasastrir.universityofmysore371909/page/n373/mode/1up'),
        # The 1873 print is two items; a Yuddha file names neither, so the name alone gives no link there.
        ('scriptures/ramayana/yuddha-6-9-16-vibhishana.md',
         'not in the critical edition (never for Index A); the 1873 Nirnaya Sagar print (scan leaf n275) has the verse and agrees.', None),
        ('scriptures/ramayana/ayodhya-2-100-kachchit.md',
         'not in the critical edition (never for Index A); the 1873 Nirnaya Sagar print (scan leaf n275) has the verse and agrees.',
         'https://archive.org/details/india.history.resource.78196/page/n275/mode/1up'),
        # A bare leaf of a print whose bare leaves are not known to be archive.org's index, and an in-copyright print: no link.
        ('scriptures/kavya/raghuvamsha/canto-1.md', "base Kale's 1922 print, printed p. 23 (scan leaf 76), page image read once", None),
        ('scriptures/gita/bhagavad-gita/chapter-01.md',
         "the Gita Press print (archive.org `dNXG_srimad-bhagavad-gita-with-tatva-vivechani-hindi-commentary-by-jay-dayal-goyandak`; in copyright, compared only), p. 39, leaf n50", None),
        # An edition docs/editions.json records as in copyright is never linked, even when the line does not say so.
        ('scriptures/kavya/vairagya-shataka/verses-091-100.md',
         "Line 4 follows Kosambi's critical edition (Group II verse 345, printed p. 135, archive.org `dli.ernet.507472` leaf n239), read twice", None),
        # A leaf in the next clause belongs to another print.
        ('scriptures/vedic/upanishads.md', "Roer's 1850 print (archive.org `in.ernet.dli.2015.345131`, printed p. 27); the Telang print, leaf n12", None),
        # A multi-file item: a leaf names no page of the item.
        ('scriptures/upanishads/isha-upanishad/isha.md',
         'ed. Vamanashastri Islampurkar, Anandashrama Sanskrit Series 5, Poona (archive.org item `Anandashram_Samskrita_Granthavali_Anandashram_Sanskrit_Series`), leaf n40', None),
    ]
    for rel, line, want in cases:
        got = p.url(rel, line)
        if got != want:
            raise BuildError(f'prints self-test: {rel}: {line[:60]}... gave {got}, expected {want}')
