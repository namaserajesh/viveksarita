"""The page shell: head, header, the site menu and the footer. Every page goes through `page()`."""
import re
from html import escape as E

from . import components as C
from . import design
from . import icons

# The one font file every page's first screen needs (the header and the headings): fetched before the stylesheet
# that names it has been read. The other faces are found through web/css/tokens.css as a page's text asks for them.
FIRST_FONT = 'anek-latin-variable-latin.woff2'
SECTIONS = [('life/', 'Life areas'), ('scriptures/', 'Scriptures'), ('niti/', 'Practical wisdom (Niti)'), ('topics/', 'Topics A to Z'),
            ('wisdom-map/', 'How ideas connect')]
MORE = [('life/lines/', 'Lines to live by'), ('life/sayings/', 'Sayings'), ('life/quoting-a-line/', 'Quoting a line to others'),
        ('life/kept/', 'Saved lines')]
ABOUT = [('about/', 'About'), ('about/editorial-standards/', 'Editorial standards'), ('about/how-lines-are-checked/', 'How lines are checked'),
         ('about/sources/', 'Sources'), ('about/corrections/', 'Corrections'), ('about/disclaimer/', 'Disclaimer'), ('about/privacy/', 'Privacy')]
# Cloudflare Web Analytics, written into our own pages (Rajesh Namase, 2026-12-12, "Do the needful" on the
# specification.website audit, item 9; "Count everyone": every visitor is counted, EU included, so the dashboard's
# EU-excluding edge injection is off): Cloudflare's automatic injection rewrote every page at the edge, which dropped
# the page's ETag, so a browser could never revalidate a page cheaply. The token is the site's public beacon id (it is in
# every page either way); no cookie, nothing that identifies a reader. Only a build with the public address carries it,
# so a local or preview build reports nothing. The script and report hosts are the ones release.CSP allows.
ANALYTICS_TOKEN = 'ad6c9aad354f4d0bb32947a9f2ab8a17'


def _analytics(site):
    if site.base != 'https://viveksarita.com/':
        return ''
    return ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
            f"data-cf-beacon='{{\"token\": \"{ANALYTICS_TOKEN}\"}}'></script>")


# Sets the theme before the first paint, so a saved choice never flashes the other palette: a blocking file
# (web/js/boot.js), not an inline script, so the Content-Security-Policy in _headers can refuse inline scripts.
def theme_boot(up):
    return f'<script src="{up}assets/js/boot.js?v={asset_version()}"></script>'


_VERSION = []


def asset_version():
    """A short hash of every file under web/js and web/css, added as ?v= to each script and stylesheet address (and,
    by build_site.py, to each import between scripts). The host lets a browser keep CSS and JS for four hours without
    asking again, so on 2026-12-04 a reader kept running the old home.js after a fix went live; a new address on every
    code change makes the browser fetch the new file, while unchanged code keeps its address and stays cached."""
    if not _VERSION:
        import hashlib
        import os
        web = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'web')
        h = hashlib.sha256()
        for folder in ('js', 'css'):
            for where, dirs, names in sorted(os.walk(os.path.join(web, folder))):
                dirs.sort()
                for name in sorted(names):
                    path = os.path.join(where, name)
                    h.update(os.path.relpath(path, web).encode() + b'\0')
                    with open(path, 'rb') as f:
                        h.update(f.read())
        _VERSION.append(h.hexdigest()[:10])
    return _VERSION[0]


