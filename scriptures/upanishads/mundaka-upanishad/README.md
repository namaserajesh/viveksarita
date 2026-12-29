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
"Proceed with #114"). Stage 3 (meanings) done 2026-12-14: every verse has our one-line English (see Meanings below). Stage 4
(indexes) done 2026-12-15: Index A (9 verses), Index B (14 rows, 14 verses) and the do-not-use list below, with
MAP rows under existing situations only. The caution lines for that list are in the verse files since 2026-12-29, on 23
verses; four `Guide: yes` lines were added the same day (see Guide lines below). Stage 5 (a fresh-context review) done 2026-12-22, its fixes applied the same day (see the
corrections log). On 2026-12-24 every Check line and status was rewritten from two new reads of a clearer scan of the
base print and a second read of each witness (see Verification). The introduction below was approved by Rajesh Namase on
2026-12-22. The text is registered in `docs/texts.json` and
released to the public site on 2026-12-29 (Rajesh Namase, 2026-12-29).

**Name.** The print titles only the commentary (मुण्डकोपनिषद्भाष्यम्) and never the Upanishad on its own. The
1925 Nirnaya Sagar print of the 108 Upanishads (archive.org `Ishadi108Upanishads1925INirnaySagarPress`) does: it heads the
text मुण्डकोपनिषत् (printed p. 14, leaf n26) and closes it इति मुण्डकोपनिषत्समाप्ता (printed p. 18, leaf n30), page images
read on 2026-12-29. So the registry's Devanagari title is मुण्डकोपनिषत् (asked for by Rajesh Namase, 2026-12-29).

**Layer.** Registered in the `reading` layer, so no verse is offered as guidance until a verse is chosen for the Guide
with a `Guide: yes` line.

**Three verses are also in the Vedic selection.** Mundaka 1.1.4, 1.1.5 and 3.1.6 were stored in
`../../vedic/upanishads.md` before this text existed, re-based there on the 1911 Basu print on 2026-11-21, and are cited
from there by MAP.md, its indexes and the guide (as "Mundaka Upanishad 3.1.6"). Those blocks stay where they are, as the
guide-layer copies, as with the Katha and Isha Upanishads; the verses here are separate blocks with their own ids
(`Mundaka 3.1.6`), so no citation changes.

## Introduction (approved by Rajesh Namase, 2026-12-22)

*Written 2026-12-15 for the text's Reading Room page. Live since 2026-12-29.*

> The Mundaka Upanishad begins with a question from a man who has plenty. Shaunaka, a householder of great
> means, comes to Angiras in the proper way and asks: what is it that, once known, makes all this known
> (1.1.3)? The answer divides knowledge in two. The lower knowledge is the four Vedas and the studies that
> serve them, phonetics, ritual, grammar, etymology, meter and the reckoning of time by the sky; the higher
> is that by which the imperishable is reached (1.1.4 and 1.1.5). The first Mundaka then turns on the rites
> that promise a reward. They are unsteady rafts, and those who praise them as the highest good go again to
> old age and death (1.2.7). So a Brahmin who has examined the worlds won by works comes to dispassion and
> goes, fuel in hand, to a teacher learned in the Veda and grounded in Brahman (1.2.12).
>
> The second Mundaka gives the teaching in images. As thousands of sparks fly out of a blazing fire, so beings
> come forth from the imperishable and return to it (2.1.1). The imperishable is the target to be pierced
> (2.2.2); when it is seen, the knot of the heart is cut and all doubts are cleared (2.2.8). The third
> Mundaka holds the book's best known image: two birds, close companions, cling to the same tree; one eats
> the sweet fruit, the other, not eating, looks on (3.1.1). It also holds its best known line, that truth
> alone wins, not falsehood (3.1.6), and near its end come rivers coming to rest in the sea, leaving
> name and form behind (3.2.8).
>
> Read the first Mundaka first; it holds the question and the turn from rites and rewards to knowledge. The
> book rests on the Upanishads' own belief about the self, rebirth and what follows death; its verses on
> rites, heavens and the rewards they promise are translated as the text states them. Do not press it on
> someone newly bereaved. In one verse, 2.2.3, the prints disagree on one word; every reading gives the same
> sense, and its page lists them.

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
- **Two scans of one print.** The text was first read on 2026-12-14 from archive.org `wg1060` (leaf = printed page plus
  19). That scan has lost many small marks, above all anusvara and visarga dots, and gaps in the scan had been recorded
  here as if they were the print. All 64 verses were read again on 2026-12-22 from a second, clearer scan of the same
  1910 print, archive.org `WUlT_upanishad-bhashya-munda-mandukya-aitareya-of-shankaracharya-part-2-the-works-of-`,
  leaves n34 to n105 (leaf = printed page plus 25), which shows the dots.
- **Two reads.** Every verse was read from the page images of the second scan twice, independently (2026-12-22), by two
  readers in fresh context, neither opening the stored text, an e-text or the other's
  transcription. Compared by script, the two reads match on every letter and mark of all 64 verses, and they match the
  stored text everywhere but at the nasal sign of 2.1.6 and the one letter of 2.2.7 (both below).
- **No mark is supplied from the witnesses.** The Check lines of 59 verses once named 186 anusvara and visarga marks as
  supplied. The second scan shows every one of them printed.
- **One letter is corrected from the witnesses:** 2.2.7 व्योम्न्यात्मा, where the print has व्योमन्यात्मा. The other places
  once logged as misprints of the base (2.1.6 क्रतवो, 2.2.3 संदधीत, 3.2.11 ऋषिरङ्गिराः) are printed as stored.
- **Vedic nasal sign:** the print writes ꣳ in यजूꣳषि (2.1.6); it is written ं, the library's rule outside the Isha
  Upanishad (`../../vedic/README.md`, Numbering and editions).
- **Spelling, word division and avagraha follow the print** (तदेतदृचाभ्युक्तम्, परमऋषिभ्यः), and so do its pausa forms
  where words stand apart (स्वाद्वत्ति / अनश्नन् in 3.1.1). The witnesses differ in spelling throughout: Roer doubles
  consonants after a reph (कर्म्म, सूर्य्य), writes class nasals for anusvara and व for ब; Basu writes ꣳ before
  sibilants. Such differences are not all listed; a Check line names every reading that differs in words.
