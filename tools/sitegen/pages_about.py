"""About the guide, how lines are checked, sources, privacy; the search page; the missing page."""
import collections
from html import escape as E

from . import chapters, charts, texts, urls
from . import components as C
from .layout import page

CC_BY_SA = 'https://creativecommons.org/licenses/by-sa/4.0/'
# What each status means, in the words of scriptures/README.md, shortened.
MEANS = [
    ('print-checked', 'Agrees with a scanned printed edition, read twice independently with matching results.'),
    ('witness-checked', 'Compared with at least one other independent copy of the text (scholars call such a copy a witness): another edition, the main text of a '
                        'critical edition, or a second electronic text. The two agree, apart from small things: spelling habits, the way Sanskrit joins words '
                        'together (sandhi), line breaks, a slip we corrected and logged, or a known variant reading.'),
    ('single-source', 'Not compared with any independent copy, or compared only with the notes of a critical edition (for passages that edition leaves out of its main text).'),
    ('doubtful', 'An open question about the wording: another copy differs and it is not settled which is right, or the rhythm of the verse (its meter) flags the line and no source explains it.'),
]


def prose(*paragraphs):
    """Each paragraph in its own <p>; a block that is already a list (edition_notes' witnesses) keeps its own box."""
    return ''.join(p if p.startswith('<div class="prose') else f'<p class="prose">{p}</p>' for p in paragraphs)


def about(site):
    lib = site.lib
    path, depth = 'about/', 1
    n = lib.meta['nodes']
    cover = C.cover(site, depth, [(path, 'About')], 'About',
                    f'Vivek Sarita is a life guide built from {n["verse"]:,} verses in {n["text"]} texts in {texts.languages()}. '
                    'You say what weighs on you; it brings back lines that have answered that for a very long time.')
    what = C.band('What it is', prose(
        f'Every verse here is given in its own language ({texts.languages()}) as its source has it, with one plain English sentence of our own. {n["situation"]} situations people '
        f'actually face are mapped to the lines that answer them, and {n["concept"]} topics tie the texts to each other.',
        'An answer opens with a few sentences of advice and one step to take. That advice is our own short reading of the verses shown under it, '
        'said to you in plain words. It names no one, because the verse it comes from stands right below with its reference; where the two seem to differ, trust the verse.',
        f'There are three ways in. {site.link(depth, "", "Ask")} in your own words. Browse by {site.link(depth, "life/", "area of life")}, '
        f'by {site.link(depth, "scriptures/", "text")} or by {site.link(depth, "topics/", "topic")}. Or {site.link(depth, "search/", "search")} for a word or a verse number.',
        'It is free to read. There is no account and no sign-up, and nothing to install.'),
        ident='what')
    limits = C.band('What it is not', prose(
        'It is not a religious authority and it does not tell you what to believe. The texts are old and speak in the voice of their age; '
        f'verses that rank people by birth, speak of women as property or threaten harm are kept in their chapters, {site.link(depth, "life/quoting-a-line/", "marked")}, '
        'and never offered as an answer.',
        'It is not a counselor or a doctor. If you are in crisis, or not safe at home: in India, call <a href="tel:14416">Tele-MANAS 14416</a> '
        '(free, 24 hours), or <a href="tel:112">112</a> in an emergency. Elsewhere, find a free helpline at '
        '<a href="https://findahelpline.com/" rel="noopener">findahelpline.com</a>.',
        'When you ask, an AI guide writes an answer for your situation from the library’s checked lines, unless you keep every answer on this device; '
        'the verses it shows are the library’s own. '
        'A question about harming yourself or being hurt is answered like any other, and the help lines above come at the end of the answer, whether the guide or your device answers it. '
        f'The {site.link(depth, "about/disclaimer/", "Disclaimer")} says how answers are written and what is sent, and lets you keep every answer on this device.'),
        ident='limits', cls='band-raised')
    eds = texts.registry.editions()
    others = [f'the {texts.BY_ID[t["id"]]["short"]}’s {texts.language(t["id"])} from {eds[texts.EDITIONS[t["id"]][0]]["host"]}'
              for t in texts.TEXTS if texts.lang(t['id']) != 'sa']   # the texts this build shows, from the registry
    made = C.band('How it is made', prose(
        f'The texts and our English meanings are under <a href="{CC_BY_SA}">CC BY-SA 4.0</a>. Most Sanskrit base texts come from Sanskrit Wikisource'
        + (f', and {E(texts.joined(others))}' if others else '')
        + f', under the same license. {site.link(depth, "about/sources/", "Sources")} lists each text’s editions.',
        'The advice, the map from situations to lines, the design and the code of this site are our own work. All rights reserved.',
        'This site names no author. Like the Vedas, which tradition holds to have none, it is the work of thousands of years: of Krishna, Chanakya, '
        'Vidura and the other voices in these texts, and of the many people who remembered the lines, copied them and kept the record. We have only arranged it.',
        f'{site.link(depth, "about/editorial-standards/", "Editorial standards")} says how the texts are chosen, copied, checked and given '
        f'meanings, and {site.link(depth, "about/corrections/", "Corrections")} how a mistake is put right.',
        f'Version {E(lib.meta["library_version"])}.'), ident='made')
    nxt = C.where_next(site, depth, [
        ('about/how-lines-are-checked/', 'How lines are checked', 'What each check status means, with the counts'),
        ('about/sources/', 'Sources', 'The editions behind each text'),
        ('about/disclaimer/', 'Disclaimer', 'How answers are written, and what they are not'),
        ('about/privacy/', 'Privacy', 'What this site keeps, and where')])
    return page(site, path=path, title='About Vivek Sarita | Vivek Sarita',
                description=f'What Vivek Sarita is: a life guide built from {n["verse"]:,} verses in {texts.count_word()} texts in {texts.languages()}, how it is made, and what it is not.',
                body=cover + what + limits + made + nxt, styles=('cover', 'shelf'))


