"""Loads docs/graph.json and docs/areas.tsv into the shapes the pages use.

The graph is the only source of verse text: nothing here retypes or edits a line. Every list is sorted,
so two builds of the same inputs give the same bytes.
"""
import collections
import itertools
import json
import os
import re

from .tsv import BuildError, tsv_rows  # noqa: F401  (the other tools import BuildError from here)


# A dash used as punctuation, in any of its forms, including a spaced hyphen; the site's prose uses none. The Unicode
# hyphens (U+2010, U+2011) are caught too: a word joined by one looks right and fails every search, so they get their
# own message. The rest: figure dash, en and em dash, horizontal bar, minus sign, the small and full-width forms, and
# the two- and three-em dashes.
UNICODE_HYPHEN = re.compile(r'[\u2010\u2011]')
DASH = re.compile(r'[\u2010\u2011\u2012\u2013\u2014\u2015\u2212\uFE58\uFE63\uFF0D\u2E3A\u2E3B]|--| - ')


def plain_problem(text):
    """What keeps our own words from being plain speech, or ''. Every loader of our prose uses this one rule. Our
    words use plain English letters only: a name in another script or with marks (Śiva, कृष्ण) would slip past the
    name rule below, which reads ASCII letters, and none of our prose needs one (the Sanskrit is in the verses)."""
    if UNICODE_HYPHEN.search(text):
        return 'a Unicode hyphen; use an ASCII hyphen'
    if '\u00ad' in text:
        return 'a soft hyphen (U+00AD); remove it'
    if any(c.isalpha() and not c.isascii() for c in text):
        return 'only plain English letters in our words'
    if DASH.search(text) or '!' in text:
        return 'plain speech, with no dash and no exclamation mark'
    return ''


# The columns of docs/areas.tsv; build_layout.py reads the same file.
AREAS_COLUMNS = ['kind', 'id', 'area', 'name', 'blurb', 'topics']


# Our own words (the advice, the longer answer, the next steps) speak in the site's voice and name no text and
# no speaker: the lines quoted beside them carry the names.
NAMED = re.compile(r'(Krishna|Arjuna|Vidura|Chanakya|Uddhava|Gita|Ramayana|Vedas?|Upanishads?|Mahabharata)')

# The texts the library holds whole, every verse of the work as its README describes it: only against one of these
# can a check say a claim is "Not in the text" (docs/myth-checks.tsv). The Ramayana and Krishna Niti are selections,
# and Vidura Niti is whole only as Vidura Niti, never as the Mahabharata it sits in.
WHOLE_TEXTS = frozenset({'Gita', 'Uddhava', 'Vidura', 'Chanakya'})


def slug(text):
    """A URL segment from a label. Never shortened: two long labels must not collide."""
    s = re.sub(r'[^a-z0-9]+', '-', text.lower().replace("'", '')).strip('-')
    if not s:
        raise BuildError(f'empty slug for {text!r}')
    return s


# Source files the library keeps and the public site never shows. The site names no author (Rajesh Namase,
# 2026-11-17), so his own lines stay off it (Rajesh Namase, 2026-11-20: "Stay off"). tools/check_site.py
# holds the built site to the same rule.
OFF_SITE = frozenset({'sayings/rajesh-own-lines.md'})
# The owner's name and his own site's name, which nothing a visitor or a follower can see may carry: tools/check_site.py
# reads every file of the built site with it, and tools/make_social.py every caption, alt text, file name and address
# of a social post.
NO_AUTHOR = re.compile(r'rajesh|namase', re.I)


def on_site(node, shown):
    """Whether a graph node reaches this build: not from an off-site file, and, for a verse or a text, from a
    text this build shows (`shown`, the ids in texts.TEXTS). A text the registry marks unreleased is left out
    here, before any page, data file, sitemap entry or the answer pack is made, so the public build never
    links to it; build_site.py --preview brings it in."""
    if node.get('file') in OFF_SITE:
        return False
    if node['type'] == 'verse':
        return node['text'] in shown
    if node['type'] == 'text':
        return node['id'][2:] in shown
    return True


