#!/usr/bin/env python3
"""The social kit, stage 1: a week of draft posts for the site's social accounts (X, a LinkedIn page, a Facebook
page), made on this machine and looked at in a local preview before anything leaves it. Nothing here uploads, posts
or calls a network; stage 2 (the image host and the drafts in the scheduling tool) is separate and not built yet.

    python3 -I -B tools/make_social.py                         next week: pick, write captions, draw cards, preview
    python3 -I -B tools/make_social.py --week 2026-W50         a given ISO week
    python3 -I -B tools/make_social.py --show-proposed         also draw the allowlist rows not yet approved, marked so
    python3 -I -B tools/make_social.py --no-render             pick and write captions only (no browser)
    python3 -I -B tools/make_social.py --week 2026-W50 --mark-used   log the week's posts once they are drafted
    python3 -I -B tools/make_social.py --self-test             the gates on fixed cases (tools/check_site.py runs it too)
    python3 -I -B tools/make_social.py --daily                 a daily quote card for each of the next 7 days
    python3 -I -B tools/make_social.py --daily 2026-12-15 --days 14   from a given date
    python3 -I -B tools/make_social.py --threads               a long X thread (5 to 7 posts) for each thread row of the allowlist
    python3 -I -B tools/make_social.py --threads --thread k:ahimsa    also a draft for an id not on the allowlist yet

What a week holds is social/mix.tsv (four kinds: a verse card, a situation thread, a saying, a myth check). What may
be drawn is decided by gates that fail closed, read through the site's own loaders (sitegen.model.Library), never from
the built JSON:

- verse: a line of the home page's daily round (pages_home.daily) that is fit for guidance, marked fine to forward
  (group_ok), checked (print- or witness-checked), with no caution, and whose meaning is a whole sentence;
- situation and saying: only a row of social/allow.tsv marked approved = yes whose checksum still matches the words
  that would be posted (a change to the words after approval stops the row until it is approved again), and which
  passes the fixed exclusions below (no off-site or misattributed file, no scripture or devotional saying file, no
  theme of grief, illness, family or the spiritual paths, no sensitive word);
- myth: an approved row of docs/myth-checks.tsv, posted with its check and its scope, never a bare verdict.

Every post then passes the post gates: each X post within 280 weighted characters (an address counts 23; a caption
over the limit is refused, never cut), the LinkedIn text within 3,000 characters, alt text within 1,000, the page link
present in the fresh build (_site), and no name of the owner (sitegen.model.NO_AUTHOR) in any caption, alt text, file
name or address. A pick that fails a gate is skipped, with its reasons, and the walk goes on to the next candidate in
the rotation; a slot with no candidate left stays empty, with the reason, and nothing is relaxed to fill it.

Rotation: each kind's candidates are in a fixed order (the daily round's own order for verses, a hash of the id for the
rest). Week n starts the walk at n times the kind's weekly count, so weeks differ without any log, and an item drafted
in the last `window` weeks (social/log.tsv) is skipped. The log is written only by --mark-used, which records what the
week's reviewed manifest holds; a preview never writes it.

Drawing uses Playwright and the installed Chrome, as tools/make_share.py does, with the site's own fonts embedded. Text
shrinks to fit, down to a floor; a card that still overflows, or whose fonts did not load, fails. PNG metadata chunks
are stripped and each file is named by its content hash, so a name never points at changed pixels. The manifest
records each image's eventual public address (MEDIA_URL plus the name). Output goes to social/out/<week>/ (git-ignored):
manifest.json, preview.html and the images.

Two more runs (issue #95 item 12: a daily quote card and X thread drafts), outside the weekly mix and its log:

- --daily: one verse card a date, the line the home page shows as today's verse on that date (the same round and the
  same day count as web/js/home.js), when it passes the verse gates; on a date whose home line fails them, the line of
  the gated pool for that day instead, with the reason recorded. Output: social/out/daily-<first date>/.
- --threads: a long X thread for a situation or a topic, 5 to 7 posts: the name and the advice, then one post a line
  (our meaning, the reference and the link to the verse's anchor on its chapter page), the opening of the longer
  answer, the course of steps, and the page link. A thread is drawn only from a `thread` row of social/allow.tsv marked
  approved = yes whose checksum still matches every word the thread would carry; any other row, and any --thread id, is
  drafted and marked NOT APPROVED. The item gates are the situation's, widened to a topic and to every word a thread
  carries. Output: social/out/threads/.

Nothing here posts, uploads or connects to an account: the owner posts the drafts by hand.
"""
import argparse
import base64
import datetime
import hashlib
import json
import os
import re
import struct
import sys
import tempfile
import unicodedata
import zlib
from html import escape as E

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Under -I Python leaves the script's own folder off the path, so the builder's modules are added by hand.
sys.path.insert(0, os.path.join(ROOT, 'tools'))

from sitegen import audit, pages_home, pages_life, texts, urls  # noqa: E402 -- imported after the sys.path insert above
from sitegen import components as C  # noqa: E402 -- imported after the sys.path insert above, which -I needs
from sitegen.model import NO_AUTHOR, OFF_SITE, BuildError, Library, tsv_rows  # noqa: E402 -- imported after the sys.path insert above, which -I needs

SITE_URL = 'https://viveksarita.com/'
MEDIA_URL = 'https://media.viveksarita.com/'   # stage 2 uploads each image here under its own name
SOCIAL = os.path.join(ROOT, 'social')
MIX = os.path.join(SOCIAL, 'mix.tsv')
ALLOW = os.path.join(SOCIAL, 'allow.tsv')
LOG = os.path.join(SOCIAL, 'log.tsv')
OUT = os.path.join(SOCIAL, 'out')
SITE = os.path.join(ROOT, '_site')

KINDS = ('verse', 'situation', 'saying', 'myth')
KIND_NAME = {'verse': 'Verse card', 'situation': 'Situation thread', 'saying': 'Saying of the week', 'myth': 'Myth check', 'thread': 'Long thread'}
SIZES = {'portrait': (1080, 1350), 'landscape': (1200, 675)}
CHANNEL_SIZE = {'x': 'landscape', 'linkedin': 'portrait', 'facebook': 'portrait'}
HASHTAGS = {'x': '#wisdom', 'linkedin': '#wisdom #philosophy', 'facebook': '#wisdom #philosophy'}
X_LIMIT, X_URL, LINKEDIN_LIMIT, ALT_LIMIT = 280, 23, 3000, 1000
CHECKED = ('print-checked', 'witness-checked')

# Behind the site: the owner's name, the site's own rule (sitegen.model.NO_AUTHOR). It may not appear in a post.
BEHIND = NO_AUTHOR

# Saying files never drawn, whatever the allowlist says: the owner's own lines (OFF_SITE), quotes with the wrong name,
# and scripture or devotion, which speak from inside one faith to a public, mixed audience (sayings/README.md).
SAYING_FILES_OUT = frozenset(OFF_SITE | {'sayings/misattributed.md', 'sayings/sanskrit-one-liners.md', 'sayings/buddhist.md',
                                         'sayings/marathi-saints.md'})
# Themes never drawn for a situation thread: advice there can reach someone in grief, illness, a hard family or an
# abusive home, or reads as religious instruction, when it arrives unasked in a stranger's feed.
THEMES_OUT = frozenset({'th:L3', 'th:L9', 'th:L11', 'th:L15', 'th:L16', 'th:L17', 'th:L18', 'th:L19', 'th:L20'})
# A second net under the allowlist, read in a situation's name, advice and step and a saying's words and meaning.
SENSITIVE = re.compile(r'\b(suicid\w*|self-harm\w*|abus\w*|violen\w*|assault\w*|rape\w*|kill\w*|death|dying|grie\w*|'
                       r'illness\w*|disease\w*|cancer|divorc\w*|marri\w*|husband\w*|wife|wives|spouse\w*|in-laws?|'
                       r'pray\w*|worship\w*|devot\w*)\b', re.I)

# The divine is named, never a bare "God" (Rajesh Namase, 2026-12-03: "Use Shree Krishna or name instead of God").
# In the texts where Krishna speaks, the speaker line "The Lord said:" is shown as "Shree Krishna said:". Where a
# meaning says "the gods" and its Sanskrit says deva, the post says "the devas", the word the verse itself uses. Any
# other God, gods, Goddess or a Lord that no name follows keeps the post out; nothing is guessed.
KRISHNA_SPEAKS = frozenset({'Gita', 'Uddhava'})
SPEAKER_LINE = re.compile(r'\bThe Lord said:')
GODS = re.compile(r'\b([Tt]he )?gods\b')
UNNAMED_DIVINE = re.compile(r'\b(?:God|Gods|gods|Goddess|goddess|Lord(?!\s+[A-Z][a-z]))\b')


def named(text, v=None):
    """A meaning as a post shows it: the divine named where the verse lets us name it (see KRISHNA_SPEAKS)."""
    if v is not None and v.get('text') in KRISHNA_SPEAKS:
        text = SPEAKER_LINE.sub('Shree Krishna said:', text)
    if v is not None and '\u0926\u0947\u0935' in (v.get('sa') or ''):   # deva in Devanagari
        text = GODS.sub(lambda m: (m.group(1) or '') + 'devas', text)
    return text


def unnamed_divine(text):
    """The words that still name the divine without a name, as a gate reason, or []."""
    left = sorted(set(UNNAMED_DIVINE.findall(text)))
    return [f'names the divine without a name ({", ".join(left)})'] if left else []


MIX_COLUMNS = ['kind', 'count', 'every', 'replaces', 'window']
ALLOW_COLUMNS = ['kind', 'id', 'approved', 'checksum', 'title', 'note']
ALLOW_KINDS = ('situation', 'saying', 'thread')   # thread: a long X thread for a situation or a topic (--threads)
LOG_COLUMNS = ['week', 'kind', 'id']


# ------------------------------------------------------------------ tables

def read_mix(path=MIX):
    """social/mix.tsv: per kind, how many posts in a week (`count`), in which weeks (`every`: 1 every week, 2 every other
    week, counted from the week index), the kind whose count drops by as many in those weeks (`replaces`, or empty), and
    how many weeks an item waits before it may be drawn again (`window`)."""
    out = []
    for line, cells in tsv_rows(path, MIX_COLUMNS):
        kind, count, every, replaces, window = (c.strip() for c in cells)
        where = f'{os.path.basename(path)} line {line}'
        if kind not in KINDS or any(m['kind'] == kind for m in out):
            raise BuildError(f'{where}: the kind is one of {", ".join(KINDS)}, each once')
        if not (count.isdigit() and every.isdigit() and window.isdigit()) or int(every) < 1:
            raise BuildError(f'{where}: count, every and window are whole numbers, every at least 1')
        if replaces and replaces not in KINDS:
            raise BuildError(f'{where}: replaces names a kind or is empty')
        out.append({'kind': kind, 'count': int(count), 'every': int(every), 'replaces': replaces, 'window': int(window)})
    return out


def week_counts(mix, widx):
    """{kind: posts this week}, in the mix file's order."""
    counts = {m['kind']: 0 for m in mix}
    for m in mix:
        if widx % m['every'] == 0:
            counts[m['kind']] += m['count']
    for m in mix:
        if m['replaces'] and widx % m['every'] == 0:
            counts[m['replaces']] = max(0, counts.get(m['replaces'], 0) - m['count'])
    return counts


def read_allow(path=ALLOW):
    """social/allow.tsv: the situations and sayings the owner approved for posting. approved is yes, no or empty (a
    proposal not yet reviewed); only yes is ever drawn. checksum is checksum() of the words the row was approved on."""
    out = []
    for line, cells in tsv_rows(path, ALLOW_COLUMNS):
        kind, rid, approved, checksum_, title, note = (c.strip() for c in cells)
        where = f'{os.path.basename(path)} line {line}'
        if kind not in ALLOW_KINDS:
            raise BuildError(f'{where}: the kind is situation, saying or thread')
        if approved not in ('yes', 'no', ''):
            raise BuildError(f'{where}: approved is yes, no or empty, not {approved!r}')
        if any(r['id'] == rid and r['kind'] == kind for r in out):   # a situation may have its weekly row and its long thread row
            raise BuildError(f'{where}: {kind} {rid} listed twice')
        if not re.fullmatch(r'[0-9a-f]{10}', checksum_):
            raise BuildError(f'{where}: the checksum is 10 lower-case hex digits (make_social.py --show-proposed prints it)')
        out.append({'kind': kind, 'id': rid, 'approved': approved == 'yes', 'checksum': checksum_, 'title': title, 'note': note, 'line': line})
    return out