def checked(site):
    lib = site.lib
    path, depth = 'about/how-lines-are-checked/', 2
    used = {v['status'] for v in lib.verses}
    items = ''.join(f'<div><dt>{E(C.STATUS[key])}</dt><dd>{E(text)}</dd></div>' for key, text in MEANS if key in used)
    cover = C.cover(site, depth, [('about/', 'About'), (path, 'How lines are checked')], 'How lines are checked',
                    'Every verse carries one status that says how far its text was checked. It is shown wherever the verse appears.')
    what = C.band('What each status means', f'<dl class="marks">{items}</dl>' + prose(
        'Where two statuses could apply, a verse takes the lower one. A line marked fine to forward must be checked against a second source.'), ident='means')
    bars = C.band('The count, text by text', charts.status_bars(site, depth, [t['id'] for t in texts.TEXTS]), ident='count', cls='band-raised')
    # How each connection on the site is known, with the count of each kind: the graph labels every edge with its basis.
    basis = collections.Counter(e['basis'] for e in lib.edges)
    KNOWN = [('text', 'From the texts themselves', 'Which text and chapter a verse stands in.'),
             ('derived', 'By a fixed rule', 'The same line, or nearly the same, found in two places. Anyone can run the rule again and get the same pairs.'),
             ('editorial', 'By our own choice', 'Which line answers which situation, the saying set beside it, and the steps of a ladder or a dialogue.'),
             ('reviewed', 'After a review', 'The topics a verse teaches.')]
    if set(basis) != {k for k, _, _ in KNOWN}:
        raise ValueError(f'the graph has a kind of connection this page does not explain: {sorted(basis)}')
    known = C.band('How a connection is known', '<dl class="marks">' + ''.join(
        f'<div><dt>{E(name)}</dt><dd>{E(what)} {C.count(basis[key], "connection")}.</dd></div>' for key, name, what in KNOWN) + '</dl>', ident='known')
    ctrl = lib.meta['parallels']['control']   # measured by tools/build_graph.py on every build
    untranslated = [t['id'] for t in texts.TEXTS if texts.lang(t['id']) != 'sa']   # meanings written with no translation beside them
    rest = C.band('The rest of the record', prose(
        'The English meanings are our own, in plain English, written from the original. For the Sanskrit texts they were read against '
        'public-domain translations' + (f'; for {E(texts.joined("the " + texts.BY_ID[t]["short"] for t in untranslated))} no translation was used.' if untranslated else '.'),
        'A topic is attached to a verse only after a review in which one pass proposes it, a second argues against it and a third decides. Only accepted tags appear.',
        'Two verses are shown as the same line when their text matches letter group by letter group above a fixed threshold. '
        f'A control run on {ctrl["random_line_pairs"]:,} random pairs of lines passed {ctrl["random_passed"]:,} at that level, '
        'and a pair that passes by chance can be a line the text itself repeats.',
        f'Each verse’s own check note is in its chapter, under the status. The editions are listed under {site.link(depth, "about/sources/", "Sources")}.'), ident='rest')
    nxt = C.where_next(site, depth, [
        ('about/sources/', 'Sources', 'The editions behind each text'),
        ('life/quoting-a-line/', 'Quoting a line to others', 'How lines are marked for sharing'),
        ('scriptures/', 'Scriptures', f'The {texts.count_word()} texts')])
    return page(site, path=path, title='How lines are checked | Vivek Sarita',
                description='What each check status in Vivek Sarita means, how many verses of each text carry it, and how meanings, topics and shared lines are established.',
                body=cover + what + bars + known + rest + nxt, styles=('cover', 'life', 'shelf', 'charts'))


def license_link(ed):
    """An edition's license, linked to its text when it has one (the public domain has none)."""
    return f'<a href="{E(ed["license_url"])}">{E(ed["license"])}</a>' if ed['license_url'] else E(ed['license'])