class Library:
    def __init__(self, root, drafts=False):
        self.root = root
        self.drafts = drafts   # a preview build: verse headlines still marked draft are shown too (build_site.py --preview)
        graph = json.load(open(os.path.join(root, 'docs', 'graph.json'), encoding='utf-8'))
        self.meta = graph['meta']
        # Every verse of every text, shown or not, for the checks of a file that may name a verse this build leaves out.
        self.all_verses = {n['id']: n for n in graph['nodes'] if n['type'] == 'verse'}
        # The site names no author, so the owner's own lines never reach it: their nodes and every edge that
        # touches one are left out here, before any page, data file or the answer pack is made.
        # A text this build does not show (unreleased, outside a preview build) goes the same way, verses and all.
        from . import texts
        self.shown = {t['id'] for t in texts.TEXTS}
        self.all_texts = {t['id'] for t in texts.ALL}
        self.nodes = {n['id']: n for n in graph['nodes'] if on_site(n, self.shown)}
        # Verses of a text this build does not show, by id: our wording that rests on one is held back with it.
        self.held_verses = {n['id']: n['text'] for n in graph['nodes'] if n['type'] == 'verse' and n['id'] not in self.nodes}
        # The counts the pages print (verses, texts) leave out a text this build does not show. Off-site sayings stay
        # in the graph's own count, as before.
        held = collections.Counter(n['type'] for n in graph['nodes']
                                   if n['type'] in ('verse', 'text') and n.get('file') not in OFF_SITE and n['id'] not in self.nodes)
        if held:
            self.meta = {**self.meta, 'nodes': {k: v - held.get(k, 0) for k, v in self.meta['nodes'].items()}}
        self.edges = [e for e in graph['edges'] if e['s'] in self.nodes and e['t'] in self.nodes]
        for n in self.nodes.values():   # a ladder or a dialogue is curated whole: it cannot lose a step
            lost = [st['v'] for st in n.get('steps', []) if st['v'] not in self.nodes]
            if lost:
                raise BuildError(f'{n["id"]} steps into a text this build does not show ({lost[0]}): release that text first')
        self._out = collections.defaultdict(list)
        self._in = collections.defaultdict(list)
        for e in self.edges:
            self._out[(e['s'], e['type'])].append(e['t'])
            self._in[(e['t'], e['type'])].append(e['s'])
        self.topics = sorted((n for n in self.nodes.values() if n['type'] == 'concept'), key=lambda n: n['id'])
        self.themes = {n['id']: n for n in self.nodes.values() if n['type'] == 'theme'}
        # Verses in reading order, by file and by text, built once.
        self.verses = sorted((n for n in self.nodes.values() if n['type'] == 'verse'), key=lambda v: (v['file'], v['line']))
        self.by_file = collections.defaultdict(list)
        for v in self.verses:
            self.by_file[v['file']].append(v)
        self._load_areas()
        self._load_area_openings()
        self._load_area_guide()
        self._name_situations()
        self._load_counsel()
        self._load_explain()
        self._load_examples()
        self._load_next()
        self._load_glossary()
        self._load_myth_checks()
        self._load_headlines()
        self._count_topics()
        self._load_topic_intros()
        self._load_theme_openings()
        self._curate()

    # ------------------------------------------------------------ graph access

    def out(self, node_id, edge_type):
        return self._out.get((node_id, edge_type), [])

    def into(self, node_id, edge_type):
        return self._in.get((node_id, edge_type), [])

    def of_type(self, node_type):
        return sorted((n for n in self.nodes.values() if n['type'] == node_type), key=lambda n: n['id'])

    # ------------------------------------------------------------ areas

    def _load_areas(self):
        path = os.path.join(self.root, 'docs', 'areas.tsv')
        rows = tsv_rows(path, AREAS_COLUMNS)
        self.areas, self.theme_area, self.topic_area, self.theme_name = [], {}, {}, {}
        by_id = {}
        for n, cells in rows:
            kind, rid, area, name, blurb, topics = (c.strip() for c in cells)
            if kind == 'area':
                if rid in by_id:
                    raise BuildError(f'areas.tsv: area {rid} listed twice')
                a = {'id': rid, 'name': name, 'blurb': blurb, 'slug': slug(name), 'themes': [], 'topics': []}
                for t in filter(None, (x.strip() for x in topics.split(','))):
                    kid = f'k:{t}'
                    if kid not in self.nodes:
                        raise BuildError(f'areas.tsv: unknown topic {t} under {rid}')
                    if kid in self.topic_area:
                        raise BuildError(f'areas.tsv: topic {t} is under two areas')
                    self.topic_area[kid] = rid
                    a['topics'].append(kid)
                by_id[rid] = a
                self.areas.append(a)
            elif kind == 'theme':
                tid = f'th:{rid}'
                if tid not in self.themes:
                    raise BuildError(f'areas.tsv: unknown theme {rid}')
                if tid in self.theme_area:
                    raise BuildError(f'areas.tsv: theme {rid} is under two areas')
                if area not in by_id:
                    raise BuildError(f'areas.tsv: theme {rid} names area {area!r} before it is defined')
                self.theme_area[tid] = area
                self.theme_name[tid] = name or self.themes[tid]['label']
                by_id[area]['themes'].append(tid)
            else:
                raise BuildError(f'areas.tsv line {n}: unknown kind {kind!r}')
        missing = sorted(set(self.themes) - set(self.theme_area))
        if missing:
            raise BuildError(f'areas.tsv: themes under no area: {missing}')
        missing = sorted({t['id'] for t in self.topics} - set(self.topic_area))
        if missing:
            raise BuildError(f'areas.tsv: topics under no area: {missing}')
        self.area_by_id = by_id

    def _load_area_openings(self):
        """docs/area-openings.tsv, read by read_area_openings (below the class), which check_site.py also runs on
        temporary copies to prove each refusal."""
        from . import texts
        found = read_area_openings(os.path.join(self.root, 'docs', 'area-openings.tsv'), self.area_by_id, self.nodes,
                                   texts.RECORDS)
        for a in self.areas:
            a['opening'] = found.get(a['id'], {'title': '', 'books': []})

    def _load_area_guide(self):
        """docs/area-guide.tsv, read by read_area_guide (below the class), which check_site.py also runs on temporary
        copies to prove each refusal. An area's explanation sits in its opening band, so it needs the opening's title."""
        from . import texts
        found = read_area_guide(os.path.join(self.root, 'docs', 'area-guide.tsv'), self.area_by_id, self.nodes, texts.RECORDS,
                                self.topic_area, lambda vid: self.out(vid, 'teaches'))
        for a in self.areas:
            a['guide'] = found.get(a['id'], {'about': None, 'ideas': [], 'questions': []})
            if a['guide']['about'] and not a['opening']['title']:
                raise BuildError(f'area-guide.tsv: {a["id"]} has an explanation but no title row in area-openings.tsv to head it')

    def _name_situations(self):
        """docs/situation-names.tsv gives some situations a plainer name for the site. The node's `label`
        becomes that name; `map_label` keeps MAP.md's own words, which the Ask engine still matches on,
        and `note` is the caution the label carried in brackets."""
        path = os.path.join(self.root, 'docs', 'situation-names.tsv')
        rows = tsv_rows(path, ['id', 'map_label', 'name', 'note'])
        for n in self.nodes.values():
            if n['type'] in ('situation', 'feeling'):
                n['map_label'], n['note'] = n['label'], ''
        seen = set()
        for _, cells in rows:
            sid, map_label, name, note = (c.strip() for c in cells)
            node = self.nodes.get(sid)
            if node is None or node['type'] not in ('situation', 'feeling'):
                raise BuildError(f'situation-names.tsv: unknown situation or starting point {sid}')
            if sid in seen:
                raise BuildError(f'situation-names.tsv: {sid} listed twice')
            if node['map_label'] != map_label:
                raise BuildError(f'situation-names.tsv: {sid} is now {node["map_label"]!r} in MAP.md; look at its row again')
            if not name:
                raise BuildError(f'situation-names.tsv: {sid} has no name')
            seen.add(sid)
            node['label'], node['note'] = name, note

    def _load_glossary(self):
        """docs/glossary.tsv: the names and Sanskrit words the English meanings keep (Partha, dharma), each
        with a few plain words. `gloss(v)` gives the ones a verse's meaning uses, names first, in file order."""
        path = os.path.join(self.root, 'docs', 'glossary.tsv')
        rows = tsv_rows(path, ['kind', 'words', 'texts', 'gloss'])
        text_ids = {v['text'] for v in self.verses}
        known = text_ids | self.all_texts   # a row may name a text this build does not show
        self.glossary, seen = [], set()
        for n, cells in rows:
            kind, words, scope, gloss = (c.strip() for c in cells)
            words = [w for w in words.split('|') if w]
            scope = frozenset(t for t in scope.split('|') if t)
            if kind not in ('name', 'word') or not words or not gloss:
                raise BuildError(f'glossary.tsv line {n}: needs a kind (name or word), a word and a gloss')
            if scope - known:
                raise BuildError(f'glossary.tsv line {n}: unknown text {sorted(scope - known)}')
            if len(gloss) > 90 or gloss.endswith('.'):
                raise BuildError(f'glossary.tsv line {n}: a gloss is a few words (90 characters at most) with no full stop')
            if (words[0], scope) in seen:
                raise BuildError(f'glossary.tsv line {n}: {words[0]} listed twice for the same texts')
            seen.add((words[0], scope))
            self.glossary.append({'kind': kind, 'word': words[0], 'texts': scope, 'gloss': gloss,
                                  're': re.compile(r'\b(?:' + '|'.join(re.escape(w) for w in words) + r')s?\b')})
        used = set()
        for v in self.verses:
            hits = [i for i, g in enumerate(self.glossary)
                    if (not g['texts'] or v['text'] in g['texts']) and g['re'].search(v['en'])]
            scoped = {self.glossary[i]['word'] for i in hits if self.glossary[i]['texts']}   # a scoped row beats the general one
            v['gloss'] = [i for i in hits if self.glossary[i]['texts'] or self.glossary[i]['word'] not in scoped]
            used.update(v['gloss'])
        idle = [g['word'] for i, g in enumerate(self.glossary) if i not in used and not (g['texts'] and g['texts'] <= set(known) - text_ids)]
        if idle:
            raise BuildError(f'glossary.tsv: no meaning uses {idle}; remove the row or fix its spelling')

    HEADLINE_TEXTS = ('Gita',)   # texts that must carry a headline on every verse; more join after the Gita is approved
    HEADLINE_WORDS = (3, 9)
    HEADLINE_CHARS = re.compile(r'[A-Za-z0-9 ,;:-]+')   # a hyphen only inside a word (plain_problem refuses a dash)

    def _load_headlines(self):
        """docs/headlines.tsv: a one-line topic for a verse (Rajesh Namase, 2026-12-02), so a chapter can be skimmed,
        written from our own English meaning. A text that has one headline needs one on every verse, and the texts in
        HEADLINE_TEXTS need them all. A headline is 3 to 9 words in sentence case: a capital opens it, and any later
        capital must stand capitalized in the verse's own meaning (a name, the Self); no full stop, no quotation mark,
        no apostrophe, plain speech. A row marked draft reaches a preview build only; approved rows reach every build."""
        path = os.path.join(self.root, 'docs', 'headlines.tsv')
        rows = tsv_rows(path, ['id', 'headline', 'status'])
        self.headlines = {}
        for n, cells in rows:
            vid, text, status = cells
            where = f'headlines.tsv line {n}'
            v = self.all_verses.get(vid)
            if v is None:
                raise BuildError(f'{where}: unknown verse {vid!r}')
            if vid in self.headlines:
                raise BuildError(f'{where}: {vid} listed twice')
            if status not in ('draft', 'approved'):
                raise BuildError(f'{where}: status is draft or approved, not {status!r}')
            if text != text.strip() or '  ' in text:
                raise BuildError(f'{where}: stray spaces in the headline')
            words = text.split(' ')
            if not self.HEADLINE_WORDS[0] <= len(words) <= self.HEADLINE_WORDS[1]:
                raise BuildError(f'{where}: {len(words)} words; a headline has {self.HEADLINE_WORDS[0]} to {self.HEADLINE_WORDS[1]}')
            problem = plain_problem(text)
            if problem:
                raise BuildError(f'{where}: {problem}')
            if not self.HEADLINE_CHARS.fullmatch(text) or text.endswith((',', ';', ':', '-')) or re.search(r'(^|\s)-|-(\s|$)', text):
                raise BuildError(f'{where}: letters, digits, spaces, hyphens inside words and inner commas, colons or semicolons '
                                 'only (no full stop, quotation mark, apostrophe or question mark)')
            if not text[0].isupper():
                raise BuildError(f'{where}: a headline opens with a capital')
            # The two speakers are always named Krishna and Arjuna, even where the meaning calls them by an epithet
            # (Rajesh Namase, 2026-12-02, design review item 28).
            meaning_words = set(re.findall(r'[A-Za-z]+', v['en'])) | {'Krishna', 'Arjuna'}
            stray = [w for w in re.findall(r'[A-Za-z]+', text)[1:] if w[0].isupper() and w not in meaning_words]
            if stray:
                raise BuildError(f'{where}: {stray[0]!r} is capitalized, and the meaning does not write it so (sentence case)')
            self.headlines[vid] = (text, status)
        by_text = collections.defaultdict(list)
        for vid, v in self.all_verses.items():
            by_text[v['text']].append(vid)
        started = {self.all_verses[vid]['text'] for vid in self.headlines} | set(self.HEADLINE_TEXTS)
        for t in sorted(started):
            missing = sorted(vid for vid in by_text[t] if vid not in self.headlines)
            if missing:
                raise BuildError(f'headlines.tsv: {len(missing)} verse(s) of {t} have no headline, for example {missing[0]}; '
                                 'a text with headlines needs one on every verse')
        for v in self.verses:
            text, status = self.headlines.get(v['id'], (None, None))
            v['headline'] = text if status == 'approved' or (status == 'draft' and self.drafts) else None

    def _load_counsel(self):
        """docs/counsel.tsv: what the lines of a situation or a topic advise, in plain words. One that has
        a row opens with it wherever it answers someone; one without a row shows its lines as before."""
        path = os.path.join(self.root, 'docs', 'counsel.tsv')
        rows = tsv_rows(path, ['id', 'counsel'])
        for n in self.nodes.values():
            if n['type'] in ('situation', 'concept'):
                n['counsel'] = ''
        for _, cells in rows:
            sid, text = (c.strip() for c in cells)
            node = self.nodes.get(sid)
            if node is None or node['type'] not in ('situation', 'concept'):
                raise BuildError(f'counsel.tsv: unknown situation or topic {sid}')
            if node['counsel']:
                raise BuildError(f'counsel.tsv: {sid} listed twice')
            if not 100 <= len(text) <= 450 or not text.endswith(('.', '?')):
                raise BuildError(f'counsel.tsv: {sid}: counsel is two to four full sentences (100 to 450 characters)')
            problem = plain_problem(text)
            if problem:
                raise BuildError(f'counsel.tsv: {sid}: {problem}')
            # The advice speaks to the reader in the site's own voice; the verse under it carries the name.
            named = re.search(r'(Krishna|Arjuna|Vidura|Chanakya|Uddhava|Gita|Ramayana|Vedas?|Upanishads?|Mahabharata)', text)
            if named:
                raise BuildError(f'counsel.tsv: {sid}: counsel names {named.group(0)}; it names no text and no speaker')
            if node['type'] == 'situation':
                backed = self.guidance(sid, 'best') or self.guidance(sid, 'also')
            else:
                backed = any(self.nodes[v].get('guide_ok') for v in self.into(sid, 'teaches'))
            if not backed:
                raise BuildError(f'counsel.tsv: {sid} has no line fit for guidance to stand behind its counsel')
            # The last sentence is the one thing to do; the site sets it apart as "A step to take".
            sentences = re.split(r'(?<=[.?])\s+', text)
            if len(sentences) < 3:
                raise BuildError(f'counsel.tsv: {sid}: counsel needs the situation, a way to see it, and a last sentence that is the step to take')
            node['counsel'] = text
            node['counsel_parts'] = (' '.join(sentences[:-1]), sentences[-1])

    def _load_explain(self):
        """docs/explain.tsv: the longer answer to what a person in this situation is asking (how does this
        work, why is it so), in a paragraph or two. An answer sets it between the first line quoted and the
        rest. It keeps the advice's rules: it speaks to the reader and names no text and no speaker."""
        path = os.path.join(self.root, 'docs', 'explain.tsv')
        rows = tsv_rows(path, ['id', 'explain'])
        for n in self.nodes.values():
            if n['type'] in ('situation', 'concept'):
                n['explain'] = []
        for _, cells in rows:
            sid, text = (c.strip() for c in cells)
            node = self.nodes.get(sid)
            if node is None or node['type'] not in ('situation', 'concept'):
                raise BuildError(f'explain.tsv: unknown situation or topic {sid}')
            if node['explain']:
                raise BuildError(f'explain.tsv: {sid} listed twice')
            if not node['counsel']:
                raise BuildError(f'explain.tsv: {sid} has an explanation and no advice in counsel.tsv to open the answer')
            paras = [p.strip() for p in text.split(' ¶ ')]
            if not 300 <= len(text) <= 1100 or len(paras) > 3 or not all(p.endswith(('.', '?')) for p in paras):
                raise BuildError(f'explain.tsv: {sid}: an explanation is one to three paragraphs of full sentences (300 to 1,100 characters)')
            problem = plain_problem(text)
            if problem:
                raise BuildError(f'explain.tsv: {sid}: {problem}')
            named = NAMED.search(text)
            if named:
                raise BuildError(f'explain.tsv: {sid}: names {named.group(0)}; the lines quoted beside it carry the names')
            node['explain'] = paras

    EXAMPLE_SIZE = (200, 650)   # characters: a short scene, read in a breath

    def _load_examples(self):
        """docs/examples.tsv: one short imagined scene per situation, set under the longer answer on a theme page with
        the heading "For example" (Rajesh Namase, 2026-12-12, issue #156 item F: "will be helpful to the readers to
        understand"). Always marked as imagined, it names no one and no text, and only shows the situation and the step
        its own lines advise. A row marked draft reaches a preview build only; approved rows reach every build."""
        from . import texts
        path = os.path.join(self.root, 'docs', 'examples.tsv')
        for n in self.nodes.values():
            if n['type'] == 'situation':
                n['example'] = ''
        if not os.path.exists(path):
            return
        seen = set()
        for line, cells in tsv_rows(path, ['id', 'status', 'example']):
            sid, status, text = (c.strip() for c in cells)
            where = f'examples.tsv line {line} ({sid or "no id"})'
            node = self.nodes.get(sid)
            if node is None or node['type'] != 'situation':
                raise BuildError(f'{where}: unknown situation')
            if sid in seen:
                raise BuildError(f'{where}: listed twice')
            seen.add(sid)
            if status not in ('draft', 'approved'):
                raise BuildError(f'{where}: status is draft or approved, not {status!r}')
            if not node['counsel']:
                raise BuildError(f'{where}: an example illustrates the advice, and this situation has none in counsel.tsv')
            lo, hi = self.EXAMPLE_SIZE
            if not lo <= len(text) <= hi or not text.endswith(('.', '?')):
                raise BuildError(f'{where}: an example is a few full sentences ({lo} to {hi} characters)')
            problem = plain_problem(text)
            if problem:
                raise BuildError(f'{where}: {problem}')
            named = NAMED.search(text)
            if named:
                raise BuildError(f'{where}: names {named.group(0)}; an example names no text and no speaker')
            if status == 'approved' or texts.PREVIEW[0]:
                node['example'] = text

    NEXT_MAX = 220   # characters in one step: a step is read at a glance

    def _load_next(self):
        """docs/next.tsv: the two steps that follow the one an item's advice ends on (Rajesh Namase, 2026-11-20:
        an answer should tell the person the next course of action). With the advice's last sentence they make a
        course of three: today, this week, and if it keeps coming back. Each is one sentence a person can act on,
        in the advice's voice. An item without a row keeps its one step."""
        path = os.path.join(self.root, 'docs', 'next.tsv')
        rows = tsv_rows(path, ['id', 'next'])   # with the file's own line numbers, for the errors
        for n in self.nodes.values():
            if n['type'] in ('situation', 'concept'):
                n['next'] = []
        for line, cells in rows:
            sid, text = (c.strip() for c in cells)
            where = f'next.tsv line {line} ({sid or "no id"})'
            node = self.nodes.get(sid)
            if node is None or node['type'] not in ('situation', 'concept'):
                raise BuildError(f'{where}: unknown situation or topic')
            if node['next']:
                raise BuildError(f'{where}: listed twice')
            if not node['counsel']:
                raise BuildError(f'{where}: has next steps and no advice in counsel.tsv, so there is no first step for them to follow')
            parts = [p.strip() for p in text.split(' ¶ ')]
            if len(parts) != 2:
                raise BuildError(f'{where}: needs exactly two steps joined by " ¶ " (this week, then if it keeps coming back); found {len(parts)}')
            for label, p in zip(('this week', 'if it keeps coming back'), parts):
                if not 20 <= len(p) <= self.NEXT_MAX:
                    raise BuildError(f'{where}: the "{label}" step is {len(p)} characters; a step is 20 to {self.NEXT_MAX}')
                if not p.endswith(('.', '?')) or len(re.split(r'(?<=[.?])\s+', p)) != 1:
                    raise BuildError(f'{where}: the "{label}" step is one full sentence, ending in a full stop')
                problem = plain_problem(p)
                if problem:
                    raise BuildError(f'{where}: the "{label}" step: {problem}')
                named = NAMED.search(p)
                if named:
                    raise BuildError(f'{where}: the "{label}" step names {named.group(0)}; it names no text and no speaker')
            node['next'] = parts

    # ------------------------------------------------------------ common claims, checked

    MYTH_COLUMNS = ['id', 'claim', 'verdict', 'text', 'check', 'verses', 'status']
    MYTH_VERDICTS = ('Not in the text', 'In the text, but different', 'In the text')

    def _load_myth_checks(self):
        """docs/myth-checks.tsv: popular claims about a text the library holds, each with a short check in our own
        words and the verses it cites (the home page's "Common claims, checked"). Every row is checked in every
        build, draft or approved, so a bad draft fails the public build too; pages_home shows the approved ones, or
        all of them in a preview build. An absence can only be shown from a whole text (WHOLE_TEXTS)."""
        path = os.path.join(self.root, 'docs', 'myth-checks.tsv')
        self.myth_checks = []
        seen = set()
        for line, cells in tsv_rows(path, self.MYTH_COLUMNS):
            row = dict(zip(self.MYTH_COLUMNS, (c.strip() for c in cells)))
            where = f'myth-checks.tsv line {line} ({row["id"] or "no id"})'
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', row['id']):
                raise BuildError(f'{where}: the id is lower-case words joined by hyphens')
            if row['id'] in seen:
                raise BuildError(f'{where}: listed twice')
            seen.add(row['id'])
            if row['verdict'] not in self.MYTH_VERDICTS:
                raise BuildError(f'{where}: the verdict is one of: {"; ".join(self.MYTH_VERDICTS)}')
            if row['status'] not in ('draft', 'approved'):
                raise BuildError(f'{where}: the status is draft or approved')
            if row['text'] not in self.all_texts:
                raise BuildError(f'{where}: unknown text {row["text"]!r}')
            if row['verdict'] == 'Not in the text' and row['text'] not in WHOLE_TEXTS:
                raise BuildError(f'{where}: the library holds only a selection of {row["text"]}, so a check cannot say a claim is not in it')
            if not 20 <= len(row['claim']) <= 160:
                raise BuildError(f'{where}: a claim is 20 to 160 characters, as people say it')
            sentences = re.split(r'(?<=[.?])\s+(?=[A-Z0-9])', row['check'])
            if not 2 <= len(sentences) <= 4 or not 120 <= len(row['check']) <= 640 or not row['check'].endswith(('.', '?')):
                raise BuildError(f'{where}: a check is two to four full sentences (120 to 640 characters)')
            for label in ('claim', 'check'):
                problem = plain_problem(row[label])
                if problem:
                    raise BuildError(f'{where}: the {label}: {problem}')
            refs = [r.strip() for r in row['verses'].split(';') if r.strip()]
            if not refs or len(set(refs)) != len(refs):
                raise BuildError(f'{where}: cite at least one verse, each once, joined by "; "')
            for ref in refs:
                v = self.nodes.get('v:' + ref)
                if v is None or v['type'] != 'verse':
                    raise BuildError(f'{where}: cites {ref}, which is not a verse of the library')
                if v['text'] != row['text']:
                    raise BuildError(f'{where}: cites {ref}, which is not a verse of {row["text"]}, the text the claim is checked against')
                if not v.get('guide_ok') or v.get('flag'):
                    raise BuildError(f'{where}: cites {ref}, which is not fit for guidance or carries a caution label')
            row['verses'] = ['v:' + r for r in refs]
            self.myth_checks.append(row)

    # ------------------------------------------------------------ topics

    def _load_topic_intros(self):
        """docs/topic-intros.tsv, read by read_topic_intros (below the class), which check_site.py also runs on temporary
        copies to prove each refusal. `topic_intro` holds the rows this build shows: the approved ones, and the drafts
        too in a preview build only, so no wording reaches the public site before it is approved."""
        from . import texts
        prose = [i['text'] for a in self.areas for i in a['guide']['ideas']] + [a['guide']['about']['text'] for a in self.areas if a['guide']['about']]
        prose += [q['text'] for a in self.areas for q in a['guide']['questions']]
        prose += [n.get('counsel') or '' for n in self.nodes.values()] + [' '.join(n.get('explain') or []) for n in self.nodes.values()]
        self.topic_intro = read_topic_intros(os.path.join(self.root, 'docs', 'topic-intros.tsv'), self.nodes, texts.RECORDS,
                                             self.topic_guide_lines, self.held_verses, prose, preview=texts.PREVIEW[0])

    def _load_theme_openings(self):
        """docs/theme-openings.tsv, read by read_theme_openings (below the class): a theme page's opening paragraph,
        where the books agree and where they part (Rajesh Namase, 2026-12-11, issue #156 item D). `theme_opening` holds
        the rows this build shows: the approved ones, and the drafts too in a preview build only."""
        from . import texts, urls
        prose = [i['text'] for a in self.areas for i in a['guide']['ideas']] + [a['guide']['about']['text'] for a in self.areas if a['guide']['about']]
        prose += [q['text'] for a in self.areas for q in a['guide']['questions']]
        prose += [n.get('counsel') or '' for n in self.nodes.values()] + [' '.join(n.get('explain') or []) for n in self.nodes.values()]
        prose += [i['text'] for i in self.topic_intro.values()]
        by_path = {urls.theme(self, t)[len('life/'):].strip('/'): t for t in self.theme_name}
        self.theme_opening = read_theme_openings(os.path.join(self.root, 'docs', 'theme-openings.tsv'), self.nodes, texts.RECORDS,
                                                 by_path, self.theme_lines, self.held_verses, prose, preview=texts.PREVIEW[0])

    def theme_lines(self, theme_id):
        """The lines a theme page quotes: the best and other lines of each of its situations, fit for guidance."""
        out = []
        for sid in self.out(theme_id, 'has'):
            for v in self.guidance(sid, 'best') + self.guidance(sid, 'also'):
                if v not in out:
                    out.append(v)
        return out

    def topic_guide_lines(self, topic_id):
        """The lines fit for guidance that teach a topic, as its page lists them."""
        return [self.nodes[v] for v in self.into(topic_id, 'teaches') if self.nodes[v].get('guide_ok')]

    def _count_topics(self):
        """Lines per topic and pairs of topics that share a line. Only lines fit for guidance count."""
        self.topic_lines = collections.Counter()
        by_verse = collections.defaultdict(set)
        for e in self.edges:
            if e['type'] == 'teaches' and self.nodes[e['s']].get('guide_ok'):
                self.topic_lines[e['t']] += 1
                by_verse[e['s']].add(e['t'])
        self.topic_pairs = collections.Counter()
        for topics in by_verse.values():
            for a, b in itertools.combinations(sorted(topics), 2):
                self.topic_pairs[(a, b)] += 1

    def _curate(self):
        """Curated lines: the ones MAP.md gives as the best or a further line for a situation, and are
        fit for guidance. `curated[verse id]` lists the situations, best first."""
        self.curated = {}
        for kind in ('best', 'also'):
            for e in self.edges:
                if e['type'] == kind and self.nodes[e['t']].get('guide_ok'):
                    sits = self.curated.setdefault(e['t'], [])
                    if e['s'] not in sits:
                        sits.append(e['s'])

    def guidance(self, situation_id, kind):
        """A situation's lines of one kind ('best' or 'also') that may be shown as guidance."""
        return [self.nodes[v] for v in self.out(situation_id, kind) if self.nodes[v].get('guide_ok')]

    def topic_slug(self, topic_id):
        return slug(self.nodes[topic_id]['label'])

    def verse_topics(self, verse_id):
        return sorted(self.out(verse_id, 'teaches'), key=lambda k: (-self.topic_lines[k], k))

    def verse_situations(self, verse_id):
        """Situations this line answers: as the best line first, then as a further line."""
        best = sorted(self.into(verse_id, 'best'))
        also = sorted(s for s in self.into(verse_id, 'also') if s not in best)
        return best + also


