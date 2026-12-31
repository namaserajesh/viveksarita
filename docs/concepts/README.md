# Ideas: how verses get their idea tags

The graph links verses to 62 Sanskrit ideas (`vocabulary.tsv`: anger, forgiveness, greed, right conduct,
self-control, the right time, detachment and so on). The vocabulary is curated by hand and can be edited
like any other file. The tags come from a review modeled on the VedAnvaya write-up's propose, attack and
adjudicate courtroom (Rajesh Namase, 2026-11-15), run with `tools/concept_review.py`:

| Step | Who | What it may never do |
|---|---|---|
| 1. Propose | One model agent per chunk of verses | Write into the graph; tag without copying the Sanskrit word that carries the idea |
| 2. Attack | A separate agent per chunk, judging every tag mixed with planted decoys it cannot tell apart | See which rows are decoys or who proposed what |
| 3. Adjudicate | A fixed rule in `concept_review.py adjudicate` | Accept a tag any attack round rejected, whose evidence word is not in the verse, from a chunk whose attacker accepted more than 10% of the decoys, or that an audit judged wrong |
| 4. Audit | A fresh agent judging a random sample of accepted tags plus hard decoys (a real word of the verse paired with a far idea), one sample per tagging pass | Ship tags when any sample's precision is below 90%, a hard decoy got through, or `tags.tsv` changed after the audit (its SHA-256 is recorded) |

`tools/build_graph.py` reads only `accepted` rows of `tags.tsv`, and only when `review.json` records a
passed audit of that exact file. When a verse's stored text changes after the audit (a re-based reading),
`concept_review.py repair <verse id> <concept> <new evidence> <reason>` mends that one tag's evidence word: nothing
else may change, the new word must occur in the verse, and the repair and the file's new SHA-256 are recorded under
`audit.repairs` in `review.json`. The new word must be one Devanagari word one sign (a letter or vowel mark) away from the old.
When the change is bigger (a print check rewrote the line), `concept_review.py withdraw <verse id> <concept> <reason>`
removes that one tag instead, only if its evidence no longer occurs in the verse; the removed row is logged in the same
`audit.repairs` history (kind `withdraw`), and a tag that still fits comes back only through a retag pass. Both steps read
the verse text from the source files through `build_graph.py`, and `build_graph.py` now fails while any accepted tag's
evidence is missing from its verse, so a text change can no longer leave a stale tag shipping (2026-11-22, after the
Chanakya print check). A rerun of an earlier append pass undoes the newest logged repairs and withdrawals (a withdrawn
row goes back into its sorted place) on the whole file, splits off its own rows and then compares its base; an audit
rerun reports a sampled tag that was later withdrawn as withdrawn, not as stale. A
full rerun of `adjudicate` reads the work directory's proposals, which still quote the old word, so it would refuse
the repaired tag: repeat the repair after any full rerun. A full rerun also rebuilds `review.json` without the repair
and withdrawal history and refuses each withdrawn tag (its evidence is not in the verse); repeat any withdrawal record
the same way. A flagged verse gets an idea only when its flag is purely about who may
hear it (religion-specific, private counsel, devotional); every verse flagged for what it says (caste,
gender, birth, threats, insults, accusations) is left out, so such lines are never offered as guidance.

## The 2026-11-15 run

| Measure | Result |
|---|---|
| Verses read | 3,572, in 7 chunks, plus a supplement pass for fear, grief, the restless mind and one's own path |
| Tags proposed | 2,776 (2,590 main, 186 supplement) |
| Decoys planted / accepted by attackers | 334 / 0 |
| Tags accepted | 2,629 (147 refused, 18 of them because an audit judged them wrong) |
| Tags in the graph | 2,169 (460 sit on verses flagged for what they say and are left out) |
| Main audit | 191 of 200 = 95.5% (95% CI 92.6% to 98.4%); hard decoys caught 25 of 25 |
| Supplement audit | 38 of 40 = 95% (95% CI 88.2% to 100%); hard decoys caught 8 of 8 |

**The supplement failed its first audit.** Its first audit found 71 of 80 correct (88.75%, below the 90%
line); fear was often only an aside in a verse about something else. The failed audit stays in
`review.json` under `superseded`. The whole pass was then re-attacked under a stricter brief (rejecting
asides, narrative, bare questions, closing reassurance and list items) without sight of the audit; a tag
needed both rounds' accept, the rows the audit judged wrong were refused, and a fresh auditor judged every
accepted supplement tag the first audit had not seen. 85 supplement tags ship, down from 168.