class Site:
    """What the build knows while it writes pages: the library, and which addresses exist yet."""

    def __init__(self, lib, paths, explicit=False, base='', design=False):
        self.lib = lib
        self.design = design       # a build for judging open design choices: both versions of each, and the panel (design.py)
        self.paths = set(paths)
        self.explicit = explicit   # write folder links as folder/index.html, for hosts that do not serve an index
        self.base = base           # the site's public address with a closing slash, or '' while it has none
        self.absolute = ''         # set for the not-found page only: every address starts here instead of being relative

    def url(self, path):
        """The public address of a page, for the canonical link, the breadcrumb data and the sitemap."""
        return self.base + path

    def up(self, depth):
        """The way from a page `depth` folders down to the top of the site."""
        return self.absolute or '../' * depth

    def href(self, depth, path):
        """A relative address from a page `depth` folders down to `path` (a folder, with an optional #anchor)."""
        folder, _, frag = path.partition('#')
        if self.explicit:
            folder += 'index.html'
        full = self.up(depth) + folder + ('#' + frag if frag else '')
        return full or './'

    def built(self, path):
        return path.split('#')[0] in self.paths

    def linkable(self):
        """The addresses the scripts may link to. The reading shelf (shelf/, books not yet checked) is not among them: no
        answer, search result or map card leads there."""
        return sorted(p for p in self.paths if not p.startswith('shelf/'))

    def attrs(self, depth, path):
        """The href of an internal link, as an attribute string. A link to a page this build does not
        write yet is marked, so the browser can say so instead of landing on a missing page."""
        return f' href="{E(self.href(depth, path))}"' + ('' if self.built(path) else ' data-soon')

    def link(self, depth, path, label, cls='', extra=''):
        return f'<a{" class=" + chr(34) + cls + chr(34) if cls else ""}{self.attrs(depth, path)}{extra}>{label}</a>'


def pages_topics_letters(lib):
    from . import pages_topics   # here, not at the top: that module imports this one
    return pages_topics.letters(lib)


def texts_in(section):
    """The texts this build shows in a header section, with their labels from the registry (docs/texts.json)."""
    from . import texts
    shown = {t['id'] for t in texts.TEXTS}
    return [(texts.HOME[tid] + '/', label) for tid, label in texts.NAV if tid in shown and texts.HOME[tid].startswith(section)]


def plans_item():
    """The way to the reading plans, only while some plan is shown (a build with none writes no plan pages)."""
    from . import plans
    return plans.nav_item()


def bars(lib):
    """The second row of navigation: each header section's own pages."""
    return {
        'life/': [(f'life/{a["slug"]}/', a['name']) for a in lib.areas] + MORE[:2],
        'scriptures/': [('scriptures/', 'All books')] + texts_in('scriptures/') + plans_item(),
        'niti/': [('niti/', 'Overview')] + texts_in('niti/') + [('niti/topics/', 'Topics'), ('niti/shared-lines/', 'Shared lines')],
        'topics/': [('topics/#popular', 'Most lines')] + [(f'topics/#{L.lower()}', L) for L in pages_topics_letters(lib)],
        'wisdom-map/': [('wisdom-map/', 'All graphs'), ('wisdom-map/library/', 'The whole library'), ('wisdom-map/connections/', 'Connection map'),
                        ('wisdom-map/cause-and-effect/', 'Cause and effect'), ('wisdom-map/dialogues/', 'Dialogues')],
    }


def _bar(site, depth, section, path):
    items = bars(site.lib).get(section)
    if not items:
        return ''
    # The item for this page is the longest one its address starts with; a section's own first page matches only itself.
    here = max((p for p, _ in items if path == p or (p != section and path.startswith(p))), key=len, default=None)
    mark = ' aria-current="page"'
    if section == 'topics/' and here is None:
        # A topic's page sits under its letter: that letter is marked as where the reader is, though it is not this page.
        from . import pages_topics   # here, not at the top: that module imports this one
        here, mark = pages_topics.letter_item(site.lib, path), ' aria-current="true"'
    links = ''.join('<li>' + site.link(depth, p, E(t), extra=mark if p == here else '') + '</li>' for p, t in items)
    label = dict(SECTIONS)[section]
    az = ' section-bar-az' if section == 'topics/' else ''
    return f'<nav class="section-bar surface-page{az}" aria-label="{E(label)}"><div class="wrap"><ul>{links}</ul></div></nav>'


