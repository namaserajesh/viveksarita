#!/usr/bin/env python3
"""Flag verse lines whose syllable count fits no common Sanskrit meter.

A wrong count usually means a dropped or garbled syllable (a transcription typo).
Idea from the GitaViswa repo review (2026-11-15); this code is our own.

Usage: python3 tools/check_meter.py [path ...]   (default: every chapter file under scriptures/)
Each Sanskrit line in a chapter file is one half-verse (two padas) or, in long meters, one pada.

Folders in NO_METER hold verse in another language and are skipped by name (added 2026-11-20): Marathi ovi,
as in the Dasbodh, has no fixed syllable count. Every Sanskrit text is checked exactly as before.
Prose passages keyed with a p (`## 1.p3`) are skipped by their heading (added 2026-11-22).
"""
import re, sys, glob, os, importlib.util

_spec = importlib.util.spec_from_file_location('known', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'known.py'))
KNOWN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(KNOWN)

VOWELS = set('अआइईउऊऋॠऌएऐओऔ')
MATRAS = set('ािीुूृॄॢेैोौ')
VIRAMA = '्'
# Syllables per line: one pada of a long meter, or two padas of a short one.
OK = {8, 11, 12, 13, 14, 15, 17, 19, 21,  # single pada (4-line layouts; 13 = praharshini)
      16, 22, 23, 24, 26, 28, 30, 34, 38, 42}  # two padas per line (anustubh 16, tristubh 22, jagati 24 ...)

NO_METER = ('scriptures/marathi-saints/',)   # Marathi ovi: no fixed count (Dasbodh)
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
        print(f'{len(skipped)} file(s) skipped: not Sanskrit meter ({", ".join(NO_METER)})', file=sys.stderr)
    flagged, seen = 0, set()
    for p in paths:
        for ref, body in verse_lines(p):
            # split two-pada lines at the danda-less midpoint is unreliable; judge the whole line
            n = syllables(body.replace('।', ''))
            if n and n not in OK:
                if (ref, n) in KNOWN.METER:
                    seen.add((ref, n)); print(f'known: {ref}  {n} syllables ({KNOWN.METER[(ref, n)]})'); continue
                flagged += 1
                print(f'{os.path.relpath(p)}  {ref}  {n} syllables  {body}')
    if not sys.argv[1:]:
        for key in sorted(set(KNOWN.METER) - seen):
            flagged += 1; print(f'stale known warning (no longer occurs; remove it from tools/known.py): {key}')
    print(f'{flagged} line(s) flagged', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