def edition_notes(ed):
    """What the Sources page says of one base edition, from docs/editions.json: the credit its license asks for,
    the license, the changes we made, the witnesses it was checked against, and the page revisions copied."""
    credit = E(ed['attribution']).replace(E(ed['license']), license_link(ed), 1) if ed['license_url'] else E(ed['attribution'])
    changes = E(ed['changes']).replace('Check line', 'check note')
    out = [f'<b>Base text.</b> {credit}', f'<b>Changes made.</b> {changes}']
    if ed.get('note'):
        out.append(E(ed['note']))
    if len(ed['witnesses']) >= 3:   # one witness a line: run together they made the page's longest paragraphs
        out.append('<div class="prose"><b>Checked against.</b><ul class="note-list">'
                   + ''.join(f'<li>{E(w)}</li>' for w in ed['witnesses']) + '</ul></div>')
    elif ed['witnesses']:
        out.append('<b>Checked against.</b> ' + '; '.join(E(w) for w in ed['witnesses']) + '.')
    if ed['revisions']:
        links = ', '.join(f'<a href="{E(ed["permalink"].format(rev=r))}">{r}</a>' for r in ed['revisions'])
        out.append(f'<b>Pages copied.</b> {C.count(len(ed["revisions"]), "page revision")} of {E(ed["host"])}, retrieved {E(ed["retrieved"])}: {links}.')
    return out


def sources(site):
    lib = site.lib
    path, depth = 'about/sources/', 2
    cover = C.cover(site, depth, [('about/', 'About'), (path, 'Sources')], 'Sources',
                    'Where each text comes from, what it was compared with, and how its verses are numbered. '
                    'These are the notes each text’s first file carries; every chapter has its own.')
    eds = texts.registry.editions()
    bands, used = [], []
    for i, t in enumerate(texts.TEXTS):
        first = chapters.files(lib, t['id'])[0]
        notes = [p for p in chapters.data(lib)[first]['intro'] if not p.startswith('**Context.**')]
        name = lib.nodes['t:' + t['id']]['label']
        mine = [eds[e] for e in texts.EDITIONS[t['id']]]
        used += [(ed, name) for ed in mine]
        body = (prose(E(t['numbering']), *[C.source_note(site, depth, p) for p in notes], *[n for ed in mine for n in edition_notes(ed)])
                + f'<p class="chart-foot">{site.link(depth, urls.TEXT_HOME[t["id"]] + "/", "Open " + E(name))}</p>')
        bands.append(C.band(E(name), body, ident=f'src-{t["pig"]}', cls='band-raised' if i % 2 else ''))
    by_license = {}
    for ed, name in used:
        by_license.setdefault(ed['license'], (ed, []))[1].append(name)
    held = '; '.join(f'{license_link(ed)}: {E(", ".join(names))}' for ed, names in by_license.values())
    # The recorded Gita recitation that Listen plays (web/js/listen.js): credited by the name its makers use.
    recitation = C.band('Recitation', prose(
        '“Listen” under a Bhagavad Gita verse first plays the verse as recited in the parayana of Samskrita Samvadah '
        '(<span lang="sa">संस्कृतसंवादः</span>), led by one voice with the group repeating each half-verse. We cut their recording into one clip a verse; '
        'chapter 16 is taken from their full recitation of the Gita, because the separate file for that chapter repeats chapter 15. '
        'The recording is on the <a href="https://archive.org/details/geeta_parayanam">Internet Archive</a>, where its makers marked it with the '
        '<a href="https://creativecommons.org/publicdomain/mark/1.0/">Public Domain Mark</a>. Our thanks to them.'), ident='recitation')
    licence = C.band('License', prose(
        f'The texts and our English meanings: <a href="{CC_BY_SA}">CC BY-SA 4.0</a>. Each text’s base edition and the credit it asks for are listed above. '
        f'The base texts’ own terms: {held}.',
        'Changes were made. Where we copied a text, we corrected misprints against other editions and prints, normalized punctuation and verse '
        'numbers, and in places renumbered verses to a standard count. Each text’s changes are summarized above, and each correction is noted under '
        'the verse it touches; the page revisions linked above are the texts as we found them.',
        'The advice, the map from situations to lines, the design and the code of this site are our own work. All rights reserved.'), ident='license')
    nxt = C.where_next(site, depth, [
        ('about/how-lines-are-checked/', 'How lines are checked', 'What each check status means'),
        ('scriptures/', 'Scriptures', f'The {texts.count_word()} texts'),
        ('about/', 'About', 'What this guide is')])
    return page(site, path=path, title='Sources and editions | Vivek Sarita',
                description='The editions behind each text of Vivek Sarita: where its text comes from, what it was checked against, and how verses are numbered.',
                body=cover + ''.join(bands) + recitation + licence + nxt, styles=('cover', 'shelf', 'charts'))


