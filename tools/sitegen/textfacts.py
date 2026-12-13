"""A text's details at a glance, beside its introduction on the text's own page: its title in its own script, its
language, the larger work it belongs to, its size, the meters it is in, who speaks in it, the edition it comes from,
how its verses were checked, how many of them the map gives as answers, and its reading plan. Every value is read or
counted from the library; nothing is written here by hand except the English names of the speakers, which the chapter
data carries only in Devanagari. The larger work is read from docs/texts.json, where each one names the file that
states it."""
import collections
import importlib.util
import os
import re
from html import escape as E

from . import chapters, components as C, plans, textgraph, texts, urls

# A speaker mark is the stored heading line before a speech ("सञ्जय उवाच"). The word for "said" and the honorific
# are dropped, the two spellings of a nasal are made one, and the name is given in English. A mark missing here stops
# the build, so a new text's speakers are named before its page is built.
SPEAKERS = {
    'अर्जुन': 'Arjuna', 'धृतराष्ट्र': 'Dhritarashtra', 'संजय': 'Sanjaya', 'भगवान्': 'Krishna', 'कृष्ण': 'Krishna',
    'वासुदेव': 'Krishna', 'उग्रसेन': 'Ugrasena', 'नारद': 'Narada', 'भीष्म': 'Bhishma', 'युधिष्ठिर': 'Yudhishthira',
    'वैशंपायन': 'Vaishampayana', 'उद्धव': 'Uddhava', 'ऐल': 'Aila (Pururavas)', 'द्विज': 'A brahmin',
    'पिङ्गला': 'Pingala', 'बादरायणि': 'Shuka', 'ब्राह्मण': 'A brahmin', 'यदु': 'Yadu', 'शुक': 'Shuka',
    'सनकादय': 'Sanaka and his brothers', 'केशिनी': 'Keshini', 'द्वास्थ': 'The doorkeeper', 'प्रह्लाद': 'Prahlada',
    'विदुर': 'Vidura', 'विरोचन': 'Virochana', 'साध्या': 'The Sadhyas', 'सुधन्वा': 'Sudhanva', 'हंस': 'The swan',
}
_SAID = re.compile(r'\s*(?:उवाच|ऊचुः)\s*$')


def _speaker(mark):
    """The English name behind a stored speaker mark."""
    word = mark.strip()
    word = re.sub(r'^श्री', '', word)
    word = re.sub(r'(?:नुवाच|रुवाच|ोवाच|्युवाच)$', lambda m: {'नुवाच': 'न्', 'रुवाच': '', 'ोवाच': 'ा', '्युवाच': 'ी'}[m.group(0)], word)
    word = _SAID.sub('', word)
    word = word.replace('ञ्ज', 'ंज').replace('म्प', 'ंप').replace('ः', '').strip()
    if word.endswith('भगवान्') or word == 'भगवान':
        word = 'भगवान्'
    if word not in SPEAKERS:
        raise KeyError(f'speaker mark {mark!r} (read as {word!r}) has no English name in textfacts.SPEAKERS')
    return SPEAKERS[word]


def _next_chapter(a, b):
    """True when file b is the chapter straight after file a (chapter-05.md, chapter-06.md): a speech may run on
    from one to the other. Passages of a selection are named for their place and never carry a speaker over."""
    m, n = re.search(r'chapter-(\d+)\.md$', a), re.search(r'chapter-(\d+)\.md$', b)
    return bool(m and n and int(n.group(1)) == int(m.group(1)) + 1)


def verse_speakers(lib, text_id):
    """(verse, speaker or None) for every verse of a text, in order. A speaker mark holds until the next one, and
    into the next chapter when the speech runs on (Uddhava Gita 11.10.1 to 34 continue Krishna's speech of chapter 9).
    Texts with no marks (Chanakya, the selections of sayings) yield None throughout."""
    now, last = None, None
    for f in chapters.files(lib, text_id):
        marks = {int(line): _speaker(v['speaker']) for line, v in chapters.data(lib)[f]['verses'].items() if v.get('speaker')}
        if not (last and _next_chapter(last, f)):
            now = None
        last = f
        for v in lib.by_file[f]:
            before = [line for line in marks if line <= v['line']]   # the latest mark at or before this verse speaks it
            if before:
                now = marks[max(before)]
            yield v, now, bool(marks)


