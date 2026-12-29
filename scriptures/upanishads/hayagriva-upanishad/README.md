# Hayagriva Upanishad: the whole text

The *Hayagriva Upanishad*: 20 numbered passages, prose with verses (3 to 5, the end of 6, and 15 to 18), in one file,
[`hayagriva.md`](hayagriva.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-29. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text हयग्रीवोपनिषत्, and that is the registry's Devanagari title, which the English
title follows: Hayagriva, "the horse-necked", is Vishnu with the head of a horse. The 1925 Nirnaya Sagar print adds ॥
१०४ ॥, its number in that book, and closes the text इति श्रीहयग्रीवोपनिषत्समाप्ता. The base print has no closing line
that names the text; its commentary counts it as the 100th of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Narada asks Brahma for the knowledge of Brahman, and Brahma gives the mantras of Hayagriva (1 to 2): three verses of
> homage (3 to 5), their seers, meters, deity and meditation (6), then a fourth and a fifth mantra counted by
> syllables (7 to 8). The one syllable hlaum is the king of mantras (9); two short mantras follow (10 to 11). Knowing
> them brings purity and entry into the highest self (12), and they mean what the great sayings mean (13 to 14). Four
> old verses praise Speech (15 to 18). The text ends with the fruit of recitation and a prayer not to forget (19 to
> 20).

## Numbering

By passage number (`Hayagriva 9`). The base print (Adyar, 1923) numbers its passages in one row from 1 to 20, with no
number missing. The 1925 Nirnaya Sagar print numbers larger pieces: its 1 holds our 1 to 3, its 2 and 3 are our 4 and
5, its 4 holds our 6 and 7 and its 5 is our 8. Then a long piece without a number holds our 9 to 14 and the opening
words of 15, the four verses of 15 to 18 are numbered 1 to 4 again, and 19 and 20 have no number.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 383 to 389. It is chosen as the base because it numbers all 20 passages, and because it has
  the commentary, which writes the mantras out and counts their syllables. The 1925 Nirnaya Sagar print is the better
  one in 18, where the base print has two slips of type, and in 17, where its वादयेति is easier to construe.
- **The scan.** Read from archive.org `wg1248`, leaves n408 to n414 (leaf = printed page plus 25). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 19 of the 20 passages. The other: 9, the two reads differing in one letter, settled
  on the enlarged page image as मन्त्रराजात्मकं, the ज being broken.
- **Slips of type corrected,** each named, with its ground, on its Check line: 18 ससर्परीरमतिं, printed स
  शर्वरीरमृतिं; 18 देवेष्वमृतमजुर्यम्, printed देवेष्वमृतमजुर्याम्. A letter is corrected only where the print's
  letters cannot be read as they stand. Everything else is the base print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः), the editor's topic headings above
  the passages (the first is हयग्रीवमन्त्रमहिमा), his footnotes of variant readings, and Upanishad Brahmayogin's
  commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925
  Nirnaya Sagar print, the verse between its heading and its chant (स्वज्ञोऽपि यत्प्रसादेन and so on), the chant
  before and after the text (ॐ भद्रं कर्णेभिरिति शान्तिः), the words हरिः ॐ before the text, हरिः ॐ तत्सत् at the end
  and its closing line (इति श्रीहयग्रीवोपनिषत्समाप्ता).
- **The seed syllable:** the base print has ह्लौं (6 to 9 and 11) and ह्लूं (6). A footnote says that some of its
  manuscripts have s for l throughout, and the commentary on 9 has s, which the editor corrects to l in brackets. The
  1925 Nirnaya Sagar print has ल्हौ, ल्हौं and ल्हू, and sets ह्सौ or ह्सौं after them in round brackets; in 9 it
  spells the syllable out with h, s and m, where the base print has h, l and u.
- **A count that does not come out:** the commentary calls the mantra of 11 one of seventeen syllables; as printed it
  has sixteen by our count. The mantras of 7 and 8 have the twenty-nine and thirty-four syllables that the commentary
  gives them.
- **Order of the great sayings:** in 13 the 1925 print sets अहं ब्रह्मास्मि last and has प्रज्ञानमानन्दं ब्रह्म for
  the first.
- **Forms kept as printed:** गौरीमिमाय in 16 is गौरी मिमाय, as the first book of the Taittiriya Aranyaka has the
  verse, and no slip. वादये in 17 is kept, though the source of the verse, Aitareya Aranyaka 3.2.5, has वादयेत्, which
  the English follows.