def disclaimer(site):
    """How an answer is written, what it is not, what is sent to write it, and the setting that keeps every answer on this
    device (Rajesh Namase, 2026-11-22: such details go here, not where an answer shows). The interface names the AI guide
    once, in the last line of the site footer, which links here; the home page keeps one "Answer on this device" tick
    box beside the question box (Rajesh Namase, 2026-11-22)."""
    path, depth = 'about/disclaimer/', 2
    cover = C.cover(site, depth, [('about/', 'About'), (path, 'Disclaimer')], 'Disclaimer',
                    'How an answer is written, what it is and is not, and what is sent to write it.')
    written = C.band('How an answer is written', prose(
        'Every answer stands on verses from the library’s checked texts. The verses are shown as the library holds them, each with its reference '
        f'and our plain meaning; {site.link(depth, "about/how-lines-are-checked/", "How lines are checked")} says how far each one can be trusted.',
        'The words around the verses, the counsel written for your situation, are written by an AI guide. It reads only the lines chosen for your '
        'question and is told never to write a verse itself, so every verse you see comes from the library and not from the guide. It is not a person, '
        'a teacher or a priest, and it can be wrong. Where its words and a verse seem to differ, trust the verse.',
        'When the guide cannot answer, or you keep answers on this device (below), a shorter answer is worked out in your browser from advice we wrote '
        'in advance for each situation, with the same verses.'), ident='written')
    nots = C.band('What an answer is not', prose(
        'It is not medical, legal or financial advice. The guide does not name illnesses, medicines or doses, does not say what your rights are or what to '
        'file, and does not say what to buy or sell; where a question needs a doctor, a counselor or a lawyer, the answer says so.',
        'It is not a counselor or a helpline. If you are in crisis, or not safe at home: in India, call <a href="tel:14416">Tele-MANAS 14416</a> '
        '(free, 24 hours), or <a href="tel:112">112</a> in an emergency. Elsewhere, find a free helpline at '
        '<a href="https://findahelpline.com/" rel="noopener">findahelpline.com</a>.',
        f'It is not a religious authority and does not tell you what to believe. {site.link(depth, "about/", "About")} says what this library is and how it handles hard verses.'),
        ident='not', cls='band-raised')
    sent = C.band('What is sent to write an answer', prose(
        'Your question is sent to Anthropic, whose Claude model writes the answer from the library’s checked lines. A follow-up, typed in the box under '
        'an answer or picked from its suggestions, also sends the earlier questions of the conversation with a shortened copy of each answer they got '
        '(its opening and the verses it quoted), the last 12 at most, so the guide knows what came before. An answer worked out on your device is not '
        'among them, and the guide does not remember it. With them goes only the version of the library your page holds: no name, account or cookie, and '
        'the answer service is given the questions alone, never your address.',
        'Anthropic handles what is sent under its <a href="https://www.anthropic.com/legal/commercial-terms" rel="noopener">Commercial Terms</a>, which say '
        'it may not train its models on what you send. Its <a href="https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data" '
        'rel="noopener">page on how long it keeps data</a> says it deletes questions and answers within 30 days. It keeps them for up to two years if its '
        'automated safety checks flag them as breaking its Usage Policy, and for longer where the law requires it.',
        'Our own log of questions, to see where answers go wrong, keeps only the question being answered, never the earlier ones a follow-up carries, '
        'for no more than 30 days, with nothing attached that identifies you. '
        'Email addresses and long numbers (phone, account and id numbers) are blanked out before it is kept, but anything else you type, such as a name or a '
        'place, stays in it, so leave out what you would not want kept.',
        'A question about harming yourself or being hurt is sent like any other and answered by the guide, with the help lines at the end of the answer; it is '
        'never kept in the log or in the page address. The conversation goes on as for any question, and this tab keeps it like any other answer, '
        'and a follow-up sends it to the guide as it sends any earlier answer. '
        'If you keep every answer on this device, your device answers it, the help lines at the end, and sends nothing; if the guide cannot answer, '
        'your device’s answer stands in, the help lines at the end. Going Back or '
        'Forward, reloading the page, or opening a link someone shared never sends a question by itself: the conversation this tab keeps is shown again, '
        'or an answer already given in this visit, or your device answers and offers the full answer on a press.'), ident='sent')
    device = C.band('Answer on this device', prose(
        'To keep your questions to yourself, keep every answer on this device. Questions are then matched in your browser to the verses and the advice '
        'written in advance, and never leave it. The setting is remembered in this browser only.')
        + '<p class="prose device-setting" id="device-setting" hidden><label><input type="checkbox" id="answer-device" switch> '
          'Answer every question on this device</label></p>'
        + '<p class="prose" id="device-setting-off" hidden>This browser is not keeping site data (a private window, or site data blocked), '
          'so the setting cannot be remembered here.</p>'
        + '<noscript><p class="prose">This setting needs JavaScript. With JavaScript off, the question box cannot ask the guide either, so nothing is sent.</p></noscript>',
        ident='device', cls='band-raised')
    nxt = C.where_next(site, depth, [
        ('', 'Ask', 'Say what weighs on you in your own words'),
        ('about/privacy/', 'Privacy', 'What this site keeps, and where'),
        ('about/how-lines-are-checked/', 'How lines are checked', 'How far each line can be trusted')])
    return page(site, path=path, title='Disclaimer | Vivek Sarita',
                description=['How a Vivek Sarita answer is written: verses from the library’s checked texts, with counsel written by an AI guide; what it is not, what is sent, and how to keep answers on this device.',
                             'How an answer is written from checked verses by an AI guide, what is sent, and how to keep every answer on this device.'],
                body=cover + written + nots + sent + device + nxt, styles=('cover', 'shelf'))


