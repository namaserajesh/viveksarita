# Mundaka Upanishad: the whole text

The *Mundaka Upanishad* of the Atharvaveda: three Mundakas of two khandas each, 64 verses in the numbering of
Shankara's text, all stored, one file per khanda:

| Mundaka, khanda | File | Verses |
|---|---|---|
| 1.1, प्रथममुण्डके प्रथमः खण्डः | [`mundaka-1-khanda-1.md`](mundaka-1-khanda-1.md) | 9 |
| 1.2, प्रथममुण्डके द्वितीयः खण्डः | [`mundaka-1-khanda-2.md`](mundaka-1-khanda-2.md) | 13 |
| 2.1, द्वितीयमुण्डके प्रथमः खण्डः | [`mundaka-2-khanda-1.md`](mundaka-2-khanda-1.md) | 10 |
| 2.2, द्वितीयमुण्डके द्वितीयः खण्डः | [`mundaka-2-khanda-2.md`](mundaka-2-khanda-2.md) | 11 |
| 3.1, तृतीयमुण्डके प्रथमः खण्डः | [`mundaka-3-khanda-1.md`](mundaka-3-khanda-1.md) | 10 |
| 3.2, तृतीयमुण्डके द्वितीयः खण्डः | [`mundaka-3-khanda-2.md`](mundaka-3-khanda-2.md) | 11 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, run as one job as the build rules allow, on the
decisions recorded on GitHub issue #114 (Rajesh Namase, 2026-12-03: the 1910 Vani Vilas print of Shankara's text as the
base of the Katha, Mundaka, Prashna and Mandukya, with Roer's and Basu's prints as witnesses; Rajesh Namase, 2026-12-14:
"Proceed with #114"). Stage 3 (meanings) done 2026-12-14: every verse has our one-line English (see Meanings below).
The text is registered in `docs/texts.json` with `released: false`: no indexes, guide lines, introduction or cover yet.

**Name.** The print titles only the commentary (मुण्डकोपनिषद्भाष्यम्) and never the Upanishad on its own, so the
registry carries no Devanagari title for it (`sa: null`) until a print that names it is read.

**Layer.** Registered in the `reading` layer, so no verse is offered as guidance until a verse is chosen for the Guide
with a `Guide: yes` line.

**Three verses are also in the Vedic selection.** Mundaka 1.1.4, 1.1.5 and 3.1.6 were stored in
`../../vedic/upanishads.md` before this text existed, re-based there on the 1911 Basu print on 2026-11-21, and are cited
from there by MAP.md, its indexes and the guide (as "Mundaka Upanishad 3.1.6"). Those blocks stay where they are, as the
guide-layer copies, as with the Katha and Isha Upanishads; the verses here are separate blocks with their own ids
(`Mundaka 3.1.6`), so no citation changes.

## Numbering