# A person's name in a heading the site writes itself (an opening's label): the owner, never named on the site, and
# the speakers and authors of the texts. A registry name that holds one (Chanakya Niti, Vidura Niti) is a book's title
# and stays allowed.
PERSON = re.compile(r'\b(rajesh|namase|krishna|arjuna|vidura|chanakya|uddhava|vasistha|vasishtha|valmiki|vyasa|narada|'
                    r'sanatkumara|rama|sita|ramdas|samarth|kautilya|yama|nachiketas?|yajnavalkya|dhritarashtra|bhishma|hanuman|'
                    r'buddha|confucius|seneca|epictetus|marcus|aurelius|socrates|plato|aristotle|laozi|mencius|heraclitus|diogenes|'
                    r'tukaram|dnyaneshwar|kabir|rahim|tiruvalluvar|duryodhana|yudhishthira|bhima|bhimasena|karna|drona|kunti|'
                    r'draupadi|partha|dhananjaya|sanjaya|shakuni|vibhishana|ravana|lakshmana|sugriva|angada|jambavan|maricha|'
                    r'raghava|akrura|janaka|prahlada|brihaspati|pingala|indra|shiva|vishnu|brahma(?!-))\b', re.I)   # brahma-nirvana, a state, passes
# Beside the list, a closed rule: any other capitalized word in our hub prose must be a word of a book's title or one
# of a few fixed words, or, at the start of a sentence, a word the library already uses in lower case. So a name no
# list holds ("Gargi") is refused wherever it stands, as a speaker or not. book_words() adds the words of the texts'
# registry names and of the Upanishads the library holds; these are the ones no registry name carries.
FIXED_BOOK_WORDS = frozenset({'Aitareya', 'Atharvaveda', 'Bhagavata', 'Brahmana', 'Gitas', 'Kanda', 'Katha', 'Mahabharata',
                              'Mandukya', 'Parva', 'Purana', 'Rigveda', 'Samaveda', 'Upanishad', 'Upanishads', 'Veda', 'Vedas',
                              'Yajurveda',
                              'Brahman', 'Lord', 'I'})   # the absolute and the Lord as the books name them, and the pronoun
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def book_words(records):
    """FIXED_BOOK_WORDS, the capitalized words of each text's registry names, and the name of every Upanishad a text's
    folder holds (its "## <Name> Upanishad" headings), less any word on the PERSON list (Vidura, Krishna)."""
    words = set(FIXED_BOOK_WORDS)
    for r in records:
        for key in ('name', 'short', 'nav', 'in_sentence'):
            words.update(re.findall(r'[A-Z][a-z]+', r.get(key) or ''))
        folder = os.path.join(REPO, r.get('folder') or '')
        if r.get('folder') and os.path.isdir(folder):
            for name in sorted(os.listdir(folder)):
                if name.endswith('.md'):
                    with open(os.path.join(folder, name), encoding='utf-8') as f:
                        words.update(re.findall(r'^## ([A-Z][a-z]+) Upanishad\b', f.read(), re.M))
    return frozenset(w for w in words if not PERSON.fullmatch(w))
