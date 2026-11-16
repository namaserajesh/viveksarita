# Yoga Vasistha: a selection

The *Yoga Vasistha* (also *Vasistha Ramayana*, *Maha Ramayana*), Vasistha's teaching to Rama, ascribed to Valmiki.
Stored: 5 verses from book 2 (मुमुक्षुव्यवहारप्रकरणम्) on effort and destiny, in one file,
[`mumukshu-2-6-9.md`](mumukshu-2-6-9.md): 2.6.4, 2.6.35, 2.8.18, 2.8.19 and 2.9.16. Added 2026-11-16 for the astrology
and prediction passages, alongside the Vedanga Jyotisha (`../../vedic/vedanga-jyotisha.md`) and the Arthashastra
(`../../niti/arthashastra/`).

**Why a separate folder.** The Yoga Vasistha is a Vedanta work, not part of Valmiki's Ramayana as the library stores it,
and its verses are cited by bare numbers (2.6.4) just as the Ramayana's are (2.100.4); in `../../ramayana/` the two
sets of keys would collide. `vedanta/` is a new group.

**Build status.** Stages 1 and 2 (ingest and check) are done: the Sanskrit and its status words. Meanings (stage 3),
indexes, the do-not-use list and MAP rows (stage 4) and the fresh-context review (stage 5) are not done yet, so nothing
here is ready to quote in a group.

## Numbering: the vulgate, with Moksopaya cross-references

Cited by the vulgate (the text printed by the Nirnaya Sagar Press with the *Vasisthamaharamayanatatparyaprakasha*
commentary, ed. Wasudev Laxman Shastri Pansikar) as book.sarga.verse: **2.8.18** = book 2 (मुमुक्षुव्यवहारप्रकरणम्),
sarga 8, verse 18. The base Wikisource pages follow the same numbers, apart from one slip (two verses numbered ५ in
sarga 8; from verse 7 on the numbers match the print).

The *Moksopaya* is the older Kashmiri recension of the same work, edited critically by Walter Slaje and colleagues
(Wiesbaden, 2011 onward). Its verses are divided and numbered differently, and its wording often differs:

| Vulgate | Moksopaya | Difference |
|---|---|---|
| 2.6.4 | 2.6.4 | None |
| 2.6.35 | half of 2.6.32 (and words of 2.6.33) | First half has no match; second half reads तच्चेत् for तद्वै |
| 2.8.18 | 2.8.17 | यस्यास्ति for यस्याति |
| 2.8.19 | 2.8.18 | None |
| 2.9.16 | 2.9.16 | इह for दृढं, हि for इह |

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | Sanskrit Wikisource, fetched 2026-11-16: योगवासिष्ठः/प्रकरणम् २ (मुमुक्षुव्यवहारप्रकरणम्)/सर्गः ०६ (rev. 108349), सर्गः ०८ (rev. 108351), सर्गः ०९ (rev. 114402) | CC BY-SA 4.0 (Wikimedia text license); stored with this attribution. The Wikisource index page says books 1 to 5 came from unproofread scan text, so every stored word was compared with the print |
| Vulgate print | *The Yoga-Vasistha of Valmiki*, Part I, Nirnaya Sagar Press, Bombay, ed. W. L. S. Pansikar, archive.org `TheYogaVasisthaOfValmikiINirnayaSagarPress`, scan text | Read once to compare; nothing copied beyond what the base already holds |
| Moksopaya critical edition | GRETIL `sa_mokSopAya` (Slaje, Krause-Stinner and others, *Anonymus Casmiriensis: Mokṣopāya*, Historisch-kritische Gesamtausgabe 1, Wiesbaden 2011, for book 2) | CC BY-NC-SA 4.0; read to compare and for its numbers, never stored |

## Verification

| Status | Count |
|---|---|
| print-checked | 0 |
| witness-checked | 5 |
| single-source | 0 |
| doubtful | 0 |

No verse is print-checked: the print was read once, in its scan text, which garbles letters but shows the words and the
verse numbers. Every verse agrees with the vulgate print under the same number. The Moksopaya readings are a different
recension: where they differ they are recorded on the Check line and the vulgate reading is kept (the
`scriptures/README.md` test for `witness-checked` allows a recorded variant of another recension). For 2.6.35 the
first half has no Moksopaya counterpart, so its only witness is the vulgate print.

`tools/check_meter.py` flags none of the five verses: each line has 16 syllables (anustubh).

## Corrections log

None: every stored word is as on the base pages.

## Not yet done

- Meanings (stage 3), checked against a public-domain translation (Vihari-Lala Mitra, *The Yoga-Vasishtha Maharamayana
  of Valmiki*, 1891 to 1899).
- Index A and B, the do-not-use list and MAP rows (stage 4).
- A fresh-context review (stage 5).