def editorial(site):
    """How the editors choose, copy, check and mean the texts, and curate the lines offered as guidance (plan v2 7.1).
    Published as "the editors": the site names no person, and the editorial identity's name waits on the domain
    (Rajesh Namase, 2026-11-21), so there is no Organization data and no contact address yet. The facts follow
    scriptures/README.md (status words, guide lines, edition lines) and CONTRIBUTING.md."""
    from . import caution
    path, depth = 'about/editorial-standards/', 2
    cover = C.cover(site, depth, [('about/', 'About'), (path, 'Editorial standards')], 'Editorial standards',
                    'How the editors of this library choose its texts, copy them, check them, write their meanings, and choose the few lines '
                    'offered as guidance.')
    who = C.band('Who makes this library', prose(
        'The library is made and kept by its editors, and it names no single person as its author. The texts are the work of many centuries '
        'and of the people who kept them; our part is to choose, check and arrange them, and this page says how we do it.',
        f'When we get something wrong, we correct it in the open. {site.link(depth, "about/corrections/", "Corrections")} says how.'), ident='who')
    chosen = C.band('How texts are chosen', prose(
        'We publish a text only from an edition that is openly licensed or in the public domain. Each text names its base edition, '
        f'the license it carries and the credit that license asks for; {site.link(depth, "about/sources/", "Sources")} lists them all.',
        'Some editions online may be read but not copied: reference-only or non-commercial files, such as some critical editions. '
        'We use those to check a reading and never copy their text. Where an online copy turns out to repeat such a file, the text is moved '
        'onto a public-domain print and read again.',
        'A new text is released only after its checks pass, a second reader has gone over it, and it has an introduction written by hand. '
        'Texts are released a few at a time.'),
        ident='chosen', cls='band-raised')
    copied = C.band('How texts are copied', prose(
        'A text from an online edition is copied by script, and the page revisions we copied are recorded, so anyone can see the text as we found it. '
        'A text from a scanned print is read from the page twice, separately. Where the two reads differ, the verse keeps a lower status until another print settles it. No verse is typed from memory. '
        'Where a verse’s check note names a print on the Internet Archive and the leaf it was read from, the verse links to that leaf '
        '("See the printed page"), so you can compare our text with the page.',
        'An AI model’s reading of a word, a meaning or a match is treated as a lead and never as a fact. It counts only once an edition or a '
        'print shows it.'), ident='copied')
    statuses = ''.join(f'<div><dt>{E(C.STATUS[key])}</dt><dd>{E(text)}</dd></div>' for key, text in MEANS)
    checked = C.band('How texts are checked', f'<dl class="marks">{statuses}</dl>' + prose(
        'Every verse carries one of these four statuses, and each has a test anyone can repeat. There is no fifth status and no "unknown": '
        'a verse that fits no test is checked until it does.',
        'Where two statuses could apply, a verse takes the lower one. A status rises only with evidence. A reading from a scanned print '
        'counts only when two separate reads of the page agree. A word in the original is changed only on the evidence of another copy '
        'in that language: an edition, its notes, a commentary or a print. A translation can raise a doubt about a word, and it never changes one.',
        f'{site.link(depth, "about/how-lines-are-checked/", "How lines are checked")} gives the count of each status, text by text.'),
        ident='checked', cls='band-raised')
    meant = C.band('How meanings are written', prose(
        'Each verse has one plain English sentence of our own, written fresh from the original. We may read a public-domain translation to check '
        'a meaning, and we never copy one. A translation still in copyright is never copied or reworded.',
        'A verse whose wording is in doubt is marked as such, and its meaning may carry the words "reading uncertain".',
        'The advice that opens an answer, and the map from situations to verses, are also our own writing. Each piece of advice stands on verses '
        'shown right below it, so a reader can always check it against the text.'), ident='meant')
    labels = ''.join(f'<li>{E(label)}</li>' for label, _ in caution.LABELS)
    curated = C.band('How lines are chosen for guidance', prose(
        'Every verse of a text can be read in its chapter. Guidance is offered only from chosen lines: in an answer, on a life page, and as '
        'today’s verse.',
        'A line is offered as guidance only when nothing about it keeps it out. The editors can also hold back a line that reads badly out of its '
        'context, and a text kept for reading in full offers no lines until the editors promote them one at a time. Lines marked fine to forward '
        'to a group must also be checked against a second source.',
        'The AI guide that writes an answer reads only the lines chosen for the question, and it is told never to write a verse itself. Every verse '
        f'on the page comes from the library. The {site.link(depth, "about/disclaimer/", "Disclaimer")} says more.',
        'A line promoted to guidance and every correction are approved by the editors before they reach the site.'),
        ident='curated', cls='band-raised')
    hard = C.band('How hard teachings are handled', prose(
        'These texts are old and speak in the voice of their age. Some verses rank people by birth, speak of women in the terms of their time, '
        'threaten harm, or set people against each other. We keep every such verse in its chapter, as the text has it, because removing it would '
        'misrepresent the text. We never soften or trim its wording.',
        'Each one is shown under a caution label that says why, chosen and confirmed by hand from a short fixed list:')
        + f'<ul class="labels">{labels}</ul>' + prose(
        'A verse under a caution label is never offered as guidance, never set apart as the picture on a cover, and never placed among answers. '
        'A verse that speaks from inside one faith’s worship, or is private counsel that reads as harsh when aimed at someone, is marked '
        '"for your own reading" and is not offered for forwarding.',
        f'{site.link(depth, "life/quoting-a-line/", "Quoting a line to others")} shows how many verses of each text carry each mark.'), ident='hard')
    nxt = C.where_next(site, depth, [
        ('about/corrections/', 'Corrections', 'How a mistake is put right and recorded'),
        ('about/how-lines-are-checked/', 'How lines are checked', 'The count of each status, text by text'),
        ('about/sources/', 'Sources', 'The editions behind each text')])
    return page(site, path=path, title='Editorial standards | Vivek Sarita',
                description='How Vivek Sarita’s editors choose openly licensed texts, copy and check them, write plain meanings, choose lines for guidance and handle hard verses.',
                body=cover + who + chosen + copied + checked + meant + curated + hard + nxt, styles=('cover', 'life', 'shelf'))


