# Narayana Upanishad: the whole text

The *Narayana Upanishad*: 5 passages in prose, with half a verse set into 4, in one file,
[`narayana.md`](narayana.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and there is no MAP candidate. Stage 5 (a fresh-context
review) done 2026-12-29. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text नारायणोपनिषत्, and that is the registry's Devanagari title, which the English
title follows. The 1925 Nirnaya Sagar print adds ॥ १८ ॥, its number in that book, and closes the text इति
नारायणोपनिषत्समाप्ता. The base print has no closing line that names the text; its commentary counts it as the 18th of
the 108. Each of 1 to 4 calls itself the head (शिरस्) of one Veda: the Rigveda, the Yajurveda, the Samaveda and the
Atharvaveda. The Mahanarayana is another Upanishad and is not in this library.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This short Upanishad calls Narayana the source of all things and counts out his mantra, a sacred formula for
> reciting (1 to 5). It says that Narayana wished to create creatures, and that breath, mind, the senses, space, air,
> fire, water and earth, the gods Brahma, Rudra, Indra and Prajapati, the groups of gods called the Adityas, the
> Rudras and the Vasus, and all the meters of verse are born from him, go on from him and dissolve in him (1). It says
> that Brahma, Shiva, Shakra (Indra), time and every direction are Narayana, that he alone is all that has been and
> will be, the one God with no second, and it promises that whoever knows this becomes Vishnu, another name of
> Narayana (2). That is the belief of the text, and we do not promise it. It then counts out the mantra of eight
> syllables, Om namo narayanaya, "Om, homage to Narayana", and promises one who studies it a full span of life, the
> state of Prajapati, more wealth, lordship of cattle and then deathlessness (3). That is not true of life, wealth or
> cattle: studying a mantra gives no one a longer life or more wealth. The text says that Om is made of the letters a,
> u and m, that a yogi, one who practices meditation, is freed by uttering it from the bondage of birth, and that one
> who meditates on the mantra will go to the dwelling of Vaikuntha, the heaven of Vishnu (4). We do not promise
> deathlessness, freedom from birth or Vaikuntha; these are the text's words about what lies beyond death. It calls
> the son of Devaki, that is Krishna, "devoted to Brahmins", the priestly caste. That singles out one caste; no one is
> worth more by birth. It calls the one Narayana, who stands in all beings, the cause that has no cause, the supreme
> Brahman, the highest reality (4). Each of these four passages is called the head of one Veda (1 to 4). The text says
> that study in the morning, in the evening and at midday destroys sin, even the five great sins, and that whoever
> knows it gains the merit of reciting all the Vedas and reaches union with Narayana (5). That is not true of sin:
> reciting a text does not undo a wrong deed. We do not promise the merit or the union.

## Numbering

By passage number (`Narayana 4`). The base print (Adyar, 1923) divides the text into four khandas, each with a closing
line, and sets no passage numbers. The first three khandas are one passage each, 1 to 3; the fourth stands in two
pieces with commentary between them, 4 and 5. The numbers are ours, by that order. The 1925 Nirnaya Sagar print cuts
the text at the same places, numbers 1 to 4 as here and leaves 5 without a number.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 167, 169 to 171 and 173. It is chosen as the base because it is the print with the
  commentary, whose glosses settle doubtful words, and the two reads of it agree on every letter. The 1925 Nirnaya
  Sagar print has the whole text too, with eight differences in words, two of them plain slips and one the ॐ it sets
  before the text; it has the better form of the one word corrected here (3), and it prints the whole verse of which 4
  has only half.
- **The scan.** Read from archive.org `wg1248`, leaves n192, n194 to n196 and n198 (leaf = printed page plus 25). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 5 passages.
- **Slips of type corrected,** each named, with its ground, on its Check line: 3 नारायणस्याष्टाक्षरं, printed
  नारायणास्याष्टाक्षरं. A letter is corrected only where the print's letters cannot be read as they stand. Everything
  else is the base print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु), the closing lines of the four khandas
  (इति प्रथमः खण्डः and so on), the editor's topic headings above the passages (the first is नारायणात्
  सर्वचेतनाचेतनजन्म), his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing line;
  and, from the 1925 Nirnaya Sagar print, the verse between its heading and its chant (मायातत्कार्यमखिलं and so on),
  the chant before and after the text (ॐ सहनाववत्विति शान्तिः), the ॐ that opens 1 (it is on the Check line) and its
  closing line (इति नारायणोपनिषत्समाप्ता).
- **What only one print has:** the second half of the verse in 4, ब्रह्मण्यः पुण्डरीकाक्षो ब्रह्मण्यो विष्णुरच्युत, is
  in the 1925 Nirnaya Sagar print and in Atmabodha 1.3; the base print gives it only in a footnote, as the reading of
  the printed book.
- **A place where the prints say different things:** in 4 the base print has तानेकधा समभवत्, which we read as "brought
  these together as one", and the 1925 print ता अनेकधा समभवत्, "in many ways".