def _menu(site, depth, path=''):
    lib = site.lib
    areas = ''.join(
        '<li>' + site.link(depth, f'life/{a["slug"]}/',
                           icons.area(a['id']) + f'<span class="menu-area-words"><span class="menu-area-name">{E(a["name"])}</span>'
                           f'<span class="menu-area-blurb">{E(a["blurb"])}</span></span>',
                           # the area you are in is marked, as the section bar marks it
                           extra=' aria-current="page"' if path == f'life/{a["slug"]}/' else '') + '</li>'
        for a in lib.areas)
    more = ''.join('<li>' + site.link(depth, p, E(t)) + '</li>' for p, t in MORE + plans_item())
    sections = ''.join('<li>' + site.link(depth, p, E(t)) + '</li>' for p, t in [('#ask', 'Ask a question')] + SECTIONS[1:] + [('search/', 'Search')] + ABOUT[:1])
    return (f'<dialog class="site-menu surface-page" id="site-menu" aria-labelledby="site-menu-title">'
            f'<div class="wrap site-menu-in"><div class="site-menu-top"><h2 id="site-menu-title">Areas of life</h2>'
            f'<button class="icon-btn menu-close" type="button" aria-label="Close the menu">{C.CLOSE}</button></div>'
            f'<ul class="menu-areas">{areas}</ul><ul class="menu-more">{more}</ul>'
            f'<ul class="menu-sections">{sections}</ul></div></dialog>')


def _header(site, depth, section, ask, search=True, path=''):
    nav = []
    for href, label in SECTIONS:   # not `path`: that is the page's own, which the menu marks as current
        current = ' aria-current="true"' if section == href else ''
        if href == 'life/':
            nav.append('<li class="has-menu">' + site.link(depth, href, E(label), extra=current) +
                       f'<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu" '
                       f'aria-label="Show the areas of life">{C.CHEVRON}</button></li>')
        else:
            nav.append('<li>' + site.link(depth, href, E(label), extra=current) + '</li>')
    home = E(site.href(depth, ''))
    # The key hint is written for any keyboard; the site script turns it into the Mac's sign on a Mac. It is a hint
    # for the eye only: a screen reader has its own ways to the search box.
    return (f'<header class="site-header surface-page"><div class="wrap site-header-in">'
            f'<a class="brand" href="{home}">{C.MARK}<span>Vivek Sarita</span></a>'
            f'<nav class="site-nav" aria-label="Sections"><ul>{"".join(nav)}</ul></nav><div class="site-tools">'
            + (f'<form class="site-search" role="search"><label class="vh" for="site-q">Search the library, or type a reference such as Gita 2.47</label>'
               f'<span class="site-search-icon">{C.SEARCH}</span>'
               f'<input id="site-q" type="search" placeholder="Search or 2.47" autocomplete="off" enterkeyhint="search" spellcheck="false">'
               f'<kbd class="site-search-key" aria-hidden="true">Ctrl K</kbd></form>' if search else '')
            + (f'<a class="btn btn-ask" href="{E(site.href(depth, "#ask"))}">Ask</a>' if ask else '')
            + (site.link(depth, 'search/', C.SEARCH, cls='icon-btn only-narrow', extra=' aria-label="Search"') if search else '') +
            # Light or dark at one press. The footer's three-way choice holds the state; this sets Light or Dark there.
            f'<button class="icon-btn theme-toggle" type="button" aria-label="Switch to the dark theme">{C.SUN}{C.MOON}</button>'
            f'<button class="icon-btn only-narrow menu-open" type="button" aria-expanded="false" aria-controls="site-menu" aria-label="Menu">{C.MENU}</button>'
            f'</div></div></header>{_menu(site, depth, path)}')


def guides_item():
    """The footer's way to the guides, only while some guide is shown (a public build with none has no guides/)."""
    from . import guides
    return [(guides.SECTION, guides.NAME)] if guides.SHOWN else []


def stories_item():
    """The footer's way to the stories, only while some story is shown."""
    from . import stories
    return [(stories.SECTION, stories.NAME)] if stories.SHOWN else []


