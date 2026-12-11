"""Who says a quoted line, and to whom: the small line under a quote's reference ("Krishna to Arjuna, on the
battlefield of Kurukshetra"), read from docs/voices.tsv (Rajesh Namase, 2026-12-11, issue #156 item B).

The speaker of a verse is the one textfacts counts: the latest speech mark in the chapter data at or before the verse
(textfacts.verse_speakers). A row's scope is a text, a file, or a part of a file: `file@2.20` (one chapter) or
`file@6.17.39-6.17.42` (a run of verses) or `file@Katha Upanishad 1.1.20` (one verse), for a file whose listener changes or that has no speech marks at all
(the Ramayana selection, where narration and several speakers alternate). The most specific scope wins."""
import os
import re

from . import textfacts
from .tsv import BuildError, tsv_rows

HEADER = ['scope', 'speaker', 'who']
NARRATOR = '-'
ANY = '*'


def _ref(ref):
    """A verse reference as numbers, for ranges: 5.122.38+39ab is (5, 122, 38)."""
    m = re.search(r'\d+(?:\.\d+)*', ref)
    if not m:
        raise BuildError(f'voices.tsv: cannot read the reference {ref!r}')
    return tuple(int(x) for x in m.group(0).split('.'))


def _part(spec):
    """A test for one part of a file: a chapter (2.20), one verse named as the site writes it (Katha Upanishad 1.1.20),
    or an inclusive range of verses (6.17.39-6.17.42)."""
    if '-' in spec:
        lo, hi = (_ref(x) for x in spec.split('-', 1))
        return lambda r, ref: lo <= r <= hi   # only in a file that holds one text
    return lambda r, ref: ref == spec or ref.startswith(spec + '.')   # one chapter, or one verse named in full


def load(root):
    """The rows as {(scope, speaker): who}."""
    table = {}
    for n, (scope, speaker, who) in tsv_rows(os.path.join(root, 'docs', 'voices.tsv'), HEADER):
        if not (scope and speaker and who) or (scope, speaker) in table:
            raise BuildError(f'voices.tsv line {n}: an empty cell or a repeated scope and speaker')
        table[(scope, speaker)] = who
    return table


class Voices:
    def __init__(self, lib, root):
        self.lib, self.table, self._speakers = lib, load(root), {}
        self.parts = {}   # file: [(test, speaker, who)] for the rows scoped to part of a file
        for (scope, speaker), who in self.table.items():
            if '@' in scope:
                f, spec = scope.split('@', 1)
                self.parts.setdefault(f, []).append((_part(spec), speaker, who))

    def speaker(self, v):
        if v['text'] not in self._speakers:
            self._speakers[v['text']] = {x['id']: sp for x, sp, _ in textfacts.verse_speakers(self.lib, v['text'])}
        return self._speakers[v['text']].get(v['id'])

    def _find(self, v, sp):
        parts = self.parts.get(v['file'], ())
        r = _ref(v['ref']) if parts else None
        for test, speaker, who in parts:
            if speaker == sp and test(r, v['ref']):
                return who
        return self.table.get((v['file'], sp)) or self.table.get((v['text'], sp))

    def who(self, v):
        """The line for verse v, or ''. A marked speaker with no row stops the build, so every quoted line spoken by
        someone gets a checked line; a narrator's mark, or no mark, gives a line only where a * row covers the verse."""
        sp = self.speaker(v)
        if sp:
            found = self._find(v, sp)
            if found is None:
                raise BuildError(f'voices.tsv: no row for {v["ref"]} ({v["file"]}), spoken by {sp}')
            if found != NARRATOR:
                return found
        return self._find(v, ANY) or ''


def who(lib, v):
    """The who-to-whom line for verse v, from one table kept on the library."""
    if getattr(lib, '_voices', None) is None:
        lib._voices = Voices(lib, lib.root)
    return lib._voices.who(v)