def corrections(site):
    """How a mistake is put right and where each correction is recorded (plan v2 7.1 and 7.4). There is no address
    to report one to yet: the "Report a problem" control and a contact address come with the domain, and the page
    reads complete without them."""
    path, depth = 'about/corrections/', 2
    cover = C.cover(site, depth, [('about/', 'About'), (path, 'Corrections')], 'Corrections',
                    'How a mistake in a verse, a number or a meaning is put right, and where every correction is recorded.')
    what = C.band('What we correct', '<dl class="marks">'
                  '<div><dt>A word of the original</dt><dd>A letter or a word that differs from the edition, or a reading that a better copy settles.</dd></div>'
                  '<div><dt>A verse number</dt><dd>A verse placed or numbered against its edition’s count.</dd></div>'
                  '<div><dt>A meaning</dt><dd>An English sentence that misreads the original, or says more than the verse does.</dd></div>'
                  '<div><dt>A status</dt><dd>A verse marked as more checked than its evidence allows.</dd></div>'
                  '<div><dt>A line offered as guidance</dt><dd>A line that should carry a caution label, or should be kept for reading only.</dd></div>'
                  '</dl>', ident='what')
    found = C.band('How mistakes are found', prose(
        'Before any change ships, the checks run over the whole library again: each quoted line against its verse, each status word against the '
        'fixed set, and each link. A meter check flags verses whose count of syllables suggests a slip. Scanned prints are read a second time, '
        'separately, before a status rises.'), ident='found', cls='band-raised')
    made = C.band('How a correction is made', prose(
        'A word of the original is changed only on the evidence of another copy in that language: an edition, its notes, a commentary or a print. '
        f'A reading from a scanned print counts only when two separate reads agree. Until a question is settled, the verse is marked "{E(C.STATUS["doubtful"])}", '
        'and its meaning may carry the words "reading uncertain".',
        'A status goes down as soon as the evidence for it is in doubt, and goes up only when new evidence is in hand. A meaning is corrected by '
        'writing it again from the original.',
        'We never change a verse’s wording to make it read better or kinder. A hard verse stays as its text has it, under a caution label.'),
        ident='made')
    kept = C.band('Where a correction is recorded', prose(
        'No correction is silent. Each one is recorded in the check note under the verse it touches, which you can read in its '
        'chapter, and in the corrections log of that text, kept with its source files. The change log of the library notes the corrections in each release.',
        f'{site.link(depth, "about/sources/", "Sources")} sums up the changes made to each text and links the page revisions as we found them. '
        f'The version number at the foot of every page changes with each release. This is version {E(site.lib.meta["library_version"])}.'),
        ident='kept', cls='band-raised')
    nxt = C.where_next(site, depth, [
        ('about/editorial-standards/', 'Editorial standards', 'How texts are chosen, checked and given meanings'),
        ('about/how-lines-are-checked/', 'How lines are checked', 'What each status means, with the counts'),
        ('about/sources/', 'Sources', 'The editions behind each text')])
    return page(site, path=path, title='Corrections | Vivek Sarita',
                description='How Vivek Sarita corrects a mistake in a verse, a number or a meaning: the evidence a change needs, and where every correction is recorded.',
                body=cover + what + found + made + kept + nxt, styles=('cover', 'life'))