SENTENCE_START = re.compile(r'(?:^|[.?!:]["\u201d\u2019)]?\s+)["\u201c\u2018(]?$')


def library_words(nodes, *own):
    """Words the library uses in lower case: in the verse meanings, the situation labels and the glosses, as written
    there (a capitalized name stays out), every word of the topic names and ids (the site's own vocabulary), and the
    lower-case words of the file being read (`own`, its texts)."""
    words = set()
    for n in nodes.values():
        if n['type'] == 'concept':
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", n.get('label', '')))
            words.add(n['id'].split(':', 1)[1])
        for k in ('en', 'label', 'map_label', 'gloss', 'meaning'):
            if isinstance(n.get(k), str):
                words.update(re.findall(r"\b[a-z][a-z]*", n[k]))
    for text in own:
        words.update(re.findall(r"\b[a-z][a-z]*", text))
    return words


def name_problem(text, titles, words, books):
    """Why `text` may name a person, or ''. A book's title (Vidura Niti, Krishna Niti) is read as "the book" first, so
    the title passes and the same name alone does not. Then: a name on the list anywhere (any case) is refused; a
    capitalized word mid-sentence must be one of `books` (book_words); one that starts a sentence must be one of those
    or a word of `words` (library_words)."""
    bare = text
    for t in titles:
        bare = bare.replace(t, 'the book')
    hit = PERSON.search(bare)
    if hit:
        return f'names a person ({hit.group(0)}); say "the book" or name the book'
    for m in re.finditer(r"[A-Za-z]+(?:'[A-Za-z]+)?", bare):
        word = re.sub(r"'s$", '', m.group(0))
        if not word[:1].isupper() or word in books:
            continue
        if SENTENCE_START.search(bare[:m.start()]) and _known(word.lower(), words):
            continue
        return f"'{word}' looks like a name; guide rows name no person"
    return ''