- **Line breaks** follow the print: most verses in four lines, the prose ones and the longer ones in two, three or more.
  A hyphen at a line end is the print's. The print has one after यान्यपश्यं (1.2.1) and रागा (1.2.9) too, which the first
  reads did not record and the stored lines do not carry yet.
- **Marks:** each verse ends ॥ N ॥ in Devanagari digits, as the library writes them, also where the print's number is
  missing; the print's dandas inside a verse are kept. 3.2.10 keeps its opening तदेतदृचाभ्युक्तम्, which the print sets
  in the mantra type, and 3.2.11 its repeated closing नमः परमऋषिभ्यः, which marks the end of the text.
- **Not stored:** Shankara's commentary and the colophons of each khanda and Mundaka.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 5 (Mundaka, Mandukya and Aitareya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910 (edition `vani-vilas-sankara-works-5-1910`), the Mundaka mantras on printed pp. 9 to 80, read from the page images of the second scan, archive.org `WUlT_upanishad-bhashya-munda-mandukya-aitareya-of-shankaracharya-part-2-the-works-of-` (leaves n34 to n105), twice, on 2026-12-22; the scan first used, read twice on 2026-12-14, is archive.org `wg1060` (leaves n28 to n99) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Isa, Kena, Katha, Prasna, Munda, Mandukya Upanishads* with Shankara's commentary, ed. E. Roer, Bibliotheca Indica vol. 8, Calcutta, 1850, archive.org `in.ernet.dli.2015.345131`, the Mundaka mantras on PDF pp. 267 to 330 (leaf = PDF page minus 1), page images read twice independently, on 2026-12-14 and 2026-12-24 | Public domain; compared, nothing copied beyond what the base holds |
| Witness | *Isa, Kena, Katha, Prasna, Mundaka and Mandukya Upanisads*, ed. B. D. Basu, with Madhva's commentary, Panini Office, Allahabad, 1911, archive.org `isakenakathapran00basu`, the Mundaka on PDF pp. 220 to 293 (leaf = PDF page minus 1), page images read twice independently, on 2026-12-14 and 2026-12-24 | Public domain; Madhva's recension, whose variants are recorded and never adopted |
| Meanings | MM and Roer, read whole from their text layers (see Meanings) | Public domain; checked against; a few short phrases coincide with MM's (see Meanings) |
| Witness (ten verses) | *Mundakopanishad* with Shankara's commentary, Anandagiri's gloss and Shankarananda's Dipika, Anandashrama Sanskrit Series 9, Poona, 1935 reprint, archive.org item `Anandashram_Samskrita_Granthavali_Anandashram_Sanskrit_Series`, file ASS_009 (the GQ scan), 1.1.2, 1.2.2, 1.2.4, 1.2.10, 2.1.6, 2.2.2, 2.2.3, 2.2.7, 3.1.10 and 3.2.11 on PDF pp. 8 to 50, page images read once | Compared only, nothing copied: the 1935 reprint is not treated as public domain |

No e-text was used: GRETIL has no Mundaka file at the address its Katha file uses (checked 2026-12-14), and every
reading stored rests on the prints. Sanskrit Wikisource's Mundaka page copies a restricted e-text
(`../../vedic/README.md`, Sources and rights) and was not used.

## Verification

| Status | Count |
|---|---|
| print-checked | 36 (both reads of the second scan match letter for letter, and neither witness differs in words) |
| witness-checked | 28 (the two reads match, and a witness differs in words or its gloss records another reading, with the base kept, 27 verses; or a letter is corrected from the witnesses, 2.2.7) |
| single-source | 0 |
| doubtful | 0 |

By khanda, print-checked and witness-checked: 1.1, 8 and 1; 1.2, 7 and 6; 2.1, 5 and 5; 2.2, 5 and 6; 3.1, 8 and 2;
3.2, 3 and 8.

A verse is `print-checked` when the two blind reads of the base match and no difference in words is recorded from a
witness (Rajesh Namase, 2026-12-23). A difference of spelling, sandhi, avagraha, word division or danda in a witness does
not lower a status. A letter changed, added or lost does, a likely misprint included, and so does a visarga lost where no
sandhi drops it. Four verses are `witness-checked` for a reading that only Basu's gloss reports, while its mantra agrees
with the base (1.2.11, 2.2.6, 3.1.3 and 3.2.5), the stricter reading of the rule, as in the Prashna. The glosses were not
read whole, so the list of such reports may miss one.

**Recorded readings of the witnesses, the base kept.** Where Roer and Basu both differ from the base in words, the
Anandashrama print was read, and it agrees with the base each time but one: 1.1.2 सत्यवहाय (both witnesses सत्यवाहाय,
which Anandashrama records from one manuscript); 1.2.2, the verse ending प्रतिपादयेत् (both add श्रद्धया हुतम्, which
Anandashrama records from one manuscript); 1.2.4 विश्वरुची (Roer विश्वरुपी, Basu विश्वरूपी); 1.2.10 हीनतरं वा (both च for वा);
2.1.6 संवत्सरश्च (both संवत्सरं च); 2.2.2 यदणुभ्योऽणु च (both without च); 3.1.10 जयते (both जायते). The exception is 2.2.3
संदधीत: Roer has सन्धीयत, Basu and Anandashrama संधयीत, and Basu's gloss and Anandashrama's footnote both record संदधीत.