def privacy(site):
    path, depth = 'about/privacy/', 2
    cover = C.cover(site, depth, [('about/', 'About'), (path, 'Privacy')], 'Privacy',
                    'This page lists everything the site keeps, and where. How a question is answered, and what is sent to write it, is on the Disclaimer page.')
    body = C.band('What the site keeps', (
        '<dl class="marks">'
        f'<div id="ai"><dt>Questions sent to the AI guide</dt><dd>A question you ask goes to the AI guide, which writes the answer; the '
        f'{site.link(depth, "about/disclaimer/#sent", "Disclaimer")} says exactly what is sent and to whom, how long Anthropic and our own log keep it, and how to keep '
        'every answer on this device instead.</dd></div>'
        '<div><dt>Your question</dt><dd>On this device, it is matched to verses inside your browser. Either way, it is kept in the part of the address after the # sign, '
        'which browsers do not send to any server, so a page with an answer can be bookmarked. Because the question is part of the address, a link you copy from an answer carries the question with it: copy a verse with “Copy as a quote” instead if you want to share only the verse.</dd></div>'
        '<div id="conversation"><dt>Your conversation</dt><dd>This tab keeps the conversation, your questions and the answers as they were shown, until you close the tab or '
        'start a new conversation, so Back, Forward and a reload show it again; no other tab or visit can read it. A follow-up sends the earlier questions and '
        f'shortened answers to the AI guide and its model provider, Anthropic ({site.link(depth, "about/disclaimer/#sent", "what is sent")}). Our log of questions '
        'keeps only the question being answered, with email addresses and long numbers blanked out. A question about harming yourself or being hurt is never kept in the tab.</dd></div>'
        '<div><dt>Your search</dt><dd>The same: worked out in your browser, kept after the # sign.</dd></div>'
        '<div><dt>Theme and reading choices</dt><dd>Light or dark, the reader’s text size, whether it shows the original, English or both, and how your questions are answered, are remembered on this device only.</dd></div>'
        '<div><dt>Saved lines</dt><dd>When you press Save under a verse, its address is stored in this browser so the Saved lines page can list it. '
        'It stays on this device; remove one line or all of them on that page.</dd></div>'
        '<div><dt>Your place in a text</dt><dd>The reader notes the chapter and verse you last read, on this device only, so the shelf of texts can offer '
        '“Continue reading”. Only the last place is kept.</dd></div>'
        '<div><dt>Reading plans and paths</dt><dd>When you start a reading plan or a reading path, this browser stores which one and the days you marked read, on this device only. '
        'Following a plan day’s link also notes that day for the open tab, so the chapter can offer to mark it; the note goes when the tab closes. '
        '“Start over” on the plan’s or path’s page clears it.</dd></div>'
        # Send on WhatsApp (web/js/site.js): a link to WhatsApp's own message address; the site sends nothing.
        '<div id="whatsapp"><dt>Send on WhatsApp</dt><dd>“Send on WhatsApp” under a verse marked fine to forward opens WhatsApp with the verse, its meaning and a link back to it '
        'already written. This site sends nothing: you choose the person in WhatsApp and press send there, and WhatsApp handles the message as it handles any other.</dd></div>'
        # A daily reminder (web/js/ics.js, site.js): a calendar file made in the browser; the site sends and keeps nothing.
        '<div id="reminder"><dt>Daily reminder</dt><dd>“Add a daily reminder” at the foot of each page makes a calendar file on your device, '
        'with the time you pick and a link to today’s verse. Nothing is sent and nothing is stored: your calendar keeps the event once you open the file, '
        'and you change or delete it there.</dd></div>'
        # Voice typing and Listen: two rows of their own (web/js/voice.js, web/js/listen.js). The browser, not the site, talks to a speech service.
        '<div id="voice"><dt>Voice typing</dt><dd>The microphone in the question box uses your browser’s own speech recognition. While it listens, your browser sends what you say '
        'to the speech service of the company that makes it (Google in Chrome, Apple in Safari, Microsoft in Edge), which turns it into text and puts it in the box; '
        'the first press says so before the microphone opens. This site never receives the sound and stores none of it. The words stay in the box until you press Enter, '
        'and then they are a question like any typed one. Only the language you chose, and that you have seen that first line, are remembered on this device.</dd></div>'
        '<div id="listen"><dt>Listen</dt><dd>“Listen” under a verse reads its English meaning aloud with the most natural voice your browser offers. '
        'For a Bhagavad Gita verse it first plays a recording of the verse recited. The meaning is a recording too, made with a computer voice and served from audio.viveksarita.com, '
        'our own address for sound; where a meaning has no recording yet, your browser reads it instead. A voice kept on the device sends nothing anywhere. '
        'Where the most natural voice is an online one (the Google voices in Chrome, the Natural voices in Edge), the browser sends the words of the verse to that voice’s maker to be spoken; '
        'the verse is public text and says nothing about you. '
        '“Listen to the chapter” plays a chapter’s verses one after another in the same way. “Listen to the answer” reads an answer’s own words with a voice kept on your device only, '
        'because an answer comes from your own question: those words are never sent anywhere, and on a device with no such voice the button does not appear.</dd></div>'
        '<div><dt>Accounts and cookies</dt><dd>None. There is nothing to sign in to and no cookie is set.</dd></div>'
        '<div><dt>Visit counts</dt><dd>Cloudflare Web Analytics counts visits to each page, so we can see which pages help. Its small script comes '
        'from Cloudflare, the company that serves this site. Cloudflare says it sets no cookie, does not fingerprint you and does not track you '
        'across sites. Your browser sends it the page address (without anything after ? or #), the page that linked here, how long the page took '
        'to load and, as with any request, your browser and device type and the country your connection comes from.</dd></div>'
        '<div><dt>Fonts and pictures</dt><dd>Every file a page uses, its typefaces and pictures included, comes from this site. '
        'The visit counter above is the one thing a page asks another server for.</dd></div></dl>'), ident='keeps')
    nxt = C.where_next(site, depth, [
        ('about/', 'About', 'What this guide is'),
        ('', 'Ask', 'Say what weighs on you in your own words'),
        ('about/how-lines-are-checked/', 'How lines are checked', 'How far each line can be trusted')])
    return page(site, path=path, title='Privacy | Vivek Sarita',
                description=['What Vivek Sarita keeps: your search stays in your browser, a question you ask goes to the AI guide that writes the answer, and there are no accounts or cookies; visits are counted without either.',
                             'What the site keeps: search stays in your browser, a question goes to the AI guide, and there are no accounts or cookies.'],
                body=cover + body + nxt, styles=('cover', 'life'))


