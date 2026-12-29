# Atma Upanishad: the whole text

The *Atma Upanishad*: 35 numbered passages: four of prose, then 31 verses, all stored in one file, [`atma.md`](atma.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done
2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context review) done
2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text आत्मोपनिषत् (the 1925 print adds ॥ ७९ ॥, its number in that book, and closes it
इत्यात्मोपनिषत्समाप्ता), so the registry's Devanagari title is आत्मोपनिषत्. In the larger type the 1921 print closes
only with इत्युपनिषत्; the name stands again in the commentary's closing line, आत्मोपनिषद्विवरणं, which counts the
text as the 76th.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The person is threefold (1.1). The first self is the body, a list of parts that is born and dies (1.2). The inner
> self feels, remembers, hears, acts and understands (1.3). The highest self is imperishable, without qualities or
> parts, beyond thought, and outside the round of birth and death (1.4). The verses then speak of that one alone, which
> they call Shiva, pure and nondual (2.1). Brahman itself appears as the universe and as every division in it (2.2,
> 2.3). The universe appearing as true sets the round of birth and death going, and its appearing as untrue makes that
> round cease (2.4, 2.5). The self is ever established and waits for no place, time or purity (2.6, 2.7), and nothing
> else can light up what lights up everything (2.8 to 2.10). The one who knows it lives content, embodied yet bodiless
> (2.10 to 2.20), and is always Brahman, as an actor is a man in any costume (2.21, 2.22). When the limiting conditions
> dissolve, that person is Brahman, as water poured into water is one (2.22 to 2.24), and does not return again (2.25).
> Bondage and liberation are fashioned by maya, like the snake seen in a rope, and are not in the self (2.26 to 2.29).
> In the ultimate truth no one is bound and no one released (2.31).

## Numbering

By part and passage number (`Atma 2.6`). The base print (Adyar, 1921) numbers the four prose passages १-१ to १-४,
which are 1.1 to 1.4 here, and then the verses १ to ३१, which are 2.1 to 2.31 here; the 2 before the point is ours.
The print sets no number at the end of 1.3, only a double danda; its १-३ stands at the end of the commentary on it.
From 2.5 on, the printed number often falls after the first line of a couplet, so the sense runs from one number into
the next: the second line of 2.5 goes on into 2.6, and that of 2.10 into 2.11. The 1925 Nirnaya Sagar print runs the
four prose passages and the first verse together as its 1; its 2 to 31 are the same verses as 2.2 to 2.31 here, so a
bare number from that print does not point to the prose at all.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 90 to 97. It is chosen as the base because it keeps the four prose passages apart and
  numbers the text throughout (1.3 excepted), while the 1925 Nirnaya Sagar print runs the four prose passages and the
  first verse together under one number.
- **The scan.** Read from archive.org `wg1243`, leaves n123 to n130 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 35 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः—इति शान्तिः), the closing line
  इत्युपनिषत् ॥, which the print sets apart after 2.31, the editor's topic headings, his footnotes of variant
  readings, and Upanishad Brahmayogin's commentary with its closing line.
- **Kept as printed in 1.3:** प्रलयाविजृंभितादिभिः with a long आ after प्रलय, and पुराणः न्यायमीमांसा, where a
  footnote figure stands between the two words and a word space is stored in its place. The print's footnotes give
  प्रलयवि, पुराणं and न्यायो from other copies.
- **Verses divided by the commentary:** in 2.5, 2.10, 2.22 and 2.24 the print sets commentary and a topic heading
  between the two lines of the verse. The two lines are stored together.
