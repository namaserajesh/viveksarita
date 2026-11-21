"""Loads docs/graph.json and docs/areas.tsv into the shapes the pages use.

The graph is the only source of verse text: nothing here retypes or edits a line. Every list is sorted,
so two builds of the same inputs give the same bytes.
"""
import collections
import itertools
import json
import os
import re


# A dash used as punctuation, in any of its forms, including a spaced hyphen; the site's prose uses none.
DASH = re.compile(r'[\u2010\u2011\u2012\u2013\u2014\u2015\u2212]|--| - ')   # hyphen, non-breaking and figure dashes and the minus sign too


class BuildError(Exception):
    """A problem in the inputs that must stop the build."""


# Our own words (the advice, the longer answer, the next steps) speak in the site's voice and name no text and
# no speaker: the lines quoted beside them carry the names.
NAMED = re.compile(r'(Krishna|Arjuna|Vidura|Chanakya|Uddhava|Gita|Ramayana|Vedas?|Upanishads?|Mahabharata)')
PLAIN_MARKS = ('—', '–', '―', '--', '!')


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
    def __init__(self, root):
        self.root = root
        graph = json.load(open(os.path.join(root, 'docs', 'graph.json'), encoding='utf-8'))
        self.meta = graph['meta']
        # The site names no author, so the owner's own lines never reach it: their nodes and every edge that
        # touches one are left out here, before any page, data file or the answer pack is made.
        # A text this build does not show (unreleased, outside a preview build) goes the same way, verses and all.
        from . import texts
        self.shown = {t['id'] for t in texts.TEXTS}
        self.all_texts = {t['id'] for t in texts.ALL}
        self.nodes = {n['id']: n for n in graph['nodes'] if on_site(n, self.shown)}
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
        self._load_next()
        self._load_glossary()
        self._count_topics()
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
        rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8')
                if line.strip() and not line.startswith('#')]
        header, rows = rows[0], rows[1:]
        if header != ['kind', 'id', 'area', 'name', 'blurb', 'topics']:
            raise BuildError(f'areas.tsv: unexpected header {header}')
        self.areas, self.theme_area, self.topic_area, self.theme_name = [], {}, {}, {}
        by_id = {}
        for n, cells in enumerate(rows, 1):
            cells += [''] * (6 - len(cells))
            kind, rid, area, name, blurb, topics = (c.strip() for c in cells[:6])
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
                raise BuildError(f'areas.tsv row {n}: unknown kind {kind!r}')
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
        rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#')]
        if rows[0] != ['id', 'map_label', 'name', 'note']:
            raise BuildError(f'situation-names.tsv: unexpected header {rows[0]}')
        for n in self.nodes.values():
            if n['type'] in ('situation', 'feeling'):
                n['map_label'], n['note'] = n['label'], ''
        seen = set()
        for cells in rows[1:]:
            sid, map_label, name, note = (c.strip() for c in (cells + [''] * 4)[:4])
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
        rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#')]
        if rows[0] != ['kind', 'words', 'texts', 'gloss']:
            raise BuildError(f'glossary.tsv: unexpected header {rows[0]}')
        text_ids = {v['text'] for v in self.verses}
        known = text_ids | self.all_texts   # a row may name a text this build does not show
        self.glossary, seen = [], set()
        for n, cells in enumerate(rows[1:], 2):
            kind, words, scope, gloss = (c.strip() for c in (cells + [''] * 4)[:4])
            words = [w for w in words.split('|') if w]
            scope = frozenset(t for t in scope.split('|') if t)
            if kind not in ('name', 'word') or not words or not gloss:
                raise BuildError(f'glossary.tsv row {n}: needs a kind (name or word), a word and a gloss')
            if scope - known:
                raise BuildError(f'glossary.tsv row {n}: unknown text {sorted(scope - known)}')
            if len(gloss) > 90 or gloss.endswith('.'):
                raise BuildError(f'glossary.tsv row {n}: a gloss is a few words (90 characters at most) with no full stop')
            if (words[0], scope) in seen:
                raise BuildError(f'glossary.tsv row {n}: {words[0]} listed twice for the same texts')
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

    def _load_counsel(self):
        """docs/counsel.tsv: what the lines of a situation or a topic advise, in plain words. One that has
        a row opens with it wherever it answers someone; one without a row shows its lines as before."""
        path = os.path.join(self.root, 'docs', 'counsel.tsv')
        rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#')]
        if rows[0] != ['id', 'counsel']:
            raise BuildError(f'counsel.tsv: unexpected header {rows[0]}')
        for n in self.nodes.values():
            if n['type'] in ('situation', 'concept'):
                n['counsel'] = ''
        for cells in rows[1:]:
            sid, text = (c.strip() for c in (cells + [''] * 2)[:2])
            node = self.nodes.get(sid)
            if node is None or node['type'] not in ('situation', 'concept'):
                raise BuildError(f'counsel.tsv: unknown situation or topic {sid}')
            if node['counsel']:
                raise BuildError(f'counsel.tsv: {sid} listed twice')
            if not 100 <= len(text) <= 450 or not text.endswith(('.', '?')):
                raise BuildError(f'counsel.tsv: {sid}: counsel is two to four full sentences (100 to 450 characters)')
            if DASH.search(text) or '!' in text:
                raise BuildError(f'counsel.tsv: {sid}: counsel is plain speech, with no dash and no exclamation mark')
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
        rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#')]
        if rows[0] != ['id', 'explain']:
            raise BuildError(f'explain.tsv: unexpected header {rows[0]}')
        for n in self.nodes.values():
            if n['type'] in ('situation', 'concept'):
                n['explain'] = []
        for cells in rows[1:]:
            sid, text = (c.strip() for c in (cells + [''] * 2)[:2])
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
            if any(mark in text for mark in PLAIN_MARKS):
                raise BuildError(f'explain.tsv: {sid}: an explanation is plain speech, with no dash and no exclamation mark')
            named = NAMED.search(text)
            if named:
                raise BuildError(f'explain.tsv: {sid}: names {named.group(0)}; the lines quoted beside it carry the names')
            node['explain'] = paras

    NEXT_MAX = 220   # characters in one step: a step is read at a glance

    def _load_next(self):
        """docs/next.tsv: the two steps that follow the one an item's advice ends on (Rajesh Namase, 2026-11-20:
        an answer should tell the person the next course of action). With the advice's last sentence they make a
        course of three: today, this week, and if it keeps coming back. Each is one sentence a person can act on,
        in the advice's voice. An item without a row keeps its one step."""
        path = os.path.join(self.root, 'docs', 'next.tsv')
        rows = [(n, line.rstrip('\n').split('\t')) for n, line in enumerate(open(path, encoding='utf-8'), 1)
                if line.strip() and not line.startswith('#')]   # with the file's own line numbers, for the errors
        if rows[0][1] != ['id', 'next']:
            raise BuildError(f'next.tsv: unexpected header {rows[0][1]}')
        for n in self.nodes.values():
            if n['type'] in ('situation', 'concept'):
                n['next'] = []
        for line, cells in rows[1:]:
            sid, text = (c.strip() for c in (cells + [''] * 2)[:2])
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
                if any(mark in p for mark in PLAIN_MARKS):
                    raise BuildError(f'{where}: the "{label}" step is plain speech, with no dash and no exclamation mark')
                named = NAMED.search(p)
                if named:
                    raise BuildError(f'{where}: the "{label}" step names {named.group(0)}; it names no text and no speaker')
            node['next'] = parts

    # ------------------------------------------------------------ topics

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
                    r'raghava|akrura|janaka|prahlada|brihaspati|pingala|indra|shiva|vishnu)\b', re.I)
