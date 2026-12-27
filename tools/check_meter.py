#!/usr/bin/env python3
"""Flag verse lines whose syllable count fits no common Sanskrit meter.

A wrong count usually means a dropped or garbled syllable (a transcription typo).
Idea from the GitaViswa repo review (2026-11-15); this code is our own.

Usage: python3 tools/check_meter.py [path ...]   (default: every chapter file under scriptures/)
Each Sanskrit line in a chapter file is one half-verse (two padas) or, in long meters, one pada.

Folders in NO_METER hold text with no meter to count and are skipped by name: Marathi ovi, as in the Dasbodh, has no
fixed syllable count (added 2026-11-20), the Yoga Sutras are prose aphorisms (added 2026-12-02), and the Chandogya
Upanishad is prose stored in the print's own line breaks, 629 passages with a handful of quoted verses among them
(added 2026-12-23), and so is the Brihadaranyaka Upanishad, 435 passages (added 2026-12-24). Every other Sanskrit
text is checked exactly as before.
Prose passages keyed with a p (`## 1.p3`) are skipped by their heading (added 2026-11-22).

Known warnings in tools/known.py are keyed by text, heading and count, (registry id, heading, syllables), so a key
written for one text never excuses a line with the same heading in another (Kena 4.3 and a Gita 4.3, say). A file's
text is the docs/texts.json record whose folder holds it (added 2026-11-22). Every run with no paths first proves
that rule on two made-up texts (self_check).
"""
import re, sys, glob, os, importlib.util

_spec = importlib.util.spec_from_file_location('known', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'known.py'))
KNOWN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(KNOWN)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))   # under -I the script's own folder is not on the path
import registry  # noqa: E402

VOWELS = set('अआइईउऊऋॠऌएऐओऔॐ')   # ॐ is one syllable (Gita 17.23, Uddhava 11.21.39; added 2026-12-13)
MATRAS = set('ािीुूृॄॢेैोौ')
VIRAMA = '्'
# Syllables per line: one pada of a long meter, or two padas of a short one.
OK = {8, 11, 12, 13, 14, 15, 17, 19, 21,  # single pada (4-line layouts; 13 = praharshini)
      16, 22, 23, 24, 26, 28, 30, 34, 38, 42}  # two padas per line (anustubh 16, tristubh 22, jagati 24 ...)

# Marathi ovi: no fixed count (Dasbodh). Sutra prose: the Yoga Sutras (added 2026-12-02) are aphorisms, not verse, so no
# syllable count applies to them. The Chandogya Upanishad (added 2026-12-23) is prose throughout, kept in the print's
# line breaks; listing its 384 short lines one by one in known.py would hide nothing more and tell the reader less.
# The Brihadaranyaka Upanishad (added 2026-12-24) is prose with a few quoted verses, skipped for the same reason.
NO_METER = ('scriptures/marathi-saints/', 'scriptures/darshana/yoga-sutras/',
            'scriptures/upanishads/chandogya-upanishad/', 'scriptures/upanishads/brihadaranyaka-upanishad/')
# A prose passage numbered with a p (Sarvadarshanasangraha 1.p3, added 2026-11-22) has no meter and is skipped by its
# heading; its verses are checked as before.
PROSE_HEADING = re.compile(r'\.p\d+$')


def syllables(line):
    n = 0
    chars = [c for c in line if 'ऀ' <= c <= 'ॿ']
    for i, c in enumerate(chars):
        if c in VOWELS:
            n += 1
        elif 'क' <= c <= 'ह' or c in 'ळक़ख़ग़ज़ड़ढ़फ़य़':
            nxt = chars[i + 1] if i + 1 < len(chars) else ''
            if nxt == VIRAMA or nxt == '़':
                continue
            n += 1  # inherent a or a matra
    return n

def verse_lines(path):
    ref = None
    for raw in open(path, encoding='utf-8'):
        line = raw.rstrip('\n')
        if line.startswith('## '):
            ref = line[3:].strip()
            if PROSE_HEADING.search(ref):
                ref = None
            continue
        if not ref or line.startswith(('*', 'EN', 'Check', '**', '#', '>', '|')):
            continue
        body = re.sub(r'॥.*?॥', '', line)
        if re.search(r'[ऀ-ॿ]', body) and not re.search(r'[A-Za-z]{3,}', body):
            yield ref, body.strip()

def text_of(path, folders):
    """The registry id of the text whose folder holds `path` (the longest folder that matches), else the file's own
    folder, so a file outside every registered text still gets a key of its own."""
    rel = os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, '/')
    for folder, text_id in folders:
        if rel.startswith(folder + '/'):
            return text_id
    return os.path.dirname(rel)


def check(lines, known, say=print):
    """Judge (text, where, heading, body) tuples against `known`, keyed (text, heading, syllables), and `say` each known
    line. Returns the lines flagged, as (where, heading, count, body), and the known keys that occurred."""
    flagged, seen = [], set()
    for text, where, ref, body in lines:
        # split two-pada lines at the danda-less midpoint is unreliable; judge the whole line
        n = syllables(body.replace('।', ''))
        if n and n not in OK:
            key = (text, ref, n)
            if key in known:
                seen.add(key); say(f'known: {text} {ref}  {n} syllables ({known[key]})'); continue
            flagged.append((where, ref, n, body))
    return flagged, seen


def self_check():
    """Two made-up texts share heading 3 and an 18-syllable line; a key for one must excuse that text's line only."""
    line = 'क' * 18
    flagged, seen = check([('Text A', 'a.md', '3', line), ('Text B', 'b.md', '3', line)], {('Text A', '3', 18): 'test'},
                          say=lambda _: None)
    if [f[0] for f in flagged] != ['b.md'] or seen != {('Text A', '3', 18)}:
        raise SystemExit(f'check_meter self-check failed: a known key for one text must not excuse another ({flagged}, {seen})')


def main(paths):
    if not paths:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        paths = sorted(glob.glob(f'{root}/scriptures/**/*.md', recursive=True))
        paths = [p for p in paths if not p.endswith('README.md')]
    paths = [p for p in paths if not p.endswith('README.md')]
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    skipped = [p for p in paths if any(os.path.relpath(os.path.abspath(p), root).startswith(d) for d in NO_METER)]
    paths = [p for p in paths if p not in skipped]
    if skipped:
        print(f'{len(skipped)} file(s) skipped: no meter to count ({", ".join(NO_METER)})', file=sys.stderr)
    folders = sorted(((t['folder'], t['id']) for t in registry.load()), key=lambda f: -len(f[0]))
    lines = ((text_of(p, folders), os.path.relpath(p), ref, body) for p in paths for ref, body in verse_lines(p))
    found, seen = check(lines, KNOWN.METER)
    for where, ref, n, body in found:
        print(f'{where}  {ref}  {n} syllables  {body}')
    flagged = len(found)
    if not sys.argv[1:]:
        self_check()
        for key in sorted(set(KNOWN.METER) - seen):
            flagged += 1; print(f'stale known warning (no longer occurs; remove it from tools/known.py): {key}')
    print(f'{flagged} line(s) flagged', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