def read_log(path=LOG):
    """social/log.tsv: what was drafted, by week. Written only by --mark-used."""
    out = []
    for line, cells in tsv_rows(path, LOG_COLUMNS):
        week, kind, rid = (c.strip() for c in cells)
        week_index(week)   # a malformed week stops here
        if kind not in KINDS:
            raise BuildError(f'{os.path.basename(path)} line {line}: unknown kind {kind!r}')
        out.append({'week': week, 'kind': kind, 'id': rid})
    return out


def week_index(week):
    """2026-W50 -> the number of whole weeks since the first Monday of the calendar (a fixed count, so rotation and the
    no-repeat window are plain subtraction)."""
    m = re.fullmatch(r'(\d{4})-W(\d{2})', week or '')
    if not m:
        raise BuildError(f'a week is written like 2026-W50, not {week!r}')
    try:
        monday = datetime.date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
    except ValueError as e:
        raise BuildError(f'{week}: {e}') from None
    return monday.toordinal() // 7


def next_week(today=None):
    today = today or datetime.date.today()
    y, w, _ = (today + datetime.timedelta(days=7)).isocalendar()
    return f'{y}-W{w:02d}'


# ------------------------------------------------------------------ gates on an item

def verse_gates(lib, v):
    """Why a verse may not be posted, or []. The daily round already asks for guidance and a checked status; a public
    feed also needs the line marked fine to forward and free of any caution."""
    out = []
    if v is None or v.get('type') != 'verse' or v['id'] not in lib.nodes:
        return ['not a verse this build shows']
    if not v.get('guide_ok'):
        out.append('not fit for guidance')
    if not v.get('group_ok'):
        out.append('not marked fine to forward (group_ok)')
    if v.get('flag'):
        out.append('carries a caution')
    if v['status'] not in CHECKED:
        out.append(f'status {v["status"]}')
    en = v['en'].strip()
    if en[-1:] not in '.?!"”’\'':
        out.append('its meaning stops mid-sentence')
    if en[:1].islower():
        out.append('its meaning opens mid-sentence')
    out += unnamed_divine(named(en, v))
    return out


def sensitive(*parts):
    hit = SENSITIVE.search(' '.join(p or '' for p in parts))
    return [f'sensitive word ({hit.group(0)})'] if hit else []


def situation_lines(lib, s):
    """A situation thread's lines: its best lines that pass the verse gates, then its further (`also`) lines that pass
    them, at most two. 233 situations have one best line, so the second usually comes from `also`."""
    best = [v for v in lib.guidance(s['id'], 'best') if not verse_gates(lib, v)]
    also = [v for v in lib.guidance(s['id'], 'also') if not verse_gates(lib, v) and v not in best]
    return (best + also)[:2]


def situation_gates(lib, s):
    if s is None or s.get('type') != 'situation':
        return ['not a situation this build shows']
    out = []
    if s['theme'] in THEMES_OUT:
        out.append(f'theme {lib.theme_name.get(s["theme"], s["theme"])} is never posted')
    if not s.get('counsel'):
        out.append('no advice in docs/counsel.tsv')
    elif not situation_lines(lib, s):
        out.append('no line passes the verse gates')
    out += sensitive(s['label'], s.get('counsel'))
    return out


def saying_gates(lib, y):
    if y is None or y.get('type') != 'saying':
        return ['not a saying this build shows']
    out = []
    if y['file'] in SAYING_FILES_OUT:
        out.append(f'{y["file"]} is never posted')
    if not y.get('verified'):
        out.append('not verified')
    out += sensitive(y['label'], y.get('meaning'))
    return out


def myth_gates(lib, r):
    out = []
    if r['status'] != 'approved':
        out.append(f'status {r["status"]}')
    if not r.get('check'):
        out.append('no check text')
    return out


def checksum(lib, kind, rid):
    """A short hash of the words a situation or saying would be posted with. The allowlist keeps it, so a change to
    the words after approval stops the row until it is reviewed again."""
    n = lib.nodes.get(rid)
    if n is None:
        return ''
    if kind == 'situation':
        lines = [[v['id'], v['en'], v['sa']] for v in situation_lines(lib, n)] if n.get('counsel') else []
        words = [n['label'], n.get('counsel') or '', lines]
    elif kind == 'thread':
        lines = [[v['id'], v['en'], v['sa']] for v in thread_lines(lib, n)]
        words = [n['label'], n.get('counsel') or '', n.get('explain') or [], n.get('next') or [], lines]
    else:
        words = [n['label'], n.get('meaning') or '']
    return hashlib.sha256(json.dumps(words, ensure_ascii=False).encode('utf-8')).hexdigest()[:10]


# ------------------------------------------------------------------ long threads (issue #95 item 12)

THREAD_MIN, THREAD_MAX, THREAD_LINES = 5, 7, 3


def thread_lines(lib, n):
    """A long thread's lines, at most three, each passing the verse gates. A situation: its best lines, then its further
    lines. A topic: its lines fit for guidance in the topic page's own order (a line the map uses as an answer first,
    then the library's order of texts)."""
    if n is None:
        return []
    if n.get('type') == 'situation':
        vs = lib.guidance(n['id'], 'best') + [v for v in lib.guidance(n['id'], 'also') if v not in lib.guidance(n['id'], 'best')]
    elif n.get('type') == 'concept':
        shelf = {t['id']: i for i, t in enumerate(texts.TEXTS)}
        vs = sorted((lib.nodes[v] for v in lib.into(n['id'], 'teaches') if lib.nodes[v].get('guide_ok')),
                    key=lambda v: (v['id'] not in lib.curated, shelf[v['text']], v['file'], v['line']))
    else:
        return []
    return [v for v in vs if not verse_gates(lib, v)][:THREAD_LINES]


def thread_gates(lib, n):
    """Why a situation or topic may not become a long thread, or []. The situation thread's gates, widened to a topic and
    to every word a long thread carries (the longer answer and the next steps too)."""
    if n is None or n.get('type') not in ('situation', 'concept'):
        return ['not a situation or topic this build shows']
    out = []
    if n['type'] == 'situation' and n['theme'] in THEMES_OUT:
        out.append(f'theme {lib.theme_name.get(n["theme"], n["theme"])} is never posted')
    if not n.get('counsel'):
        out.append('no advice in docs/counsel.tsv')
    if len(thread_lines(lib, n)) < 2:
        out.append('fewer than two lines pass the verse gates')
    out += sensitive(n['label'], n.get('counsel'), ' '.join(n.get('explain') or []), ' '.join(n.get('next') or []))
    return out


ITEM_GATES = {'situation': situation_gates, 'saying': saying_gates, 'thread': thread_gates}


def compose_thread(lib, rid):
    """A long X thread, 5 to 7 posts, from reviewed text only: the name and the advice; one post a line, with our
    meaning, its reference and the link to the verse on its chapter page; the opening of the longer answer (whole
    sentences); the course of steps; the page link. Over seven posts, the longer answer goes first, then the third
    line; under five, the post_gates refuse it. LinkedIn and Facebook get the same words as one text."""
    n = lib.nodes.get(rid)
    if n is None or n.get('type') not in ('situation', 'concept') or not n.get('counsel'):
        return None
    lead, step = n['counsel_parts']
    situation = n['type'] == 'situation'
    url = link(urls.situation(lib, n) if situation else urls.topic(lib, rid))
    lines = thread_lines(lib, n)
    said = [f'{named(v["en"], v)}\n\n{C.reference(lib, v)}\n{link(urls.verse(v))}' for v in lines]
    opening = pack(sentences(lead), head=n['label'])
    longer = pack(sentences(n['explain'][0]), head=C.LONGER)[:1] if n.get('explain') else []
    course = [f'{when}: {text}' for when, text in zip(C.WHEN, (step, *(n.get('next') or [])))]
    steps = pack(course, head=C.COURSE, sep='\n') if n.get('next') else [f'{C.STEP}: {step}']
    close = [f'More on {n["label"]}: {url}\n\n{HASHTAGS["x"]}']

    def build(k, with_longer):
        return opening + said[:k] + (longer if with_longer else []) + steps + close

    kept = len(said)
    x = build(kept, True)
    if len(x) > THREAD_MAX:
        x = build(kept, False)
    if len(x) > THREAD_MAX and kept > 2:
        kept = 2
        x = build(kept, False)
    used = lines[:kept]   # by count, not by looking for each link in the posts: the link to 2.4 is the start of the link to 2.47
    quoted = ''.join(f'\n\n{named(v["en"], v)}\n{C.reference(lib, v)}: {link(urls.verse(v))}' for v in used)
    long = (f'{n["label"]}\n\n{lead}{quoted}' + (f'\n\n{C.LONGER}\n{n["explain"][0]}' if n.get('explain') else '')
            + '\n\n' + ('\n'.join([C.COURSE] + course) if n.get('next') else f'{C.STEP}: {step}') + f'\n\nMore on {n["label"]}: {url}')
    card = {'kicker': 'When you face this' if situation else 'In plain words', 'title': n['label'], 'lead': lead, 'step': step,
            'pig': texts.BY_ID[lines[0]['text']]['pig'] if lines else '', 'text': lines[0]['text'] if lines else '',
            'key': painting_key('situation' if situation else 'topic', rid)}
    alt = f'Card from Vivek Sarita. {n["label"]}. {lead} {C.STEP}: {step}' + painting_alt(card)
    post = _post('thread', rid, n['label'], url, x, long, card, alt)
    post['verse_links'] = [link(urls.verse(v)) for v in used]
    return post


def thread_post_gates(post, site=SITE):
    """A long thread's own gates on top of post_gates: 5 to 7 posts, and every verse link on a page of the build with
    its anchor."""
    out = []
    n = len(post['channels']['x']['posts'])
    if not THREAD_MIN <= n <= THREAD_MAX:
        out.append(f'a thread of {n} posts, outside {THREAD_MIN} to {THREAD_MAX}')
    if len(post.get('verse_links', [])) < 2:
        out.append('fewer than two verse posts')
    for u in post.get('verse_links', []):
        if site and not anchor_exists(site, u):
            out.append(f'a verse link is not in the build: {u}')
    return out


# ------------------------------------------------------------------ daily quote cards (issue #95 item 12)

def epoch_day(date):
    """The day count web/js/home.js uses to pick today's verse: whole days from 1970-01-01 to the reader's own date."""
    return (date - datetime.date(1970, 1, 1)).days


def daily_pick(lib, date, pool=None):
    """(the verse id for a date's card, a note or ''). The home page's line for that date (pages_home.daily, the same
    round and day count as web/js/home.js) when it passes the verse gates; otherwise the gated pool's line for the day,
    with the home line's reasons in the note. None when the pool is empty."""
    round_ = pages_home.daily(lib)
    if not round_:
        return None, 'the daily round is empty'
    home = round_[epoch_day(date) % len(round_)]
    why = verse_gates(lib, lib.nodes.get(home))
    if not why:
        return home, ''
    pool = candidates(lib, 'verse', [])[0] if pool is None else pool
    if not pool:
        return None, f'the home page\'s line {home} fails the verse gates ({"; ".join(why)}) and the pool is empty'
    return pool[epoch_day(date) % len(pool)], f'the home page\'s line {home} is held back ({"; ".join(why)}); drawn from the gated pool instead'


# ------------------------------------------------------------------ captions

URL_RE = re.compile(r'https?://\S+|\b[a-z0-9-]+\.(?:com|org|net|in|io|co)\b(?:/\S*)?', re.I)