# A rule beside the list: our words make a book speak, never a person. A capitalized word right before a speech verb must be
# a book's word or a plain subject, so a name the list does not hold ("Yama grants") is refused too.
SPEAKER = re.compile(r'\b([A-Z][a-z]+)\s+(?:says|said|asks|asked|tells|told|grants|granted|holds|teaches|taught|replies|'
                     r'answers|warns|praises|counsels|calls|adds)\b')
SPEAKER_OK = frozenset({'Gita', 'Niti', 'Upanishad', 'Upanishads', 'Ramayana', 'Brahmana', 'Atharvaveda', 'Rigveda', 'Yajurveda',
                        'Veda', 'Vedas', 'Vasistha', 'Arthashastra', 'Dasbodh', 'Selection', 'It', 'He', 'She', 'They', 'This',
                        'That', 'One', 'Another', 'Each', 'Neither', 'Both', 'Verse', 'Line', 'Book', 'Hymn', 'Prayer', 'Passage'})


def read_area_openings(path, area_by_id, nodes, records):
    """docs/area-openings.tsv: what an area's aim means in each book, in our own plain words, each paragraph resting
    on one verse that the page renders from its own data. Returns {area id: {'title', 'books'}}; an area with no rows
    is left out and opens as before. Columns: area (an id from docs/areas.tsv), book (a text id from docs/texts.json),
    label (optional; the heading over the paragraph, else the text's registry name), verse (a reference as the site
    writes it), text. One title row per area has an empty book, label and verse. Raises BuildError on any bad row."""
    out = {}
    if not os.path.exists(path):
        return out
    rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#')]
    if not rows:
        raise BuildError('area-openings.tsv: no header row (the file holds only comments)')
    if rows[0] != ['area', 'book', 'label', 'verse', 'text']:
        raise BuildError(f'area-openings.tsv: unexpected header {rows[0]}')
    names = {r['id']: r['name'] for r in records}
    titles = sorted({n for r in records for n in (r['name'], r['name'].removesuffix(' selection'))}, key=len, reverse=True)

    def plain(where, text):
        if DASH.search(text) or '!' in text:
            raise BuildError(f'area-openings.tsv: {where}: plain speech, with no dash and no exclamation mark')

    for n, cells in enumerate(rows[1:], 2):
        if len(cells) != 5:   # a tab inside a text would cut it short without a word
            raise BuildError(f'area-openings.tsv: data row {n} has {len(cells)} columns; it needs exactly 5, tab-separated')
        area, book, label, ref, text = (c.strip() for c in cells)
        if area not in area_by_id:
            raise BuildError(f'area-openings.tsv: unknown area {area!r}')
        o = out.setdefault(area, {'title': '', 'books': []})
        if not book and not ref and not label:   # the area's title row
            if o['title']:
                raise BuildError(f'area-openings.tsv: {area} has two title rows')
            if not 10 <= len(text) <= 80:
                raise BuildError(f'area-openings.tsv: {area}: a title of 10 to 80 characters')
            plain(f'{area} title', text)
            o['title'] = text
            continue
        if not book or not ref:
            raise BuildError(f'area-openings.tsv: {area}: a book row needs both a book and a verse ({book!r}, {ref!r})')
        if book not in names:
            raise BuildError(f'area-openings.tsv: {area}: unknown book {book!r}; use a text id from docs/texts.json')
        if any(b['book'] == book for b in o['books']):
            raise BuildError(f'area-openings.tsv: {area}: {book} has two rows')
        if label:
            if not 3 <= len(label) <= 40:
                raise BuildError(f'area-openings.tsv: {area}, {book}: a label of 3 to 40 characters')
            plain(f'{area}, {book} label', label)
            bare = label
            for t in titles:
                bare = bare.replace(t, '')
            hit = PERSON.search(bare)
            if hit:
                raise BuildError(f'area-openings.tsv: {area}, {book}: the label names a person ({hit.group(0)})')
        v = nodes.get(f'v:{ref}')
        if v is None or v['type'] != 'verse':
            raise BuildError(f'area-openings.tsv: {area}, {book}: unknown verse {ref!r}')
        if v['text'] != book:
            raise BuildError(f'area-openings.tsv: {area}, {book}: {ref} is a verse of {v["text"]}, not of {book}')
        # A paragraph on what a book teaches rests only on a line fit for guidance that carries no caution label.
        if not v.get('guide_ok') or v.get('flag') or v['status'] not in ('witness-checked', 'print-checked'):
            raise BuildError(f'area-openings.tsv: {area}, {book}: {ref} is not a checked line fit for guidance')
        if not 150 <= len(text) <= 600 or not text.endswith('.'):
            raise BuildError(f'area-openings.tsv: {area}, {book}: a paragraph of two to four full sentences (150 to 600 characters)')
        plain(f'{area}, {book}', text)
        o['books'].append({'book': book, 'name': label or names[book], 'verse': v['id'], 'text': text})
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
    joined by "; "), text. `teaches(verse id)` gives the topics a verse is tagged with. Raises BuildError on any bad row."""
    out = {}
    if not os.path.exists(path):
        return out
    rows = [line.rstrip('\n').split('\t') for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#')]
    if not rows:
        raise BuildError('area-guide.tsv: no header row (the file holds only comments)')
    if rows[0] != ['area', 'kind', 'heading', 'verses', 'text']:
        raise BuildError(f'area-guide.tsv: unexpected header {rows[0]}')
    titles = sorted({n for r in records for n in (r['name'], r['name'].removesuffix(' selection'))}, key=len, reverse=True)

    def plain(where, text):
        if DASH.search(text) or '!' in text:
            raise BuildError(f'area-guide.tsv: {where}: plain speech, with no dash and no exclamation mark')
        bare = text
        for t in titles:   # a book's own title may hold a name (Vidura Niti); nothing else may
            bare = bare.replace(t, '')
        hit = PERSON.search(bare)
        if hit:
            raise BuildError(f'area-guide.tsv: {where}: names a person ({hit.group(0)}); say "the book" or name the book')
        spoke = next((m.group(1) for m in SPEAKER.finditer(text) if m.group(1) not in SPEAKER_OK), None)
        if spoke:
            raise BuildError(f'area-guide.tsv: {where}: "{spoke}" speaks; our words make a book speak, never a person')

    for n, cells in enumerate(rows[1:], 2):
        if len(cells) != 5:   # a tab inside a text would cut it short without a word
            raise BuildError(f'area-guide.tsv: data row {n} has {len(cells)} columns; it needs exactly 5, tab-separated')
        area, kind, heading, refs, text = (c.strip() for c in cells)
        if area not in area_by_id:
            raise BuildError(f'area-guide.tsv: unknown area {area!r}')
        if kind not in GUIDE_KINDS:
            raise BuildError(f'area-guide.tsv: {area}: unknown kind {kind!r}; use one of {", ".join(GUIDE_KINDS)}')
        g = out.setdefault(area, {'about': None, 'ideas': [], 'questions': []})
        where = f'{area}, {kind} {heading!r}' if heading else f'{area}, {kind}'
        if kind == 'about':
            if heading:
                raise BuildError(f'area-guide.tsv: {where}: an explanation has no heading (the opening\'s title row heads it)')
            if g['about']:
                raise BuildError(f'area-guide.tsv: {area} has two explanations')
        elif kind == 'idea':
            if topic_area.get(f'k:{heading}') != area:
                raise BuildError(f'area-guide.tsv: {where}: the heading must be a topic id of {area} (docs/areas.tsv)')
            if any(i['topic'] == f'k:{heading}' for i in g['ideas']):
                raise BuildError(f'area-guide.tsv: {where}: that topic has two rows')
        else:
            if not 10 <= len(heading) <= 90 or not heading.endswith('?'):
                raise BuildError(f'area-guide.tsv: {where}: a question of 10 to 90 characters, ending in a question mark')
            same = lambda q: ' '.join(q.lower().split()) == ' '.join(heading.lower().split())
            if any(same(q['question']) for q in g['questions']):
                raise BuildError(f'area-guide.tsv: {where}: that question is asked twice')
            plain(where, heading)
        low, high, few, many, least, most = GUIDE_SIZES[kind]
        verses = []
        for ref in filter(None, (r.strip() for r in refs.split(';'))):
            v = nodes.get(f'v:{ref}')
            if v is None or v['type'] != 'verse':
                raise BuildError(f'area-guide.tsv: {where}: unknown verse {ref!r}')
            # What the books teach rests only on a line fit for guidance that carries no caution label.
            if not v.get('guide_ok') or v.get('flag') or v['status'] not in ('witness-checked', 'print-checked'):
                raise BuildError(f'area-guide.tsv: {where}: {ref} is not a checked line fit for guidance')
            if v['id'] in verses:
                raise BuildError(f'area-guide.tsv: {where}: {ref} is listed twice')
            verses.append(v['id'])
        if not least <= len(verses) <= most:
            raise BuildError(f'area-guide.tsv: {where}: {least} to {most} verses, joined by "; " (found {len(verses)})')
        if kind == 'idea' and f'k:{heading}' not in teaches(verses[0]):
            raise BuildError(f'area-guide.tsv: {where}: {verses[0][2:]} is not tagged with the topic {heading}, so it cannot be its core line')
        sentences = re.split(r'(?<=[.?])\s+', text)
        if not low <= len(text) <= high or not text.endswith('.') or not few <= len(sentences) <= many:
            raise BuildError(f'area-guide.tsv: {where}: {few} to {many} full sentences of {low} to {high} characters, ending in a full stop '
                             f'(found {len(sentences)} sentences, {len(text)} characters)')
        plain(where, text)
        if kind == 'about':
            g['about'] = {'verses': verses, 'text': text}
        elif kind == 'idea':
            g['ideas'].append({'topic': f'k:{heading}', 'verse': verses[0], 'text': text})
        else:
            g['questions'].append({'question': heading, 'verses': verses, 'text': text})
    for area, g in out.items():   # an area that explains its topics explains every one of them
        missing = [k[2:] for k in sorted(k for k, a in topic_area.items() if a == area) if g['ideas'] and k not in {i['topic'] for i in g['ideas']}]
        if missing:
            raise BuildError(f'area-guide.tsv: {area} explains some of its topics but not {", ".join(missing)}')
    return out
