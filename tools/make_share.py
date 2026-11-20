#!/usr/bin/env python3
"""Draws the pictures a link to the site carries: the share card (1200 x 630, shown when a page is posted
or sent) and the icons (a phone's home screen, a browser tab that takes no SVG). Run by hand when the
painting, the mark or the opening line changes; the site build never needs it.

    python3 -I -B tools/make_share.py

The card is the Bhagavad Gita's painting (web/img/covers/, from tools/make_covers.py) with the mark, the
name and the home page's question and opening line, set in the site's own faces. The icons are the mark
(tools/build_site.py MARK_FILE) at 32, 180, 192 and 512 pixels. Needs Playwright and an installed Chrome,
which draw the page; neither is a dependency of the build.
"""
import base64
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from build_site import MARK_FILE  # noqa: E402
from sitegen.layout import FIRST_FONT  # noqa: E402

OUT = os.path.join(ROOT, 'web', 'img')
QUESTION = 'What weighs on you today?'
LINE = 'Plain advice for your situation, from the Bhagavad Gita, Chanakya, Vidura and other old texts.'


def card():
    with open(os.path.join(OUT, 'covers', 'gita-1024.webp'), 'rb') as f:
        paint = base64.b64encode(f.read()).decode()
    mark = MARK_FILE.replace('<rect width="32" height="32" fill="#151210"/>', '').replace('fill="#151210"', 'fill="none"')
    with open(os.path.join(ROOT, 'web', 'fonts', FIRST_FONT), 'rb') as f:
        face = base64.b64encode(f.read()).decode()
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family: "Anek Latin"; font-weight: 400 700; src: url(data:font/woff2;base64,{face}) format("woff2"); }}
html, body {{ margin: 0; }}
.card {{ position: relative; width: 1200px; height: 630px; overflow: hidden; background: rgb(5 6 35); color: oklch(93.5% 0.02 85); font-family: "Anek Latin", sans-serif; }}
.card img {{ position: absolute; right: -40px; top: -490px; width: 860px; height: auto; }}
.card::after {{ content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, rgb(5 6 35) 0%, rgb(5 6 35) 34%, rgb(5 6 35 / 0.72) 50%, transparent 74%), linear-gradient(transparent 62%, rgb(5 6 35 / 0.85)); }}
.words {{ position: absolute; z-index: 1; left: 72px; top: 64px; bottom: 64px; width: 600px; display: flex; flex-direction: column; }}
.name {{ display: flex; align-items: center; gap: 16px; font-size: 30px; font-weight: 600; letter-spacing: -0.01em; }}
.name svg {{ width: 56px; height: 56px; }}
h1 {{ margin: auto 0 0; font-size: 84px; line-height: 0.98; font-weight: 700; letter-spacing: -0.035em; }}
p {{ margin: 26px 0 0; max-width: 520px; font-size: 29px; line-height: 1.35; color: oklch(87% 0.03 85); }}
</style><div class="card"><img src="data:image/webp;base64,{paint}" alt=""><div class="words">
<div class="name">{mark}Wisdom Library</div><h1>{QUESTION}</h1><p>{LINE}</p></div></div>'''


def main():
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        pg = b.new_page(viewport={'width': 1200, 'height': 630})
        pg.set_content(card(), wait_until='networkidle')
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(OUT, 'share.jpg'), type='jpeg', quality=86)
        for size in (32, 180, 192, 512):
            pg.set_viewport_size({'width': size, 'height': size})
            pg.set_content(f'<style>html, body {{ margin: 0; }} svg {{ display: block; width: {size}px; height: {size}px; }}</style>{MARK_FILE}')
            pg.screenshot(path=os.path.join(OUT, f'icon-{size}.png'))
        b.close()
    for f in sorted(os.listdir(OUT)):
        if os.path.isfile(os.path.join(OUT, f)):
            print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, 'KB')


if __name__ == '__main__':
    main()
