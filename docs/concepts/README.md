# Ideas: how verses get their idea tags

The graph links verses to 51 Sanskrit ideas (`vocabulary.tsv`: anger, forgiveness, greed, right conduct,
self-control, the right time, detachment and so on). The vocabulary is curated by hand and can be edited
like any other file. The tags come from a review modeled on the VedAnvaya write-up's propose, attack and
adjudicate courtroom (Rajesh Namase, 2026-11-15), run with `tools/concept_review.py`:

| Step | Who | What it may never do |
|---|---|---|
| 1. Propose | One model agent per chunk of verses | Write into the graph; tag without copying the Sanskrit word that carries the idea |
| 2. Attack | A separate agent per chunk, judging every tag mixed with planted decoys it cannot tell apart | See which rows are decoys or who proposed what |
| 3. Adjudicate | A fixed rule in `concept_review.py adjudicate` | Accept a tag the attacker rejected, whose evidence word is not in the verse, or from a chunk whose attacker accepted more than 10% of the decoys |
| 4. Audit | A fresh agent judging a random sample of accepted tags plus hard decoys (a real word of the verse paired with a far idea) | Ship tags when the sample's precision is below 90% or a hard decoy got through |

`tools/build_graph.py` reads only `accepted` rows of `tags.tsv`, and only when `review.json` records a
passed audit. It also never attaches an idea to a verse flagged for caste, gender, sexual content or
insult to a group, so such lines are never offered as guidance under an idea.

## The 2026-11-15 run

| Measure | Result |
|---|---|
| Verses read | 3,572, in 7 chunks |
| Tags proposed | 2,590 |
| Decoys planted / accepted by attackers | 312 / 0 |
| Tags accepted | 2,553 (37 refused) |
| Tags in the graph | 2,345 (208 sit on verses flagged for caste, gender or group insult and are left out) |
| Audit sample precision | 191 of 200 = 95.5% (95% CI 92.6% to 98.4%) |
| Hard decoys caught by the auditor | 25 of 25 |

**What the decoy check did not prove.** The first-round decoys used a random word of the verse as their
evidence, so attackers could spot them by the throwaway word; they caught every decoy but also accepted 99%
of real tags. The independent audit with hard decoys is the real test of judgment, and the numbers above
come from it. Most audit errors were virtues named inside lists (sacrifice types, caste natures); the caste
lists are now excluded by the rule above. Keyword overlap: 1,202 accepted tags also match a simple Sanskrit
keyword baseline and 1,351 do not (the baseline is a comparison, not a test).

Every row of `tags.tsv` keeps its verdict and the reason given, refused ones included. To challenge a tag,
open a "Report a reading" issue with the verse and the reason.