Mundaka, khanda and verse (`Mundaka 3.1.6`), in the numbering of Shankara's text: 9 and 13 verses in the first Mundaka,
10 and 11 in the second, 10 and 11 in the third, 64 in all, the count expected (issue #114) and the count of Roer's,
Basu's and the Anandashrama prints. **The base print counts 65:** it sets ॥ ७ ॥ after the fourth line of 2.2.7 and
numbers the four lines that follow (मनोमयः प्राणशरीरनेता ...) as verse 8. Roer, Basu ("MANTRA 7 (continued.)") and the
Anandashrama print take the eight lines as one verse, so 2.2.7 is stored whole, with the print's ॥ ७ ॥ kept after its
fourth line, and the print's 2.2.9 to 2.2.12 are 2.2.8 to 2.2.11 here; each of those verses' Check line gives the
print's number. The well-known verse भिद्यते हृदयग्रन्थिः is therefore 2.2.8, as it is cited elsewhere.

The print sets no verse number at twelve verses (1.1.3, 1.1.6, 1.2.6, 1.2.12, 1.2.13, 2.1.4, 2.1.10, 2.2.5, 3.1.8,
3.2.2, 3.2.3, 3.2.4); they are numbered by their place, as the witnesses number them, and each Check line says so.

## Edition and conventions

- **Base:** the mantras of the Mundaka in the 1910 Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary, printed pp. 9 to 80. Only the mantra text is taken; the commentary is not stored.
- **Two reads.** Every verse was read from the page images twice, independently (2026-12-14): reader A and reader B,
  separate agents in fresh context, each given only the page images, the page map and the conventions, and neither seeing
  the other's transcription. Compared by script (ignoring spaces): the two reads match on 42 verses; on 20 more they agree
  on every letter and differ only at a damaged visarga or anusvara; they differ at a letter on 2 (see the corrections
  log), each settled by a third, enlarged look at the page and by the witnesses.
- **Marks the scan does not show.** The base print often prints no anusvara where the grammar and every witness have one
  (देवाना for देवानां, सबभूव for संबभूव), and often only one dot of a visarga or none. Both readers transcribed only what
  the page shows and listed each expected mark. A visarga of which one dot is printed is written ः. The missing marks
  are supplied in the stored text where the witnesses have them (an anusvara where a witness writes a class nasal or ꣳ):
  183 marks in 59 verses, each named on its verse's Check line. Each rests on Roer's print and Basu's, which agree,
  except three that rest on one of them because the other has a different word there (1.2.13 तां, 2.2.1 परं,
  3.2.6 परामृताः), as their Check lines say. A verse with a supplied mark is at most `witness-checked`, since the stored
  text then differs from what the page shows.
- **Vedic nasal sign:** the print writes ꣳ in यजूꣳषि (2.1.6); it is written ं, the library's rule outside the Isha
  Upanishad (`../../vedic/README.md`, Numbering and editions).
- **Spelling, word division and avagraha follow the print** (तदेतदृचाभ्युक्तम्, परमऋषिभ्यः), and so do its pausa forms
  where words stand apart (स्वाद्वत्ति / अनश्नन् in 3.1.1). The witnesses differ in spelling throughout: Roer doubles
  consonants after a reph (कर्म्म, सूर्य्य), writes class nasals for anusvara and व for ब; Basu writes ꣳ before
  sibilants. Such differences are not listed one by one; a Check line names only readings that differ in words.
- **Line breaks** follow the print: most verses in four lines, the prose ones and the longer ones in two, three or more.
  A hyphen at a line end is the print's; the print also breaks a word across a line without one (1.2.1 यान्यपश्यं /
  स्तानि, 1.2.9).
- **Marks:** each verse ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number is
  missing; the print's dandas inside a verse are kept. 3.2.10 keeps its opening तदेतदृचाभ्युक्तम्, which the print sets
  in the mantra type, and 3.2.11 its repeated closing नमः परमऋषिभ्यः, which marks the end of the text.
- **Not stored:** Shankara's commentary and the colophons of each khanda and Mundaka.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 5 (Mundaka, Mandukya and Aitareya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910, archive.org `wg1060` (edition `vani-vilas-sankara-works-5-1910`), the Mundaka mantras on printed pp. 9 to 80 (leaves 28 to 99), read from the page images (JP2, about 1,600 px wide) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Mundaka mantras on PDF pp. 267 to 330, page images read once | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Mundaka on PDF pp. 220 to 293, page images read once | Public domain; Madhva's recension, whose variants are recorded and never adopted |
| Meanings | MM and Roer, read whole from their text layers (see Meanings) | Public domain; checked against, no wording copied |
| Witness (ten verses) | *Mundakopanishad* with Shankara's commentary, Anandagiri's gloss and Shankarananda's Dipika, Anandashrama Sanskrit Series 9, Poona, 1935 reprint, archive.org item `Anandashram_Samskrita_Granthavali_Anandashram_Sanskrit_Series`, file ASS_009 (the GQ scan), 1.1.2, 1.2.2, 1.2.4, 1.2.10, 2.1.6, 2.2.2, 2.2.3, 2.2.7, 3.1.10 and 3.2.11 on PDF pp. 8 to 50, page images read once | Compared only, nothing copied: the 1935 reprint is not treated as public domain |

No e-text was used: GRETIL has no Mundaka file at the address its Katha file uses (checked 2026-12-14), so the places
where a mark is missing were found from the two reads' own lists and the witnesses alone. Sanskrit Wikisource's Mundaka
page copies a restricted e-text (`../../vedic/README.md`, Sources and rights) and was not used.

## Verification

| Status | Count |
|---|---|
| print-checked | 2 (both reads match letter for letter, no mark supplied, no correction: 1.1.4, 2.1.9) |
| witness-checked | 61 (a supplied mark, a damaged mark the reads took differently, or a letter settled from the witnesses) |
| single-source | 0 |
| doubtful | 1 (2.2.3: संदधीत in the base, read with its commentary, against सन्धीयत in Roer and Basu and संधयीत in the Anandashrama print; see its Check line) |