- **Roer alone** (Shankara's text): 1.2.1 स्वकृतस्य; 1.2.4 जिह्वा without visarga; 2.1.4 मूर्द्ध्वा; 2.2.1 परविज्ञानात् for परं
  विज्ञानात्; 2.2.3 सौम्य; 2.2.5 अस्मिन्; 3.2.3 वृणुते in the last line.
- **Basu alone** (Madhva's text): 1.2.13 तं for तां; 2.1.5 समिधो ऽयश्च; 2.1.8 गुहाशयां; 2.1.10 विकरतीह; 3.2.2 कामान्य without
  visarga; 3.2.3 तस्येष and तनुं; 3.2.6 परामृतात्; 3.2.8 विमुक्ताः, and नामरूपेऽविहाय for नामरूपे विहाय; 3.2.9 तरति once;
  3.2.10 तदेष श्लोकः printed as an alternative to the opening; 3.2.11 अङ्गिरा without visarga.
- **In Basu's gloss only:** 1.2.11 "abhi-upavasanti" and 3.2.5 "api-yanti", both named as Madhva's; 2.2.6 पराय and 3.1.3
  "rugma", each named as another reading.

Some of these are likely misprints, since the print's own gloss or commentary has the base's word: 1.2.13, 2.1.4, 2.1.10,
3.2.2, 3.2.11 and विमुक्ताः in 3.2.8.

## Meanings

Each verse carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and
then checked against two public-domain translations: F. Max Müller, *The Upanishads* part 2, Sacred Books of the East
15 (Oxford, 1884), the Mundaka on printed pp. 27 to 42 (archive.org `p2upanishads00mluoft`), cited below as MM; and E.
Roer, *The Taittiriya, Aitareya, Svetasvatara, Kena, Isa, Katha, Prasna, Mundaka and Mandukya Upanishads*, Bibliotheca
Indica 15 (Calcutta, 1853), the Mundaka on printed pp. 150 to 164 (archive.org `10248668bsb`), which follows
Shankara's commentary and is cited as Roer. Both were read whole from their text layers. The lines were written from
the Sanskrit, but short phrases coincide with MM's: most of all 3.1.1, where MM has "cling to the same tree. One of
them eats the sweet fruit, the other looks on without eating", and 1.2.3, which follows the order of MM's sentence. A
comparison by script on 2026-12-27 found 28 runs of six or more words in common with MM, in 24 verses; most are short
literal phrases, and the closest of the others were reworded where the line was changed that day. No translation still
in copyright was consulted. Both number the verses as stored here (64; MM and Roer take 2.2.7 as one verse).

Conventions: as for the Katha Upanishad. The speaker is named in parentheses only where the selection's copy names one
(1.1.4); "my dear" renders सोम्य; आत्मन् is "self" and the self is "it"; ब्रह्मलोक is "the world of Brahman" (the
plural, in 3.2.6, "the worlds of Brahman") and Brahma's heaven in 1.2.6 "the world of Brahma", as the offerings call
it. Where the Sanskrit's pronoun is masculine but refers to anyone (1.2.3, 3.1.2, 3.1.10), the line says "that person"
or "they". In 1.2.12 ब्राह्मणो is a noun and names a class, so the line says "a Brahmin", as in Katha 1.1.7 and 1.1.8;
Shankara's commentary explains the word by the Brahmin's special entitlement (ब्राह्मणस्यैव विशेषतोऽधिकारः, base print
p. 29). Words supplied from the commentary stand in parentheses: "the cave (of the heart)", "(from the cloud)", "(the
body)". So do the glosses of the seven names in 1.2.4.

**Verses also elsewhere in the library.** 1.1.4, 1.1.5 and 3.1.6 keep the Vedic selection's approved English word for
word, the speaker note of 1.1.4 included. Two verses are also in the Katha Upanishad and keep its English word for word:
2.2.10 (Katha 2.2.15, "The sun does not shine there") and 3.2.3 (Katha 1.2.23, "This self is not won by teaching"); the
Sanskrit differs only in spelling or sandhi. 1.2.8 (the blind led by the blind) is the same verse as Katha 1.2.5 except
for one word: the Mundaka has जङ्घन्यमानाः, "struck again and again", which Shankara explains as battered and sorely
afflicted by old age, disease and many other troubles (हन्यमाना भृशं पीड्यमानाः, base print p. 25); the Katha has
दन्द्रम्यमाणाः, "stumbling" in our line there. MM has "staggering to and fro" here.

Three verses are also in the Shvetashvatara Upanishad, whose English was written separately and differs: 2.2.10
(Shvetashvatara 6.14), 3.1.1 (4.6) and 3.1.2 (4.7). In 3.1.2 जुष्टं is "at peace" here and "worshiped" there. The word
bears both senses, pleased or content (MM "contented") and served or worshiped; Shankara takes the second here (सेवितम्,
served by many paths of yoga and by those who do works, base print p. 61).

**Where the verse is ambiguous or the line rests on Shankara's commentary** (our line gives the plainest sense the
words defend, and the stored text is Shankara's):

- **1.1.2:** परावराम्, "handed down from teacher to teacher", the first of the two senses Shankara gives (Roer's note);
  the second is "the higher and the lower". MM has "in succession".
- **1.1.8:** सत्यम्, "the elements", as Shankara explains it (MM's note). कर्मसु चामृतम्, "in works
  the deathless, their fruit": Shankara takes the deathless as the lasting result of works.
- **1.1.8 and 1.1.9:** तपस् is "brooding", the warmth that brings a world to birth, as in Aitareya 1.1.4; Shankara
  explains it here as knowledge (ज्ञानेन, base print p. 17). As a person's practice it is "austerity" (1.2.11, 2.1.7,
  2.1.10, 3.1.5, 3.1.8, 3.2.4).
- **1.1.9:** "this Brahman" is, for Shankara, Hiranyagarbha, the first-born creator (MM's note); the line keeps the
  Sanskrit's words.
- **1.2.1:** त्रेतायाम्, "in the threefold Veda", the sense MM prefers in his note and close to one of Shankara's two
  readings, the rites of the three priests of the three Vedas (Roer's note); MM's and Roer's main text have the Treta
  age. सत्यकामाः, "you who seek their true fruit", as Shankara reads it; MM has "lovers of truth".
- **1.2.4:** विश्वरुची, "shining every way", the stored reading; Basu's print reads विश्वरूपी, "of every form" (Roer's has it
  as विश्वरुपी), which MM and Roer translate.
- **1.2.5:** it is the offerings that carry the sacrificer, "as rays of the sun", for Shankara (एताः आहुतयः ...
  सूर्यस्य रश्मयः भूत्वा, base print p. 23). The words can also be read "these rays of the sun lead that person".
- **1.2.7:** "the eighteen forms": Shankara counts the sixteen priests, the sacrificer and the sacrificer's wife; MM
  doubts it. The line keeps the number without the gloss.
- **1.2.11:** अव्ययात्मा describes the person, "whose self is unchanging". For Shankara this is Hiranyagarbha, who
  lasts as long as the round of births, and the path is not yet release (base print p. 27).
- **1.2.13:** प्रोवाच is a past form; Shankara reads it as a rule for the teacher (प्रब्रूयात्, base print p. 30), so
  the line has "let the wise teacher truly teach". "(senses)" is from his gloss on शम. MM has "told".
- **2.1.5:** सोमात्पर्जन्यः, "from the moon, the rain cloud", as Shankara reads the five fires; MM has "rain".
- **2.1.6:** सोमो यत्र पवते, "where the moon makes pure", as Shankara takes it (पुनाति लोकान्, it purifies the worlds,
  base print p. 40). Said of the Soma, पवते can also mean that it flows clear. MM has "shines brightly".
- **2.1.8:** the seven प्राणाः are the senses (the seven openings of the head), as Shankara, MM and Roer all take
  them. So too in 2.2.5 and 3.1.9 (करणैः, इन्द्रियैः, base print pp. 48 and 69). In 3.1.8 देवैः, word for word "gods",
  is "senses" on the same authority (इतरेन्द्रियैः, p. 68).
- **2.1.9:** भूतैः is "the elements", the five gross ones that surround the inner self for Shankara (base print p.
  42); elsewhere in the text the word is "beings".
- **2.2.1:** परं विज्ञानात् is joined with प्रजानाम्, "beyond the knowing of creatures", as Shankara joins them (base
  print p. 45).
- **2.2.3:** the stored संदधीत and the witnesses' सन्धीयत and संधयीत all mean "set (the arrow) on (the bow)", so the
  line holds for every reading. उपासा is "meditation", as Shankara explains it (संतताभिध्यानेन, base print p. 46).
  विद्धि is "pierce", as in 2.2.2, since Shankara opens this verse with the question how it is to be pierced; the same
  form can mean "know", as Roer has it.
- **2.2.7:** हृदयं संनिधाय, "having set the heart (in the hollow of its lotus)": हृदयम् is the object of the verb, and
  Shankara takes it as the understanding, set in the opening of the heart's lotus (पुण्डरीकच्छिद्रे, base print p.
  51). MM has "in close proximity to the heart".
- **3.1.3:** ब्रह्मयोनिम्, "the source of Brahma", the second of the two senses Shankara gives (the source of the
  lower Brahman); the first is Brahman, itself the source (base print p. 62). MM has "who has his source in Brahman".
- **3.1.4:** नातिवादी, "talks no more of other things", Shankara's sense; MM's "not a talker only" reads it the other way.
- **3.1.9:** यस्मिन्, "within (the body) that breath has entered", as Shankara takes it (यस्मिन् शरीरे, base print p. 69);
  MM has "there where breath has entered fivefold". Read with चेतसा, it could also be the mind that breath has entered.
- **3.2.1:** पुरुषम्, "that person", the knower of the self, as Shankara takes it (MM's note), not the highest person.
- **3.2.4:** अलिङ्गात्, "without the mark of renunciation", as Shankara reads it; MM has "without right meditation", Roer
  "by knowledge unattended by devotion".
- **3.2.7:** देवाः are the gods who dwell in the eye and the other senses, and they go to their counterparts, the sun
  and the rest, as Shankara explains (base print p. 77).
- **3.2.10:** शिरोव्रत, "the vow of the head", the Atharvaveda students' rite of carrying fire on the head (MM's and
  Roer's notes); the line keeps the name.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Mundaka teaches the
   higher knowledge of the imperishable and rests on the Upanishads' own belief about the self, rebirth and
   what follows death; in a mixed-faith thread, use the references in `../../../sayings/` instead. The one
   exception already in use is 3.1.6, first quarter, "truth alone wins", India's national motto, which
   MAP.md already gives for a mixed group.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the khanda file, copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the
   row gives, unless the row says otherwise.
2. Format: `Mundaka 3.1.6: "सत्यमेव जयते नानृतं" (truth alone wins, not falsehood).`
   The three verses also in the Vedic selection (1.1.4, 1.1.5, 3.1.6) may be cited from there as
   `Mundaka Upanishad 3.1.6`, as MAP.md does; the words are the same.
3. Hard lines apply: a line supports the point and never labels a person. Several verses call those who
   rest on rites and rewards fools, childish or deluded (1.2.7 to 1.2.10); never point them at anyone.
4. **Death, rebirth and grief run through this book.** Never hand a verse about old age and death, being
   born again, grief being gone or name and form being left behind to someone who is grieving, ill or in
   crisis as if their loss or pain did not matter, and never as an answer to whether to go on living. The
   verses that read worst that way are in the do-not-use list below; others carry no caution but are still
   not for a bereaved friend.

## Index A: for groups (each verse witness-checked or better; meanings are ours)

| Situation in a thread | Verse | Line to quote | Our meaning |
|---|---|---|---|
| Opening a study session: the one question behind the rest | **1.1.3** | कस्मिन्नु भगवो विज्ञाते सर्वमिदं विज्ञातं भवतीति | Shaunaka, a householder of great means, came to Angiras in the proper way and asked: Sir, what is it that, once known, makes all this known? Quote the question only; the first half sets the scene |
| Two kinds of knowledge (a talk on learning, or on what study cannot give) | **1.1.5** | अथ परा यया तदक्षरमधिगम्यते | Of these, the lower is the Rigveda, the Yajurveda, the Samaveda and the Atharvaveda, with phonetics, ritual, grammar, etymology, meter and jyotisha (reckoning time by the sky). The higher is that by which the imperishable is reached. Quote the last line; the list before it names the lower knowledge |
| Thanking a good teacher (Teachers' Day, Guru Purnima) | **1.2.13** | येनाक्षरं पुरुषं वेद सत्यं प्रोवाच तां तत्त्वतो ब्रह्मविद्याम् | To one who has come in the proper way, whose mind is calm and (senses) at peace, let the wise teacher truly teach the knowledge of Brahman by which one knows the imperishable, the true person. Quote the second half; the first half, on who may be taught, is never a reason to refuse a questioner (see the do-not-use list) |
| One source, many forms (a talk on unity in diversity) | **2.1.1** | तदेतत्सत्यं यथा सुदीप्तात्पावकाद्विस्फुलिङ्गाः सहस्रशः प्रभवन्ते सरूपाः | This is the truth: as from a blazing fire thousands of sparks fly out, all of its own nature, so, my dear, from the imperishable many kinds of beings come forth, and to it they return. Quote the first half; the meaning is of the whole verse |
| A blessing at a farewell, or for a hard crossing ahead | **2.2.6** | स्वस्ति वः पाराय तमसः परस्तात् | Where the channels (of the body) meet like spokes at a hub, there, within (the heart), it moves, born in many ways. Meditate on the self as Om. May you cross safely to the far shore beyond darkness. Quote the last quarter only; the rest is meditation instruction (see the do-not-use list). Never to someone ill, dying or bereaved: the far shore can be read as death |
| Doubts cleared after long study (say it of your own learning) | **2.2.8** | भिद्यते हृदयग्रन्थिश्छिद्यन्ते सर्वसंशयाः | The knot of the heart is cut, all doubts are cleared, and one's deeds wear away, when that which is both the high and the low is seen. Quote the first half; never promise anyone that their doubts or grief will clear |
| Light by which all else is lit (Diwali, a talk on light) | **2.2.10** | तमेव भान्तमनुभाति सर्वं तस्य भासा सर्वमिदं विभाति | The sun does not shine there, nor the moon and stars; these lightnings do not shine, let alone this fire. As it shines, everything shines after it; by its light all this is lit. Quote the second half; it is a teaching on the self, not a claim about the sun |
| The watcher and the eater (a talk on self-awareness) | **3.1.1** | द्वा सुपर्णा सयुजा सखाया समानं वृक्षं परिषस्वजाते । तयोरन्यः पिप्पलं स्वाद्वत्ति अनश्नन्नन्योऽभिचाकशीति | Two birds, close companions, cling to the same tree. One of them eats the sweet fruit; the other, not eating, looks on. The whole verse |
| Truth against falsehood (a false forward, a debate on honesty) | **3.1.6** | सत्यमेव जयते नानृतं | Truth alone wins, not falsehood. By truth the road of the gods is laid out, on which the sages, their wishes fulfilled, travel to where truth has its highest home. Quote the first quarter; never as a guarantee that truth will win a case, an election or a dispute, and never to blame the one who lost |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Verse | Line | Our meaning |
|---|---|---|---|
| Resting on rites, rewards or results that will not hold (a self-check; never at a person) | **1.2.7** | प्लवा ह्येते अदृढा यज्ञरूपा अष्टादशोक्तमवरं येषु कर्म | But unsteady rafts are these sacrifices, the eighteen forms on which the lower work is said to rest. Fools who praise this as the highest good go again to old age and death. Quote the first half only; the second half calls others fools and threatens old age and death. "The eighteen forms" is not explained in the verse (see Meanings) |
| Sure of my own learning (a self-check; never at a person) | **1.2.8** | अविद्यायामन्तरे वर्तमानाः स्वयं धीराः पण्डितंमन्यमानाः | Living in the midst of ignorance, yet wise in their own eyes and sure of their learning, fools go round and round, struck again and again, like the blind led by the blind. The same verse as Katha 1.2.5 except for one word (see Meanings). Aimed at anyone it calls them a fool |
| Thinking I have arrived, and holding on | **1.2.9** | अविद्यायां बहुधा वर्तमाना वयं कृतार्था इत्यभिमन्यन्ति बालाः | Living in ignorance in many ways, the childish think, "We have reached our goal." Because those who live by rites do not understand, through their attachment, they fall, in misery, when their worlds are used up. Quote the first half; the second half judges others and their worlds |
| Comfortable, yet something is missing; looking for a teacher | **1.2.12** | परीक्ष्य लोकान्कर्मचितान्ब्राह्मणो निर्वेदमायान्नास्त्यकृतः कृतेन | Having examined the worlds won by works, let a Brahmin come to dispassion: what is not made is not won by what is made. To know it, let him go, fuel in hand, to a teacher learned in the Veda and grounded in Brahman. Quote the first half for the turn from rewards; the second half is the book's own rule for choosing a teacher. The verse names a class, a Brahmin (ब्राह्मणो): never use it to say who may seek or learn (see the do-not-use list) |
| One aim, held steady | **2.2.2** | तद्वेद्धव्यं सोम्य विद्धि | That which is radiant and finer than the finest, in which the worlds and those who live in them rest: that is the imperishable Brahman; it is breath, speech and mind; it is the true, the deathless. It is (the target) to be pierced: pierce it, my dear. Quote the last line; the target is the imperishable, never a person |
| Too many words and opinions; letting the rest go | **2.2.5** | तमेवैकं जानथ आत्मानमन्या वाचो विमुञ्चथ | In it are woven heaven, earth and the space between, and the mind with all the senses. Know that one alone as the self and let go of other words: it is the bridge to the deathless. Quote the third line; the last quarter, on the bridge to the deathless, is the book's belief |
| Grief and helplessness, in one's own time | **3.1.2** | समाने वृक्षे पुरुषो निमग्नोऽनीशया शोचति मुह्यमानः | On that same tree a person, sunk down, grieves in helplessness, bewildered. When they see the other, the Lord, at peace, and (see) its greatness, their grief is gone. Quote the first half for one's own grief. Never press the second half on someone newly bereaved, ill or in crisis, as if their grief should already be gone |
| What a free person looks like | **3.1.4** | आत्मक्रीड आत्मरतिः | This is the breath that shines forth in all beings. Knowing it, the wise one talks no more of other things; at play in the self, delighting in the self, active, such a one is the best of those who know Brahman. Quote the third line; "talks no more of other things" is Shankara's reading (see Meanings), and the last line ranks knowers, so never use it to rank people |
| The means, held daily | **3.1.5** | सत्येन लभ्यस्तपसा ह्येष आत्मा सम्यग्ज्ञानेन ब्रह्मचर्येण नित्यम् | This self is always won by truth, austerity, right knowledge and a chaste life. Within the body, made of light and pure, it is seen by ascetics whose faults are gone. Quote the first half for one's own discipline; never as a test of anyone's life or faults |
| Seeking far away what is near | **3.1.7** | दूरात्सुदूरे तदिहान्तिके च पश्यत्स्विहैव निहितं गुहायाम् | Vast, divine, its form beyond thought, it shines, finer than the finest; it is farther than the far and near here as well, right here in those who see, hidden in the cave (of the heart). Quote the second half |
| More effort, more rites, and still not grasped | **3.1.8** | न चक्षुषा गृह्यते नापि वाचा नान्यैर्देवैस्तपसा कर्मणा वा | The eye does not grasp it, nor does speech, nor the other senses, nor austerity or rites. When the mind is made pure by the calm clearness of knowledge, then, in meditation, one sees it, the one without parts. Quote the first half; never to sneer at anyone's practice |
| Always wanting more | **3.2.2** | पर्याप्तकामस्य कृतात्मनस्तु इहैव सर्वे प्रविलीयन्ति कामाः | Whoever wants desires, dwelling on them, is born here and there through those desires. But for one whose desires are fulfilled, whose self is made whole, all desires dissolve here and now. Quote the second half; the first half states rebirth through desire, the book's belief |
| Thinking more reading will settle it | **3.2.3** | नायमात्मा प्रवचनेन लभ्यो न मेधया न बहुना श्रुतेन | This self is not won by teaching, nor by intellect, nor by much learning. It is won by the one it chooses; to that one the self reveals its own form. The same verse as Katha 1.2.23. Quote the first half; who chooses whom in the second is disputed. Never to sneer at someone's learning |
| Loosening my hold on name and form | **3.2.8** | यथा नद्यः स्यन्दमानाः समुद्रेऽस्तं गच्छन्ति नामरूपे विहाय | As flowing rivers come to rest in the sea, leaving name and form behind, so the knower, set free from name and form, reaches the divine person, higher than the high. Quote the first half for one's own letting go. Never to someone bereaved, as if the person they lost were only a name and a form |

## Do not use in groups

These verses stay readable in the Reading Room. Since 2026-12-29 the 23 verses named under "Caution lines" below the
table each carry a "Do not use in groups" line in their verse block, with its row in `docs/caution-labels.tsv`; the
other verses in the table have none, for the reasons given there. The text's `reading` layer also keeps every verse
out of guidance until a verse is given a `Guide: yes` line; four have one (see Guide lines below).

| Verses | Why |
|---|---|
| 1.2.1 to 1.2.6 | The fire rites and their reward: perform them always, place the offerings, the seven tongues of fire, carried on the rays of the sun to the lord of the gods, the holy world of Brahma earned by good deeds. Religion-specific ritual with a promised heaven; read as a guarantee it misleads. 1.2.3 adds a threat: a rite done without its parts or against the rule "destroys that person's worlds up to the seventh". Never guidance |
| 1.2.7, second half; 1.2.8, 1.2.9 and 1.2.10 aimed at a person | 1.2.7, 1.2.8 and 1.2.9 are in Index B, quoted there in part only. "Fools who praise this as the highest good go again to old age and death" (1.2.7); fools, blind led by the blind (1.2.8); the childish who think they have reached the goal and fall in misery when their worlds are used up (1.2.9); the deluded who know no other good and enter this world or a lower one (1.2.10). Pointed at a named person, each is an insult, and each judges what follows death. Index B only, as quoted there; 1.2.10 in no index. Never guidance |
| 1.2.11 | Forest austerity, faith and living on alms, then through the door of the sun to the deathless person: the renunciate path with its promised end. Never press it on anyone as a call to leave home, work or family, and never to someone ill. Religion-specific. Never guidance |
| 1.2.12, second half; 1.2.13, first half | Who may seek and who may be taught: go fuel in hand to a teacher learned in the Veda and grounded in Brahman (1.2.12, in Index B for its first half; the verse names a class, a Brahmin, ब्राह्मणो, and Shankara's commentary says the Brahmin is specially entitled to this knowledge); teach only one who has come in the proper way, mind calm and senses at peace (1.2.13, in Index A for its second half only). Never use either half to refuse a questioner, to gatekeep learning, or to test anyone by birth, calm or conduct. Never guidance |
| 2.1.3 to 2.1.9 | The creation account: breath, mind, senses and elements born from it (2.1.3); fire its head, moon and sun its eyes, the Vedas its speech (2.1.4); a man pours seed into a woman (2.1.5); the Vedas, sacrifices, offerings and priests' fees (2.1.6); gods, humans, cattle, birds, austerity, faith, truth and chastity (2.1.7); the seven senses and seven worlds in the cave of the heart (2.1.8); seas, mountains and rivers (2.1.9). Religion-specific, and never quoted as science or as a fact about the world to a mixed group. 2.1.5 speaks of man and woman in the terms of its age: never guidance |
| 2.1.10 | Whoever knows it hidden in the cave of the heart "scatters the knot of ignorance here and now": read alone it promises an instant cure for ignorance. Private counsel at most, and never as a promise to anyone in distress. Never guidance |
| 2.2.1, 2.2.7, 2.2.9, 2.2.11 | The great abode in the cave of the heart (2.2.1); the divine city of Brahman and the deathless form of bliss (2.2.7); the highest golden sheath, the light of lights (2.2.9); Brahman in front, behind, right and left, below and above (2.2.11). Devotional teaching on the self; for a group that shares the tradition only, and in no index |
| 2.2.2, last line, aimed at a person; 2.2.4; 2.2.6, first three lines | The target to be pierced (2.2.2, in Index B): the target is the imperishable, and the line is never a threat or a call to aim at anyone. Om is the bow, the self the arrow, Brahman the target (2.2.4), and meditate on the self as Om (2.2.6, in Index A for its last quarter only): Om and meditation instruction, religion-specific. Never practice advice to a group, and never guidance |
| 2.2.8 and 3.1.6 as promises | 2.2.8 is in Index A for one's own doubts cleared; never promise anyone that their doubts, grief or deeds will clear. 3.1.6 is in Index A, first quarter; "truth alone wins" is never a guarantee that truth will win a case, an election or a dispute, and never a word against the one who lost |
| 3.1.2, second half; 3.1.3; 3.2.9 | Grief is gone when the other is seen (3.1.2, in Index B for its first half); merit and sin shaken off, the highest sameness reached (3.1.3); whoever knows the highest Brahman becomes Brahman, no one who does not know Brahman is born in that family, and such a one crosses grief and sin and becomes deathless (3.2.9). Said to someone grieving, ill or in crisis, each can read as calling their grief a failure; 3.2.9 also ties knowledge to birth in a family. Never to the newly bereaved. Never guidance |
| 3.1.4, last line; 3.1.5, second half | "The best of those who know Brahman" (3.1.4, in Index B for its third line) ranks knowers; never use it to rank people. Seen by ascetics whose faults are gone, won by a chaste life (3.1.5, in Index B for its first half): never as a test of anyone's life, sexuality or faults. Never guidance |
| 3.1.9 | The subtle self known by the mind, breath entered fivefold, the self shining forth when the mind is pure: a teaching on breath and mind, never quoted as a claim about the body or as practice advice. Private counsel at most. Never guidance |
| 3.1.10 | A person of pure mind wins whatever world and wishes they think of, so anyone who wants well-being should honor one who knows the self: a promised winning of wishes, and honor asked for gain. Read as a guarantee it misleads. Never guidance |
| 3.2.1, 3.2.5, 3.2.6, 3.2.7 | Free of desire, passing beyond the seed of birth (3.2.1); seers satisfied with knowledge entering into the all (3.2.5); ascetics freed in the worlds of Brahman at the final end, wholly deathless (3.2.6); the fifteen parts, the gods of the senses, deeds and the self made of knowledge becoming one in the highest, unchanging (3.2.7). Liberation and what follows death, stated as the book's belief; for a group that shares the tradition only, never to someone ill, old or bereaved as a promise, and in no index. Never guidance |
| 3.2.2, first half; 3.2.8 aimed at the bereaved | Born here and there through desires (3.2.2, in Index B for its second half) states rebirth as fact; never press it on anyone as a verdict on their life or death. Rivers leaving name and form behind (3.2.8, in Index B for one's own letting go) is never a word to someone bereaved, as if the person they lost were only a name and a form. Never guidance |
| 3.2.4 | Not won by one without strength, nor through carelessness, nor by austerity without the mark of renunciation: said to someone ill, disabled, old or in crisis, "without strength" and "carelessness" shame them. "The mark of renunciation" is Shankara's reading (see Meanings). Private counsel at most, in no index. Never guidance |
| 3.2.10, 3.2.11 | Teach this knowledge only to those who keep the rites, know the Veda, are grounded in Brahman, offer to the fire with faith and have kept the vow of the head (3.2.10); one who has not kept the vow does not study it, homage to the highest seers (3.2.11). Eligibility tied to ritual, learning and a vow; never use either verse to refuse a reader or a questioner. Religion-specific. Never guidance |
| 1.1.2, 1.1.8, 1.1.9, 1.2.1, 1.2.4, 1.2.7, 2.1.5, 2.1.8, 3.1.3, 3.1.4, 3.1.9, 3.2.1, 3.2.4, 3.2.10 | Our line follows Shankara's reading, or a disputed word, where the translators differ (see Meanings): kept out of Index A, and quoted, if at all, with that said. 1.2.7 and 3.1.4 are in Index B with the point noted there. No caution line needed for this alone |
| 2.2.3 | The prints disagree on one word (the base's संदधीत against सन्धीयत in Roer and संधयीत in Basu and the Anandashrama print), with the same sense. In no index: it was `doubtful` when the indexes were made. Its bow, arrow and target are also never a word aimed at a person. No caution line needed |

The rest of the text (1.1.1, 1.1.2, 1.1.4, 1.1.6, 1.1.7, 1.1.8, 1.1.9, 2.1.2, 3.2.3, second half) is the
lineage of the teaching and the description of the imperishable; it carries no caution beyond the rows above,
but it makes sense only inside the teaching and is in no index, except 1.1.4 and 1.1.5, which the Vedic
selection already offers, and 3.2.3, whose first half is in Index B.

**Caution lines (2026-12-29).** All 64 verses were read again, and each row above was tested against its verse:

- **Carry a line (23):** 1.2.1, 1.2.3, 1.2.5 to 1.2.12, 2.1.5, 3.1.2, 3.1.3, 3.1.5, 3.1.10, 3.2.2, 3.2.4 and 3.2.6 to
  3.2.11. Two lines say more than the table: "shakes off merit and sin" (3.1.3) can sound as if knowledge wipes a wrong
  away, and "becomes Brahman itself" (3.2.9) can feed the delusion of someone who believes they are God.
- **In Index A, so no line:** 1.2.13, 2.2.6, 2.2.8 and 3.1.6. Quote each only as its Index A row says.
- **Only religion-specific, which rule 0 covers, as in the Kaivalya:** 1.2.2, 1.2.4, 2.1.3, 2.1.4, 2.1.6 to 2.1.9, 2.2.1,
  2.2.4, 2.2.7, 2.2.9, 2.2.11, 3.2.1 and 3.2.5. None promises a reward for a rite, threatens, or speaks of dying.
- **The reason did not hold as a caution:** 2.1.10 speaks of ignorance, not of illness or distress; 2.2.2 names the
  imperishable as its target; 3.1.4 praises a knower and puts nobody down; 3.1.9 gives no practice and no claim about
  health.

**Guide lines.** Four verses carry a `Guide: yes` line: 1.2.13, 2.2.4, 3.1.1 and 3.2.3 (chosen by Rajesh Namase, 2026-12-29), each linked
from `MAP.md` under the situations it answers. No other verse is
offered from this file; the three verses also in the Vedic selection (1.1.4, 1.1.5, 3.1.6) are already offered from
their copies there, so their blocks here are not proposed.

## Corrections log

- **Caution lines (2026-12-29).** 23 verses carry a "Do not use in groups" line, with 21 rows in `docs/caution-labels.tsv`
  (1.2.8 shares the Katha's row for the same verse). No Sanskrit, English or status changed.
- **Second scan, two new reads, and a second read of each witness (2026-12-24).** The first scan (`wg1060`) had lost dots
  that this README had blamed on the print. Two more readers in fresh context read all 64 verses on
  2026-12-22 from the second scan, each without seeing the stored text or the other's work, and on 2026-12-24 two others
  read all 64 again in Roer's and Basu's prints, one each, without the first reads. No Sanskrit or English line changed:
  - **The base:** the two reads match each other on every letter and mark, and the stored text everywhere but at the ꣳ of
    2.1.6 (written ं) and व्योमन्यात्मा in 2.2.7 (corrected since 2026-12-14). All 186 marks once supplied from the witnesses
    are printed. So are क्रतवो (2.1.6), संदधीत (2.2.3) and ऋषिरङ्गिराः (3.2.11): the misprints ऋतवो and ऋषिराङ्गिराः and the
    missing anusvara of सदधीत, logged below, came from the first scan. This entry supersedes those statements.
  - **The witnesses:** where the two reads of a witness differed, the page image was looked at a third time, enlarged.
    Basu has तं in 1.2.13 (first read: तां left out), संधयीत in 2.2.3 (first read: सन्धीयत) and सखाया, its last stroke
    damaged, in 3.1.1 (first read: सखायः). Roer has विश्वरुपी in 1.2.4 (first read: विश्वरूपी), and its द्वा in 3.1.1 carries
    an ink blot (second read: द्वां). Seven readings the first reads had passed over are now recorded: in Roer, जिह्वा (1.2.4)
    and सौम्य (2.2.3); in Basu, गुहाशयां (2.1.8), कामान्य (3.2.2), तस्येष (3.2.3), नामरूपेऽविहाय (3.2.8) and अङ्गिरा (3.2.11).
    Roer's मूर्द्ध्वा (2.1.4), first taken as spelling, has a letter too many. Roer's वेदितव्य इति (1.1.4) and जुह्वते एकर्षिं
    (3.2.10), once listed as readings, are differences of sandhi.
  - **Statuses reset from the new evidence:** 36 `print-checked`, 27 `witness-checked` and 1 `doubtful`, where this README
    had 2, 61 and 1. Thirty-four verses rise from `witness-checked` to `print-checked`: 1.1.1, 1.1.3, 1.1.5 to 1.1.9;
    1.2.3, 1.2.5 to 1.2.9, 1.2.12; 2.1.1 to 2.1.3, 2.1.7; 2.2.4, 2.2.8 to 2.2.11; 3.1.1, 3.1.2, 3.1.4 to 3.1.9; 3.2.1,
    3.2.4, 3.2.7. None goes down. Every Check line is rewritten.
  - **2.2.3 settled the same day:** the introduction's sentence on it was changed (Rajesh Namase, 2026-12-24), so the verse
    is `witness-checked`, and the counts are 36 `print-checked` and 28 `witness-checked`, none doubtful.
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
- **Three readings corrected after the stage 5 review (2026-12-22).** A fresh-context review found three words stored as
  the first scan (`wg1060`) shows them, without a mark that every witness has. Each was then looked at in both scans of
  the 1910 volume (the second is named under Edition and conventions) and in Roer's and Basu's prints:
  - **1.2.5:** त नयन्त्येताः corrected to तं नयन्त्येताः. First scan, leaf n42: त; second scan, leaf n48: तं. Roer and Basu
    तन्नयन्त्येताः.
  - **1.2.10:** हीनतर वा corrected to हीनतरं वा. First scan, leaf n45: हीनतर; second scan, leaf n51: हीनतरं. Roer हीनतरञ्च,
    Basu हीनतरं च.
  - **2.1.2:** परतः परं corrected to परतः परः. First scan, leaf n53: पर with a short stroke above the र and a gap after
    it; second scan, leaf n59: परः. Roer and Basu परः.
  All three stay `witness-checked`. The review's changes to the English (1.2.8, 1.2.12, 2.1.10, 2.2.7, 3.1.9, and
  parentheses around words supplied from the commentary in 2.1.5, 2.1.8, 2.1.10, 2.2.1, 2.2.6, 2.2.7 and 3.1.7) are
  explained under Meanings where a reading is at stake.
- **Numbering:** the base's verses 2.2.7 and 2.2.8 stored as one verse 2.2.7, and its 2.2.9 to 2.2.12 as 2.2.8 to 2.2.11
  (see Numbering).
- **Conventions applied to the print** (listed under Edition and conventions): 186 anusvara and visarga marks supplied
  from the witnesses; ꣳ written ं; verse numbers written ॥ N ॥, twelve of them missing in the print.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 42 points, 2 were accepted, 23 in part and 17 rejected. The sense changed in 1.2.11 (a deathless
  person whose self is unchanging, where the line named the highest self), 2.2.1 (manifest, known as the one that
  moves in the cave), 2.2.3 (pierce the target, with meditation), 2.2.7 (the heart is set in the hollow of its lotus)
  and 3.1.2 (sunk down, grieving in helplessness). English changed as well in 1.1.6, 1.1.9, 1.2.4, 1.2.6, 1.2.13,
  2.1.2, 2.1.5, 2.1.7, 2.2.2, 2.2.4, 2.2.6, 3.1.4, 3.1.5, 3.1.7, 3.1.8, 3.1.10, 3.2.1, 3.2.5 and 3.2.7 to 3.2.10,
  partly to stand further from the old translations. Rudrahridaya 38 changed with 2.2.4. No Sanskrit letter and no
  status changed.
- **2026-12-29, released.** Rajesh Namase, 2026-12-29: "Go", on the question to put the Mundaka, Mandukya and Prashna on
  the live site.

## Not yet done

- **Guide lines:** any beyond the four of 2026-12-29 are Rajesh Namase's choice.
- **2.2.3, the reading:** which of संदधीत, संधयीत and सन्धीयत stood in Shankara's own text is open; another print of his
  commentary would help. The base's word is kept, and the sense is the same in all three.
- **Three small points of layout** where the stored lines differ from the clear scan: the print's hyphens after यान्यपश्यं
  (1.2.1) and रागा (1.2.9), and अन्तःशरीरे set as one word (3.1.5). No Sanskrit line was changed on 2026-12-24.
- **Cover:** painted (2026-12-29): sparks from a blazing fire (2.1.1).