def _footer(site, depth):
    lib = site.lib
    col = lambda title, items: (f'<div class="foot-col"><h2>{E(title)}</h2><ul>'
                                + ''.join('<li>' + site.link(depth, p, E(t)) + '</li>' for p, t in items) + '</ul></div>')
    life = [(f'life/{a["slug"]}/', a['name']) for a in lib.areas]
    counts = lib.meta['nodes']
    return (f'<footer class="site-footer surface-page" id="site-map"><div class="wrap">'
            f'<p class="foot-iti"><span lang="sa">इति</span> <span class="foot-iti-gloss"><i>iti</i>, “here it ends”: the word that closes every chapter of a Sanskrit text.</span></p>'
            f'<nav class="foot-cols" aria-label="Site map">{col("Life areas", life)}{col("Read", SECTIONS[1:] + MORE + plans_item() + guides_item() + stories_item())}{col("About", ABOUT)}</nav>'
            f'<div class="foot-base"><p>Vivek Sarita. {counts["verse"]:,} verses in {counts["text"]} texts; '
            f'{sum(v["status"] in ("print-checked", "witness-checked") for v in lib.verses):,} are checked against a second source, and every line says how it was checked.</p>'
            f'<fieldset class="seg foot-theme" id="theme"><legend>Theme</legend><div class="seg-in">'
            f'<label><input type="radio" name="theme" value="system" checked><span>System</span></label>'
            f'<label><input type="radio" name="theme" value="light"><span>Light</span></label>'
            f'<label><input type="radio" name="theme" value="dark"><span>Dark</span></label></div></fieldset>'
            # Install as an app: shown by site.js only where the browser can install it (navigator.install or its
            # beforeinstallprompt), so no browser ever sees a button that does nothing.
            f'<p class="foot-install" hidden><button class="btn btn-text" id="install-app" type="button">Install as an app</button>'
            f'<span id="install-status"></span></p>'
            # A daily reminder: a calendar file made on the reader's device (site.js, web/js/ics.js), so it needs
            # script and a browser that can save a made file; site.js shows it only then. A row of its own, so
            # opening it moves nothing above it.
            f'<details class="foot-remind" id="remind" hidden><summary class="btn btn-text">Add a daily reminder</summary>'
            f'<div class="remind-in"><p class="remind-note" id="remind-note">One calendar event that repeats every day at this time and opens '
            f'today’s verse. Open the saved file to add it to your calendar; change the time there whenever you like.</p>'
            f'<p class="remind-row"><label for="remind-time">Time</label><input type="time" id="remind-time" value="07:00" required aria-describedby="remind-note">'
            f'<button class="btn btn-quiet" id="remind-save" type="button">Save the reminder file</button></p>'
            f'<p class="remind-status" id="remind-status"></p></div></details></div>'
            # The one line that says answers come from an AI (Anthropic's Usage Policy: disclose it in the product
            # interface; decided 2026-11-22: at the very bottom, not beside the question box or on an answer).
            f'<p class="foot-ai">Answers draw on the Gita, Vidura, Chanakya and other old Indian wisdom: an AI guide finds the lines that fit '
            f'your question and writes the answer around them. {site.link(depth, "about/disclaimer/", "How answers are written")}</p>'
            f'</div><p class="vh" id="copy-live" role="status"></p><div class="notice" hidden><p id="notice-text"></p>'
            f'<button class="icon-btn notice-close" type="button" aria-label="Dismiss this notice">{C.CLOSE}</button></div></footer>')


def _captions(body):
    """A wide table scrolls sideways inside its own box. Its caption is lifted out and shown above the box,
    so it wraps to the screen and is never cut mid-sentence; the table keeps it, unseen, for a screen reader,
    which is why the copy above the box is hidden from one (it would hear the caption twice)."""
    return re.sub(r'(<div class="chart-scroll"[^>]*>)(<table[^>]*>)<caption>(.*?)</caption>',
                  r'<p class="chart-cap" aria-hidden="true">\3</p>\1\2<caption class="vh">\3</caption>', body, flags=re.S)


SUFFIX = ' · Vivek Sarita'   # a middle dot, as TechLila sets its titles (Rajesh Namase, 2026-12-12)
OLD_SUFFIX, NAME = ' | Vivek Sarita', 'Vivek Sarita'   # titles written before the middle dot still end in the bar
TITLE_MAX = 60   # a search result cuts a longer title
DESC_MAX = 158   # and a longer description


def _fit(candidates, limit):
    """The first wording that fits; a page may give several, fullest first. The last is used if none fits."""
    candidates = [candidates] if isinstance(candidates, str) else list(candidates)
    return next((c for c in candidates if len(c) <= limit), candidates[-1])