**What the decoy check did not prove.** The first-round decoys used a random word of the verse as their
evidence, so attackers could spot them by the throwaway word; they caught every decoy but also accepted 99%
of real tags. The audits with hard decoys are the real test of judgment, and the figures above come from
them. Most main-audit errors were virtues named inside lists (sacrifice types, caste natures). Keyword
overlap: 1,254 accepted tags also match a simple Sanskrit keyword baseline and 1,375 do not (the baseline
is a comparison, not a test).

## The 2026-11-16 append pass: astrology and prediction

Fifteen verses added for the astrology and prediction passages (Vedanga Jyotisha, Mundaka, Chandogya and
Brihadaranyaka Upanishads, Arthashastra, Yoga Vasistha) were tagged in an append pass, with a 56th idea,
`jyotisha` (Astrology and prediction), added to the vocabulary (Rajesh Namase, 2026-11-16: tag new
verses in the same pull request). `concept_review.py adjudicate --append astrology` judged only the new
verses with the same rule and left the 2,776 existing rows of `tags.tsv` unchanged, which the audit
confirms by SHA-256 against the file the 2026-11-15 audits passed.

| Measure | Result |
|---|---|
| Verses read | 15 (two left untagged: list-only passages) |
| Tags proposed | 18 |
| Hard decoys planted / accepted by the attacker | 5 / 0 |
| Tags accepted | 17 (1 refused: jyotisha on Mundaka 1.1.5, one item in a list of sciences) |
| Audit | every accepted tag judged, 17 of 17 correct; hard decoys caught 6 of 6 |
| Tags in the graph | 10; the other 7 sit on verses flagged for what they say after the review and stay out (Arthashastra 9.4.25 and 9.4.26, Yoga Vasistha 2.6.35 and 2.8.18, Brihadaranyaka 4.4.5) |

`review.json` gives this audit a 95% interval of [1.0, 1.0] because every accepted tag was judged and none was
sampled, so the interval formula collapses to a point. The figure is a full count of one auditor's judgments; it
claims no certainty. The attacker's recorded reason on Vedanga Jyotisha 36 calls the verse's sense of the idea
"auspicious-time"; "ritual calendar" is more exact, since the verse is about fixing the times of rites. The reason
is left as recorded because `tags.tsv` is locked by the audit's SHA-256.

## The 2026-11-21 idea pass: six ideas for the Moksha area

The Moksha area had three ideas (detachment, devotion, faith) and none for liberation itself (Rajesh Namase,
2026-11-21: "It's the ultimate aim/target of one's life and the page is short with little data"). Six ideas were
added: `moksha` (Liberation), `atmajnana` (Self-knowledge), `dhyana` (Meditation), `tyaga` (Renunciation), `guru`
(The teacher) and `sthitaprajna` (Free while living, which names jivanmukti in its gloss). `tyaga` is kept apart from
`vairagya` (an inner state of not clinging) and `karma` (work without clinging to its fruit): it is the act or the
question of giving something up. `guru` is the teacher of the inner path; learning in general stays with `vidya` and
respect for elders with `vriddha`. Every Sanskrit headword and baseline stem was copied from a stored verse and occurs
in at least one.

These ideas are new, but most of the verses that teach them already carried tags, which a verse append pass refuses.
So `concept_review.py` gained idea passes (`IDEA_PASSES`): an append pass that may name only its own new ideas, on
verses that may already be tagged. Its base is every row of an idea outside the pass, which here is every existing
row; its decoys draw on the same six ideas; the rule, the audit and the SHA-256 chain are those of any append pass.

| Measure | Result |
|---|---|
| Verses read | 863: those whose meaning or Sanskrit speaks of liberation, the self, meditation, renunciation, a teacher or steady wisdom, plus every Vedic and Yoga Vasistha verse; three proposers read a third each |
| Tags proposed | 219 |
| Hard decoys planted / accepted by the attacker | 26 / 0 |
| Tags accepted by the attacker | 187 (32 rejected: asides, list items, narrative, or an evidence word that carries another idea) |
| Audit | every accepted tag judged: 183 of 187 correct (97.9%); hard decoys from far ideas caught 16 of 16 |
| Tags accepted | 183; the 4 the audit judged wrong are refused (renunciation on Gita 6.4, inner non-clinging only; and three evidence words clipped or naming the place instead of the practice: Gita 2.15, 6.10, Uddhava 11.29.34) |
| Tags in the graph | 179 (4 sit on verses flagged for what they say) |