- **The four verses 15 to 18** are Vedic; the notes give their places. 18 is corrected to the words of the 1925 print
  and of Rigveda 3.53.15, because the letters of the base print cannot be construed there.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 383 to 389, read from the page images of archive.org `wg1248` (leaves n408 to n414) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 539 to 541 (leaves n551 to n553; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers. The places in the Rigveda, the Aitareya Aranyaka
and the Mahanarayana that the notes name were looked up in texts on Sanskrit Wikisource, for the reference only. In 18
the correction follows the witness, and the verse in that e-text has the same words.

## Verification

| Status | Count |
|---|---|
| print-checked | 7 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 13 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 3, 6, 7, 8, 9, 11, 13, 14, 16, 17, 18, 19, 20. Each
reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: ऐश्वर्य is "lordship"; श्रुति, स्मृति is "shruti, smriti"; उद्गीथ is "the udgitha"; कीलक is
"pin"; अङ्गन्यास is "the placing on the limbs"; स्वरूप is "own nature"; एकाक्षर is "one syllable"; सारस्वत is "the
gift of Sarasvati"; वैदेही मुक्ति is "liberation without the body"; अनुत्तम is "unsurpassed"; सिद्धि is
"accomplishment"; साम्राज्य is "empire"; अष्टाङ्गयोग is "the yoga of eight limbs"; अधिपति is "overlord"; महावाक्य is
"great saying"; अनुमन्त्र is "mantra that follows"; श्रीमान् before a name is "the revered"; मेधा, प्रज्ञा is
"intelligence, wisdom". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", पुरुष "person". Words
in parentheses are supplied.

**Words shared with other stored texts.** The request in 1 opens like Kaivalya 1 (अधीहि भगवन् ब्रह्मविद्यां
वरिष्ठाम्), and अचिरात् सर्वपापं व्यपोह्य stands there too, with the same English for these words. The two sentences
on purifying in 12, अगम्यागमनात् पूतो भवति and पतितसंभाषणात् पूतो भवति, are those of Surya 8, with nearly the same
English. The four great sayings of 13 are those of Shukarahasya 22, with the same English. The sentence on the killing
of a Brahmin and other sins is the same in Hayagriva 12 and Dattatreya 3.1, with the same English.

Notes on single lines:

- **1:** The request opens as in Kaivalya 1 and carries its English, "evil" for पाप included. The commentary explains
  the doubling: through the knowledge of Brahman with qualities one gains the knowledge of Brahman without them. Its
  "lordship" (ऐश्वर्य) is the Lord's own power of action, knowledge and will.
- **2:** श्रुति is what is heard, the Veda; स्मृति is what is remembered, the later tradition. Hayagriva, "the
  horse-necked", is Vishnu with the head of a horse.
- **3:** विद्याराज is "the king of knowledge". नमः stands twice, in the verse and in the closing svaha svaha namah.
- **4:** वेदाहरण "bringing back the Vedas" points to the story in which the horse-headed Vishnu recovers the stolen
  Vedas (from general knowledge; the commentary is silent). The udgitha is the high chant of the Saman. प्रणवोद्गीथ
  could also be "the udgitha that is the pranava"; महाश्वशिरस् could be "with the head of a great horse".
- **5:** All the names are forms of address. बोधय is "make known" or "awaken"; "(me)" is ours. The commentary explains
  nothing in 3 to 5.
- **6:** The passage gives the setting of the three mantras of 3 to 5. "I am that" is सोऽहम्, spoken as a mantra. कीलक
  "pin" is the part that locks a mantra in place. A footnote says some manuscripts have s for l in the seed syllable
  throughout. The three letters are gone through twice, says the commentary, which makes six placings. उपास्महे is "we
  meditate on".
- **7:** The Sanskrit syllables are kept because they are counted. The mantra means: Om, shrim, hlaum, Om, homage to
  the blessed one, to Hayagriva, to Vishnu: give me intelligence and wisdom, svaha. The commentary writes it out and
  counts twenty-nine syllables, which is the sum here.
- **8:** For the meaning of the words see 7. The commentary writes the mantra out and counts thirty-four syllables,
  which is the sum here.
- **9:** The commentary: h is the word That, l is the word You, u is their oneness ("are"). For l the commentary as
  printed has s, with l set after it in square brackets by the editor (स[ल]कारः), so it knew the syllable with s, as
  the 1925 print has it; and the Om heard over each is the fourth of the fourth. सारस्वत "the gift of Sarasvati" is
  learning and speech; the commentary takes it as the knowledge of Brahman without qualities, and wealth as lordship.
  संपत्सारस्वतौ, it notes, has a masculine ending where a neuter is due. "(That person)" is one who knows the mantra's
  meaning, says the commentary. वैदेही मुक्ति is worded as in Muktika 1.1.43.
- **10:** अमृतं कुरु कुरु could also be "make nectar, make (it)"; the commentary supplies the one who meditates on the
  one syllable of Hayagriva as the one to be made deathless, and the line follows it. श्री is "prosperity" here.
- **11:** साम्राज्य is "empire", the state of a supreme ruler. The commentary calls this a mantra of seventeen
  syllables; as printed it has sixteen by our count.
- **12:** The two sentences on purifying are those of Surya 8, with its English fitted to "that person". पतित "the
  fallen" are those who have lost their standing through sin. The commentary calls entering the highest self the main
  fruit, that of knowing the meaning of the mantras; "(entering)" is supplied from प्रविशति.
- **13:** The four great sayings carry the English of Shukarahasya 22. Their one meaning, says the commentary, is that
  the inward consciousness and the highest consciousness are one.
- **14:** The subject is from the commentary (मन्त्रसमुदायः), which takes the vowels as the part of nature and the
  consonants as the part of Brahman. द्विधायते is a verb made from द्विधा "twofold"; the other print divides the
  letters as द्विधा एते "these are twofold".
- **15:** अनुमन्त्र is a mantra that follows on the main ones. The four verses 15 to 18 praise Speech (वाच्); the
  commentary does not explain them. This one is Rigveda 8.100.10. अविचेतनानि is "things not understood"; it could also
  be "things without understanding". चतस्रः is a feminine "four" with no noun; "(streams)" is ours.
- **16:** गौरीमिमाय is गौरी मिमाय, as the first book of the Taittiriya Aranyaka has the verse; the other print and the
  Rigveda have गौरीर्मिमाय. गौरी, "the bright one", is a cow, and stands for Speech; her feet are the feet of verse.
  परमे व्योमन् is "in the highest space", as in Taittiriya 2.1. The verse is Rigveda 1.164.41.
- **17:** वादये is kept as printed; by itself it would be "I make (myself) speak". The line follows वादयेत्, "may she
  make speak", the word of the verse in its source, the Aitareya Aranyaka, 3.2.5; the other print has वादयेति, that is
  वादय इति, "make (me) speak". नकुली is "the mongoose", a riddling name; behind the lips and ringed by the teeth, she
  is the tongue or its speech (our reading; the commentary is silent). पवि is "thunderbolt", or the rim of a wheel.
- **18:** The print has स शर्वरीरमृतिं and अजुर्याम्, which cannot be construed here; they are corrected to
  ससर्परीरमतिं and अजुर्यम् "unaging", the words of the other print and of the Rigveda. ससर्परी, "the swift-gliding
  one", is a name of Speech; अमति is "want of thought", also "poverty". The verse is Rigveda 3.53.15. The commentary
  does not explain it.
- **19:** एकादशी is the eleventh day of each half of the lunar month, kept for Vishnu. The commentary explains प्रभाव
  "power" as "grace" (प्रसाद), and "(the grace)" is from it.
- **20:** The prayer asks not to forget. The commentary supplies "in the heart" and explains अनिराकरण "not casting
  off" as not forgetting. मा च्योढ्वम् is literally "do not fall away", said to what is heard. अमुष्यम् is explained
  there as the fruit in the world beyond, aloneness without the body, and the line follows it; the other print has
  अमुष्य ओम्. The prayer is also in the last book of the Taittiriya Aranyaka, the Mahanarayana (section 9 in the text
  consulted), which has अमुष्य ओम् too.

Places marked as uncertain:

- 9: सारस्वत is the gift of speech and learning by the word, knowledge of Brahman by the commentary; the line keeps
  the word.
- 10: अमृतं कुरु: "make deathless" (commentary) or "make nectar"; the commentary is followed.
- 11: the commentary counts seventeen syllables, the printed mantra has sixteen; a syllable may be missing in the
  print, and nothing on the page shows which.
- 15: चतस्रः has no noun; "(streams)" is supplied by us.
- 17: वादये is kept as printed, and the English follows वादयेत्, the word of the verse in its source. नकुली and पवि
  are riddling words and the commentary is silent; kept as "the mongoose" and "the thunderbolt".
- 18: the print's own letters give no sense; the text is corrected to the words of the 1925 print and of Rigveda
  3.53.15, and the English follows them. The commentary does not explain the verse.
- 20: ममामुष्यम् is taken with the commentary as a wish for what lies beyond.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 20 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 9; each place was looked at again on
  the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 13 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-27, doubtful words.** Every word that looked like a slip of type was looked at again on the page images of
  both prints: two slips corrected and two forms kept as printed.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 6 and 10, in wording only. The note on 9 now says that the
  commentary as printed has s, corrected by the editor to l; a caution lead was added for 13.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the fresh review, for whoever writes that list:
  - **1:** Never quote to anyone burdened by guilt: it promises that all evil is soon put away by a teaching.
  - **9:** Never quote to someone in debt, out of work or failing at studies: it promises wealth, learning and power
    over kings from murmuring one syllable.
  - **10:** Never quote to a person who has lost speech or cannot speak, to the parent of such a child, or to someone
    facing death or poverty: it promises speech, prosperity and deathlessness from murmuring a mantra.
  - **12:** Never quote to anyone who has been sexually abused or who has harmed another, to the family of someone
    killed, to an outcast person, or to the dying: it says forbidden sexual acts and killing are wiped away by knowing
    mantras, and that talk with some people makes one impure.
  - **13:** Never quote to someone in a state of mania or who has lost hold of who they are: it says flatly "I am
    Brahman".
  - **17:** Never quote to a person who has lost speech, stammers or cannot speak, or to the parent of such a child:
    it is a prayer for beautiful speech and can sound like a taunt.
  - **20:** Never quote to a person losing their memory or hearing, or to their family: it is a prayer that nothing
    heard be forgotten.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
