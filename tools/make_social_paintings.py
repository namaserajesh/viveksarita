#!/usr/bin/env python3
"""Turns the social kit's per-post painting masters into the files the kit draws its cards with (Rajesh Namase,
2026-12-03: every post gets its own painting, made from its line's meaning). Run by hand when a painting is added or
replaced; the kit itself never needs Pillow or the masters.

    python3 -I -B tools/make_social_paintings.py <folder of masters>

social/paintings.json is the list: one entry per post key (tools/make_social.py `painting_key`, e.g. "v-Gita-2.47"),
holding `alt` (what the picture shows, in a short sentence) and optionally `fy_hand` (the subject's height as a share
of the picture, set by eye when the measured one is wrong). For every entry the tool reads <folder>/<key>.png, a 2:3
painting in the covers' house style, and writes social/paintings/<key>.webp (1024 px wide, no metadata), then records
`file`, `w`, `h`, `floor`, the picture's bottom-edge color, which the card's ground continues, and `fy`, where the card
centers the picture: `fy_hand` if set, otherwise the middle of the band that holds the most detail (the scene is set
small in a large quiet field, and its height varies from painting to painting). A master missing for an entry is an error; a WebP left
without an entry is reported, so it can be removed by hand.

Requires Pillow (a tool for the person making paintings, never a dependency of the build).
"""
import json
import os
import sys

from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'social', 'paintings')
DATA = os.path.join(ROOT, 'social', 'paintings.json')
WIDTH = 1024


def floor_color(im):
    w, h = im.size
    r, g, b = im.crop((0, int(h * .97), w, h)).resize((1, 1), Image.BOX).getpixel((0, 0))
    return f'rgb({r} {g} {b})'


def subject_height(im):
    """Where the scene is, as a share of the picture's height: the middle of the 20%-tall band, between 20% and 74%
    of the height, whose rows hold the most edge detail. The quiet sky above and the dark ground below hold almost
    none, so the band lands on the figures and the things they do."""
    small = im.convert('L').resize((96, 200), Image.BOX).filter(ImageFilter.FIND_EDGES)
    w, h = small.size
    px = small.load()
    rows = [sum(px[x, y] for x in range(1, w - 1)) for y in range(h)]
    band, lo, hi = int(h * .2), int(h * .2), int(h * .74)
    best = max(range(lo, hi - band + 1), key=lambda y: sum(rows[y:y + band]))
    return round((best + band / 2) / h, 3)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    with open(DATA, encoding='utf-8') as f:
        data = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for key, row in sorted(data.items()):
        if not row.get('alt'):
            sys.exit(f'make_social_paintings: {key} has no alt in social/paintings.json')
        master = os.path.join(src, key + '.png')
        if not os.path.exists(master):
            sys.exit(f'make_social_paintings: no master for {key} ({master})')
        im = Image.open(master).convert('RGB')
        if abs(im.size[1] / im.size[0] - 1.5) > .01:
            sys.exit(f'make_social_paintings: {key}.png is {im.size[0]}x{im.size[1]}; a painting is 2:3')
        h = round(im.size[1] * WIDTH / im.size[0])
        path = os.path.join(OUT, key + '.webp')
        # A fresh RGB image carries no EXIF, XMP or ICC data, and none is passed to save: the file holds pixels only.
        im.resize((WIDTH, h), Image.LANCZOS).save(path, 'WEBP', quality=80, method=6)
        total += os.path.getsize(path)
        data[key] = {'alt': row['alt'], 'fy': row.get('fy_hand', subject_height(im)), 'file': key + '.webp', 'w': WIDTH, 'h': h,
                     'floor': floor_color(im)}
        if 'fy_hand' in row:
            data[key]['fy_hand'] = row['fy_hand']
    stray = sorted(f for f in os.listdir(OUT) if f.endswith('.webp') and f[:-5] not in data)
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    print(f'{len(data)} paintings, {total // 1024} KB of WebP in social/paintings/; social/paintings.json written')
    if stray:
        print('without an entry (remove by hand if no longer wanted):', ', '.join(stray))


if __name__ == '__main__':
    main()
