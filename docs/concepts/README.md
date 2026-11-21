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
passed audit of that exact file. A flagged verse gets an idea only when its flag is purely about who may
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
| Liberation (`moksha`) | 49 | 46 |
| Self-knowledge (`atmajnana`) | 38 | 38 |
| Renunciation (`tyaga`) | 32 | 32 |
| Meditation (`dhyana`) | 28 | 27 |
| The free one while living (`sthitaprajna`) | 20 | 20 |
| The teacher (`guru`) | 16 | 16 |

As in the astrology pass, `review.json` gives the audit a full count rather than a sample: every accepted tag was
judged, so the figure is one auditor's judgment of all of them. The audit carries the three earlier audits forward
and confirms by SHA-256 that the 2,794 rows it appended to are the file they passed, byte for byte.

Every row of `tags.tsv` keeps its verdict and the reason given, refused ones included. To challenge a tag,
open a "Report a reading" issue with the verse and the reason.
