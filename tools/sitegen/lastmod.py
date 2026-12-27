"""Each page's last-modified date for sitemap.xml, read from git: the date of the newest commit that touched the files
the page is made from. The build never reads the clock, so the same checkout always gives the same dates.

What a page is made from:
- a chapter page: its source file in scriptures/;
- a text's home: its source files and the README of their folder;
- an About page: tools/sitegen/pages_about.py, where its words are written, and the registry and editions it lists;
- a guide: its own file in docs/guides/; the Guides page: every file there; a story and the Stories page, the same in docs/stories/;
- every other page: the library's data (docs/, sayings/), which its lines, situations and topics come from.
The site's code and styles are left out on purpose: a change of layout is not a change of what a page says.

A checkout without its history (a shallow clone, as CI makes) gives every file the one commit it has, so every page
gets that commit's date; a build for publishing is made from a full clone. Without git at all there are no dates,
the sitemap is written without them, and tools/check_site.py fails the build.
"""
import os
import subprocess

ABOUT = ['tools/sitegen/pages_about.py', 'docs/texts.json', 'docs/editions.json']
LIBRARY = ['docs/', 'sayings/']


def dates(root):
    """Path (relative to the repository, with forward slashes) -> the YYYY-MM-DD of the newest commit that touched it."""
    try:
        # Dates in UTC, whatever the committer's zone: check_site compares them with today's UTC date, and a commit at
        # 00:30 in India is still the day before in UTC.
        out = subprocess.run(['git', '-C', root, '-c', 'core.quotePath=false', 'log', '--format=%x00%cd', '--date=format-local:%Y-%m-%d',
                              '--name-only', '--no-renames', 'HEAD'],
                             capture_output=True, text=True, encoding='utf-8', check=True, timeout=120,
                             env={**os.environ, 'TZ': 'UTC'}).stdout
    except (OSError, subprocess.SubprocessError):
        return {}
    found = {}
    for chunk in out.split('\x00')[1:]:
        day, *files = chunk.strip('\n').split('\n')
        for f in files:
            if f and day > found.get(f, ''):
                found[f] = day
    return found


def shallow(root):
    """True in a shallow clone, where every file carries the newest commit's date."""
    try:
        return subprocess.run(['git', '-C', root, 'rev-parse', '--is-shallow-repository'], capture_output=True, text=True,
                              timeout=30).stdout.strip() == 'true'
    except (OSError, subprocess.SubprocessError):
        return False


def newest(known, sources):
    """The newest date among `sources`: a path ending in / stands for every file under that folder. '' when none is known.
    A folder's own Markdown notes (docs/DESIGN.md and the like) are not page content, so docs/ counts its data files only."""
    best = ''
    for src in sources:
        if src.endswith('/'):
            for path, day in known.items():
                if path.startswith(src) and not (src == 'docs/' and path.endswith('.md')) and day > best:
                    best = day
        elif known.get(src, '') > best:
            best = known[src]
    return best


def sources(path, chapter_files, home_files):
    """What the page at folder address `path` is made from (see the module's notes)."""
    if path in chapter_files:
        return [chapter_files[path]]
    if path in home_files:
        files = home_files[path]
        return files + sorted({os.path.dirname(f) + '/README.md' for f in files})
    if path.startswith('about/'):
        return ABOUT
    if path.startswith('guides/'):
        slug = path[len('guides/'):].strip('/')
        return [f'docs/guides/{slug}.md'] if slug else ['docs/guides/']
    if path.startswith('stories/'):
        slug = path[len('stories/'):].strip('/')
        return [f'docs/stories/{slug}.md'] if slug else ['docs/stories/']
    return LIBRARY