- **Words the commentary speaks of and neither print has:** the commentary explains इत्युपनिषत् at the end of 5; the
  text of both prints ends with य एवं वेद.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 167, 169 to 171 and 173, read from the page images of archive.org `wg1248` (leaves n192, n194 to n196 and n198) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 135 and 136 (leaves n147 and n148; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers. The place in the Aitareya Brahmana that the note
on 4 names was read on the page image of Theodor Aufrecht's edition (Bonn, 1879, printed p. 154, archive.org
`india.history.resource.85703`), for the reference only.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 5 (the witness differs in words, with the base kept and the reading on the Check line; or, in 3, the print has a slip of type) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 4, 5. Each reading is on that passage's Check
line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: ब्रह्मण्य is "devoted to Brahmins"; निष्कलङ्क is "without blemish"; निराख्यात is "beyond
telling"; विज्ञानघन is "a solid mass of understanding"; श्रीमत्, श्री before a name is "revered"; प्रजाः is
"creatures"; शक्र is "Shakra"; अमृतत्व is "deathlessness". The library's shared choices hold for प्राण "breath", पुरुष
"person". Words in parentheses are supplied.

**Words shared with other stored texts.** In 1 the words from मनः सर्वेन्द्रियाणि to विश्वस्य धारिणी are those of
Mundaka 2.1.3, with the same English; Kaivalya 15 has them with ज्योतिरापश्च पृथ्वी. The words Let me create creatures
(प्रजाः सृजेयेति) in 1 also stand in Krishna 27, with the same English. The words यद्भूतं यच्च भव्यम् in 2 are those
of Shvetashvatara 3.15 and Subala 6.7, which say of the person (पुरुष एवेदं सर्वम्) what is said here of Narayana. In
3 the words from अनपब्रुवः to गौपत्यं stand in Bhasmajabala 1.11, with the same English. Tarasara 1.5 counts the
syllables of the same mantra in the same way and calls it, too, the eight-syllabled one of Narayana. Bhasmajabala 2.4
builds the mantra of Shiva in the same way, with Om first and namah after it. Most of 4 is also Atmabodha 1.1 to 1.4:
the inner bliss, the three letters, the mantra and the dwelling of Vaikuntha (1.1), the gleam like lightning (1.2),
the verse ब्रह्मण्यो देवकीपुत्रो (1.3, which has all four quarters) and the one Narayana in all beings (1.4). The
English follows the lines there where the words are the same. The two sentences on morning and evening in 5 are those
of Ganapati 16, in the other order, and of Akshamalika 16.

Notes on single lines:

- **1:** The run from breath to the earth carries the words of Mundaka 2.1.3 (it also stands in Kaivalya 15). "(are
  born)" before the twelve Adityas: the commentary carries the verb जायते over to every item. प्रवर्तन्ते is "go on":
  the commentary takes it of the time while the world stands, each thing on its own path. छन्दांसि is "meters", as in
  the commentary (Gayatri and the rest). एतदृग्वेदशिरोऽधीते has no stated subject, so "one"; the commentary supplies
  यः and a result: whoever studies this head of the Rigveda becomes Narayana, the Lord of all.
- **2:** Shakra is Indra. निर्विकल्प is "free of imagining", as in Adhyatma 2.63. निराख्यात, "beyond telling", is
  literally "not told of", that which no name reaches. The commentary says that the repetition at the end shows
  reverence.
- **3:** The mantra is Om namo narayanaya, "Om, homage to Narayana"; the words are left in Sanskrit here because the
  syllables are being counted. The print has नारायणास्य at its first place, a slip of type, corrected here to
  नारायणस्य, as the next sentence, the commentary and the 1925 print have it. The run from अनपब्रुवः to गौपत्यं stands
  in Bhasmajabala 1.11 and carries its words. The commentary explains some of them differently: अनपब्रुवः as "without
  ill fame", गौपत्यं as rule over the whole earth, and प्राजापत्यं as the world of Brahma after death; it gives these
  fruits to one who murmurs the mantra with desire, and deathlessness, through knowledge, to one without desire.
- **4:** Most of this passage stands in Atmabodha 1.1 to 1.4 and carries its words. तानेकधा समभवत्: तान् is an object,
  so the verb is taken as "brought together", with "(It)", the pranava or Brahman, supplied; the commentary first
  divides the letters into fifteen measures and then quotes the words as the name Om of Brahman, which points to "in
  many ways", the sense of the 1925 print's ता अनेकधा. The line reads तान् एकधा, and follows the older form of the
  sentence in Aitareya Brahmana 5.32, which has समभरत्, "brought together" (printed p. 154 of the edition of Theodor
  Aufrecht, Bonn, 1879). "(of the heart)" is from the commentary, for which the dwelling of Vaikuntha is this very
  lotus of the heart. ब्रह्मण्य is "devoted to Brahmins", as in Atmabodha 1.3; the commentary explains it as the one
  whose own self is those who know Brahman. The print has only the first half of the verse of Atmabodha 1.3; its
  footnote and the 1925 print give the second half. "Supreme" for परं is the word of Atmabodha 1.4; elsewhere in this
  group it is "highest". अथर्व is the Atharvaveda.