def x_length(text):
    """The weighted length X counts (twitter-text 3): code points up to U+10FF and a few punctuation ranges count 1,
    every other code point 2, and an address 23, after NFC."""
    text = unicodedata.normalize('NFC', text)
    n = X_URL * len(URL_RE.findall(text))
    for ch in URL_RE.sub('', text):
        o = ord(ch)
        n += 1 if (o <= 0x10FF or 0x2000 <= o <= 0x200D or 0x2010 <= o <= 0x201F or 0x2032 <= o <= 0x2037) else 2
    return n


def pack(sentences, head='', limit=X_LIMIT, sep=' '):
    """Whole sentences into as few X posts as they fit, in order; the first post opens with `head`. A sentence that
    alone is over the limit stays whole, so its post fails the length gate rather than being cut. `sep` joins two
    sentences in one post (a newline for a list of steps)."""
    posts, cur = [], head
    for s in sentences:
        joined = (cur + ('\n\n' if cur == head and head else sep) + s) if cur else s
        if x_length(joined) <= limit:
            cur = joined
        else:
            if cur:
                posts.append(cur)
            cur = s
    if cur:
        posts.append(cur)
    return posts


def sentences(text):
    return [x for x in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9“"])', text.strip()) if x]


def link(path):
    return SITE_URL + path


def _deva(text):
    return bool(re.search(r'[ऀ-ॿ]', text))


def compose(lib, kind, rid, myth_rows=None):
    """One post: its words for every channel, its card's content and its alt text, assembled only from reviewed text
    in the library (no new claim, nothing rewritten). Returns None when the id is unknown."""
    if kind == 'verse':
        v = lib.nodes.get(rid)
        if v is None:
            return None
        ref = C.reference(lib, v)
        lang = texts.language(v['text'])
        words = '; '.join(f'{lib.glossary[i]["word"]}: {lib.glossary[i]["gloss"]}' for i in v.get('gloss', []))
        url = link(urls.verse(v))
        en = named(v['en'], v)
        x = [f'{en}\n\n{ref}\n{url}\n\n{HASHTAGS["x"]}']
        long = f'{en}\n\n{ref}' + (f'\n({words})' if words else '') + f'\n\nRead the verse in its chapter: {url}'
        card = {'kicker': ref, 'ref': ref, 'headline': v.get('headline') or '', 'lead': en, 'sa': v['sa'], 'lang': texts.lang(v['text']),
                'pig': texts.BY_ID[v['text']]['pig'], 'text': v['text'], 'key': painting_key(kind, rid)}
        alt = (f'Card from Vivek Sarita. {ref}. Our English meaning: {en} Below it, the verse in {lang}: '
               f'{" ".join(v["sa"].split())}') + painting_alt(card)
        return _post(kind, rid, ref, url, x, long, card, alt)
    if kind == 'saying':
        y = lib.nodes.get(rid)
        if y is None:
            return None
        a = pages_life.saying_for_answer(lib, rid)
        url = link(a['u'])
        meaning = (a['m'] + ('' if a['m'][-1:] in '.?!' else '.')) if a['m'] else ''
        said = f'“{a["q"]}”'
        tail = (f'\n\nIn English: {meaning}' if _deva(a['q']) else f'\n\n{meaning}') if meaning else ''
        x = [f'{said}\n{a["w"]}{tail}\n\n{url}\n\n{HASHTAGS["x"]}']
        long = f'{said}\n{a["w"]}{tail}\n\nMore sayings from this tradition: {url}'
        card = {'kicker': 'Saying of the week', 'lead': a['q'], 'who': a['w'], 'meaning': meaning, 'lang': a.get('g', ''), 'pig': '',
                'key': painting_key(kind, rid)}
        alt = f'Card from Vivek Sarita. {said} {a["w"]}.' + (f' In English: {meaning}' if meaning else '') + painting_alt(card)
        return _post(kind, rid, a['w'], url, x, long, card, alt)
    if kind == 'situation':
        s = lib.nodes.get(rid)
        if s is None or not s.get('counsel'):
            return None
        lead, step = s['counsel_parts']
        lines = situation_lines(lib, s)
        url = link(urls.situation(lib, s))
        x = pack(sentences(lead), head=s['label'])
        x += [f'{named(v["en"], v)}\n({C.reference(lib, v)})' for v in lines]
        x.append(f'A step to take: {step}\n\n{url}\n\n{HASHTAGS["x"]}')
        quoted = ''.join(f'\n\n{named(v["en"], v)}\n{C.reference(lib, v)}' for v in lines)
        long = f'{s["label"]}\n\n{lead}{quoted}\n\nA step to take: {step}\n\nMore lines for this situation: {url}'
        card = {'kicker': 'When you face this', 'title': s['label'], 'lead': lead, 'step': step,
                'pig': texts.BY_ID[lines[0]['text']]['pig'] if lines else '', 'text': lines[0]['text'] if lines else '', 'key': painting_key(kind, rid)}
        alt = f'Card from Vivek Sarita. {s["label"]}. {lead} A step to take: {step}' + painting_alt(card)
        return _post(kind, rid, s['label'], url, x, long, card, alt)
    if kind == 'thread':
        return compose_thread(lib, rid)
    if kind == 'myth':
        r = next((m for m in (myth_rows if myth_rows is not None else lib.myth_checks) if m['id'] == rid), None)
        if r is None:
            return None
        scope = pages_home.claim_scope(lib, r)
        url = link(f'#claim-{r["id"]}')
        x = pack(sentences(r['check']), head=f'A common claim: “{r["claim"]}”\n\nChecked: {r["verdict"]}.')
        x.append(f'{scope}\n\nThe verses cited, with our meaning of each: {url}\n\n{HASHTAGS["x"]}')
        long = (f'A common claim: “{r["claim"]}”\n\nChecked: {r["verdict"]}.\n\n{r["check"]}\n\n{scope}\n\n'
                f'The verses cited, with our meaning of each: {url}')
        card = {'kicker': 'A common claim, checked', 'claim': r['claim'], 'verdict': r['verdict'], 'lead': r['check'], 'scope': scope,
                'pig': texts.BY_ID[r['text']]['pig'], 'text': r['text'], 'key': painting_key(kind, rid)}
        alt = f'Card from Vivek Sarita. A common claim: “{r["claim"]}” Checked: {r["verdict"]}. {r["check"]} {scope}' + painting_alt(card)
        return _post(kind, rid, r['claim'], url, x, long, card, alt)
    raise BuildError(f'unknown kind {kind}')


def _post(kind, rid, title, url, x, long, card, alt):
    return {'kind': kind, 'id': rid, 'title': title, 'link': url, 'card': card, 'alt': alt,
            'channels': {'x': {'posts': x, 'image': None},
                         'linkedin': {'text': f'{long}\n\n{HASHTAGS["linkedin"]}', 'image': None},
                         'facebook': {'text': f'{long}\n\n{HASHTAGS["facebook"]}', 'image': None}}}


def behind_hits(obj, where=''):
    """Every string in a post or a manifest (captions, alt text, titles, file names, addresses) that names someone
    behind the site, as (where, the word)."""
    out = []
    if isinstance(obj, dict):
        for k, val in obj.items():
            out += behind_hits(val, f'{where}.{k}' if where else str(k))
    elif isinstance(obj, list):
        for i, val in enumerate(obj):
            out += behind_hits(val, f'{where}[{i}]')
    elif isinstance(obj, str):
        hit = BEHIND.search(obj)
        if hit:
            out.append((where, hit.group(0)))
    return out


def anchor_exists(site, url):
    """Whether a link's page is in the build at `site` and its anchor, if any, is an id on it."""
    path, _, frag = url[len(SITE_URL):].partition('#')
    page = os.path.join(site, path, 'index.html')
    if not os.path.isfile(page):
        return False
    return not frag or f'id="{frag}"' in open(page, encoding='utf-8').read()


def post_gates(post, site=SITE):
    """Why a composed post may not go out, or []: lengths, the link, and no one behind the site."""
    out = []
    for i, t in enumerate(post['channels']['x']['posts'], 1):
        n = x_length(t)
        if n > X_LIMIT:
            out.append(f'X post {i} is {n} of {X_LIMIT} weighted characters (refused, never cut)')
    n = len(post['channels']['linkedin']['text'])
    if n > LINKEDIN_LIMIT:
        out.append(f'LinkedIn text is {n} of {LINKEDIN_LIMIT} characters')
    if len(post['alt']) > ALT_LIMIT:
        out.append(f'alt text is {len(post["alt"])} of {ALT_LIMIT} characters')
    if not post['link'].startswith(SITE_URL):
        out.append('the link is not on the site')
    elif site and not anchor_exists(site, post['link']):
        out.append(f'the link is not in the build: {post["link"]}')
    for t in (post['channels']['x']['posts'][-1], post['channels']['linkedin']['text'], post['channels']['facebook']['text']):
        if post['link'] not in t:   # a thread carries it in its last post
            out.append('a channel lacks the page link')
            break
    out += [f'names someone behind the site at {w} ({hit})' for w, hit in behind_hits(post)]
    words = ' '.join([*post['channels']['x']['posts'], post['channels']['linkedin']['text'], post['alt']])
    out += unnamed_divine(words)
    return out


def passed(post):
    """The gates a post passed, in words, for the preview."""
    x = post['channels']['x']['posts']
    return ([f'X {"thread of " + str(len(x)) if len(x) > 1 else "post"}: {max(x_length(t) for t in x)}/{X_LIMIT} at most',
             f'LinkedIn {len(post["channels"]["linkedin"]["text"])}/{LINKEDIN_LIMIT}', f'alt {len(post["alt"])}/{ALT_LIMIT}',
             'link in the build', 'names no one behind the site'])


# ------------------------------------------------------------------ candidates and the week's plan

def _hash_order(kind, ids):
    return sorted(ids, key=lambda i: hashlib.sha256(f'{kind}:{i}'.encode('utf-8')).hexdigest())


def candidates(lib, kind, allow):
    """(the kind's candidates in rotation order, the item gates each failed, the pool's counts). Verses: the daily
    round, less any line that fails the verse gates (counted by reason). Situations and sayings: the approved rows of
    the allowlist; a row that fails its own gates or no longer matches its checksum is kept as a candidate, so the walk
    reports it. Myth checks: the approved rows."""
    if kind == 'verse':
        excluded, pool = {}, []
        for vid in pages_home.daily(lib):
            why = verse_gates(lib, lib.nodes.get(vid))
            for w in why:
                excluded[w] = excluded.get(w, 0) + 1
            if not why:
                pool.append(vid)
        return pool, {}, {'eligible': len(pool), 'daily round': len(pages_home.daily(lib)), 'excluded': excluded}
    if kind == 'myth':
        rows = [r for r in lib.myth_checks if not myth_gates(lib, r)]
        return _hash_order(kind, [r['id'] for r in rows]), {}, {'eligible': len(rows), 'rows': len(lib.myth_checks)}
    rows = [r for r in allow if r['kind'] == kind]
    approved = [r for r in rows if r['approved']]
    fails = {}
    for r in approved:
        node = lib.nodes.get(r['id'])
        why = ITEM_GATES[kind](lib, node)
        if node is not None and checksum(lib, kind, r['id']) != r['checksum']:
            why.append('its words changed since approval: review the row again')
        if why:
            fails[r['id']] = why
    return (_hash_order(kind, [r['id'] for r in approved]), fails,
            {'eligible': len(approved) - len(fails), 'approved': len(approved), 'proposed': len(rows) - len(approved)})


def recent(log, kind, widx, window):
    """{id: week} of the items of a kind drafted in the `window` weeks before week index widx."""
    out = {}
    for r in log:
        w = week_index(r['week'])
        if r['kind'] == kind and widx - window <= w < widx:
            out[r['id']] = r['week']
    return out


def plan_week(lib, week, mix, allow, log, site=SITE, fit=None):
    """The week's posts. For each kind of the mix, walk its candidates from this week's start, skipping (with reasons)
    any that fails an item gate, a post gate or the fit check (`fit(post)` returns [] or reasons; None skips drawing),
    or was drafted within the window; take as many as the week holds. Pure: writes nothing."""
    widx = week_index(week)
    counts = week_counts(mix, widx)
    posts, skipped, empty, pools = [], [], [], {}
    for m in mix:
        kind, need = m['kind'], counts[m['kind']]
        order, fails, pools[kind] = candidates(lib, kind, allow)
        if not need:
            continue
        used = recent(log, kind, widx, m['window'])
        start = (widx * max(1, m['count'])) % len(order) if order else 0
        got = 0
        for rid in order[start:] + order[:start]:
            if got == need:
                break
            if rid in used:
                skipped.append({'kind': kind, 'id': rid, 'reasons': [f'drafted in {used[rid]}, within the {m["window"]}-week window']})
                continue
            if rid in fails:
                skipped.append({'kind': kind, 'id': rid, 'reasons': fails[rid]})
                continue
            post = compose(lib, kind, rid)
            why = ['unknown id'] if post is None else post_gates(post, site)
            if not why and fit:
                why = fit(post)
            if why:
                skipped.append({'kind': kind, 'id': rid, 'reasons': why})
                continue
            post['approved'] = True
            post['checksum'] = checksum(lib, kind, rid) if kind in ('situation', 'saying') else ''
            post['passed'] = passed(post) + (post.pop('_fit', []))
            posts.append(post)
            got += 1
        for _ in range(need - got):
            reason = ('no approved row in social/allow.tsv' if kind in ('situation', 'saying') and not pools[kind].get('approved')
                      else 'no candidate left that passes every gate outside the no-repeat window')
            empty.append({'kind': kind, 'reason': reason})
    return {'week': week, 'week_index': widx, 'counts': counts, 'posts': posts, 'skipped': skipped, 'empty': empty, 'pools': pools}


def proposed_posts(lib, allow, site=SITE, fit=None):
    """Every allowlist row not approved, composed and gated as it would be, for the owner's review. Each is marked
    approved: false; none is ever drawn into a week."""
    out = []
    for r in allow:
        if r['approved']:
            continue
        node = lib.nodes.get(r['id'])
        why = ITEM_GATES[r['kind']](lib, node)
        post = compose(lib, r['kind'], r['id'])
        if post is None:
            out.append({'kind': r['kind'], 'id': r['id'], 'title': r['title'], 'approved': False, 'failed': why or ['unknown id']})
            continue
        why += post_gates(post, site) + (thread_post_gates(post, site) if r['kind'] == 'thread' else [])
        if not why and fit:
            why = fit(post)
        post.update(approved=False, checksum=checksum(lib, r['kind'], r['id']), failed=why, passed=[] if why else passed(post) + post.pop('_fit', []))
        post.pop('_fit', None)
        out.append(post)
    return out


# ------------------------------------------------------------------ drawing

def _tokens():
    """The colors the cards use, read from web/css/tokens.css (the site's source of truth), and each text pigment's
    deep and soft tones by the pigment name a text carries."""
    css = open(os.path.join(ROOT, 'web', 'css', 'tokens.css'), encoding='utf-8').read()
    val = dict(re.findall(r'(--[\w-]+):\s*([^;]+);', css))
    pig = {}
    for names, which in re.findall(r'((?:\[data-pig="\w+"\](?:,\s*)?)+)\s*\{\s*--pig:\s*var\(--pig-(\w+)\)', css):
        for n in re.findall(r'data-pig="(\w+)"', names):
            pig[n] = (val[f'--p-{which}-deep'], val[f'--p-{which}-soft'])
    return val, pig


def _font(name):
    with open(os.path.join(ROOT, 'web', 'fonts', name), 'rb') as f:
        return base64.b64encode(f.read()).decode()


FACES = [('Anek Latin', 'anek-latin-variable-latin.woff2', '400 700', 'U+0000-00FF, U+2000-206F'),
         ('Tiro Devanagari Sanskrit', 'tiro-devanagari-sanskrit-regular-latin.woff2', '400', 'U+0000-00FF, U+2000-206F'),
         ('Tiro Devanagari Sanskrit', 'tiro-devanagari-sanskrit-regular-devanagari.woff2', '400', 'U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+25CC, U+A8E0-A8FF'),
         ('Tiro Devanagari Marathi', 'tiro-devanagari-marathi-regular-latin.woff2', '400', 'U+0000-00FF, U+2000-206F'),
         ('Tiro Devanagari Marathi', 'tiro-devanagari-marathi-regular-devanagari.woff2', '400', 'U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+25CC, U+A8E0-A8FF')]
FIT_FLOOR = 0.6   # text may shrink to 60% of its set size; past that the card fails
# Design A geometry (px). Words never stand on the painting: on a wide card the painting starts right of the text column;
# on a tall card the painting has faded out by PORT_MAIN_TOP, where the words' box begins; the header sits on a scrim.
LAND_COL = 660          # the wide card's text column, from the left edge
PORT_MAIN_TOP = 600     # the tall card: the painting band ends and the words' box begins
PORT_FOOT = 150         # the tall card: the words' box ends this far above the bottom (room for the address)
SCRIM = 230             # height of the darkening under the header


# The painting behind a card (design A, Rajesh Namase, 2026-12-03: the painted cover for every kind). A post's own
# painting, made for its line's meaning (Rajesh Namase, 2026-12-03: "New painting" for all six pilot posts), comes first:
# social/paintings/<key>.webp, recorded in social/paintings.json by tools/make_social_paintings.py. Without one, the
# card stands on its text's cover from docs/covers.json (tools/make_covers.py); a saying has no text, so without its own
# painting its card is the deep ground alone.
PAINTINGS = os.path.join(SOCIAL, 'paintings')
PAINTINGS_DATA = os.path.join(SOCIAL, 'paintings.json')
_COVERS = None
_OWN = None


def painting_key(kind, rid):
    """A post's painting key, its file name without .webp: the post id with every run of characters other than
    letters, digits and dots as one '-' ("v:Gita 2.47" -> "v-Gita-2.47", "v:Aitareya Brahmana 7.15, verse 4" ->
    "v-Aitareya-Brahmana-7.15-verse-4"); a myth check's id carries no kind prefix, so it gets "m-"."""
    return re.sub(r'[^A-Za-z0-9.]+', '-', f'm:{rid}' if kind == 'myth' else rid)


def _own_paintings():
    global _OWN
    if _OWN is None:
        _OWN = {}
        if os.path.exists(PAINTINGS_DATA):
            with open(PAINTINGS_DATA, encoding='utf-8') as f:
                _OWN = json.load(f)
    return _OWN


def _covers():
    global _COVERS
    if _COVERS is None:
        with open(os.path.join(ROOT, 'docs', 'covers.json'), encoding='utf-8') as f:
            _COVERS = json.load(f)
    return _COVERS


def text_name(tid):
    """A text's name for a card's corner: "Bhagavad Gita", "Ramayana" (the sentence form without its article or the
    word selection)."""
    name = texts.IN_SENTENCE[tid]
    return (name[4:] if name.startswith('the ') else name).removesuffix(' selection')


def painting(card):
    """The painting a card stands on, as {file, w, h, fy, floor, alt}, or None: the post's own, else its text's cover."""
    own = _own_paintings().get(card.get('key', ''))
    if own:
        return {'file': os.path.join(PAINTINGS, own['file']), 'w': own['w'], 'h': own['h'], 'fy': own['fy'],
                'floor': own['floor'], 'alt': own.get('alt', '')}
    tid = card.get('text')
    c = _covers().get(tid) if tid else None
    if not c:
        return None
    f = next((x for x in c['files'] if x['w'] == 1024), c['files'][-1])
    return {'file': os.path.join(ROOT, 'web', 'img', 'covers', f['file']), 'w': f['w'], 'h': f['h'], 'fy': c['fy'],
            'floor': c['floor'], 'alt': c.get('alt', '')}


def painting_alt(card):
    p = painting(card)
    if not p or not p['alt'] or unnamed_divine(p['alt']):   # a description that would trip the naming gate is left out
        return ''
    return f' Behind the words, a painting: {p["alt"]}'


def card_html(post, size, tokens):
    """Design A, the painted cover: the text's painting fades into its deep ground, and the words stand on the dark
    lower part (the covers' own rule: the painting's lower third is dark ground). The Sanskrit is the image, in orpiment
    with red dandas; a red thread with the mark's node ties it to our meaning."""
    from build_site import MARK_FILE
    val, pig = tokens
    w, h = SIZES[size]
    c = post['card']
    land = size == 'landscape'
    pt = painting(c)
    deep, soft = pig.get(c.get('pig'), (val['--lt-night'], val['--night-muted']))
    bg = pt['floor'] if pt else deep
    text_c, orp, red, red_text, faint = val['--night-text'], val['--lt-orpiment'], val['--lt-thread'], val['--dk-thread-text'], val['--night-muted']
    faces = ''.join(f'@font-face {{ font-family: "{fam}"; font-weight: {wt}; src: url(data:font/woff2;base64,{_font(f)}) format("woff2"); unicode-range: {rng}; }}\n'
                    for fam, f, wt, rng in FACES)
    mark = MARK_FILE.replace('<rect width="32" height="32" fill="#151210"/>', '').replace('fill="#151210"', f'fill="{bg}"')
    read = '"Tiro Devanagari Marathi"' if c.get('lang') in ('mr', 'hi') else '"Tiro Devanagari Sanskrit"'
    px = (lambda p, l: f'calc(var(--k) * {l if land else p}px)')
    paint = ''
    scrim = ''
    if pt:
        scrim = (f'<div class="scrim" style="background:linear-gradient(to bottom, {bg} 0, color-mix(in srgb, {bg} 82%, transparent) {SCRIM * .45:.0f}px, '
                 f'transparent {SCRIM}px)"></div>')
    if pt:
        with open(pt['file'], 'rb') as f:
            uri = 'data:image/webp;base64,' + base64.b64encode(f.read()).decode()
        if land:
            iw = w - LAND_COL - 24   # the painting starts right of the text column, so its faded edge never meets a word
            ih = iw * pt['h'] / pt['w']
            y = max(min(0, -(pt['fy'] * ih - h * 0.5)), h - ih)
            box = f'top:0;right:0;bottom:0;width:{iw:.0f}px;background-size:{iw:.0f}px {ih:.0f}px;'
        else:
            ih = w * pt['h'] / pt['w']
            band = PORT_MAIN_TOP   # the painting has faded out where the words may begin
            y = max(min(0, -(pt['fy'] * ih - band * 0.6)), band - ih)
            box = f'top:0;left:0;right:0;height:{band:.0f}px;background-size:{w}px {ih:.0f}px;'
        paint = f'<div class="paint" style="{box}background-image:url({uri});background-position:0 {y:.0f}px"></div>'
    thread = '<div class="thr" aria-hidden="true"><i></i><b></b><i></i></div>'
    kind = post['kind']
    sa = lambda t: E(t).replace('॥', '<span class="d">॥</span>').replace('।', '<span class="d">।</span>')  # noqa: E731 -- one-line markup helper
    if kind == 'verse':
        kicker = text_name(c['text'])
        body = (f'<p class="sa" lang="{c["lang"]}" style="font-size:{px(50, 34)}">{sa(c["sa"])}</p>{thread}'
                f'<p class="read" style="font-size:{px(46, 31)}">{E(c["lead"])}</p>'
                f'<p class="ref" style="font-size:{px(26, 20)}">{E(c["ref"])}</p>')
    elif kind in ('situation', 'thread'):
        kicker = c['kicker']
        body = (f'<p class="title" style="font-size:{px(72, 50)}">{E(c["title"])}</p>'
                f'<p class="read" style="font-size:{px(34, 24)}">{E(c["lead"])}</p>{thread}'
                f'<p class="step" style="font-size:{px(34, 24)}"><span>{C.STEP}</span>{E(c["step"])}</p>')
    elif kind == 'saying':
        kicker = c['kicker']
        lang = f' lang="{c["lang"]}"' if c['lang'] else ''
        big = 74 if len(c['lead']) < 60 else 54
        body = (f'<p class="qm" aria-hidden="true">“</p><p class="read q"{lang} style="font-size:{px(big, int(big * .68))}">{E(c["lead"])}</p>{thread}'
                f'<p class="who" style="font-size:{px(28, 21)}">{E(c["who"])}</p>'
                + (f'<p class="read mean" style="font-size:{px(34, 24)}">{E(c["meaning"])}</p>' if c['meaning'] else ''))
    else:
        kicker = c['kicker']
        body = (f'<p class="claim" style="font-size:{px(50, 33)}">“{E(c["claim"])}”</p>'
                f'<p class="verdict" style="font-size:{px(38, 27)}">{E(c["verdict"])}</p>{thread}'
                f'<p class="read" style="font-size:{px(31, 21)}">{E(c["lead"])}</p>'
                f'<p class="scope" style="font-size:{px(24, 18)}">{E(c["scope"])}</p>')
    pad = 64 if land else 84
    if land and pt:
        main = f'width: {LAND_COL - pad}px; flex: 1; justify-content: center;'
    elif pt:
        main = f'position: absolute; left: {pad}px; right: {pad}px; top: {PORT_MAIN_TOP}px; bottom: {PORT_FOOT}px; justify-content: flex-end;'
    else:
        main = 'flex: 1; justify-content: center;'
    fade = 'to left' if land else 'to bottom'
    stop = '40%' if land else '55%'
    return f"""<!doctype html><meta charset="utf-8"><style>
{faces}html, body {{ margin: 0; }}
*, *::before, *::after {{ box-sizing: border-box; }}
p {{ margin: 0; }}
.card {{ --k: 1; position: relative; width: {w}px; height: {h}px; overflow: hidden; padding: {pad}px; display: flex; flex-direction: column;
  background: {bg}; color: {text_c}; font-family: "Anek Latin", sans-serif; }}
.scrim {{ position: absolute; left: 0; right: 0; top: 0; height: {SCRIM}px; }}
.paint {{ position: absolute; background-repeat: no-repeat; -webkit-mask-image: linear-gradient({fade}, #000 {stop}, transparent 100%);
  mask-image: linear-gradient({fade}, #000 {stop}, transparent 100%); }}
.top {{ position: relative; display: flex; align-items: center; justify-content: space-between; gap: 24px; }}
.name {{ display: flex; align-items: center; gap: 14px; font-weight: 600; font-size: {28 if land else 32}px; text-shadow: 0 1px 12px rgb(0 0 0 / .45); white-space: nowrap; }}
.name svg {{ width: {46 if land else 54}px; height: {46 if land else 54}px; }}
.kicker {{ font-weight: 600; font-size: {19 if land else 23}px; letter-spacing: .1em; text-transform: uppercase; text-align: right; text-shadow: 0 1px 12px rgb(0 0 0 / .5); }}
.main {{ position: relative; min-height: 0; display: flex; flex-direction: column; {main} }}
.inner {{ display: flex; flex-direction: column; gap: calc(var(--k) * {18 if land else 26}px); }}
.d {{ color: {red_text}; }}
.sa {{ font-family: {read}, serif; color: {orp}; line-height: 1.5; white-space: pre; }}
.read {{ font-family: {read}, serif; line-height: 1.32; text-wrap: pretty; }}
.ref {{ font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: {soft}; }}
.thr {{ display: flex; align-items: center; height: 18px; width: {'70%' if land else '62%'}; }}
.thr i {{ flex: 1; height: 2px; background: {red}; }}
.thr b {{ width: 16px; height: 16px; border-radius: 50%; border: 2.5px solid {text_c}; background: {bg}; }}
.title {{ font-weight: 700; line-height: 1.02; letter-spacing: -.03em; text-wrap: balance; }}
.step {{ font-family: "Tiro Devanagari Sanskrit", serif; line-height: 1.35; }}
.step span {{ display: block; font: 600 calc(var(--k) * {18 if land else 22}px)/1.2 "Anek Latin", sans-serif; letter-spacing: .1em; text-transform: uppercase; color: {orp}; margin-bottom: 10px; }}
.qm {{ font-weight: 700; font-size: {170 if land else 260}px; line-height: 1; height: {72 if land else 110}px; overflow: hidden; color: {orp}; margin-bottom: {-6 if land else -10}px; }}
.q {{ line-height: 1.22; text-wrap: balance; }}
.who {{ font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: {orp}; }}
.mean {{ line-height: 1.32; color: {faint}; }}
.claim {{ font-weight: 700; line-height: 1.08; letter-spacing: -.02em; text-wrap: balance; }}
.verdict {{ font-weight: 700; color: {orp}; }}
.scope {{ color: {soft}; line-height: 1.35; }}
.foot {{ position: relative; margin-top: auto; padding-top: {18 if land else 30}px; font-size: {21 if land else 25}px; }}
.foot b {{ font-weight: 600; }}
</style><div class="card">{paint}{scrim}<div class="top"><div class="name">{mark}Vivek Sarita</div><div class="kicker">{E(kicker)}</div></div>
<div class="main"><div class="inner">{body}</div></div>
<div class="foot"><b>viveksarita.com</b></div></div>"""


FIT_JS = '''async (floor) => {
  await document.fonts.ready;
  const card = document.querySelector('.card'), main = card.querySelector('.main'), inner = card.querySelector('.inner');
  const over = () => inner.getBoundingClientRect().height > main.clientHeight + 0.5
    || [...card.querySelectorAll('p, .name, .kicker, .foot span, .foot b')].some(e => e.scrollWidth > e.clientWidth + 1);
  let k = 1;
  card.style.setProperty('--k', k);
  while (over() && k > floor + 1e-9) { k = Math.round((k - 0.02) * 100) / 100; card.style.setProperty('--k', k); }
  const fonts = {sa: document.fonts.check('40px "Tiro Devanagari Sanskrit"', 'क'), mr: document.fonts.check('40px "Tiro Devanagari Marathi"', 'क'),
                 latin: document.fonts.check('40px "Tiro Devanagari Sanskrit"', 'a'), ui: document.fonts.check('600 40px "Anek Latin"', 'a')};
  return {k, over: over(), fonts};
}'''


def strip_png(data):
    """The PNG with only the chunks that draw it (IHDR, PLTE, tRNS, IDAT, IEND): no text, time, color profile or
    other metadata. Each kept chunk's CRC is checked."""
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise BuildError('not a PNG')
    out, i = [data[:8]], 8
    while i < len(data):
        n, typ = struct.unpack('>I4s', data[i:i + 8])
        chunk = data[i:i + 12 + n]
        if zlib.crc32(chunk[4:8 + n]) & 0xffffffff != struct.unpack('>I', chunk[8 + n:12 + n])[0]:
            raise BuildError('a PNG chunk fails its CRC')
        if typ in (b'IHDR', b'PLTE', b'tRNS', b'IDAT', b'IEND'):
            out.append(chunk)
        i += 12 + n
    return b''.join(out)


def png_chunks(data):
    out, i = [], 8
    while i < len(data):
        n, typ = struct.unpack('>I4s', data[i:i + 8])
        out.append(typ.decode('latin-1'))
        i += 12 + n
    return out


class Drawer:
    """One Chrome for the whole run. draw(post) renders both sizes into memory and returns [] or the reasons the post
    cannot be drawn (overflow at the floor, a font that did not load); the images wait on the post until written."""

    def __init__(self):
        from playwright.sync_api import sync_playwright
        self._pw = sync_playwright().start()
        from playwright.sync_api import Error as PlaywrightError
        try:
            self._browser = self._pw.chromium.launch(channel='chrome')
        except PlaywrightError as e:
            # No installed Chrome (a Linux container): Playwright's own Chromium draws the same card, since the fonts are
            # embedded in the card and nothing is read from the system.
            print(f'make_social: no installed Chrome ({type(e).__name__}); drawing with Playwright\'s Chromium', file=sys.stderr)
            self._browser = self._pw.chromium.launch()
        # One page per size, never resized: a page resized between two screenshots once gave a picture with a stale
        # strip of the previous card in it.
        self._pages = {size: self._browser.new_page(viewport={'width': w, 'height': h}) for size, (w, h) in SIZES.items()}
        self.tokens = _tokens()

    def draw(self, post):
        why, notes, images = [], [], {}
        for size, (w, h) in SIZES.items():
            page = self._pages[size]
            page.set_content(card_html(post, size, self.tokens), wait_until='load')
            r = page.evaluate(FIT_JS, FIT_FLOOR)
            deva = _deva(json.dumps(post['card'], ensure_ascii=False))
            need = ['ui', 'latin'] + ((['mr'] if post['card'].get('lang') in ('mr', 'hi') else ['sa']) if deva else [])
            lost = [f for f in need if not r['fonts'][f]]
            if lost:
                why.append(f'{w}x{h}: font not loaded ({", ".join(lost)})')
            if r['over']:
                why.append(f'{w}x{h}: text overflows even at {int(FIT_FLOOR * 100)}% of its size')
            notes.append(f'fits {w}x{h} at {round(r["k"] * 100)}%')
            images[size] = strip_png(page.screenshot(type='png'))
            if struct.unpack('>II', images[size][16:24]) != (w, h):
                why.append(f'{w}x{h}: the picture came out {struct.unpack(">II", images[size][16:24])}')
        if not why:
            post['_images'] = images
            post['_fit'] = notes
        return why

    def close(self):
        self._browser.close()
        self._pw.stop()


def image_name(kind, size, data):
    w, h = SIZES[size]
    return f'{kind}-{w}x{h}-{hashlib.sha256(data).hexdigest()[:16]}.png'


def attach_images(post, out):
    """Write the post's drawn images under their content-hash names and record them with their eventual addresses."""
    imgs = post.pop('_images', None)
    post['images'] = []
    if not imgs:
        return
    alt = post['alt']
    for size, data in imgs.items():
        name = image_name(post['kind'], size, data)
        with open(os.path.join(out, name), 'wb') as f:
            f.write(data)
        w, h = SIZES[size]
        post['images'].append({'size': f'{w}x{h}', 'file': name, 'url': MEDIA_URL + name, 'alt': alt, 'bytes': len(data),
                               'sha256': hashlib.sha256(data).hexdigest()})
    for ch, size in CHANNEL_SIZE.items():
        w, h = SIZES[size]
        post['channels'][ch]['image'] = next(i['file'] for i in post['images'] if i['size'] == f'{w}x{h}')


# ------------------------------------------------------------------ the preview page

def preview_html(m):
    def post_block(n, p):
        ok = p.get('approved')
        badge = '<span class="ok">APPROVED</span>' if ok else '<span class="no">NOT APPROVED</span>'
        failed = p.get('failed') or []
        gates = (''.join(f'<li class="bad">{E(g)}</li>' for g in failed) if failed
                 else ''.join(f'<li>{E(g)}</li>' for g in p.get('passed', [])))
        imgs = ''.join(f'<figure><img src="{E(i["file"])}" width="{i["size"].split("x")[0]}" height="{i["size"].split("x")[1]}" alt="{E(i["alt"])}">'
                       f'<figcaption>{E(i["size"])} · {i["bytes"] // 1024} KB · {E(i["url"])}</figcaption></figure>' for i in p.get('images', []))
        ch = p.get('channels')
        caps = ''
        if ch:
            xs = ''.join(f'<pre>{E(t)}</pre><p class="n">{x_length(t)}/{X_LIMIT}</p>' for t in ch['x']['posts'])
            caps = (f'<div class="caps"><div><h4>X ({len(ch["x"]["posts"])} post{"s" if len(ch["x"]["posts"]) > 1 else ""}, 1200x675)</h4>{xs}</div>'
                    f'<div><h4>LinkedIn (1080x1350)</h4><pre>{E(ch["linkedin"]["text"])}</pre><p class="n">{len(ch["linkedin"]["text"])}/{LINKEDIN_LIMIT}</p></div>'
                    f'<div><h4>Facebook (1080x1350)</h4><pre>{E(ch["facebook"]["text"])}</pre></div></div>'
                    f'<p class="alt"><b>Alt text</b> {E(p["alt"])}</p>')
        extra = f' · checksum <code>{E(p["checksum"])}</code>' if p.get('checksum') else ''
        return (f'<section class="post{"" if ok else " proposed"}"><h3>{n}. {E(KIND_NAME[p["kind"]])}: {E(p["title"])} {badge}</h3>'
                f'<p class="meta"><code>{E(p["id"])}</code>{extra}{" · " + E(p["link"]) if p.get("link") else ""}</p>'
                f'<ul class="gates">{gates}</ul><div class="imgs">{imgs}</div>{caps}</section>')

    posts = ''.join(post_block(i, p) for i, p in enumerate(m['posts'], 1))
    empty = ''.join(f'<li>{E(KIND_NAME[e["kind"]])}: {E(e["reason"])}</li>' for e in m['empty'])
    skipped = ''.join(f'<li>{E(KIND_NAME[s["kind"]])} <code>{E(s["id"])}</code>: {E("; ".join(s["reasons"]))}</li>' for s in m['skipped'])
    pools = ''.join(f'<li>{E(KIND_NAME[k])}: {E(json.dumps(v, ensure_ascii=False))}</li>' for k, v in m['pools'].items())
    prop = ''.join(post_block(f'P{i}', p) for i, p in enumerate(m.get('proposed') or [], 1))
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>Social kit {E(m.get("heading") or m["week"])}</title><meta name="robots" content="noindex">
<style>
body {{ font: 15px/1.45 system-ui, sans-serif; margin: 0 auto; max-width: 1280px; padding: 24px; background: #f6f1e7; color: #2a211b; }}
h1 {{ margin: 0 0 4px; }} code {{ font-size: 13px; }}
.post {{ background: #fffdf8; border: 1px solid #ddd2bf; border-radius: 10px; padding: 18px 20px; margin: 18px 0; }}
.post.proposed {{ border: 3px dashed #b3261e; }}
.ok {{ background: #1f6f3f; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 13px; }}
.no {{ background: #b3261e; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 13px; }}
.meta {{ color: #6b5d4f; margin: 0 0 8px; word-break: break-all; }}
.gates {{ margin: 0 0 12px; padding-left: 20px; color: #1f6f3f; }} .gates .bad {{ color: #b3261e; font-weight: 600; }}
.imgs {{ display: flex; gap: 16px; align-items: flex-start; flex-wrap: wrap; }}
.imgs figure {{ margin: 0; }} .imgs img {{ height: 420px; width: auto; border: 1px solid #ccc; display: block; }}
figcaption {{ font-size: 12px; color: #6b5d4f; word-break: break-all; max-width: 560px; }}
.caps {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 12px; }}
pre {{ white-space: pre-wrap; background: #f3ede2; padding: 10px; border-radius: 6px; margin: 0; font: 14px/1.45 system-ui, sans-serif; }}
.n {{ font-size: 12px; color: #6b5d4f; margin: 2px 0 10px; text-align: right; }}
.alt {{ font-size: 13px; color: #4a3f35; }}
</style>
<h1>Social kit: {E(m.get("heading") or "week " + m["week"])}</h1>
<p>Draft posts for review. Nothing here has been uploaded or posted. Images carry their eventual address on the media host; captions are assembled from the library's reviewed text.</p>
<h2>Posts ({len(m["posts"])})</h2>{posts or '<p>No post passed every gate.</p>'}
<h2>Empty slots</h2><ul>{empty or '<li>None</li>'}</ul>
<h2>Skipped on the way</h2><ul>{skipped or '<li>None</li>'}</ul>
<h2>Pools</h2><ul>{pools}</ul>
{f'<h2>Proposed allowlist rows, NOT APPROVED ({len(m["proposed"])})</h2><p>None of these is drawn into a week. To approve one, set approved to yes in social/allow.tsv; its checksum must stay as shown.</p>{prop}' if m.get('proposed') is not None else ''}
</html>
'''


# ------------------------------------------------------------------ the run

def fresh_build(site=SITE):
    """Why the build at `site` is not a fresh public build of this checkout, or ''. Links are checked against it."""
    path = os.path.join(site, audit.NAME)
    if not os.path.isfile(path):
        return f'no build at {os.path.relpath(site, ROOT)}: run python3 -I -B tools/build_site.py first'
    m = json.load(open(path, encoding='utf-8'))
    if m['options'].get('preview') or m['options'].get('design') or m['options'].get('held'):
        return 'the build is a preview, design or held build: run python3 -I -B tools/build_site.py'
    if m['content'] != audit.revision(ROOT, audit.CONTENT) or m['code'] != audit.revision(ROOT, audit.CODE):
        return 'the build is older than this checkout: run python3 -I -B tools/build_site.py'
    return ''


def load_library():
    texts.select(preview=False, hold=[])
    return Library(ROOT)


def make_week(week, render=True, show_proposed=False, out_root=OUT, site=SITE, mix=MIX, allow=ALLOW, log=LOG):
    lib = load_library()
    stale = fresh_build(site)
    if stale:
        raise BuildError(stale)
    drawer = Drawer() if render else None
    try:
        allow_rows = read_allow(allow)
        m = plan_week(lib, week, read_mix(mix), allow_rows, read_log(log), site=site, fit=drawer.draw if drawer else None)
        m['proposed'] = proposed_posts(lib, allow_rows, site=site, fit=drawer.draw if drawer else None) if show_proposed else None
    finally:
        if drawer:
            drawer.close()
    out = os.path.join(out_root, week)
    _write_run(m, out, render)
    return m, out


def _write_run(m, out, render):
    """Write a run's images, manifest and preview into `out`, after the no-author check on everything it ships. The
    folder holds only this run's files."""
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        if name.endswith(('.png', '.json', '.html')):
            os.remove(os.path.join(out, name))
    for p in m['posts'] + [p for p in (m['proposed'] or []) if 'channels' in p]:
        attach_images(p, out)
        p.pop('card', None)
    m.update(rendered=render, site=SITE_URL, media=MEDIA_URL, built_from=audit.revision(ROOT, audit.CONTENT))
    shipped = [{k: p.get(k) for k in ('title', 'link', 'alt', 'channels', 'images')} for p in m['posts'] + (m['proposed'] or [])]
    hits = behind_hits(shipped)
    if hits:
        for name in os.listdir(out):
            os.remove(os.path.join(out, name))
        raise BuildError('the run names someone behind the site: ' + '; '.join(f'{w} ({h})' for w, h in hits[:5]))
    with open(os.path.join(out, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(os.path.join(out, 'preview.html'), 'w', encoding='utf-8') as f:
        f.write(preview_html(m))


def plan_daily(lib, first, days, site=SITE, fit=None):
    """A verse card for each of `days` dates from `first`, each passing every gate, or an empty slot with its reason.
    Pure: writes nothing."""
    pool = candidates(lib, 'verse', [])[0]
    posts, skipped, empty, drawn = [], [], [], set()
    for i in range(days):
        date = first + datetime.timedelta(days=i)
        vid, note = daily_pick(lib, date, pool)
        if vid is None:
            empty.append({'kind': 'verse', 'reason': f'{date}: {note}'})
            continue
        # The day's pick first; if it fails a post gate or was drawn for an earlier date of this run, the walk goes on
        # through the gated pool from the day's own place, as a week's walk does. Nothing is relaxed to fill a date.
        start = epoch_day(date) % len(pool) if pool else 0
        for rid in [vid] + [r for r in pool[start:] + pool[:start] if r != vid]:
            if rid in drawn:
                continue
            post = compose(lib, 'verse', rid)
            why = post_gates(post, site)
            if not why and fit:
                why = fit(post)
            if why:
                skipped.append({'kind': 'verse', 'id': rid, 'reasons': [f'{date}'] + why})
                if rid == vid:
                    note = f'the day\'s line {vid} failed a post gate ({"; ".join(why)}); the next line of the gated pool instead'
                continue
            post.update(title=f'{date.isoformat()}: {post["title"]}', date=date.isoformat(), approved=True, checksum='',
                        passed=passed(post) + post.pop('_fit', []) + ([note] if note else ['the home page\'s line for this date']))
            posts.append(post)
            drawn.add(rid)
            break
        else:
            empty.append({'kind': 'verse', 'reason': f'{date}: no line of the gated pool passes every post gate'})
    return {'week': f'daily-{first.isoformat()}', 'heading': f'daily quote cards from {first.isoformat()} ({days} days)',
            'posts': posts, 'skipped': skipped, 'empty': empty, 'pools': {'verse': {'eligible': len(pool), 'daily round': len(pages_home.daily(lib))}},
            'proposed': None}


def make_daily(first, days, render=True, out_root=OUT, site=SITE):
    lib = load_library()
    stale = fresh_build(site)
    if stale:
        raise BuildError(stale)
    drawer = Drawer() if render else None
    try:
        m = plan_daily(lib, first, days, site=site, fit=drawer.draw if drawer else None)
    finally:
        if drawer:
            drawer.close()
    out = os.path.join(out_root, m['week'])
    _write_run(m, out, render)
    return m, out


def plan_threads(lib, allow, extra=(), site=SITE, fit=None):
    """Every `thread` row of the allowlist, and each extra id: an approved row whose checksum still matches and that
    passes every gate is a post; every other row and every extra id is drafted as a proposal, NOT APPROVED, with the
    gates it failed. Pure: writes nothing."""
    rows = [r for r in allow if r['kind'] == 'thread'] + [{'kind': 'thread', 'id': i, 'approved': False, 'checksum': '', 'title': '', 'note': 'from --thread'}
                                                          for i in extra if not any(r['kind'] == 'thread' and r['id'] == i for r in allow)]
    posts, proposed, skipped = [], [], []
    for r in rows:
        node = lib.nodes.get(r['id'])
        why = thread_gates(lib, node)
        if node is not None and r['approved'] and checksum(lib, 'thread', r['id']) != r['checksum']:
            why.append('its words changed since approval: review the row again')
        post = compose(lib, 'thread', r['id'])
        if post is None:
            (skipped if r['approved'] else proposed).append(
                {'kind': 'thread', 'id': r['id'], 'title': r['title'] or r['id'], 'approved': False, 'failed': why or ['unknown id'], 'reasons': why or ['unknown id']})
            continue
        why += post_gates(post, site) + thread_post_gates(post, site)
        if not why and fit:
            why = fit(post)
        sum_ = checksum(lib, 'thread', r['id'])
        if r['approved'] and not why:
            post.update(approved=True, checksum=sum_, passed=passed(post) + post.pop('_fit', []))
            posts.append(post)
            continue
        if r['approved']:
            skipped.append({'kind': 'thread', 'id': r['id'], 'reasons': why})
        post.update(approved=False, checksum=sum_, failed=why, passed=[] if why else passed(post) + post.pop('_fit', []))
        post.pop('_fit', None)
        proposed.append(post)
    return {'week': 'threads', 'heading': 'long X threads', 'posts': posts, 'skipped': skipped, 'empty': [],
            'pools': {'thread': {'approved': sum(r['approved'] for r in rows), 'rows': len(rows)}}, 'proposed': proposed}


def make_threads(extra=(), render=True, out_root=OUT, site=SITE, allow=ALLOW):
    lib = load_library()
    stale = fresh_build(site)
    if stale:
        raise BuildError(stale)
    drawer = Drawer() if render else None
    try:
        m = plan_threads(lib, read_allow(allow), extra, site=site, fit=drawer.draw if drawer else None)
    finally:
        if drawer:
            drawer.close()
    out = os.path.join(out_root, 'threads')
    _write_run(m, out, render)
    return m, out


def mark_used(week, out_root=OUT, log=LOG):
    """Append the week's reviewed posts (its manifest, approved posts only) to social/log.tsv. Refused when the week is
    already logged, was not drawn, or has a post without its images."""
    path = os.path.join(out_root, week, 'manifest.json')
    if not os.path.isfile(path):
        raise BuildError(f'no manifest for {week}: make and review the week first')
    m = json.load(open(path, encoding='utf-8'))
    if m['week'] != week or not m.get('rendered'):
        raise BuildError(f'{week}: the manifest was made without drawing (--no-render); make the week again with its images')
    if any(r['week'] == week for r in read_log(log)):
        raise BuildError(f'{week} is already in {os.path.relpath(log, ROOT)}')
    posts = [p for p in m['posts'] if p.get('approved')]
    if not posts or any(len(p.get('images', [])) != len(SIZES) for p in posts):
        raise BuildError(f'{week}: no post, or a post without both images')
    with open(log, 'a', encoding='utf-8', newline='\n') as f:
        for p in posts:
            f.write(f'{week}\t{p["kind"]}\t{p["id"]}\n')
    return posts


# ------------------------------------------------------------------ self-test

def self_test(lib=None):
    """The gates on fixed cases, without a browser or the network: verse gates against real lines, the allowlist's
    refusals, caption limits (refused, never cut), the no-repeat window across simulated weeks, an exhausted pool left
    empty, and the no-author check on a manifest. Returns the problems found ([] when all hold)."""
    lib = lib or load_library()
    bad = []

    def expect(ok, what):
        if not ok:
            bad.append(what)

    # The divine is named (KRISHNA_SPEAKS): Krishna's speaker line, deva as devas, and a bare God, gods or Lord refused.
    gita = {'text': 'Gita', 'sa': ''}
    expect(named('The Lord said: act.', gita) == 'Shree Krishna said: act.', 'the Gita speaker line is not named Shree Krishna')
    expect(named('The Lord said: act.', {'text': 'Vedic', 'sa': ''}) == 'The Lord said: act.', 'a speaker outside Krishna\'s texts was renamed')
    deva = {'text': 'Vedic', 'sa': '\u0926\u0947\u0935\u093e\u0903'}
    expect(named('as the gods of old', deva) == 'as the devas of old', 'gods over deva is not shown as devas')
    expect(named('as the gods of old', {'text': 'Vedic', 'sa': 'x'}) == 'as the gods of old', 'gods became devas without deva in the verse')
    for phrase in ('God made the world.', 'the gods of old', 'the Lord dwells in all.', 'Goddess of wealth'):
        expect(unnamed_divine(phrase), f'an unnamed divine passes: {phrase}')
    for phrase in ('Shree Krishna said: act.', 'Lord Hari is near.', 'the devas of old', 'a goodness that lasts'):
        expect(not unnamed_divine(phrase), f'a named or plain phrase is refused: {phrase}')
    for vid in pages_home.daily(lib):
        v = lib.nodes[vid]
        if UNNAMED_DIVINE.search(named(v['en'], v)):
            expect(verse_gates(lib, v), f'{vid} reaches the pool with an unnamed divine')

    # Per-post paintings: the key maps ids to file names; a post's own painting wins over its text's cover; every
    # entry of social/paintings.json has its file, its measured fields and an alt that names the divine.
    expect(painting_key('verse', 'v:Gita 2.47') == 'v-Gita-2.47', 'a verse painting key is wrong')
    expect(painting_key('myth', 'gita-no-results') == 'm-gita-no-results', 'a myth painting key lacks its m- prefix')
    expect(painting_key('verse', 'v:Aitareya Brahmana 7.15, verse 4') == 'v-Aitareya-Brahmana-7.15-verse-4', 'a painting key kept a comma or a double dash')
    own = _own_paintings()
    for key, row in own.items():
        expect(os.path.exists(os.path.join(PAINTINGS, row.get('file', ''))), f'painting {key}: its WebP is missing')
        expect(all(k in row for k in ('w', 'h', 'fy', 'floor')), f'painting {key}: run tools/make_social_paintings.py')
        expect(row.get('alt') and not unnamed_divine(row['alt']), f'painting {key}: its alt is empty or names the divine unnamed')
    if own:
        key = next(iter(own))
        expect(painting({'key': key, 'text': 'Gita'})['file'].endswith(own[key]['file']), 'a post\'s own painting lost to the cover')
    expect(painting({'key': 'no-such-post', 'text': 'Gita'})['file'].endswith('-1024.webp'), 'a post without its own painting lost its cover')
    expect(painting({'key': 'no-such-post', 'text': ''}) is None, 'a saying without its own painting got one')

    # Verse gates: every line of the pool passes; real lines that are flagged, not group_ok or unchecked fail.
    pool, _, stats = candidates(lib, 'verse', [])
    expect(pool and all(not verse_gates(lib, lib.nodes[v]) for v in pool), 'a verse in the pool fails a verse gate')
    expect(stats['eligible'] < stats['daily round'], 'the verse gates removed nothing from the daily round')
    daily = [lib.nodes[v] for v in pages_home.daily(lib)]
    for label, pick in (('flagged', lambda v: v.get('flag')), ('without group_ok', lambda v: not v.get('group_ok'))):
        sample = next((v for v in daily if pick(v)), None)
        expect(sample is None or (sample['id'] not in pool and verse_gates(lib, sample)), f'a {label} verse of the daily round reached the pool')
    for v in lib.verses:
        if v['status'] not in CHECKED or v.get('flag') or not v.get('group_ok'):
            expect(verse_gates(lib, v), f'{v["id"]} passes the verse gates')
            break

    # The allowlist: unapproved rows never drawn; excluded files, themes and changed words refused.
    def allow_rows(rows):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, 'allow.tsv')
            with open(p, 'w', encoding='utf-8') as f:
                f.write('\t'.join(ALLOW_COLUMNS) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows))
            return read_allow(p)

    sits = [s for s in lib.of_type('situation') if not situation_gates(lib, s)]
    says = [y for y in lib.of_type('saying') if not saying_gates(lib, y)]
    s0, y0 = sits[0], says[0]
    ok_rows = [['situation', s0['id'], 'yes', checksum(lib, 'situation', s0['id']), 't', ''],
               ['saying', y0['id'], 'yes', checksum(lib, 'saying', y0['id']), 't', '']]
    allow = allow_rows(ok_rows)
    for kind in ('situation', 'saying'):
        order, fails, _ = candidates(lib, kind, allow)
        expect(len(order) == 1 and not fails, f'an approved {kind} row with its checksum is not drawable')
    proposed = allow_rows([[k, i, '', c, t, n] for k, i, _, c, t, n in ok_rows])
    for kind in ('situation', 'saying'):
        expect(not candidates(lib, kind, proposed)[0], f'an unapproved {kind} row became a candidate')
    changed = allow_rows([['saying', y0['id'], 'yes', '0000000000', 't', '']])
    expect(y0['id'] in candidates(lib, 'saying', changed)[1], 'a saying whose words changed since approval is drawable')
    own = [n for n in json.load(open(os.path.join(ROOT, 'docs', 'graph.json'), encoding='utf-8'))['nodes']
           if n['type'] == 'saying' and n['file'] in OFF_SITE]
    expect(own and all(n['id'] not in lib.nodes for n in own), 'an off-site saying is in the library this build shows')
    for f in ('sayings/misattributed.md', 'sayings/sanskrit-one-liners.md', 'sayings/marathi-saints.md', 'sayings/buddhist.md'):
        y = next((y for y in lib.of_type('saying') if y['file'] == f), None)
        expect(y is None or saying_gates(lib, y), f'a saying from {f} passes the saying gates')
    grief = next((s for s in lib.of_type('situation') if s['theme'] in THEMES_OUT and s.get('counsel')), None)
    expect(grief is None or situation_gates(lib, grief), 'a situation from an excluded theme passes the gates')
    expect(sensitive('A quarrel in a marriage') and sensitive('abuse at home') and not sensitive('Think before acting'),
           'the sensitive-word net misreads its fixed cases')
    for bad_row in (['saying', y0['id'], 'maybe', '0000000000', 't', ''], ['verse', 'v:x', 'yes', '0000000000', 't', ''],
                    ['saying', y0['id'], 'yes', 'zz', 't', '']):
        try:
            allow_rows([bad_row])
            bad.append(f'the allowlist accepted a bad row {bad_row[:3]}')
        except BuildError:
            pass
    # A situation's two lines: best first, then also, each passing the verse gates.
    for s in sits[:40]:
        lines = situation_lines(lib, s)
        expect(1 <= len(lines) <= 2 and all(not verse_gates(lib, v) for v in lines), f'{s["id"]}: its lines break the rule')
        best = [v for v in lib.guidance(s['id'], 'best') if not verse_gates(lib, v)]
        expect(lines[:len(best[:2])] == best[:2], f'{s["id"]}: a further line comes before a best line')

    # Long threads (--threads): 5 to 7 posts, a verse post per line with its chapter link, drawn only from an approved
    # `thread` row whose checksum matches; an excluded theme, an unknown id and a short thread are refused.
    fit = [n for n in list(lib.of_type('situation')) + lib.topics if not thread_gates(lib, n)]
    expect(any(n['type'] == 'situation' for n in fit) and any(n['type'] == 'concept' for n in fit), 'no situation or no topic passes the thread gates')
    for n in fit[:60]:
        t = compose(lib, 'thread', n['id'])
        xs = t['channels']['x']['posts']
        if post_gates(t, site=None) or thread_post_gates(t, site=None):
            continue   # refused for its length: reported in the run, never cut
        expect(THREAD_MIN <= len(xs) <= THREAD_MAX, f'{n["id"]}: a thread of {len(xs)} posts passed')
        expect(xs[0].startswith(n['label']) and t['link'] in xs[-1], f'{n["id"]}: the thread does not open on its name or close on its page')
        lines = thread_lines(lib, n)
        expect(2 <= len(t['verse_links']) <= THREAD_LINES and all(not verse_gates(lib, v) for v in lines), f'{n["id"]}: its lines break the rule')
        for u in t['verse_links']:
            expect(sum(u in x.split() for x in xs) == 1 and '#v' in u and u in t['channels']['linkedin']['text'].split(),
                   f'{n["id"]}: a verse link is missing or repeated: {u}')
    t0 = fit[0]
    short = compose(lib, 'thread', t0['id'])
    short['channels']['x']['posts'] = short['channels']['x']['posts'][:THREAD_MIN - 1]
    expect(thread_post_gates(short, site=None), 'a thread of four posts passed')
    expect(grief is None or thread_gates(lib, grief), 'a situation from an excluded theme passes the thread gates')
    expect(compose(lib, 'thread', 's:no-such') is None and thread_gates(lib, lib.nodes[pool[0]]), 'an unknown id or a verse became a thread')
    yes = allow_rows([['thread', t0['id'], 'yes', checksum(lib, 'thread', t0['id']), 't', '']])
    m_yes = plan_threads(lib, yes, site=None)
    expect([p['id'] for p in m_yes['posts']] == [t0['id']] and not m_yes['proposed'], 'an approved thread row with its checksum is not drawn')
    for label, rows in (('unapproved', [['thread', t0['id'], '', checksum(lib, 'thread', t0['id']), 't', '']]),
                        ('changed', [['thread', t0['id'], 'yes', '0000000000', 't', '']])):
        m_no = plan_threads(lib, allow_rows(rows), site=None)
        expect(not m_no['posts'] and m_no['proposed'] and not m_no['proposed'][0]['approved'], f'a thread row that is {label} was drawn as approved')
    m_extra = plan_threads(lib, yes, extra=[fit[1]['id']], site=None)
    expect(len(m_extra['posts']) == 1 and [p['id'] for p in m_extra['proposed']] == [fit[1]['id']], 'an id from --thread was drawn as approved')
    expect(checksum(lib, 'thread', t0['id']) != checksum(lib, 'situation', t0['id']), 'a thread and a situation thread share a checksum')
    both = [['situation', s0['id'], 'yes', checksum(lib, 'situation', s0['id']), 't', ''], ['thread', s0['id'], '', checksum(lib, 'thread', s0['id']), 't', '']]
    expect(len(allow_rows(both)) == 2, 'a situation cannot have its weekly row and its thread row')
    try:
        allow_rows([both[1], both[1]])
        bad.append('the allowlist accepted the same thread row twice')
    except BuildError:
        pass
    expect(pack(['a: x.', 'b: y.'], head='H', sep='\n') == ['H\n\na: x.\nb: y.'], 'pack lost its separator')

    # Daily cards (--daily): the home page's own day count and round; every pick passes the verse gates.
    expect(epoch_day(datetime.date(1970, 1, 2)) == 1 and epoch_day(datetime.date(2026, 12, 15)) == 20802, 'the day count differs from the home page')
    round_ = pages_home.daily(lib)
    day0, same = datetime.date(2027, 1, 1), 0
    for i in range(60):
        d = day0 + datetime.timedelta(days=i)
        vid, note = daily_pick(lib, d, pool)
        home = round_[epoch_day(d) % len(round_)]
        expect(vid in pool and not verse_gates(lib, lib.nodes[vid]), f'{d}: the daily pick fails a verse gate')
        expect((vid == home and not note) if home in pool else (vid != home and home in note), f'{d}: the daily pick does not follow the home page\'s line')
        same += vid == home
    expect(same, 'no daily pick in 60 days is the home page\'s line')
    week7 = plan_daily(lib, day0, 7, site=None)
    expect(len({p['id'] for p in week7['posts']}) == 7, 'one line drawn for two dates of a run')
    expect(len(week7['posts']) == 7 and [p['date'] for p in week7['posts']] == [(day0 + datetime.timedelta(days=i)).isoformat() for i in range(7)],
           'seven days did not make seven dated cards')

    # Captions: X's weighting; an over-long post is refused and kept whole.
    expect(x_length('a' * 10) == 10 and x_length('https://viveksarita.com/a/b/c/#x') == 23 and x_length('क' * 5) == 5
           and x_length('中' * 5) == 10 and x_length('“x”') == 3, 'the X length rule misreads its fixed cases')
    v = lib.nodes[pool[0]]
    long = dict(v, en='A meaning that goes on. ' * 15 + 'End.')
    lib.nodes[v['id']] = long
    try:
        post = compose(lib, 'verse', v['id'])
    finally:
        lib.nodes[v['id']] = v
    expect(any('refused, never cut' in g for g in post_gates(post, site=None)) and long['en'] in post['channels']['x']['posts'][0],
           'an X post over 280 was not refused, or was cut')
    posts = [compose(lib, k, i) for k, i in (('verse', pool[0]), ('situation', s0['id']), ('saying', y0['id']))]
    myth = next((r for r in lib.myth_checks if r['status'] == 'approved'), None)
    if myth:
        posts.append(compose(lib, 'myth', myth['id']))
        joined = '\n'.join(posts[-1]['channels']['x']['posts'])
        expect(myth['check'].split('. ')[0] in joined and pages_home.claim_scope(lib, myth) in joined,
               'a myth check post lacks its check text or its scope')
        draft = dict(myth, status='draft')
        expect(myth_gates(lib, draft), 'a draft myth check passes')
    for p in posts:
        expect(all(p['link'] in t for t in p['channels']['x']['posts'][-1:]) and p['link'] in p['channels']['linkedin']['text'],
               f'{p["kind"]} {p["id"]}: a channel lacks the page link')
        expect(not URL_RE.sub('', ' '.join(p['channels']['x']['posts'])).count('viveksarita'), 'a caption names the site bare, which X counts as an address')
        expect(p['alt'] and len(p['alt']) <= ALT_LIMIT, f'{p["kind"]} {p["id"]}: alt text missing or too long')

    # No repeat within the window, across 40 simulated weeks with every kind drawable.
    mix = [{'kind': 'verse', 'count': 2, 'every': 1, 'replaces': '', 'window': 26},
           {'kind': 'situation', 'count': 1, 'every': 1, 'replaces': '', 'window': 8},
           {'kind': 'saying', 'count': 1, 'every': 1, 'replaces': '', 'window': 12},
           {'kind': 'myth', 'count': 1, 'every': 2, 'replaces': 'verse', 'window': 12}]
    full = allow_rows([['situation', s['id'], 'yes', checksum(lib, 'situation', s['id']), 't', ''] for s in sits[:12]]
                      + [['saying', y['id'], 'yes', checksum(lib, 'saying', y['id']), 't', ''] for y in says[:20]])
    log, start = [], week_index('2027-W01')
    first = datetime.date.fromordinal(start * 7)
    for n in range(40):
        y, w, _ = (first + datetime.timedelta(weeks=n)).isocalendar()
        week = f'{y}-W{w:02d}'
        m = plan_week(lib, week, mix, full, log, site=None)
        expect(sum(m['counts'].values()) == 4, f'{week}: the mix does not make four posts')
        expect(m['counts']['myth'] == (1 if m['week_index'] % 2 == 0 else 0), f'{week}: the myth check is not every other week')
        for p in m['posts']:
            last = [r for r in log if r['kind'] == p['kind'] and r['id'] == p['id']]
            win = next(x['window'] for x in mix if x['kind'] == p['kind'])
            if last:
                expect(m['week_index'] - week_index(last[-1]['week']) > win, f'{week}: {p["id"]} repeats within its window')
        expect(len({p['id'] for p in m['posts']}) == len(m['posts']), f'{week}: one item drawn twice')
        log += [{'week': week, 'kind': p['kind'], 'id': p['id']} for p in m['posts']]
    # An exhausted pool stays empty: a window longer than the pool leaves the slot open, never relaxes a gate.
    tight = [{'kind': 'saying', 'count': 1, 'every': 1, 'replaces': '', 'window': 99}]
    one = allow_rows([['saying', y0['id'], 'yes', checksum(lib, 'saying', y0['id']), 't', '']])
    m1 = plan_week(lib, '2027-W01', tight, one, [], site=None)
    m2 = plan_week(lib, '2027-W02', tight, one, [{'week': '2027-W01', 'kind': 'saying', 'id': y0['id']}], site=None)
    expect(len(m1['posts']) == 1 and not m2['posts'] and m2['empty'], 'an exhausted pool was refilled')
    # Unapproved seed: nothing drawn, and the slot says why.
    m3 = plan_week(lib, '2027-W01', tight, proposed, [], site=None)
    # A run without --show-proposed carries proposed = None, and its preview must still be written.
    for none in (None, []):
        try:
            preview_html(dict(m1, proposed=none, rendered=False, site=SITE_URL, media=MEDIA_URL, built_from='self-test'))
        except Exception as e:   # noqa: BLE001 -- any failure here is the finding, reported by name
            expect(False, f'the preview fails with proposed={none!r}: {type(e).__name__}: {e}')
    expect(not m3['posts'] and m3['empty'] and 'no approved row' in m3['empty'][0]['reason'], 'an unapproved allowlist filled a slot')

    # The no-author check reads every string of a manifest: captions, alt text, file names and addresses.
    clean = {'posts': posts}
    expect(not behind_hits(clean), 'a clean manifest is reported as naming someone')
    for where, plant in (('caption', lambda p: p['channels']['linkedin'].update(text='by Rajesh')),
                         ('alt', lambda p: p.update(alt='made by namase')),
                         ('file', lambda p: p.update(images=[{'file': 'verse-rajesh.png', 'url': MEDIA_URL + 'x.png'}])),
                         ('url', lambda p: p.update(images=[{'file': 'x.png', 'url': 'https://namaserajesh.example/x.png'}])),
                         ('title', lambda p: p.update(title='Rajesh'))):
        planted = json.loads(json.dumps(posts[0]))
        plant(planted)
        expect(behind_hits({'posts': [planted]}) and post_gates(planted, site=None), f'a name planted in the {where} was not caught')

    # The PNG strip keeps the picture and drops text chunks.
    raw = _tiny_png(with_text=True)
    stripped = strip_png(raw)
    expect('tEXt' in png_chunks(raw) and png_chunks(stripped) == ['IHDR', 'IDAT', 'IEND'], 'PNG metadata is not stripped')
    return bad


def _tiny_png(with_text=False):
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    ihdr = struct.pack('>IIBBBBB', 1, 1, 8, 2, 0, 0, 0)
    body = chunk(b'IHDR', ihdr) + (chunk(b'tEXt', b'Author\x00someone') if with_text else b'')
    return b'\x89PNG\r\n\x1a\n' + body + chunk(b'IDAT', zlib.compress(b'\x00\xff\x00\x00')) + chunk(b'IEND', b'')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--week', help='the ISO week, such as 2026-W50 (default: next week)')
    ap.add_argument('--no-render', action='store_true', help='pick and write captions only; no browser, no images')
    ap.add_argument('--show-proposed', action='store_true', help='also compose and draw every allowlist row not yet approved, marked NOT APPROVED')
    ap.add_argument('--mark-used', action='store_true', help="append the week's reviewed posts to social/log.tsv (after they are drafted)")
    ap.add_argument('--self-test', action='store_true', help='run the gates on fixed cases and stop')
    ap.add_argument('--daily', nargs='?', const='tomorrow', metavar='DATE',
                    help='a daily quote card for each date from DATE (YYYY-MM-DD; default tomorrow), outside the weekly mix')
    ap.add_argument('--days', type=int, default=7, help='how many daily cards (default 7, at most 366)')
    ap.add_argument('--threads', action='store_true', help="a long X thread for each thread row of social/allow.tsv")
    ap.add_argument('--thread', action='append', default=[], metavar='ID',
                    help='with --threads: also draft this situation or topic id (s:..., k:...), marked NOT APPROVED (repeatable)')
    args = ap.parse_args()
    try:
        if args.self_test:
            problems = self_test()
            for p in problems:
                print(p)
            print(f'{len(problems)} problem(s)')
            sys.exit(1 if problems else 0)
        if args.thread and not args.threads:
            raise BuildError('--thread goes with --threads')
        if args.daily and args.threads:
            raise BuildError('--daily and --threads are two runs: give one at a time')
        if args.daily or args.threads:
            if args.daily:
                try:
                    first = (datetime.date.today() + datetime.timedelta(days=1) if args.daily == 'tomorrow'
                             else datetime.date.fromisoformat(args.daily))
                except ValueError:
                    raise BuildError(f'a date is written like 2026-12-15, not {args.daily!r}') from None
                if not 1 <= args.days <= 366:
                    raise BuildError('--days is 1 to 366')
                m, out = make_daily(first, args.days, render=not args.no_render)
            else:
                m, out = make_threads(args.thread, render=not args.no_render)
            report(m, out)
            return
        week = args.week or next_week()
        week_index(week)
        if args.mark_used:
            posts = mark_used(week)
            print(f'{len(posts)} post(s) of {week} added to {os.path.relpath(LOG, ROOT)}: commit it')
            return
        m, out = make_week(week, render=not args.no_render, show_proposed=args.show_proposed)
    except BuildError as e:
        sys.exit(f'make_social: {e}')
    report(m, out)


def report(m, out):
    for k, v in m['pools'].items():
        print(f'pool {k}: {json.dumps(v, ensure_ascii=False)}')
    for p in m['posts']:
        print(f'post {p["kind"]}: {p["id"]} ({len(p.get("images", []))} images)')
    for e in m['empty']:
        print(f'empty {e["kind"]}: {e["reason"]}')
    for s in m['skipped']:
        print(f'skipped {s["kind"]} {s["id"]}: {"; ".join(s["reasons"])}')
    if m.get('proposed') is not None:
        print(f'{len(m["proposed"])} proposed row(s) shown, NOT APPROVED')
        for p in m['proposed']:
            print(f'proposed {p["kind"]} {p["id"]}: checksum {p.get("checksum", "")}'
                  + (f' (failed: {"; ".join(p["failed"])})' if p.get('failed') else ''))
    print(f'preview: {os.path.relpath(os.path.join(out, "preview.html"), ROOT)}')


if __name__ == '__main__':
    main()