def _known(word, words):
    """A word of the library, or a plain inflection of one (preparing from prepare, judged from judge)."""
    if word in words:
        return True
    for end, back in (('ing', ''), ('ing', 'e'), ('ed', ''), ('ed', 'e'), ('es', ''), ('s', ''), ('ly', '')):
        if word.endswith(end) and len(word) > len(end) + 2 and word[:-len(end)] + back in words:
            return True
    return False


def _titles(records):
    return sorted({n for r in records for n in (r['name'], r['name'].removesuffix(' selection'))}, key=len, reverse=True)


def read_area_openings(path, area_by_id, nodes, records):
    """docs/area-openings.tsv: what an area's aim means in each book, in our own plain words, each paragraph resting
    on one verse that the page renders from its own data. Returns {area id: {'title', 'books'}}; an area with no rows
    is left out and opens as before. Columns: area (an id from docs/areas.tsv), book (a text id from docs/texts.json),
    label (optional; the heading over the paragraph, else the text's registry name), verse (a reference as the site
    writes it), text. One title row per area has an empty book, label and verse. Raises BuildError on any bad row,
    naming its line in the file."""
    out = {}
    if not os.path.exists(path):
        return out
    rows = tsv_rows(path, ['area', 'book', 'label', 'verse', 'text'])
    names = {r['id']: r['name'] for r in records}
    titles, books = _titles(records), book_words(records)
    words = library_words(nodes, *(c for _, cells in rows for c in cells[2:]))

    def plain(where, text):
        problem = plain_problem(text) or name_problem(text, titles, words, books)
        if problem:
            raise BuildError(f'{where}: {problem}')

    def one(cells):
        area, book, label, ref, text = (c.strip() for c in cells)
        if area not in area_by_id:
            raise BuildError(f'unknown area {area!r}')
        o = out.setdefault(area, {'title': '', 'books': []})
        if not book and not ref and not label:   # the area's title row
            if o['title']:
                raise BuildError(f'{area} has two title rows')
            if not 10 <= len(text) <= 80:
                raise BuildError(f'{area}: a title of 10 to 80 characters')
            plain(f'{area} title', text)
            o['title'] = text
            return
        if not book or not ref:
            raise BuildError(f'{area}: a book row needs both a book and a verse ({book!r}, {ref!r})')
        if book not in names:
            raise BuildError(f'{area}: unknown book {book!r}; use a text id from docs/texts.json')
        if any(b['book'] == book for b in o['books']):
            raise BuildError(f'{area}: {book} has two rows')
        if label:
            if not 3 <= len(label) <= 40:
                raise BuildError(f'{area}, {book}: a label of 3 to 40 characters')
            plain(f'{area}, {book} label', label)
        v = nodes.get(f'v:{ref}')
        if v is None or v['type'] != 'verse':
            raise BuildError(f'{area}, {book}: unknown verse {ref!r}')
        if v['text'] != book:
            raise BuildError(f'{area}, {book}: {ref} is a verse of {v["text"]}, not of {book}')
        # A paragraph on what a book teaches rests only on a line fit for guidance that carries no caution label.
        if not v.get('guide_ok') or v.get('flag') or v['status'] not in ('witness-checked', 'print-checked'):
            raise BuildError(f'{area}, {book}: {ref} is not a checked line fit for guidance')
        if not 150 <= len(text) <= 600 or not text.endswith('.'):
            raise BuildError(f'{area}, {book}: a paragraph of two to four full sentences (150 to 600 characters)')
        plain(f'{area}, {book}', text)
        o['books'].append({'book': book, 'name': label or names[book], 'verse': v['id'], 'text': text})

    for line, cells in rows:
        try:
            one(cells)
        except BuildError as e:
            raise BuildError(f'area-openings.tsv line {line}: {e}') from None
    for area, o in out.items():
        if o['books'] and not o['title']:
            raise BuildError(f'area-openings.tsv: {area} has book rows but no title row')
    return out