By khanda: 1.1, 1 print-checked and 8 witness-checked; 1.2, 13 witness-checked; 2.1, 1 and 9; 2.2, 10 witness-checked
and 1 doubtful; 3.1, 10 witness-checked; 3.2, 11 witness-checked.

**Recorded readings of the witnesses, the base kept.** Where Roer and Basu both differ from the base in words, the
Anandashrama print was read and agrees with the base each time: 1.1.2 सत्यवहाय (both witnesses सत्यवाहाय, which
Anandashrama records from one manuscript); 1.2.2, the verse ending प्रतिपादयेत् (both add श्रद्धया हुतम्, which
Anandashrama records from one manuscript); 1.2.4 विश्वरुची (both विश्वरूपी); 1.2.10 हीनतरं वा (both हीनतरं च); 2.1.6
संवत्सरश्च (both संवत्सरं च); 2.2.2 यदणुभ्योऽणु च (both without च); 3.1.10 जयते (both जायते). Roer alone (Shankara's
text): 1.1.4 वेदितव्य (a slip); 1.2.1 स्वकृतस्य (unclear on the scan); 2.2.5 अस्मिन्; 3.2.3 वृणुते in the last line;
3.2.10 जुह्वते. Basu alone (Madhva's text): 1.2.13 without तां; 2.1.5 समिधो ऽयश्च; 2.1.10 विकरतीह; 3.1.1 सखायः; 3.2.3
तनुं; 3.2.6 परामृतात्; 3.2.8 विमुक्ताः; 3.2.9 तरति once; 3.2.10 तदेष श्लोकः printed as an alternative to the opening.

## Meanings

Each verse carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against two public-domain translations: F. Max Müller, *The Upanishads* part 2, Sacred Books of the East
15 (Oxford, 1884), the Mundaka on printed pp. 27 to 42 (archive.org `p2upanishads00mluoft`), cited below as MM; and E.
Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa, Katha, Prasna, Mundaka and Mandukya Upanishads*, Bibliotheca
Indica 15 (Calcutta, 1853), the Mundaka on printed pp. 150 to 164 (archive.org `10248668bsb`), which follows Shankara's
commentary and is cited as Roer. Both were read whole from their text layers. No wording is taken from either, and no
translation still in copyright was consulted. Both number the verses as stored here (64; MM and Roer take 2.2.7 as one
verse).

Conventions: as for the Katha Upanishad. The speaker is named in parentheses only where the selection's copy names one
(1.1.4); "my dear" renders सोम्य; आत्मन् is "self" and the self is "it"; ब्रह्मलोक is "the world of Brahman" (the plural,
in 3.2.6, "the worlds of Brahman") and Brahma's heaven in 1.2.6 "the world of Brahma", as the offerings call it. Where
the Sanskrit's pronoun is masculine but refers to anyone (1.2.3, 1.2.12, 3.1.2, 3.1.10), the line says "that person",
"the seeker" or "they".

**Verses also elsewhere in the library.** 1.1.4, 1.1.5 and 3.1.6 keep the Vedic selection's approved English word for
word, the speaker note of 1.1.4 included. Three verses are also in the Katha Upanishad and keep its English word for
word: 1.2.8 (Katha 1.2.5, the blind led by the blind), 2.2.10 (Katha 2.2.15, "The sun does not shine there") and 3.2.3
(Katha 1.2.23, "This self is not won by teaching"); the Sanskrit differs only in spelling or sandhi.

**Where the verse is ambiguous or the line rests on Shankara's commentary** (our line gives the plainest sense the
words defend, and the stored text is Shankara's):

- **1.1.2:** परावराम्, "handed down from teacher to teacher", the first of the two senses Shankara gives (Roer's note);
  the second is "the higher and the lower". MM has "in succession".
- **1.1.8:** सत्यम्, "the elements", as Shankara explains it (MM's note). कर्मसु चामृतम्, "in works
  the deathless, their fruit": Shankara takes the deathless as the lasting result of works.
- **1.1.9:** "this Brahman" is, for Shankara, Hiranyagarbha, the first-born creator (MM's note); the line keeps the
  Sanskrit's words.
- **1.2.1:** त्रेतायाम्, "in the threefold Veda", the sense MM prefers in his note and close to one of Shankara's two
  readings, the rites of the three priests of the three Vedas (Roer's note); MM's and Roer's main text have the Treta
  age. सत्यकामाः, "you who seek their true fruit", as Shankara reads it; MM has "lovers of truth".
- **1.2.4:** विश्वरुची, "shining every way", the stored reading; Roer's and Basu's prints read विश्वरूपी, "of every form",
  which MM and Roer translate.
- **1.2.7:** "the eighteen forms": Shankara counts the sixteen priests, the sacrificer and the sacrificer's wife; MM
  doubts it. The line keeps the number without the gloss.
- **2.1.5:** सोमात्पर्जन्यः, "from the moon, the rain cloud", as Shankara reads the five fires; MM has "rain".
- **2.1.8:** the seven प्राणाः are the senses (the seven openings of the head), as Shankara, MM and Roer all take them.
- **2.2.3:** the stored संदधीत (doubtful) and the witnesses' सन्धीयत and संधयीत all mean "set (the arrow) on (the bow)",
  so the line holds for every reading.
- **3.1.4:** नातिवादी, "talks no more of other things", Shankara's sense; MM's "not a talker only" reads it the other way.
- **3.2.1:** पुरुषम्, "that person", the knower of the self, as Shankara takes it (MM's note), not the highest person.
- **3.2.4:** अलिङ्गात्, "without the mark of renunciation", as Shankara reads it; MM has "without right meditation", Roer
  "by knowledge unattended by devotion".
- **3.2.10:** शिरोव्रत, "the vow of the head", the Atharvaveda students' rite of carrying fire on the head (MM's and Roer's
  notes); the line keeps the name.

## Index A, Index B and lines not to use in groups

None yet. Choosing lines for the Guide, with their indexes and cautions, is stage 4.

## Corrections log

- **Ingest, two reads (2026-12-14):** reader A and reader B, fresh-context agents, read every mantra from the page images
  of the base, one Mundaka each, each without seeing the other's work, after a page map (verse to leaf) was drawn from the
  scan's OCR, used only to find the pages. Compared by script, ignoring spaces: 42 verses match letter for letter, 20
  differ only at a damaged visarga or anusvara (one reader wrote the single printed dot as a mark, the other noted it and
  wrote none), and 2 differ at a letter:
  - **2.1.6:** reader A read ऋतवो, reader B क्रतवो. A third, enlarged look, against the same page's ऋ (in the
    commentary's ऋच) and क्र (in क्रमेण), shows ऋ: the print's misprint. क्रतवो stored, as Roer, Basu and the
    Anandashrama print read.
  - **3.2.11:** reader A read ऋषिराङ्गिराः, reader B ऋषिरङ्गिराः. A third look shows the long ā: a misprint. ऋषिरङ्गिराः
    stored, as Roer, Basu and the Anandashrama print read.
- **Misprints both readers saw, corrected (2026-12-14):**
  - **2.2.7:** व्योमन्यात्मा, a letter short of the locative व्योम्नि, corrected to व्योम्न्यात्मा from Roer, Basu and the
    Anandashrama print.
  - **2.2.3:** सदधीत, with no anusvara, written संदधीत, the form Shankara's commentary on the same page glosses (सदधीत
    सधान कुर्यात्, that is संदधीत संधानं कुर्यात्) and a written reading the Anandashrama print records in a footnote. No
    independent witness's main text has it (Roer and Basu सन्धीयत, Anandashrama संधयीत), so the verse is `doubtful`.
  Each verse is at most `witness-checked`, since the base differs at that letter.
- **Not corrected, after a first look:** 1.1.2 सत्यवहाय, which Roer and Basu read सत्यवाहाय, looked like a misprint until
  the Anandashrama print showed the same reading in its main text; the base is kept.
- **Numbering:** the base's verses 2.2.7 and 2.2.8 stored as one verse 2.2.7, and its 2.2.9 to 2.2.12 as 2.2.8 to 2.2.11
  (see Numbering).
- **Conventions applied to the print** (listed under Edition and conventions): 183 anusvara and visarga marks supplied
  from the witnesses; ꣳ written ं; verse numbers written ॥ N ॥, twelve of them missing in the print.

## Not yet done

- **Indexes and cautions (stage 4), and the fresh-context review (stage 5).**
- **2.2.3:** whether Shankara's text read संदधीत (the base's commentary) or संधयीत or सन्धीयत is open; another print of
  Shankara's commentary would settle it.
- **Introduction and release:** a hand-written introduction before release; release is then a change of `released` to
  true in `docs/texts.json`.
- **Cover:** none painted; the shelf shows the cover drawn from the text's own numbers (`cover: null`).