def voices(lib, text_id):
    """Who speaks in a text and for how many verses, and how many verses come before any mark."""
    count, unmarked = collections.Counter(), 0
    for v, now, marked in verse_speakers(lib, text_id):
        if now:
            count[now] += 1
        elif marked or count:
            unmarked += 1
    return count.most_common(), (unmarked if count else 0)

# The syllable count of tools/check_meter.py, so the page and the meter check never count a line differently.
_spec = importlib.util.spec_from_file_location('check_meter', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'check_meter.py'))
_meter = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_meter)

# Syllables between two dandas. Mostly a half-verse; a passage that stores a lone quarter, or a whole stanza with no
# danda between its halves, gives one quarter or four.
SHLOKA = {16, 17, 8, 32, 33}               # the shloka (anushtubh): eight a quarter, now and then one extra
LONG = {22, 23, 24, 25, 11, 12, 44, 46, 48}   # trishtubh and jagati, the long meters of the epics: eleven or twelve a quarter
METER_SHARE = 0.9             # the row shows only when this share of the verses falls in one of the two


def meters(lib, text_id):
    """(shloka verses, long-meter verses, others) counted from the stored Sanskrit, every half-verse of a verse in the
    same meter; or None when fewer than nine verses in ten scan as one of the two. That leaves out prose, Marathi ovi
    and the classical court meters, which a syllable count alone cannot tell apart."""
    count = collections.Counter()
    for v in lib.verses:
        if v['text'] != text_id or not v.get('sa'):
            continue
        # A half-verse ends at a danda; a long-meter verse stores one quarter a line, so line breaks do not end one.
        halves = [_meter.syllables(h) for h in re.split(r'[।॥|]+', v['sa']) if _meter.syllables(h)]
        if halves and all(n in SHLOKA for n in halves):
            count['shloka'] += 1
        elif halves and all(n in LONG for n in halves):
            count['long'] += 1
        else:
            count['other'] += 1
    total = sum(count.values())
    if not total or (count['shloka'] + count['long']) / total < METER_SHARE:
        return None
    return count['shloka'], count['long'], count['other']


TOPICS_SHOWN = 8   # topics in the panel's graph, the strongest first


def topics(lib, text_id):
    """The topics this text's guidance lines teach, as (topic id, lines), the strongest first, then by id: the same
    count the text's ring graph uses (textgraph.points)."""
    per = collections.Counter(k for v in lib.verses if v['text'] == text_id and v.get('guide_ok') for k in lib.out(v['id'], 'teaches'))
    return sorted(per.items(), key=lambda kv: (-kv[1], kv[0]))


def topic_graph(site, depth, text_id):
    """How the text connects with the library's topics: one bar for each topic its lines teach, as long as the count
    of lines, each bar a link to the topic's page. The count is written beside every bar, so the length only repeats it."""
    lib = site.lib
    found = topics(lib, text_id)
    if not found:
        return ''
    shown, most = found[:TOPICS_SHOWN], found[0][1]
    bars = ''.join(
        f'<li><a class="facts-bar" href="{site.href(depth, urls.topic(lib, k))}" style="--share:{n / most:.3f}">'
        f'<span class="facts-bar-name">{E(lib.nodes[k]["label"])}</span><span class="facts-n">{n:,}</span></a></li>'
        for k, n in shown)
    more = f'{len(found) - len(shown)} more topics' if len(found) > len(shown) else ''
    graph = textgraph.points(lib, text_id) is not None and textgraph.layout(textgraph.points(lib, text_id)['groups']) is not None
    tail = ' · '.join(x for x in (more, '<a href="#connects">All its ties in one graph</a>' if graph else '') if x)
    return (f'<ul class="facts-bars">{bars}</ul><span class="facts-small">lines fit for guidance that teach each topic'
            + (f'</span><span class="facts-small">{tail}</span>' if tail else '</span>'))