GUIDE_KINDS = ('about', 'idea', 'question')
# Lengths, in characters and sentences, per kind: (shortest, longest, fewest sentences, most sentences, fewest verses, most verses).
GUIDE_SIZES = {'about': (300, 900, 3, 7, 1, 3), 'idea': (120, 480, 2, 3, 1, 1), 'question': (120, 600, 2, 4, 1, 2)}


def read_area_guide(path, area_by_id, nodes, records, topic_area, teaches):
    """docs/area-guide.tsv: what an area is about, what each of its topics means in the books, and the questions people
    ask about it, in our own plain words, each resting on stored verses the page renders from their own data. Returns
    {area id: {'about', 'ideas', 'questions'}}; an area with no rows is left out and its page is as before. Columns:
    area (an id from docs/areas.tsv), kind (about, idea or question), heading (empty for about; a topic id of the area
    for idea; the question, ending in a question mark, for question), verses (references as the site writes them,
    joined by "; "), text. `teaches(verse id)` gives the topics a verse is tagged with. Raises BuildError on any bad row,
    naming its line in the file."""
    out = {}
    if not os.path.exists(path):
        return out
    rows = tsv_rows(path, ['area', 'kind', 'heading', 'verses', 'text'])
    titles, books = _titles(records), book_words(records)
    words = library_words(nodes, *(c for _, cells in rows for c in cells[4:]))

    def plain(where, text):
        problem = plain_problem(text) or name_problem(text, titles, words, books)
        if problem:
            raise BuildError(f'{where}: {problem}')

    def same(q):   # one question however it is typed: case, spacing, the curly apostrophe, a space before the mark
        q = ' '.join(re.sub('[\u2018\u2019\u02bc]', "'", q.lower()).split())
        return re.sub(r'\s+([?.,;:])', r'\1', q)

    def one(cells):
        area, kind, heading, refs, text = (c.strip() for c in cells)
        if area not in area_by_id:
            raise BuildError(f'unknown area {area!r}')
        if kind not in GUIDE_KINDS:
            raise BuildError(f'{area}: unknown kind {kind!r}; use one of {", ".join(GUIDE_KINDS)}')
        g = out.setdefault(area, {'about': None, 'ideas': [], 'questions': []})
        where = f'{area}, {kind} {heading!r}' if heading else f'{area}, {kind}'
        if kind == 'about':
            if heading:
                raise BuildError(f'{where}: an explanation has no heading (the opening\'s title row heads it)')
            if g['about']:
                raise BuildError(f'{area} has two explanations')
        elif kind == 'idea':
            if topic_area.get(f'k:{heading}') != area:
                raise BuildError(f'{where}: the heading must be a topic id of {area} (docs/areas.tsv)')
            if any(i['topic'] == f'k:{heading}' for i in g['ideas']):
                raise BuildError(f'{where}: that topic has two rows')
        else:
            if not 10 <= len(heading) <= 90 or not heading.endswith('?'):
                raise BuildError(f'{where}: a question of 10 to 90 characters, ending in a question mark')
            if any(same(q['question']) == same(heading) for q in g['questions']):
                raise BuildError(f'{where}: that question is asked twice')
            plain(where, heading)
        low, high, few, many, least, most = GUIDE_SIZES[kind]
        verses = []
        for ref in filter(None, (r.strip() for r in refs.split(';'))):
            v = nodes.get(f'v:{ref}')
            if v is None or v['type'] != 'verse':
                raise BuildError(f'{where}: unknown verse {ref!r}')
            # What the books teach rests only on a line fit for guidance that carries no caution label.
            if not v.get('guide_ok') or v.get('flag') or v['status'] not in ('witness-checked', 'print-checked'):
                raise BuildError(f'{where}: {ref} is not a checked line fit for guidance')
            if v['id'] in verses:
                raise BuildError(f'{where}: {ref} is listed twice')
            verses.append(v['id'])
        if not least <= len(verses) <= most:
            raise BuildError(f'{where}: {least} to {most} verses, joined by "; " (found {len(verses)})')
        if kind == 'idea' and f'k:{heading}' not in teaches(verses[0]):
            raise BuildError(f'{where}: {verses[0][2:]} is not tagged with the topic {heading}, so it cannot be its core line')
        sentences = re.split(r'(?<=[.?])\s+', text)
        if not low <= len(text) <= high or not text.endswith('.') or not few <= len(sentences) <= many:
            raise BuildError(f'{where}: {few} to {many} full sentences of {low} to {high} characters, ending in a full stop '
                             f'(found {len(sentences)} sentences, {len(text)} characters)')
        plain(where, text)
        if kind == 'about':
            g['about'] = {'verses': verses, 'text': text}
        elif kind == 'idea':
            g['ideas'].append({'topic': f'k:{heading}', 'verse': verses[0], 'text': text})
        else:
            g['questions'].append({'question': heading, 'verses': verses, 'text': text})

    for line, cells in rows:
        try:
            one(cells)
        except BuildError as e:
            raise BuildError(f'area-guide.tsv line {line}: {e}') from None
    for area, g in out.items():   # an area that explains its topics explains every one of them
        missing = [k[2:] for k in sorted(k for k, a in topic_area.items() if a == area) if g['ideas'] and k not in {i['topic'] for i in g['ideas']}]
        if missing:
            raise BuildError(f'area-guide.tsv: {area} explains some of its topics but not {", ".join(missing)}')
    return out