- **5:** Much of this stands in Ganapati 16 and carries its words. पापोऽपापः is read with the commentary: even one who
  has done great wrong becomes free of sin. The commentary gives the fruits after the midday study to one who recites
  the text, and again to one who "knows this"; the line puts य एवं वेद first because English needs it there. The
  commentary also explains the words इत्युपनिषत्, which neither print has.

Places marked as uncertain:

- 3: अनपब्रुवः and गौपत्यं. The commentary's glosses (without ill fame; rule over the whole earth) differ from the
  stored line for the same words in Bhasmajabala 1.11. The stored words were kept and the glosses put in the note.
- 4: तानेकधा समभवत्: an object with a verb that normally has none. Chosen: (It) brought these together as one. One
  could also read: these came together as one. The 1925 print has ता अनेकधा, "in many ways", and the commentary points
  that way too; the older sentence, in Aitareya Brahmana 5.32, supports the line.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Narayana Upanishad praises
   Narayana as the one God, in whom the other gods have their source, and it rests on the Upanishads' own belief; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`narayana.md`](narayana.md),
   copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out), and give the reference and our
   meaning in the same message. Quote only the words the row gives. The meaning beside them is the part of our own
   line that goes with those words.
2. Format: `Narayana 1: "नारायणादेव समुत्पद्यन्ते नारायणात् प्रवर्तन्ते नारायणे प्रलीयन्ते" (from Narayana alone they arise, from Narayana they go on, in Narayana they dissolve).`
3. Hard lines apply: a line supports the point and never labels a person. Passage 1 has Brahma, Rudra and Indra born
   from Narayana, and 2 calls Shiva Narayana; never use either to rank one group's god below another's.
4. **Promises and high claims stay in the text.** Never hand 3, 4 or 5 to someone ill, dying, bereaved, short of money
   or weighed down by guilt as if the promise were made to them. Never hand 2, which says that whoever knows this
   becomes Vishnu, to someone in mania or psychosis or who believes they are God; for that reason no line of 2 is in
   an index.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A talk, among devotees of Vishnu, on where all things come from and where they go | **1** | नारायणादेव समुत्पद्यन्ते नारायणात् प्रवर्तन्ते नारायणे प्रलीयन्ते | From Narayana alone they arise, from Narayana they go on, in Narayana they dissolve. Quote these words only. "They" are the gods and the meters named just before; the passage opens with breath, mind and the elements, also born from him |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I want to say the mantra of Narayana and am unsure of its words and their order | **3** | ॐमित्यग्रे व्याहरेत् । नम इति पश्चात् । नारायणायेत्युपरिष्टात् | One should say Om first, namah after it, narayanaya after that. Quote these words only. The mantra means "Om, homage to Narayana". The gains named later in the passage are the belief of the text and no reason to count on them |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 2 | "Becomes Vishnu himself", said of whoever knows this: to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 3 | A full span of life, wealth, cattle and deathlessness, promised for the study of a mantra: to someone ill, dying, bereaved or in money trouble it raises a false hope. In Index B for the words of the mantra, as private counsel only |
| 4 | "Will go to the dwelling of Vaikuntha": to someone dying or bereaved a promise about where a person goes after death. "Devoted to Brahmins", said of the Lord, wounds someone ranked lower because of caste. Never guidance |
| 5 | Study morning, midday and evening said to destroy sin, the five great sins among them: to someone weighed down by guilt, or to someone they have wronged, it can sound as if a recitation wipes the deed out. Never guidance |

The rest of the text (1) carries no caution. Rule 3 says how far it may be used.

**Leads tested.** No caution lead was dropped; a caution was added for 2 in the second reading of 2027-01-02.

**MAP candidates.** None. Narayana 2, listed here at first, now carries a caution.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 5 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 4 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-27, doubtful words.** Every word that looked like a slip of type was looked at again on the page images of
  both prints: one slip corrected, named with its ground on its Check line.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 2 and 3, in wording only, after the same words in other
  stored texts. The note on 4 now gives the commentary's division of the letters and the older form of the sentence.
  Two more readings of the witness, ॐ before 1 and तस्मात्तडिदाभमात्रम् in 4, are on the Check lines.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (2 lines), Index B (1 line), the do-not-use list, MAP
  candidates (no MAP row), and a caution line in the block of 3 passages (3 to 5), with the rows for
  `docs/caution-labels.tsv`. No caution lead was dropped. No Sanskrit, English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: the
  draft said "every god" where 2 names Brahma, Shiva and Indra; it made Vaikuntha the lotus of understanding, which is
  the commentary's reading of 4; and it left the fruits in 3 and 5 unnamed.
- **2027-01-02, second reading of stage 4.** A reader who had not written it tested the introduction, the indexes, the
  MAP candidates and the caution lines against every passage. A caution was added for 2, which takes it out of Index A
  and out of the MAP candidates; rules 2 and 4 follow. The introduction now says that the promises of 2, 4 and 5 are
  not ours, names caste in 4 and explains Shakra and Vaikuntha. No Sanskrit, English line or status was changed. The
  introduction is approved after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second
  reader and then approved).

## Not yet done

- **MAP rows:** none, and no candidate (see Do not use in groups).
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