def facts(site, depth, text_id, titled=True):
    """The details list, as a definition list in its own aside; untitled when it is the band's whole body, and then
    named by the band's heading."""
    lib = site.lib
    t = texts.BY_ID[text_id]
    s = texts.stats(lib)[text_id]
    files = chapters.files(lib, text_id)
    rows = []
    if t['sa']:
        rows.append(('Title', f'<span lang="{texts.lang(text_id)}" class="facts-sa">{E(t["sa"])}</span>'))
    rows.append(('Language', E(texts.language(text_id))))
    if t.get('part_of'):
        rows.append(('Part of', E(t['part_of'])))
    rows.append(('Length', f'{C.count(s["verses"], "verse")} in {E(texts.parts(text_id, len(files)))}'))
    scanned = meters(lib, text_id)
    if scanned:
        shloka, long, other = scanned
        kinds = [(shloka, 'shloka (anushtubh), eight syllables a quarter'), (long, 'trishtubh or jagati, eleven or twelve a quarter'),
                 (other, 'other meter' if other == 1 else 'other meters')]
        rows.append(('Meter', '<ul class="facts-checks">' + ''.join(f'<li><span class="facts-n">{n:,}</span> {w}</li>' for n, w in kinds if n)
                     + '</ul><span class="facts-small">counted by the syllables of each half-verse</span>'))
    spoken, unmarked = voices(lib, text_id)
    if spoken:
        shown = spoken[:4]
        rest = sum(n for _, n in spoken[4:])
        items = ''.join(f'<li><span>{E(name)}</span> <span class="facts-n">{n:,}</span></li>' for name, n in shown)
        if rest:
            items += f'<li><span>{len(spoken) - 4} others</span> <span class="facts-n">{rest:,}</span></li>'
        note = 'verses after each speaker’s mark' + (f'; {unmarked:,} before any mark' if unmarked else '')
        rows.append(('Who speaks', f'<ul class="facts-voices">{items}</ul><span class="facts-small">{note}</span>'))
    tied = topic_graph(site, depth, text_id)
    if tied:
        rows.append(('Topics', tied))
    eds = texts.registry.editions()
    mine = [eds[e] for e in texts.EDITIONS[text_id]]
    if len(mine) == 1:
        host = mine[0]['host'][:1].upper() + mine[0]['host'][1:]
        rows.append(('Base text', f'{E(host)}, {E(mine[0]["license"])}. ' + site.link(depth, 'about/sources/', 'Sources')))
    elif mine:
        # Several editions may carry different terms: each license is named with how many editions carry it.
        terms = collections.Counter(ed['license'] for ed in mine)
        listed = '; '.join(f'{E(lic)} ({n})' for lic, n in sorted(terms.items(), key=lambda kv: (-kv[1], kv[0])))
        rows.append(('Base text', f'{len(mine)} editions: {listed}. ' + site.link(depth, 'about/sources/', 'Sources')))
    st = s['status']
    checked = [(st['print-checked'], 'against a print'), (st['witness-checked'], 'against a second source'),
               (st['single-source'], 'one source only'), (st['doubtful'], 'reading in doubt')]
    rows.append(('Checked', '<ul class="facts-checks">' + ''.join(f'<li><span class="facts-n">{n:,}</span> {w}</li>' for n, w in checked if n)
                 + '</ul>'))
    used = sum(1 for v in lib.verses if v['text'] == text_id and v['id'] in lib.curated)
    if used:
        rows.append(('In the map', f'{C.count(used, "line")} given as answers to life situations'))
    plan = plans.for_text(text_id)
    if plan:
        rows.append(('Reading plan', site.link(depth, plans.path(plan), f'{len(plan["days"])} days, a passage a day')))
    body = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
    if not titled:
        return f'<div class="facts facts-alone" role="group" data-pig="{t["pig"]}" aria-labelledby="about"><dl>{body}</dl></div>'
    return f'<div class="facts" role="group" data-pig="{t["pig"]}" aria-labelledby="facts-title"><h3 class="facts-title" id="facts-title">At a glance</h3><dl>{body}</dl></div>'   # a group inside the page's section, not a second landmark