# docs/topic-intros.tsv: what each topic means across the books, in our own words, resting on 1 to 3 of its lines.
INTRO_STATUSES = ('draft', 'approved')
INTRO_SIZE = (150, 600, 2, 4)   # shortest, longest, fewest sentences, most sentences
# A topic gets an intro only when its lines come from at least two books or number at least five (Rajesh Namase,
# 2026-12-02, approving the term pages): fewer would make a page that says less than its one line.
INTRO_MIN_TEXTS, INTRO_MIN_LINES = 2, 5


def _sentences(text):
    return [' '.join(x.lower().split()) for x in re.split(r'(?<=[.?])\s+', text) if x.strip()]


def read_topic_intros(path, nodes, records, guide_lines, held, prose, preview=False):
    """docs/topic-intros.tsv: a topic's opening paragraph on its page, what the topic means across the books, in our
    own plain words, resting on lines the page links to. Columns: topic (a concept id from docs/concepts/vocabulary.tsv),
    status (draft or approved: a draft is shown only in a preview build), verses (1 to 3 references as the site writes
    them, joined by "; "), text. Every row is checked in every build. `guide_lines(topic id)` gives the lines fit for
    guidance that teach the topic; `held` the verses of texts this build does not show (a row resting on one is held
    back with them, and refused if it would be shown); `prose` our wording already on other pages, none of whose
    sentences an intro may repeat. Returns {topic id: {'status', 'verses', 'text'}} for the rows this build shows.
    Raises BuildError on any bad row, naming its line in the file."""
    out = {}
    if not os.path.exists(path):
        return out
    rows = tsv_rows(path, ['topic', 'status', 'verses', 'text'])
    titles, books = _titles(records), book_words(records)
    words = library_words(nodes, *(c for _, cells in rows for c in cells[3:]))
    elsewhere = {x for p in prose for x in _sentences(p) if len(x) > 30}
    seen = set()

    def one(cells):
        topic, status, refs, text = (c.strip() for c in cells)
        k = f'k:{topic}'
        node = nodes.get(k)
        if node is None or node['type'] != 'concept':
            raise BuildError(f'unknown topic {topic!r}; use an id from docs/concepts/vocabulary.tsv')
        if k in seen:
            raise BuildError(f'{topic} has two rows')
        seen.add(k)
        if status not in INTRO_STATUSES:
            raise BuildError(f'{topic}: status is {" or ".join(INTRO_STATUSES)}, not {status!r}')
        shown = status == 'approved' or preview
        lines = guide_lines(k)
        verses, rest_texts, held_here = [], set(), False
        for ref in filter(None, (r.strip() for r in refs.split(';'))):
            vid = f'v:{ref}'
            if vid in held:
                held_here = True
                continue
            v = nodes.get(vid)
            if v is None or v['type'] != 'verse':
                raise BuildError(f'{topic}: unknown verse {ref!r}')
            # What the books say rests only on a line fit for guidance that carries no caution label.
            if not v.get('guide_ok') or v.get('flag') or v['status'] not in ('witness-checked', 'print-checked'):
                raise BuildError(f'{topic}: {ref} is not a checked line fit for guidance')
            if v not in lines:
                raise BuildError(f'{topic}: {ref} is not tagged with the topic, so the intro cannot rest on it')
            if vid in verses:
                raise BuildError(f'{topic}: {ref} is listed twice')
            verses.append(vid)
            rest_texts.add(v['text'])
        if held_here:
            if shown:
                raise BuildError(f'{topic}: it rests on a line of a text this build does not show; release that text first')
            return
        if not 1 <= len(verses) <= 3:
            raise BuildError(f'{topic}: 1 to 3 verses, joined by "; " (found {len(verses)})')
        line_texts = {v['text'] for v in lines}
        if len(line_texts) < INTRO_MIN_TEXTS and len(lines) < INTRO_MIN_LINES:
            raise BuildError(f'{topic}: its lines come from {len(line_texts)} book(s) and number {len(lines)}; an intro needs '
                             f'{INTRO_MIN_TEXTS} books or {INTRO_MIN_LINES} lines')
        if len(line_texts) >= 2 and len(rest_texts) < 2:
            raise BuildError(f'{topic}: its lines come from several books, so the intro rests on lines of at least two')
        problem = plain_problem(text) or name_problem(text, titles, words, books)
        if problem:
            raise BuildError(f'{topic}: {problem}')
        low, high, few, many = INTRO_SIZE
        sentences = re.split(r'(?<=[.?])\s+', text)
        if not low <= len(text) <= high or not text.endswith('.') or not few <= len(sentences) <= many:
            raise BuildError(f'{topic}: {few} to {many} full sentences of {low} to {high} characters, ending in a full stop '
                             f'(found {len(sentences)} sentences, {len(text)} characters)')
        again = next((x for x in _sentences(text) if x in elsewhere), None)
        if again:
            raise BuildError(f'{topic}: the sentence "{again[:60]}" is already on another page; every page is written for its own address')
        # Each intro's sentences join the guard, so two topic pages never share one (Codex review, PR #85).
        elsewhere.update(x for x in _sentences(text) if len(x) > 30)
        if shown:
            out[k] = {'status': status, 'verses': verses, 'text': text}

    for line, cells in rows:
        try:
            one(cells)
        except BuildError as e:
            raise BuildError(f'topic-intros.tsv line {line}: {e}') from None
    return out


