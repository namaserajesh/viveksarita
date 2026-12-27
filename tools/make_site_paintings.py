#!/usr/bin/env python3
"""The paintings the site's reading pages show (Rajesh Namase, 2026-12-11: "I think we should proceed with all"), made
from two sources and written to web/img/paintings/ with their list in docs/paintings.json:

1. the social kit's per-post paintings (social/paintings/*.webp, social/paintings.json) for a verse (`v-...`) or a
   situation (`s-...`): reused as they are, never repainted;
2. the site's own painting masters (2:3 PNGs in the covers' house style, kept outside git like the cover masters)
   for a chapter opening (`ch-...`), a Wisdom Map story (`map-...`), a life area (`life-...`) and a verse that has
   no social painting (`v-...`), each with its alt text from a JSON file {key: alt}.

    python3 -I -B tools/make_site_paintings.py <folder of masters> <alts.json>

A tall painting keeps its scene small in a large quiet field, so the site shows a landscape band (3:2) cut around the
scene: its height is the social kit's measured `fy` where one exists, else measured here the same way
(make_social_paintings.subject_height). Each band is written twice, WebP with no metadata: at the master's full width
(1024 px, quality 85) for large and dense screens, and 720 px wide (quality 82) for the rest; pages offer both by srcset
(Rajesh Namase, 2026-12-11: the 720 px band at quality 76 looked blurry in a chapter's opening plate). Rerunning
rewrites every file; a key whose source is gone drops out of the list.

Requires Pillow (a tool for the person making paintings, never a dependency of the build).
"""
import json
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from make_social_paintings import subject_height  # noqa: E402  (tools/ is on the path only now)

OUT = os.path.join(ROOT, 'web', 'img', 'paintings')
DATA = os.path.join(ROOT, 'docs', 'paintings.json')
SOCIAL = os.path.join(ROOT, 'social', 'paintings')
SOCIAL_DATA = os.path.join(ROOT, 'social', 'paintings.json')
SIZES, RATIO = ((1024, 85, ''), (720, 82, '-720')), 3 / 2   # (width, WebP quality, file suffix), largest first


def band(im, fy):
    """The 3:2 band of a tall painting centered on the scene's height `fy` (a share of the picture's height)."""
    w, h = im.size
    bh = round(w / RATIO)
    top = min(max(round(fy * h - bh / 2), 0), h - bh)
    return im.crop((0, top, w, top + bh))


def write(key, im, fy, alt, out):
    b = band(im.convert('RGB'), fy)
    files = []
    for width, quality, suffix in SIZES:
        w = min(width, b.width)
        x = b.resize((w, round(w / RATIO)), Image.LANCZOS)
        x.save(os.path.join(OUT, key + suffix + '.webp'), 'WEBP', quality=quality, method=6)
        files.append({'file': key + suffix + '.webp', 'w': x.width, 'h': x.height})
    out[key] = {'file': files[0]['file'], 'w': files[0]['w'], 'h': files[0]['h'], 'files': files, 'alt': alt}


def main(masters, alts_path):
    os.makedirs(OUT, exist_ok=True)
    with open(alts_path, encoding='utf-8') as f:
        alts = json.load(f)
    with open(SOCIAL_DATA, encoding='utf-8') as f:
        social = json.load(f)
    out = {}
    for key, e in sorted(social.items()):
        if key[:2] in ('v-', 's-'):
            write(key, Image.open(os.path.join(SOCIAL, e['file'])), e.get('fy_hand', e['fy']), e['alt'], out)
    for key, alt in sorted(alts.items()):
        src = os.path.join(masters, key + '.png')
        if not os.path.exists(src):
            raise SystemExit(f'{key}: no master {src}')
        im = Image.open(src)
        write(key, im, subject_height(im), alt, out)
    for name in os.listdir(OUT):   # a file left from a key that is gone
        if name.endswith('.webp') and name not in {f['file'] for p in out.values() for f in p['files']}:
            os.remove(os.path.join(OUT, name))
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    size = sum(os.path.getsize(os.path.join(OUT, e['file'])) for e in out.values())
    print(f'{len(out)} paintings, {size // 1024} KB in web/img/paintings/')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