def _fit_title(candidates):
    """A title keeps the site's name at its end while that fits; a long one drops the name before any of its own words."""
    candidates = [candidates] if isinstance(candidates, str) else list(candidates)
    # the name is stripped in either form, the middle dot or the older bar, so it is never written twice
    bare = [next((c[:-len(x)] for x in (SUFFIX, OLD_SUFFIX) if c.endswith(x)), c) for c in candidates]
    for c in bare:   # fullest wording first: with the site's name if that fits, without it before any shorter wording is tried
        if NAME in c and len(c) <= TITLE_MAX:   # a title that already names the site ("About Vivek Sarita") takes no suffix
            return c
        if len(c + SUFFIX) <= TITLE_MAX:
            return c + SUFFIX
        if len(c) <= TITLE_MAX:
            return c
    return bare[-1]


def page(site, *, path, title, description, body, styles=(), scripts=(), section=None, body_class='', ask=True, listed=True, search=True):
    """A whole document. `path` is the folder address ('' for the home page). The home page is the
    question itself, so it drops the header's Ask button: one primary action per page; the search page
    drops the header's search box for the same reason. A page that is not `listed` (the not-found page, the
    search page, the reader's saved lines) gets no canonical address, asks search engines to leave it out, and is kept
    out of sitemap.xml. A title too long for a search
    result loses the site's name from its end before it loses any of its own words."""
    depth = path.count('/')
    up = site.up(depth)
    title, description = _fit_title(title), _fit(description, DESC_MAX)
    meta = (f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(description)}"><meta property="og:type" content="website">'
            '<meta property="og:site_name" content="Vivek Sarita">'
            # The share card needs a full address, so it is named only once the site has one; until then a link shows words alone.
            + (f'<meta property="og:image" content="{E(site.base)}assets/img/share.jpg"><meta property="og:image:width" content="1200">'
               '<meta property="og:image:height" content="630"><meta property="og:image:alt" content="Vivek Sarita: What weighs on you today?">'
               '<meta name="twitter:card" content="summary_large_image">' if site.base else '<meta name="twitter:card" content="summary">') +
            # the browser's own bars take the header's paper: the light paper, or the dark one on a dark device
            # (web/css/tokens.css --lt-paper and --dk-paper as hex)
            '<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f9f2e7">'
            '<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#120d09">')
    if not listed:
        meta += '<meta name="robots" content="noindex">'
    elif site.base:
        meta += f'<link rel="canonical" href="{E(site.url(path))}"><meta property="og:url" content="{E(site.url(path))}">'
    # Where a page opens on a cover, a browser that fades between pages waits for the cover before it paints,
    # so the fade never lands on a half-drawn page. Other browsers ignore the line.
    if 'id="top"' in body:
        meta += '<link rel="expect" href="#top" blocking="render">'
    v = asset_version()
    css = ''.join(f'<link rel="stylesheet" href="{up}assets/css/{name}.css?v={v}">' for name in ('tokens', 'base', 'chrome', 'listen', *styles, 'motion'))   # listen: the Listen button stands on every page that shows a verse
    js = ''.join(f'<script type="module" src="{up}assets/js/{name}.js?v={v}"></script>' for name in ('site', 'listen', *scripts))
    if site.design:
        js += design.foot(up)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)}</title>'
            f'<meta name="description" content="{E(description)}">{meta}<meta name="color-scheme" content="light dark">'
            f'<link rel="icon" href="{up}assets/mark.svg" type="image/svg+xml"><link rel="icon" href="{up}assets/img/icon-32.png" sizes="32x32" type="image/png">'
            f'<link rel="apple-touch-icon" href="{up}assets/img/icon-180.png"><link rel="manifest" href="{up}assets/site.webmanifest">'
            f'<link rel="preload" href="{up}assets/fonts/{FIRST_FONT}" as="font" type="font/woff2" crossorigin>'
            f'{css}{theme_boot(up)}{design.head(up) if site.design else ""}</head>'
            f'<body{" class=" + chr(34) + body_class + chr(34) if body_class else ""}>'
            f'<a class="skip" href="#main">Skip to the content</a>{_header(site, depth, section, ask, search, path)}'
            f'{_bar(site, depth, section, path)}<main id="main" data-root="{up}"{" data-explicit" if site.explicit else ""}>{_captions(body)}</main>'
            f'{_footer(site, depth)}{js}{_analytics(site)}</body></html>')
