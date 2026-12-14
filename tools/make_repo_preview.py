#!/usr/bin/env python3
"""Draws the repository's social preview: the 1280 x 640 picture a link to the repository carries on GitHub and
wherever it is posted. Run by hand; the owner uploads the file in the repository's settings (issue #95).

    python3 -I -B tools/make_repo_preview.py            writes social/out/repo-preview-1280x640.png (not in git)

The picture is a leaf of the site: paper, ink, the red thread with the mark's ring, set in the site's own faces
(web/fonts/) and colors (web/css/tokens.css). Its verse and meaning are read from the library (Bhagavad Gita 2.47, the
line the site's own examples use), never typed here, and its counts are the public build's. The build stops if that
line is ever unfit for guidance or not checked against a second source. Needs Playwright and a Chrome or Chromium,
which draw the page; neither is a dependency of the build.
"""
import os
import re
import struct
import sys
from html import escape as E

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import make_social  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from build_site import MARK_FILE  # noqa: E402
from sitegen import components as C  # noqa: E402
from sitegen.model import NO_AUTHOR, BuildError  # noqa: E402

W, H = 1280, 640
LINE = 'v:Gita 2.47'
OUT = os.path.join(make_social.OUT, f'repo-preview-{W}x{H}.png')
HEADLINE = 'Old Indian wisdom, checked verse by verse'


def content(lib):
    """The words of the picture: the line as the library stores it, and the counts of the texts the public site shows."""
    v = lib.nodes.get(LINE)
    if v is None or not v.get('guide_ok') or v['status'] not in make_social.CHECKED or v.get('flag'):
        raise BuildError(f'{LINE} is missing, unfit for guidance or not checked: choose another line for the preview')
    n = lib.meta['nodes']
    checked = sum(x['status'] in make_social.CHECKED for x in lib.verses)
    return {'sa': v['sa'], 'en': v['en'], 'ref': C.reference(lib, v),
            'counts': f'{n["verse"]:,} verses in {n["text"]} texts. {checked:,} checked against a second source. '
                      'Our own plain English on every line.'}


def card(c):
    val, _ = make_social._tokens()
    paper, ink, faint = val['--lt-paper'], val['--lt-ink'], val['--lt-ink-2']
    red, red_text, raised, edge = val['--lt-thread'], val['--lt-thread-text'], val['--lt-raised'], val['--lt-hair']
    faces = ''.join(f'@font-face {{ font-family: "{fam}"; font-weight: {wt}; src: url(data:font/woff2;base64,{make_social._font(f)}) format("woff2"); unicode-range: {rng}; }}\n'
                    for fam, f, wt, rng in make_social.FACES[:3])
    # The mark on paper: the ring in ink, filled with the paper, on the thread that runs across the whole picture.
    mark = (MARK_FILE.replace('<rect width="32" height="32" fill="#151210"/>', '').replace('fill="#151210"', f'fill="{paper}"')
            .replace('stroke="#efe9dc"', f'stroke="{ink}"').replace('stroke="#e24a2e"', f'stroke="{red}"'))
    if ink not in mark or red not in mark:
        raise BuildError('the mark in tools/build_site.py changed: its colors could not be set for paper')
    sa = E(c['sa']).replace('॥', '<span class="d">॥</span>').replace('।', '<span class="d">।</span>')
    return f'''<!doctype html><meta charset="utf-8"><style>
{faces}html, body {{ margin: 0; }}
*, *::before, *::after {{ box-sizing: border-box; }}
p, h1 {{ margin: 0; }}
.card {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {paper}; color: {ink}; font-family: "Anek Latin", sans-serif;
  padding: 72px 80px; display: grid; grid-template-columns: 5fr 6fr; column-gap: 64px; }}
.thread {{ position: absolute; left: 0; right: 0; top: 98px; height: 4px; background: {red}; }}
.left {{ position: relative; display: flex; flex-direction: column; }}
.name {{ display: flex; align-items: center; font-size: 30px; font-weight: 600; letter-spacing: -.01em; align-self: flex-start; }}
.name svg {{ width: 56px; height: 56px; }}
.name span {{ background: {paper}; padding: 0 16px 0 14px; }}
h1 {{ margin-top: auto; font-size: 68px; line-height: 1; font-weight: 700; letter-spacing: -.035em; text-wrap: balance; }}
.counts {{ margin-top: 22px; font-size: 24px; line-height: 1.38; color: {faint}; }}
.site {{ margin-top: 24px; font-size: 24px; font-weight: 600; }}
.leaf {{ position: relative; align-self: center; background: {raised}; border: 1.5px solid {edge}; border-radius: 28px; padding: 44px 44px 40px; }}
.ref {{ font-size: 20px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: {red_text}; }}
.sa {{ margin-top: 18px; font-family: "Tiro Devanagari Sanskrit", serif; font-size: 33px; line-height: 1.55; white-space: pre; }}
.d {{ color: {red_text}; }}
.en {{ margin-top: 22px; padding-top: 22px; border-top: 1px solid {edge}; font-family: "Tiro Devanagari Sanskrit", serif; font-size: 25px; line-height: 1.4; text-wrap: pretty; }}
</style><div class="card"><div class="thread"></div>
<div class="left"><div class="name">{mark}<span>Vivek Sarita</span></div><h1>{E(HEADLINE)}</h1><p class="counts">{E(c["counts"])}</p><p class="site">viveksarita.com</p></div>
<div class="leaf"><p class="ref">{E(c["ref"])}</p><p class="sa" lang="sa">{sa}</p><p class="en">{E(c["en"])}</p></div></div>'''


CHECK_JS = '''async () => {
  await document.fonts.ready;
  const card = document.querySelector('.card');
  const box = card.getBoundingClientRect();
  const out = [...card.querySelectorAll('p, h1, .name, .leaf')].filter(e => {
    const r = e.getBoundingClientRect();
    return r.right > box.right - 40 || r.bottom > box.bottom - 40 || e.scrollWidth > e.clientWidth + 1;
  }).map(e => e.className || e.tagName);
  return {out, sa: document.fonts.check('33px "Tiro Devanagari Sanskrit"', 'क'), ui: document.fonts.check('700 68px "Anek Latin"', 'a')};
}'''


def main():
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
    try:
        c = content(make_social.load_library())
    except BuildError as e:
        sys.exit(f'make_repo_preview: {e}')
    html = card(c)
    hit = NO_AUTHOR.search(re.sub(r'base64,[A-Za-z0-9+/=]+', '', html))   # the site's rule: the picture names no one
    if hit:
        sys.exit(f'make_repo_preview: the picture names someone behind the site ({hit.group(0)})')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with sync_playwright() as p:
        try:
            b = p.chromium.launch(channel='chrome')
        except PlaywrightError:
            b = p.chromium.launch()   # no installed Chrome: Playwright's own Chromium; the fonts are embedded either way
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content(html, wait_until='load')
        r = pg.evaluate(CHECK_JS)
        data = make_social.strip_png(pg.screenshot(type='png'))
        b.close()
    if not (r['sa'] and r['ui']):
        sys.exit('make_repo_preview: a font did not load')
    if r['out']:
        sys.exit(f'make_repo_preview: text overflows or leaves the 40px safe edge: {r["out"]}')
    if struct.unpack('>II', data[16:24]) != (W, H):
        sys.exit('make_repo_preview: the picture is not 1280 x 640')
    with open(OUT, 'wb') as f:
        f.write(data)
    print(f'{os.path.relpath(OUT, ROOT)} written: {len(data) // 1024} KB (GitHub takes up to 1 MB)')


if __name__ == '__main__':
    main()