| Idea | Accepted | In the graph |
|---|---|---|
| Liberation (`moksha`) | 49 | 46 |
| Self-knowledge (`atmajnana`) | 38 | 38 |
| Renunciation (`tyaga`) | 32 | 32 |
| Meditation (`dhyana`) | 28 | 27 |
| Free while living (`sthitaprajna`) | 20 | 20 |
| The teacher (`guru`) | 16 | 16 |

As in the astrology pass, `review.json` gives the audit a full count rather than a sample: every accepted tag was
judged, so the figure is one auditor's judgment of all of them. The audit carries the three earlier audits forward
and confirms by SHA-256 that the 2,794 rows it appended to are the file they passed, byte for byte.

Known limit (an older pattern, shared with verse passes): when it rebuilds the base, `concept_review.py` counts every
row that pairs a pass idea with a pass verse as the pass's own, so a row of that shape added to `tags.tsv` between
`adjudicate` and `audit` would sit outside the base hash, and only the audit sample, not the hash, would catch it; once
the audit passes, its SHA-256 of the whole file stops the graph from reading any later edit.

Every row of `tags.tsv` keeps its verdict and the reason given, refused ones included. To challenge a tag,
open a "Report a reading" issue with the verse and the reason.

## The 2026-11-29 append pass: the new texts, with pair rows

The texts added since the last pass carried no idea tags: the Isha and Kena Upanishads, Bhartrihari's Niti and Vairagya
Shatakas, the Charvaka lines of the Sarvadarshanasangraha and the Dasbodh pilot. Three Chanakya tags had also been
withdrawn after the 2026-11-22 print check changed their verses (1.7 `anitya`, 5.16 `dana`, 15.5 `artha`), and a verse
append pass refuses those verses because they keep other tags. So `concept_review.py` gained pair rows: the ids file
may list a verse as `<verse id><TAB><idea>,<idea>`, and the pass then owns only those (verse, idea) pairs on it. Its
first run refuses a pair already in `tags.tsv`, a proposal on a pair verse may name only its listed ideas, and a decoy
never repeats an existing tag. The base is every other row, so the append rule and the audit chain are unchanged.

| Measure | Result |
|---|---|
| Verses read | 410: every untagged verse of the six texts, plus the three Chanakya pairs |
| Tags proposed | 257 on 221 verses (none on the Charvaka lines, which state a view the library does not offer as guidance) |
| Hard decoys planted / accepted by the attacker | 31 / 0 |
| Tags accepted by the attacker | 240 (17 rejected: an evidence word carrying another idea, list items and asides, narrative, a line that would mislead as guidance) |
| Audit | every accepted tag judged: 237 of 240 correct (98.8%); hard decoys from ideas never tagged together on one verse caught 16 of 16 |
| Tags accepted | 237; the 3 the audit judged wrong are refused (Chanakya 5.16 `dana` and Niti Shataka 44 `dana`, each one item in a list; Niti Shataka 68 `mitra`, one of three gifts of fortune) |
| Tags in the graph | 102; the other 135 sit on verses not open to guidance yet (the reading-layer texts and lines flagged for what they say) and enter the graph when a verse is promoted |

Accepted by text: Vairagya Shataka 83, Niti Shataka 72, Dasbodh 68, Isha 9, Kena 3, Chanakya 2 (1.7 `anitya` and 15.5
`artha`; 5.16 stays untagged). The audit carries every earlier audit forward and confirms by SHA-256 that the 3,008
rows it appended to are the file they passed, byte for byte.

## The 2026-12-31 append pass: Vidura Niti on the 1907 print

When Vidura Niti moved to the 1907 Kumbakonam print, 26 tags whose evidence word changed only in form were mended and 52
were withdrawn. This pass put ideas back where the printed verse carries them, as pair rows of the kind described above:
only (verse, idea) pairs absent from `tags.tsv`, on 44 verses.

| Measure | Result |
|---|---|
| Tags proposed | 49 on 44 verses |
| Hard decoys planted / accepted by the attacker | 6 / 0 |
| Tags accepted | 42 (7 refused: one item in a list, an epithet, or a word that does not state the idea) |
| Audit | a random sample of 25 of the 42: 25 correct; hard decoys caught 4 of 4 |
| Tags in the graph | 36 (the other 6 sit on verses flagged for what they say) |

After the attacker's verdict one accepted row had its evidence lengthened by the word before it (5.33.50 `durjana`, which
began in the middle of a joined word); the idea and the verse are those the attacker judged.
