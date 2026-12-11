"""Who says a quoted line, and to whom: the small line under a quote's reference ("Krishna to Arjuna, on the
battlefield of Kurukshetra"), read from docs/voices.tsv (Rajesh Namase, 2026-12-11, issue #156 item B).

The speaker of a verse is the one textfacts.voices counts: the latest speech mark in the chapter data at or before
the verse, carried into the next chapter when the speech runs on. The Ramayana selection has no marks; its own
translation opens each speech with the speaker's name ("Rama said: ..."), and that name holds to the next one in the
same file. Texts with neither (Chanakya, the Vedic hymns, the Yoga Sutras) get no line."""
import os
import re

from . import chapters, textfacts
from .tsv import BuildError, tsv_rows

HEADER = ['scope', 'speaker', 'who']
NARRATOR = '-'
_SAID = re.compile(r"^((?:The )?[A-Z][A-Za-z']*(?: [a-z]+)?) said:")


def load(root):
    """The table as {(scope, speaker): who}, and the set of texts it covers."""
    table = {}
    for n, (scope, speaker, who) in tsv_rows(os.path.join(root, 'docs', 'voices.tsv'), HEADER):
        if not (scope and speaker and who) or (scope, speaker) in table:
            raise BuildError(f'voices.tsv line {n}: an empty cell or a repeated scope and speaker')
        table[(scope, speaker)] = who
    return table


def _walk(lib, text_id):
    """{verse id: speaker or None} for one text."""
    out, now, last = {}, None, None
    for f in chapters.files(lib, text_id):
        marks = {int(line): textfacts._speaker(v['speaker'])
                 for line, v in chapters.data(lib)[f]['verses'].items() if v.get('speaker')}
        if not (last and textfacts._next_chapter(last, f)):
            now = None
        last = f
        for v in lib.by_file[f]:
            before = [line for line in marks if line <= v['line']]
            if before:
                now = marks[max(before)]
            elif not marks:   # no marks in the file: the translation names the speaker
                m = _SAID.match(v.get('en') or '')
                if m:
                    now = m.group(1)
            out[v['id']] = now
    return out


class Voices:
    def __init__(self, lib, root):
        self.lib, self.table, self._speakers = lib, load(root), {}
        self.texts = {scope for scope, _ in self.table if '/' not in scope}
        self.files = {scope for scope, _ in self.table if '/' in scope}

    def speaker(self, v):
        if v['text'] not in self._speakers:
            self._speakers[v['text']] = _walk(self.lib, v['text'])
        return self._speakers[v['text']].get(v['id'])

    def who(self, v):
        """The line for verse v, or '' when its text has no rows. A covered text with no row for the speaker
        stops the build: every quoted line of such a text gets a checked line or none by decision."""
        if v['text'] not in self.texts and v['file'] not in self.files:
            return ''
        sp = self.speaker(v)
        for key in ((v['file'], sp), (v['text'], sp)):
            if sp and key in self.table:
                found = self.table[key]
                if found != NARRATOR:
                    return found
                sp = None
                break
        for key in ((v['file'], '*'), (v['text'], '*')):
            if key in self.table:
                return self.table[key]
        raise BuildError(f'voices.tsv: no row for {v["ref"]} ({v["file"]}), spoken by {sp or "no marked speaker"}')


_ONE = {}


def who(lib, v):
    """The who-to-whom line for verse v, from one table per library."""
    if id(lib) not in _ONE:
        _ONE.clear()
        _ONE[id(lib)] = Voices(lib, lib.root)
    return _ONE[id(lib)].who(v)
