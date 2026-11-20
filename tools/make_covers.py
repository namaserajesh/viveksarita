#!/usr/bin/env python3
"""Turns the painted cover masters into the files the site serves, and writes what the builder needs to
know about each (docs/covers.json). Run by hand when a painting is added or replaced; the site build itself
never needs Pillow or the masters.

    python3 -I -B tools/make_covers.py <folder of masters>

A master is a PNG named in COVERS below: a tall one (2:3) per text, and a square close-up for each short
selection, which stands on a slim cover. Each painting keeps its lower third quiet and dark, because a
cover's words are set over it. For every painting the tool writes WebP files in two widths to
web/img/covers/, and records: `base`, the height of the scene's ground line as a share of the picture (the
line sits at the foot of a cover's picture band, and the picture continues under the words); `show`, how
much of the picture's height a cover shows above that line; `fx` and `fy`, where the subject is; `top`,
`floor` and `side`, the picture's own edge colors, which the cover's ground continues; and `bright`, the
relative luminance of the brightest ground a word can stand on, which tools/check_site.py holds the cover's
text colors against.

Requires Pillow (a tool for the person making covers, never a dependency of the build).
"""
import json
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'web', 'img', 'covers')
DATA = os.path.join(ROOT, 'docs', 'covers.json')

# text id: (master, base, show, show on the large cover, focus x, focus y, what the picture shows)
COVERS = {
    'Gita': ('gita2', .68, .46, .60, .49, .55, 'A chariot with four white horses on a wide plain at dusk, two figures in it, a low sun behind.'),
    'Uddhava': ('uddhava', .70, .43, .52, .50, .55, 'Two men seated under a great tree on a shore at sunset.'),
    'Ramayana': ('ramayana', .665, .43, .52, .50, .50, 'A thatched hut in a forest clearing at dawn, a bow against its wall, two seated figures.'),
    'Vedic': ('vedic', .665, .43, .52, .47, .57, 'Three seated figures around a small fire on a river bank before sunrise.'),
    'Chanakya': ('chanakya', .725, .43, .52, .30, .60, 'A teacher and a student on a terrace at twilight, a city on a river plain below.'),
    'Vidura': ('vidura', .64, .41, .50, .50, .52, 'An old king on a low throne and his counselor on the floor, one lamp between them, in a dark pillared hall.'),
    'Krishna Niti': ('krishna', .60, .41, .50, .50, .42, 'One standing figure in yellow speaking in a great court hall, elders seated on both sides.'),
    'Arthashastra': ('artha', .68, .43, .52, .50, .585, 'A seal ring and a tied scroll on a stone ledge.'),
    'Yoga Vasistha': ('vasistha', .68, .43, .52, .80, .50, 'A sage and a prince seated at a mountain cave at dawn.'),
    'Dasbodh': ('dasbodh', .68, .43, .52, .66, .40, 'A hilltop fort with a saffron pennant above misty slopes.'),
}
# A short selection's square close-up, for its slim cover: (master, focus x, focus y)
SQUARES = {'Arthashastra': ('artha-sq', .47, .52), 'Yoga Vasistha': ('vasistha-sq', .50, .50), 'Dasbodh': ('dasbodh-sq', .55, .47)}
TALL, SQUARE = (512, 1024), (360,)


def lin(c):
    c /= 255
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4


def lum(rgb):
    return .2126 * lin(rgb[0]) + .7152 * lin(rgb[1]) + .0722 * lin(rgb[2])


def avg(im, x0, y0, x1, y1):
    w, h = im.size
    box = (int(w * x0), int(h * y0), max(int(w * x1), int(w * x0) + 1), max(int(h * y1), int(h * y0) + 1))
    return im.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))


def brightest(im, x0, y0, x1, y1):
    """The 99th percentile luminance of a region: the brightest ground a word set there can meet."""
    w, h = im.size
    small = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1))).resize((92, 60), Image.BOX)
    vals = sorted(lum(small.getpixel((x, y))) for x in range(92) for y in range(60))
    return vals[int(len(vals) * .99)]


def css(rgb):
    return 'rgb(%d %d %d)' % tuple(rgb)


def save(im, name, widths):
    files = []
    for w in widths:
        h = round(im.size[1] * w / im.size[0])
        path = os.path.join(OUT, f'{name}-{w}.webp')
        im.resize((w, h), Image.LANCZOS).save(path, 'WEBP', quality=80, method=6)
        files.append({'file': f'{name}-{w}.webp', 'w': w, 'h': h, 'bytes': os.path.getsize(path)})
    return files


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    out = {}
    for text_id, (master, base, show, show_big, fx, fy, alt) in COVERS.items():
        im = Image.open(os.path.join(src, master + '.png')).convert('RGB')
        if abs(im.size[1] / im.size[0] - 1.5) > .01:
            sys.exit(f'make_covers: {master}.png is {im.size[0]}x{im.size[1]}; a cover painting is 2:3')
        slug = text_id.lower().replace(' ', '-')
        row = {'alt': alt, 'base': base, 'show': show, 'show_big': show_big, 'fx': fx, 'fy': fy,
               'top': css(avg(im, .1, 0, .9, .04)), 'floor': css(avg(im, 0, .97, 1, 1)),
               'bright': round(brightest(im, .04, base, .96, 1), 4), 'files': save(im, slug, TALL)}
        if text_id in SQUARES:
            master, sx, sy = SQUARES[text_id]
            sq = Image.open(os.path.join(src, master + '.png')).convert('RGB')
            if sq.size[0] != sq.size[1]:
                sys.exit(f'make_covers: {master}.png is not square')
            side = avg(sq, .93, .25, 1, .75)   # the dark right edge: a slim cover's words stand beside the picture on this color
            row['square'] = {'fx': sx, 'fy': sy, 'side': css(side), 'bright': round(lum(side), 4), 'files': save(sq, slug + '-sq', SQUARE)}
        out[text_id] = row
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    total = sum(x['bytes'] for r in out.values() for x in r['files'] + r.get('square', {}).get('files', []))
    print(f'{len(out)} covers, {total // 1024} KB of WebP in web/img/covers/; {os.path.relpath(DATA, ROOT)} written')


if __name__ == '__main__':
    main()