- **Footnote variants of note:** in 1.4 सोप for नोप at the start of नोपलभ्यते ("it is grasped" for "it is not
  grasped"), and स्थीयते or छिद्यते for स्विद्यते; in 2.27 अवृतेः for आवृतेः, which is also what the 1925 print has.
- **The scan:** in some words the thin stroke of the vowel sign े did not ink and only its slanted head is left, as in
  भेदेन (2.3), नावर्तते (2.25) and आवृतेः (2.27); the त् of तथाऽऽत्मनि (2.24) is broken. Both readers read these
  places the same way. Pen or pencil marks by a former reader of the book, on pp. 96 and 97, are left out.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 90 to 97, read from the page images of archive.org `wg1243` (leaves n123 to n130) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 451 to 453 (leaves n463 to n465; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 30 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 5 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (three places in this text; see the Corrections log). The page or pages named for the witness
are those of its own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.3, 1.4, 2.14, 2.21, 2.27. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: परमात्मन् / अन्तरात्मन् is "highest self / inner self"; अद्वय / अद्वितीय / निर्द्वय is
"nondual / without a second / without duality"; जगत् is "the universe"; संसार is "the round of birth and death"; उपाधि
is "limiting condition"; सन्मात्र is "sheer being"; वस्तु is "thing"; पदार्थ is "object"; प्रमाण is "means of
knowledge"; विज्ञान / वेदन / प्रत्यय / धी is "understanding / insight / notion / thought"; बुद्धि is "intellect";
शास्त्र is "treatise"; धर्मशास्त्र is "books of law"; काम / इच्छा / द्वेष is "desire / wish / aversion"; विकल्पना,
कल्पना / निर्विकल्प is "imagining / without distinctions"; क्लृप्त is "fashioned"; मुक्त, विमुक्त / मोक्ष, मोक्षण is
"free (2.20), set free (2.16, 2.17) or released (2.31) / liberation"; मुनि / यति is "sage / ascetic"; धारणा /
प्रत्याहार / समाधि is "concentration / withdrawal / absorption"; परमार्थता is "the ultimate truth". The library's
shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath", पुरुष "person". Words in parentheses are
supplied.

**Words shared with other stored texts.** 2.31 is word for word Mandukya Karika 2.32 and carries the same English.
Amritabindu 10 is a near twin of 2.31, with the same first and last quarters and other words between; its English is
its own, and has "the highest truth" where 2.31 keeps the Karika's "the ultimate truth". The first half of 2.30 has
the five words of the first half of Shvetashvatara 6.19 (निष्कलं निष्क्रियँ शान्तं निरवद्यं निरञ्जनम्) in another
case; the English there has "calm, blameless, stainless" and here "at peace, without fault, without stain", because
निरञ्जन is "without stain" in 1.4 too and the run of "without" goes on to "without a second". The bodiless one whom
the pleasant and the unpleasant do not touch (2.14, 2.15) stands in nearly the same words at the close of Chandogya
8.12.1 (अशरीरं वाव सन्तं न प्रियाप्रिये स्पृशतः); अशरीर is "bodiless" here and "without a body" there. 1.3 shares the
series श्रोता घ्राता रसयिता and कर्ता विज्ञानात्मा पुरुषः with Prashna 4.9; विज्ञानात्मा is "the self of
understanding" here, beside this text's "inner self" and "highest self", where the Prashna has "the person whose self
is knowing".

Notes on single lines:

- **1.1:** अङ्गिराः is the subject of अजायत, "was born", with the commentary, which explains the name as the highest
  self (परमात्मा); "(the highest self)" is supplied from it. आत्मन् in this first sense is the body, as 1.2 shows.
- **1.2:** त्वक् and चर्म both mean skin; the line tells them apart as outer and inner, in words we supply. अङ्गुष्ठ
  can be the thumb or the big toe. श्रोत्र is "ears" here, in a list of body parts, and "hearing" elsewhere. "The
  self" here is the bodily self, the first of the three in 1.1.
- **1.3:** उदात्त and अनुदात्त are the high and low tones of recitation; ह्रस्व, दीर्घ and प्लुत are the three vowel
  lengths. प्रलयाविजृंभित is read as प्रलय with आविजृंभित, "swooning, yawning", close to the variant प्रलयवि-. The
  print's पुराणः goes with पुरुषः, "the ancient person"; the variant पुराणं would instead put the Purana at the head
  of the list with Nyaya (logic) and Mimamsa (the reading of the Veda). "(With)" is supplied, since the list of books
  has no verb. The इति that closes the list is not translated.
- **1.4:** अक्षर is "the imperishable"; it also means "syllable", and so can point to Om. The compound ending -चिन्तक-
  is taken as the one who reflects, who reaches the self by these images of smallness; "(seed)" is supplied, since
  वटकणिका is only "banyan speck". For नोपलभ्यते, "it is not grasped", three manuscripts read सोपलभ्यते, "it is
  grasped", which reverses the sense; the commentary explains that reading, "it is reached". For स्विद्यते, "sweat",
  variants give स्थीयते (from "stand") and छिद्यते, "is cut"; for अनिर्वर्ण्यः two manuscripts have निर्वर्ण,
  "colorless". संसार is "the round of birth and death".
- **2.1:** शिव is kept as "Shiva", the fixed term; as an adjective it means "kindly, blessed". अद्वय is "nondual"
  throughout.
- **2.2:** जगत् is "the universe", to keep it apart from लोक, "world".
- **2.5:** The question runs on into 2.6. अपेक्षते is active in form; the sense needed is "is required".
- **2.6:** The first half completes the question of 2.5. प्रमाण is a means of valid knowledge, such as perception. Two
  manuscripts have स्वस्मिन् for यस्मिन्, "when itself is there" for "given which".
- **2.7:** Devadatta is the stock name for any man, like John Smith. "It" is the self of 2.6. The comparison is
  completed in 2.8.
- **2.8:** The first half completes 2.7; the second runs on into 2.9.
- **2.9:** The first half completes 2.8; the second runs on into 2.10. शास्त्र is "treatise".
- **2.10:** The first half completes 2.9; the comparison of the child is completed in 2.11. वस्तु here is the thing
  played with.
- **2.11:** कामान्निष्कामरूपी is divided as कामान् निष्कामरूपी, "(among) desires, in a desireless form"; it could also
  be कामात्, "out of desire" or "at will", and the words recall कामरूप्यनुसंचरन् in Taittiriya 3.10. Four manuscripts
  have सन् चरति for संचरति, which gives the same sense.
- **2.12:** The subject is the sage of 2.11, masculine in the Sanskrit. सर्वात्मना could also mean "with the whole
  being". The sentence runs on to the first half of 2.14.
- **2.13:** भुज् means both to eat and to enjoy or undergo; "the fruits" are the results of action. The sentence runs
  on to the first half of 2.14.
- **2.14:** The second half runs on into 2.15. क्वचित् is "at any time"; it can also be "anywhere".
- **2.15:** The first half completes 2.14; the second, about an eclipse, runs on into 2.16. शुभ and अशुभ are also "the
  lucky and the unlucky".
- **2.16:** The first half completes 2.15; the second runs on into 2.17.
- **2.17:** The first half completes 2.16. मुक्तदेहः is taken as "the body of the one set free", which carries on into
  2.18; it could also be "the one who has let go of the body".
- **2.18:** The first half completes 2.17; the comparison is completed in 2.19.
- **2.19:** No तथा answers the यथा of 2.18, so "(so)" is supplied. यथा कालोपभुक्तिषु is taken as one phrase, "in
  experiences according to their time". One manuscript has -उपपत्तिषु, "as time brings things about". लक्ष्यालक्ष्य is
  "the perceived and the unperceived", word for word what can be marked and what cannot; it could also mean "aim and
  no aim". The second half runs on into 2.20.
- **2.20:** The first half completes 2.19; the second runs on into 2.21. ब्रह्मविदुत्तम is "the highest", ब्रह्मवित्तम
  "the best" and ब्रह्मविच्छ्रेष्ठ (2.22) "the foremost" knower of Brahman.
- **2.21:** The first half completes 2.20; the comparison is completed in 2.22. उपाधि is a "limiting condition", such
  as the body, that makes the self seem bounded.
- **2.22:** The first half completes 2.21; the comparison is completed in 2.23. "Space" here is व्योमन्, a synonym of
  आकाश.
- **2.23:** The first half completes 2.22; the comparison is completed in 2.24.
- **2.24:** The first half completes 2.23. विदेहकैवल्य, "bodiless aloneness", is final freedom without a body.
  सन्मात्र is "sheer being", being and nothing else. The second half could also be joined to 2.25 as what the ascetic
  reaches.
- **2.25:** The second half runs on into 2.26. सदात्मकत्व is divided as सत् and आत्मकत्व, "having being as its self";
  with सदा it would be "always being the self".
- **2.26:** The first half completes 2.25; the second runs on into 2.27.
- **2.27:** The first half completes 2.26. आवृति, "covering", is what would hide the self: bondage is said when it is
  there, liberation when it is not. One manuscript has अवृतेः, "of non-covering".
- **2.28:** The first half answers 2.27; the second runs on into 2.29. वस्तु, "the thing", is here the one real thing.
- **2.29:** The first half completes 2.28. बुद्धि is "intellect". "The eternal thing" is the one real thing of 2.28.
- **2.30:** व्योमवत् is "like space": the truth is as free of what is imagined in it as space is. निष्कल here and
  निरवयव in 1.4 are both "without parts". अद्वितीय is "without a second", beside अद्वय, "nondual".
- **2.31:** The same verse as Mandukya Karika 2.32, and its English is the same line. साधक is one who works toward a
  goal by practice, "one striving".

Places marked as uncertain:

- 1.1: अङ्गिराः is read with the commentary as the subject of "was born". It could also be the name of the speaker,
  with a verb of saying supplied.
- 1.3: loosely built. लिङ्ग is taken as closing the compound of marks; प्रलयाविजृंभित as प्रलय + आविजृंभित, "swooning,
  yawning" (अविजृंभित would be "not yawning"); पुराणः as an adjective of पुरुषः, though the variant पुराणं makes it
  the Purana; the list of books has no construction, and "(with)" is supplied.
- 1.4: the long compound ending in -आत्मचिन्तकवटकणिका does not construe strictly; taken as the one who reflects on the
  self and the banyan speck, with the images of smallness as the means of reaching it. The text has both लभ्यते and
  नोपलभ्यते; both are kept, as "reached" and "not grasped".
- 2.5: नियमः को न्वपेक्षते is active where a passive is expected; translated "what rule is needed".
- 2.11: कामान्निष्कामरूपी divides as कामान् or as कामात् ("out of desire", "at will"); the first is chosen.
- 2.17: मुक्तदेहः is read as the body of the one set free, because 2.18 goes on to speak of a thing moved by the
  breath.
- 2.19: यथा कालोपभुक्तिषु is printed as two words; read together as "according to time". लक्ष्यालक्ष्यगति is "the way
  of the perceived and the unperceived"; "aim and no aim" is possible.
- 2.24: the second half may stand alone (chosen) or be the object of प्रपद्य in 2.25.
- 2.25: सदात्मकत्व read with सत्, "being"; सदा, "always", is possible.
- 2.30: व्योमवत् may compare the truth to space (chosen) or go with कल्पना.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Atma is a teaching on the
   threefold person, Brahman appearing as everything, and bondage and liberation fashioned by maya, and it rests on
   the Upanishads' own belief about birth, death and release; in a mixed-faith thread, use the references in
   `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`atma.md`](atma.md), copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Atma 2.3: "गुरुशिष्यादिभेदेन ब्रह्मैव प्रतिभासते" (through the division into teacher, student and the
   rest it is Brahman itself that appears).`
3. Hard lines apply: a line supports the point and never labels a person. Several verses run on across their
   numbers (2.5 to 2.10, 2.12 to 2.14 and onward), so quote only the half a row gives. "I am Brahman" (2.8) and "is
   Shiva himself" (2.20) are said of the knower and of one who abides as the self alone; never hand either to someone
   in mania or psychosis or who believes they are God.
4. Never hand a passage on the body born and dying, hunger and pain set aside, the cast skin, destiny, the broken
   pot, not returning, or none bound and none released (1.2, 2.10, 2.17 to 2.19, 2.21 to 2.27, 2.29 and 2.31) to
   someone grieving, ill, dying, captive, abused or in crisis as if their pain did not matter. Those passages are in
   the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A talk on how the world and Brahman are related | **2.2** | जगद्रूपतयाऽप्येतद्ब्रह्मैव प्रतिभासते | In the form of the universe too it is this Brahman itself that appears, through the division into knowledge, ignorance and the rest, through the division into existence, nonexistence and the rest. Quote the first half only; the second half speaks of divisions into knowledge and ignorance, existence and nonexistence. |
| A teacher and students reading together | **2.3** | गुरुशिष्यादिभेदेन ब्रह्मैव प्रतिभासते | Through the division into teacher, student and the rest it is Brahman itself that appears; when the truth is seen, there is Brahman itself alone, pure. Quote the first half only; the second half says that when the truth is seen there is Brahman itself alone, pure. It never sets aside what a teacher or a student owes the other. |
| A talk on whether the self has to be gained | **2.6** | अयमात्मा नित्यसिद्धः प्रमाणे सति भासते | This self, ever established, shines when the means of knowledge is there. Quote the second half only. The verse runs on from 2.5, which asks what rule is needed to know a pot, and its first half speaks of the means of knowledge and the thought of the object. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Feeling that I must wait for the right place or hour to turn to the self | **2.7** | न देशं नापि कालं वा न शुद्धिं वाऽप्यपेक्षते | It needs no place, no time and no purity. Quote the first half only; the second half is the understanding "I am Devadatta", and 2.8, "I am Brahman", stays out of groups. Purity here is what the self does not wait for, never a word about cleanliness or health. |
| Delighting without "mine" or "I", in one's own day | **2.11** | तथैव विद्वान् रमते निर्ममो निरहं सुखी | just so the one who knows delights, without "mine", without "I", happy. The sage who walks alone moves among desires in a desireless form. Quote the first half only; the second half is the sage who walks alone among desires in a desireless form. For oneself, and never to tell someone grieving or in need to be happy. |
| Thinking that something stands between me and Brahman | **2.28** | नावृतिर्ब्रह्मणः काचिदन्याभावादनावृतम् | Brahman has no covering at all; since there is nothing else, it is uncovered. Quote the first half only; the second half, on the notions "it is" and "it is not", runs into 2.29, which stays out of groups. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1.2 | The body part by part, born and dying: never to someone grieving, gravely ill, or distressed about their body. Never guidance |
| 2.4, 2.5, 2.30 | No universe and nothing else, the universe appearing as untrue, and no imagining in the supreme truth: never to someone who feels unreal or cut off from the world, and 2.5 never to someone in grief, pain or despair. Never guidance |
| 2.8, 2.20 | "I am Brahman" and "is Shiva himself": never to someone in mania or psychosis, or who believes they are God. Never guidance |
| 2.10 | Hunger and the body's pain set aside as a child plays: never to someone hungry, in pain or ill, or a sick child's parent. Never guidance |
| 2.12 | Content without wealth or a helper: never to someone in poverty or left without help. Never guidance |
| 2.13, 2.15 | Not a doer though doing, and good and evil not touching the knower: never as an excuse for wrong, or to brush off someone harmed. Never guidance |
| 2.17 to 2.19 | The cast skin of a snake, the body moved by breath, and the body carried by destiny: never to someone grieving, dying, seriously ill, disabled or struck by misfortune. Never guidance |
| 2.21 to 2.25 | Limiting conditions perishing and dissolving, the broken pot, bodiless aloneness and not returning: never to someone grieving a death or thinking of ending their life. Never guidance |
| 2.26, 2.27, 2.29, 2.31 | Bondage and liberation fashioned by maya, and none bound and none released in the ultimate truth: never to someone captive, abused, oppressed, or struggling and asking for help. Never guidance |

No caution lead was dropped: each lead from the translator and the review was tested against its passage and held. The rest of the
text (1.1, 1.3, 1.4, 2.1, 2.2, 2.3, 2.6, 2.7, 2.9, 2.11, 2.14, 2.16, 2.28) carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 2.3, teacher
and student, for what appears through a division; 2.2, Brahman appearing as the universe; 2.6, the self ever
established, for what shines when knowledge is there.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 35 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 5 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at three letters, each looked at again on the
  page image: the print has मेढ्र and रसयिता in the prose; at 2.18 the scan does not settle whether it has दारू or
  दारु, and that place is not counted.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.4, 2.6, 2.19, 2.25, 2.26, 2.27, 2.30, and the introduction. Notes changed: 1.3,
  1.4, 2.11, 2.12, 2.13, 2.19, 2.29. Caution leads added: 2.4, 2.8, 2.13, 2.20, 2.27, 2.30. Statuses changed: none;
  the counts stay 30 and 5. The terms list and the sentences on words shared with other stored texts were brought up
  to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 1.1 (the highest self was born as the threefold person; the name is explained so in
  the commentary), 1.2 and 1.4. Notes changed at 1.1, 1.2, 1.4 and 2.14, and the first sentence of the draft
  introduction with 1.1. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (3), the do-not-use list, MAP
  candidates in this README with no MAP row added, and a caution line in the block of 22 passages (1.2, 2.4, 2.5, 2.8,
  2.10, 2.12, 2.13, 2.15, 2.17, 2.18, 2.19, 2.20, 2.21, 2.22, 2.23, 2.24, 2.25, 2.26, 2.27, 2.29, 2.30, 2.31), with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. One sentence
  of the draft introduction was given its passage number, so every sentence stands on a named passage. In
  `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit, English line or
  status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): a child at play, wood carried by the stream.
