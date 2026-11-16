# Changelog

All notable changes to this library. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Astrology and prediction: 15 passages on what the scriptures say about the stars, auspicious times and
  foretelling. The Vedanga Jyotisha's praise of jyotisha as the reckoning of time for the rites (35, 36);
  the Mundaka and Chandogya Upanishads ranking it with all learning below self-knowledge (Mundaka 1.1.4,
  1.1.5; Chandogya 7.1.2 to 7.1.4); Brihadaranyaka 4.4.5, "as one acts, so one becomes"; two new
  selections, the Arthashastra (9.4.25, 9.4.26: the man who keeps asking the stars) and the Yoga Vasistha
  (2.6.4, 2.6.35, 2.8.18, 2.8.19, 2.9.16: destiny as past effort). Each passes all five stages, with
  Index A and B rows, do-not-use entries and a MAP row, "Tempted to decide by horoscope or auspicious
  times" (Private).
- A 56th idea, `jyotisha` (Astrology and prediction), and `concept_review.py` append passes, which tag new
  verses without rebuilding `tags.tsv`: the existing rows stay byte for byte, and the earlier audits carry
  forward by SHA-256. This pass: 17 tags accepted, the audit judged all 17 correct and caught 6 of 6 hard
  decoys; 10 reach the graph, the rest sitting on verses flagged for what they say.

### Changed
- Arthashastra 9.4.25 and 9.4.26 rest on R. Shama Sastri's public-domain 1919 print, and Brihadaranyaka
  4.4.5 on the 1916 Panini Office print (read twice, now `print-checked`); their first bases were copies
  of non-commercial e-texts, which CONTRIBUTING rule 4 keeps out. Arthashastra 9.4.25 is `doubtful`: one
  word of the print is Sanskrit in neither reading.

## [1.1.0] - 2026-11-15

### Changed
- Life guidance is now the library's main aim (Rajesh Namase, 2026-11-15); replying in a group is one
  feature. `MAP.md` opens with "What are you facing?" and 14 life themes (decisions, fear, grief, a
  restless mind, work, purpose, desire, pride and envy, family, money, aging and death, discipline,
  mistakes, success), built from the texts' Index A and B lines; the group themes follow.

### Added
- Ideas: 55 Sanskrit ideas (`docs/concepts/vocabulary.tsv`), including fear, grief, the restless mind and
  one's own path, tagged on verses by a propose, attack and adjudicate review (`tools/concept_review.py`,
  `docs/concepts/README.md`), with planted decoys and an independent audit per pass; 2,169 tags reach the
  graph. Lines flagged for caste, gender, birth, threats or insults never get an idea.
- A graph of the library: `tools/build_graph.py` reads MAP.md, the verse files, the indexes and the
  sayings and writes `docs/graph.json` (every edge labeled text, derived, editorial or reviewed) and
  `docs/README.md` (Mermaid diagrams of feelings, chains, arcs and repeated lines). Repeated Sanskrit
  lines are found by a fixed 4-gram rule with two negative controls. CI fails when the graph is stale.
- `docs/index.html`: an explorer served by GitHub Pages. Start from a feeling, a theme, a chain or a
  search, and follow each link with its basis, status and group-safe mark.

## [1.0.0] - 2026-11-15, Initial public release

### Added
- Four texts in full, verse by verse: the Bhagavad Gita (700 shlokas), the Uddhava Gita (1,040 verses),
  Chanakya Niti (343 verses) and Vidura Niti (558 verses).
- Three selections: Krishna Niti, Krishna's counsel in the Mahabharata (570 blocks); the Ramayana's counsel
  passages, from the Kachchit sarga, Maricha, Vibhishana and the refuge council (323 verses); and 37 Vedic
  and Upanishad lines.
- 3,572 verse blocks in all, with the Sanskrit checked against independent witnesses, our own one-line
  English meanings, situation indexes (Index A and B) and a do-not-use list for each text.
- Status words on every verse (`print-checked`, `witness-checked`, `single-source`, `doubtful`), each with
  a written test in `scriptures/README.md`; only the first two may be quoted in a group.
- `MAP.md`: situations in 14 themes, each mapped to the best line across the texts plus a saying for a
  mixed group, with group-safe rows marked; also a "How do you feel?" entry point, cause and effect chains,
  dialogue arcs, a never-quote list and checks before posting.
- `sayings/`: short lines sorted by tradition (Marathi saints and proverbs, Hindi and English proverbs,
  Sanskrit one-liners, Thirukkural, Rahim and Kabir, Greek and Western, Stoic, Chinese, Buddhist, modern
  essayists), each with its source and a verification status, plus a list of misattributed quotes.
- `words/word-bank.md`: 28 uncommon English words with meanings and example sentences.
- Two checkers: `tools/check_index.py` (every quoted line occurs verbatim in its source, status words,
  index rules) and `tools/check_meter.py`, with accepted warnings recorded in `tools/known.py`.
- Contributor files: `LICENSE` (CC BY-SA 4.0), `tools/LICENSE` (MIT), `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1), `SECURITY.md`, issue forms, a pull request template and
  a CI job running both checkers on every pull request.
