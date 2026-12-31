# Garuda Purana (the reading shelf: not yet checked)

The whole book in Sanskrit, copied from Sanskrit Wikisource, one file per chapter: Achara kanda (240 chapters), Preta kanda
(49) and Brahma kanda (29), 12,010 numbered verses as the source numbers them. A trial of the reading shelf (GitHub issue
#234; Rajesh Namase, 2026-12-31): one book, built in preview builds only (`released: false` in `shelf/books.json`).

**Never quote from here.** No line has been checked, no line has an English meaning, and none may reach an answer, a topic,
the graph, the search or the map. `tools/check_shelf.py` holds every build to that. A line leaves the shelf only by being
read from a printed book under the rules of issue #234 and stored in an ordinary text, as chapter 1.108 was
(`scriptures/niti/garuda-niti-sara/`).

## Source and license

Sanskrit Wikisource, [गरुडपुराणम्](https://sa.wikisource.org/wiki/गरुडपुराणम्), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Each file names its page, the version copied and that version's date. Where the wiki's own typists took the text from is
not stated on the pages read here.

Copied by `python3 -I -B tools/shelf_import.py garuda-purana`. It takes wiki markup away and changes no letter, so the
source's slips are still in the text. Left out: 318 page headers, 318 category lines, 208 running titles, 13 footnotes, 10
outside links, 10 pictures or sounds and 1 editor's note. One editor's cross-reference, set inside verse 1.23.40, is still
there, and 48 lines hold a question mark the source's typists left.

## How far the text can be trusted

Three chapters were compared with page images of the 1906 Khemraj print (archive.org), verse by verse: 1.108, read for the
library in December 2026, and 1.18 and 3.8, each read once by a reader who had not seen this text. Doubling, nasals and
similar spelling are counted apart from real differences.

| Chapter | Verses | Same in every letter | Spelling only | Letters differ | Missing |
|---|---|---|---|---|---|
| Achara 18 | 20 | 10 | 1 | 9 | 0 |
| Achara 108 | 29 | 10 | 11 | 8 | 0 |
| Brahma 8 | 17 | 3 | 13 | 1 (at a worn letter of the print) | 0 |
| Together | 66 | 23 | 25 | 18 | 0 |

So about one verse in four (18 of 66) has at least one letter that is not the print's, for example गतिं for गीतं (1.18.10) and
नैवद्यं for नैवेद्यं (1.18.9), and in 1.108.21 it is the print that slips. The print's own oddities (पूजेयं 1.18.17, यमनां 1.18.18)
are here too, so the source was probably typed from this print or one like it (inferred). A comparison with it therefore
shows typing slips and never the slips of the print itself. Three chapters of 318 are a sample, not a measure of the whole.

## Numbering in the source

Kept as found. No verse is known to be lost, because these gaps are slips of the numbers; whether whole verses are missing
can only be seen against a print.

| Chapter | What the source has |
|---|---|
| Achara 116 | The whole chapter twice on one page, its closing line too |
| Achara 209 | The page also holds seven verses of chapter 210, which stand on their own page as well |
| Achara 238 | Ends on ten verses numbered 239.1 to 239.10; the page of chapter 239 has other verses under those numbers |
| Achara 1, 160, 211 | Two verses numbered 1 |
| Achara 23 | Verse 40 is followed by an editor's note on its line |
| Achara 126 | No closing line |
| Achara 207 | Verse numbers without dandas |
| Preta 35 | Verses 42 and 43 twice |
| Brahma 10, 13 | A verse 28 and a verse 5 with the number in brackets on a line of its own, after the next number |
| Brahma 26 | Verse 76 without the danda before its number |
| Brahma 28 | Verse 130 printed as 1130 |
| Brahma 29 | Verse 18 twice |