# A theme page's opening (docs/theme-openings.tsv) is longer than a topic intro: where the books agree, where they part.
OPENING_SIZE = (400, 1000, 3, 8)   # shortest, longest, fewest sentences, most sentences
OPENING_VERSES = (2, 7)            # fewest and most lines it rests on


def read_theme_openings(path, nodes, records, by_path, theme_lines, held, prose, preview=False):
    """docs/theme-openings.tsv: a theme page's opening paragraph, what its books agree on and where they part, in our own
    plain words, resting only on lines the page itself quotes. Columns: theme (its address under life/, as
    mind/anger-and-calm), status (draft or approved: a draft is shown only in a preview build), verses (the lines it rests
    on, as the site writes them, joined by "; "), text. The same wording rules as a topic intro: a book is named by its
    title, no person is named, no dash, plain English letters, and no sentence repeats one on another page. Returns
    {theme id: {'status', 'verses', 'text'}} for the rows this build shows. Raises BuildError naming the line."""
    out = {}
    if not os.path.exists(path):
        return out
    rows = tsv_rows(path, ['theme', 'status', 'verses', 'text'])
    titles, books = _titles(records), book_words(records)
    words = library_words(nodes, *(c for _, cells in rows for c in cells[3:]))
    elsewhere = {x for p in prose for x in _sentences(p) if len(x) > 30}
    seen = set()

    def one(cells):
        where, status, refs, text = (c.strip() for c in cells)
        tid = by_path.get(where)
        if tid is None:
            raise BuildError(f'unknown theme {where!r}; use its address under life/, as mind/anger-and-calm')
        if tid in seen:
            raise BuildError(f'{where} has two rows')
        seen.add(tid)
        if status not in INTRO_STATUSES:
            raise BuildError(f'{where}: status is {" or ".join(INTRO_STATUSES)}, not {status!r}')
        shown = status == 'approved' or preview
        lines = theme_lines(tid)
        verses, rest_texts, held_here = [], set(), False
        for ref in filter(None, (r.strip() for r in refs.split(';'))):
            vid = f'v:{ref}'
            if vid in held:
                held_here = True
                continue
            v = nodes.get(vid)
            if v is None or v['type'] != 'verse':
                raise BuildError(f'{where}: unknown verse {ref!r}')
            if not v.get('guide_ok') or v.get('flag') or v['status'] not in ('witness-checked', 'print-checked'):
                raise BuildError(f'{where}: {ref} is not a checked line fit for guidance')
            if v not in lines:
                raise BuildError(f'{where}: {ref} is not quoted on the theme page, so the opening cannot rest on it')
            if vid in verses:
                raise BuildError(f'{where}: {ref} is listed twice')
            verses.append(vid)
            rest_texts.add(v['text'])
        if held_here:
            if shown:
                raise BuildError(f'{where}: it rests on a line of a text this build does not show; release that text first')
            return
        few, many = OPENING_VERSES
        if not few <= len(verses) <= many:
            raise BuildError(f'{where}: {few} to {many} verses, joined by "; " (found {len(verses)})')
        if len({v['text'] for v in lines}) >= 2 and len(rest_texts) < 2:
            raise BuildError(f'{where}: its lines come from several books, so the opening rests on lines of at least two')
        problem = plain_problem(text) or name_problem(text, titles, words, books)
        if problem:
            raise BuildError(f'{where}: {problem}')
        low, high, least, most = OPENING_SIZE
        sentences = re.split(r'(?<=[.?])\s+', text)
        if not low <= len(text) <= high or not text.endswith('.') or not least <= len(sentences) <= most:
            raise BuildError(f'{where}: {least} to {most} full sentences of {low} to {high} characters, ending in a full stop '
                             f'(found {len(sentences)} sentences, {len(text)} characters)')
        again = next((x for x in _sentences(text) if x in elsewhere), None)
        if again:
            raise BuildError(f'{where}: the sentence "{again[:60]}" is already on another page; every page is written for its own address')
        elsewhere.update(x for x in _sentences(text) if len(x) > 30)
        if shown:
            out[tid] = {'status': status, 'verses': verses, 'text': text}

    for line, cells in rows:
        try:
            one(cells)
        except BuildError as e:
            raise BuildError(f'theme-openings.tsv line {line}: {e}') from None
    return out