def search(site):
    """The search page. It holds nothing until a word is typed, so search engines are asked to leave it out."""
    path, depth = 'search/', 1
    cover = C.cover(site, depth, [(path, 'Search')], 'Search',
                    extra='<form class="search-form" id="search" role="search" novalidate><label for="search-q">A word, a Sanskrit word, a topic, or a reference such as Gita 2.47</label>'
                          '<div class="search-line"><input id="search-q" type="search" autocomplete="off" enterkeyhint="search" spellcheck="false">'
                          '<button class="btn" type="submit">Search</button></div></form>'
                          '<p class="search-status" id="search-status" role="status">Results appear as you type. Nothing you type leaves this page.</p>')
    body = ('<section class="band surface-page" aria-labelledby="results-title"><div class="wrap thread-in"><h2 class="vh" id="results-title">Results</h2>'
            '<div class="search-filters" id="search-filters" hidden><p><label for="search-text">Text (narrows the verses only)</label> <select id="search-text"><option value="">All texts</option>'
            + ''.join(f'<option value="{E(t["id"])}">{E(site.lib.nodes["t:" + t["id"]]["label"])}</option>' for t in texts.TEXTS) + '</select></p></div>'
            '<div id="search-results"><p class="prose">Try <a href="#q=anger">anger</a>, <a href="#q=क्रोध">क्रोध</a>, '
            '<a href="#q=Gita%202.47">Gita 2.47</a> or <a href="#q=Vidura%205.33.16">Vidura 5.33.16</a>. '
            'A reference may be typed as Gita 2.47, gita 2:47 or bg 2 47.</p></div>'
            '<noscript><p class="prose">Search needs JavaScript. Without it, find a line through Topics A to Z or a text’s chapters.</p></noscript>'
            '</div></section>')
    nxt = C.where_next(site, depth, [
        ('topics/', 'Topics A to Z', 'Browse every topic'),
        ('scriptures/', 'Scriptures', f'Browse the {texts.count_word()} texts'),
        ('', 'Ask', 'Say what weighs on you in your own words')])
    return page(site, path=path, title='Search Vivek Sarita | Vivek Sarita',
                description=f'Search {site.lib.meta["nodes"]["verse"]:,} verses by word, Sanskrit word, topic or reference, and jump straight to a verse such as Gita 2.47.',
                body=cover + body + nxt, styles=('cover', 'verse', 'search'), scripts=('search',), ask=False, search=False, listed=False)


MISSING_LINE = 'v:Gita 2.16'


def missing(site):
    """The page a host serves for an address that does not exist. The miss can be at any depth, so the
    build gives this page a site whose addresses all start at the top (`Site.absolute`)."""
    # The line the cover carries is the Gita on what is and what is not. It is named here, not chosen by a
    # rule, and the build stops if the library ever marks it unfit for guidance.
    line = site.lib.nodes[MISSING_LINE]
    find = ('<form class="cover-find" data-search role="search"><label for="find-q">Look for it: a word, a topic, or a reference such as Gita 2.47</label>'
            '<div class="search-line"><input id="find-q" type="search" placeholder="anger, or Gita 2.47" autocomplete="off" enterkeyhint="search" spellcheck="false">'
            '<button class="btn" type="submit">Search</button></div></form>')
    body = C.cover(site, 0, [('404', 'Not found')], 'This leaf is missing',
                   'Old manuscripts lose leaves to time. Nothing is tied to the thread at this address: it may have moved, or the link may be mistyped.',
                   verse=line, extra=find, cls='cover-missing')
    nxt = C.where_next(site, 0, [
        ('', 'Ask', 'Say what weighs on you in your own words'),
        ('search/', 'Search', 'Find a word or a verse number'),
        ('topics/', 'Topics A to Z', 'Browse every topic')])
    return page(site, path='', title='Page not found | Vivek Sarita', description='There is no page at this address. Ask a question, search, or browse the topics.',
                body=body + nxt, styles=('cover',), listed=False)
