# Garuda Upanishad: the whole text

The *Garuda Upanishad*: 25 numbered passages, prose mantras with nine verses in 5, in one file,
[`garuda.md`](garuda.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-29. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text गरुडोपनिषत्, and that is the registry's Devanagari title, which the English title
follows. The 1925 Nirnaya Sagar print closes the text इति श्रीगारुडोपनिषत्समाप्ता; its heading gives the number ॥ १०३
॥ and its page heads ॥ १०६ ॥. The base print has no closing line that names the text; its commentary counts it as the
102nd of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> This short Upanishad hands down a set of mantras, sacred formulas for reciting, against poison; it calls them the
> Garuda knowledge of Brahman, the highest reality. Garuda is the great bird on which the god Vishnu rides (1, 2, 5).
> What it says of poison is not true: a mantra destroys no poison and keeps no snake away. The text says that Brahma
> taught this knowledge to Narada, and that it came through Brihatsena and Indra to Bharadvaja, who gave it to his
> students, who wished to live (1). Its stated use is in murmuring, to please Garuda and to destroy all poison (2).
> First its words of homage are placed on the fingers and hands, and the directions are bound (3, 4). In the
> meditation that follows, Garuda, whom it calls the mount of Vishnu, wears the great serpents as bracelet, sacred
> thread, girdle and necklace; he is golden to the knees, white as snow to the hips and red as saffron to the neck,
> and the text says that he quickly destroys poison, as fire destroys a heap of cotton (5). Mantras call on him to
> destroy, to remove and to cut the poison (6, 7, 10), and one passage praises him as the fair-winged bird whose head,
> wings and limbs are hymns, chants and meters (11). A spell declares that the poison is slain, by Brahman and by
> Indra's thunderbolt (9, 12); it is said again against each of ten great serpents (13 to 22), against spiders,
> scorpions and other creatures (23), and against a long list of creatures, wounds, sores and spirits (24). The text
> promises that snakes do not harm, as long as life lasts, one who recites or hears it on the day of the new moon, and
> that one who has had Brahmins learn it may free a person from poison with a blade of grass, with the eye or with the
> mind (25). None of these promises is true. A bite, a sting, a poisoning or a serious wound needs a doctor at once,
> and a sore that does not heal needs one too; a mantra is no treatment and no protection.

## Numbering

By passage number (`Garuda 11`). The base print (Adyar, 1923) numbers its passages in one row from 1 to 25, with no
number missing. The 1925 Nirnaya Sagar print numbers only the nine verses of our 5, as 1 to 9, and leaves the rest
without a number.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 32 to 40. It is chosen as the base because it numbers all 25 passages, while the 1925
  Nirnaya Sagar print numbers only the verses of 5, and because its words construe better in places: तक्षकः and
  नागाभरणभूषितम् in 5 and the full sentence on Takshaka in 15. The 1925 Nirnaya Sagar print has the right words in the
  three places where the base print has a slip of type, two in 5 and one in 25.
- **The scan.** Read from archive.org `wg1248`, leaves n57 to n65 (leaf = printed page plus 25). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 24 of the 25 passages. The other: 5, the two reads differing on the word ध्यानम्, a
  label set in the margin of the print, which is not stored.
- **Slips of type corrected,** each named, with its ground, on its Check line: 5 पौण्ड्रकालिकनागाभ्यां, printed
  पाण्ड्रकालिकनागाभ्यां; 5 कुङ्कुमारुणमाकण्ठं, printed कुङ्कुमारुणमाकन्थं; 25 काष्ठे न, printed काष्ठान्. A letter is
  corrected only where the print's letters cannot be read as they stand. Everything else is the base print's, odd
  forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः), the label ध्यानम् set in the margin
  of 5, the editor's topic headings above the passages (the first is गारुडविद्यासंप्रदायः), his footnotes of variant
  readings, and Upanishad Brahmayogin's commentary with its closing line (इति
  श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from the 1925 Nirnaya Sagar print, the verse between its
  heading and its chant (विषं ब्रह्मातिरिक्तं and so on), the chant before and after the text (ॐ भद्रं कर्णेभिरिति
  शान्तिः), the word हरिः before the first ॐ, हरिः ॐ तत्सत् at the end and its closing line (इति
  श्रीगारुडोपनिषत्समाप्ता).
- **What only one print has:** पौर्णमास्यां, "on the full moon day", before पुरोवाच in 12 is only in the 1925 Nirnaya
  Sagar print. A footnote of the base print says that 22 is only in the printed book and not in the manuscripts; the
  1925 print has it.
- **Small words the prints spell differently throughout:** तत्कारि मत्कारि here, तत्कारी मत्कारी in the 1925 print, in
  9 and in 12 to 23; a footnote to 9 gives the same from the printed book.
- **Words we could not settle:** घ्रणासानां in 24, the same in both prints, is no known word and is kept as a name;
  who moves in स चरति (9 and 12 to 23) is not said.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 32 to 40, read from the page images of archive.org `wg1248` (leaves n57 to n65) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 543 to 546 (leaves n555 to n558; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers. The places in the Taittiriya Samhita and the
Vajasaneyi Samhita that the notes name were looked up in texts on Sanskrit Wikisource, for the reference only.

## Verification

| Status | Count |
|---|---|
| print-checked | 6 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 19 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 5, 6, 7, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
21, 22, 23, 24, 25. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: विषनाशिनी is "the destroyer of poison"; विषदूषिणी is "the spoiler of poison"; विषहारिणी is
"the remover of poison"; विषशोषणी, विषशोषिणी is "the drier-up of poison"; विषरूपिणी is "the one whose form is poison";
हत, हन is "slain, slay"; तत्कारि मत्कारि is "the doer of that, the doer of mine"; वज्र is "thunderbolt"; नाग is
"Naga"; कालानल is "the fire of time"; विष्णुवल्लभ, हरिवल्लभ is "whose lord is Vishnu, whose lord is Hari"; सुपर्ण is
"fair-winged bird"; गरुत्मान् is "the winged one"; दिग्बन्ध is "the binding of the directions"; भूत, प्रेत is "spirit,
ghost"; लूता, प्रलूता is "spider, praluta"; श्रीमहागरुड is "the revered great Garuda". The library's shared choices
hold for आत्मन् "self", ब्रह्म "Brahman". Words in parentheses are supplied.

**Words shared with other stored texts.** The placing on the hands in 3 has the frame of Shukarahasya 23 and 25, from
the thumbs to the palms and backs of the hands, and its last words, एवं हृदयादिन्यासः, stand there too, with the same
English. 4 is the last line of Shukarahasya 25, with the same English; it stands in Shukarahasya 20, 23 and 27 too.
The words अष्टौ ब्राह्मणान् ग्राहयित्वा in 25 stand in Akshi 1.1 and, with सम्यक्, in Ganapati 18, with the same
English.

Notes on single lines:

- **1:** The commentary takes the knowledge of Brahman here as knowledge of the lower Brahman, named after Garuda, and
  explains why Bharadvaja gave it to students who wished to live: when the body is lost there can be no knowing.
- **2:** "The revered" is श्री before the name. मम may go with the poison ("all my poison") or with the purpose ("for
  me").
- **3:** The placing of the mantra on the hands, worded as in Shukarahasya 23. विष्णुवल्लभ is usually "dear to
  Vishnu"; the commentary on passage 5 explains the like word हरिवल्लभ as "whose lord is Hari", and the line follows
  it in both. The fire of time (कालानल) is the fire that burns up the world at its end.
- **4:** The words are those of Shukarahasya 23. The binding of the directions is a rite of protection on every side.
- **5:** The Nagas are the great serpents, worn here as ornaments. हरिवल्लभ is "whose lord is Hari", from the
  commentary; the word is usually "dear to Hari". स्वस्तिकः stands in the nominative; one manuscript in the footnote
  has स्वस्तिकं. भुजान्तर, "between the arms", is the chest. The print has पाण्ड्र, with the sign over its first
  letter lost, corrected here to पौण्ड्र, as in the 1925 print: the same name is पौण्ड्रकालिक, one Naga, in passages
  21 and 24, but the dual here makes two. The print has आकन्थं, corrected here to आकण्ठं, "up to the neck", with the
  1925 print; manuscripts in the footnote have कन्धं and स्कन्धं, "shoulder". The body is gold, snow-white and red by
  parts, and then red as a whole; the text gives both. The last sentence names no subject; the commentary speaks of
  the poison of snakes and the like destroyed in keeping with the worshiper's meditation.
- **6:** The commentary calls this the garland mantra of Garuda. ओमीमों is the three syllables om, im, om run
  together. वज्र is "thunderbolt"; it can also mean diamond. अप्रतिशासन is "whose command none can oppose". "(person)"
  is supplied after अस्मिन्, "into this". स्पृष्टानां, "of those touched", can be those whom the poison has touched.
  The poison "of the wicked" (दुष्टानां) is that of vicious creatures.
- **7:** The commentary explains the first as said of his color, and the second as said of him in the form of the
  whole universe, in whose fist is the disk of the sun.
- **8:** क्षिप is kept as it sounds: with Om and svaha it makes the five syllables of Garuda's root mantra. As a word
  it means "throw (it) off".
- **9:** The frame of passages 9 to 24 is worded here and carried through. The commentary does not explain it. स चरति,
  "he moves", names no one: it may be the serpent or Garuda. तत्कारि मत्कारि is taken as "doer of that, doer of mine",
  with the feminine words that follow. By its short i the form is one of address ("you doer of that"); the 1925 print
  has the nominatives तत्कारी मत्कारी, and the line follows that sense. That print also writes सचरति as one word
  throughout. The feminine words fit the knowledge (विद्या) of passage 1, and "(She is)" is supplied for it. ब्रह्मणा
  can be "by Brahman", "by the sacred word" or "by Brahma". ते can be "for you" or "your".
- **10:** आवेशय is "make enter", with no object in the Sanskrit; passage 6 has आविश, "enter". The words are close to
  those of passage 6, which has "marked by" (आलक्षित) for "adorned with" (अलंकृत).
- **11:** Garuda praised as a bird made of the Veda. The words belong to the Yajurveda: Taittiriya Samhita 4.1.10,
  word for word, and Vajasaneyi Samhita 12.4, in a slightly different order. The commentary explains सुपर्ण as "having
  fair wings" and गरुत्मान् as the one who roots out poison (गर). "(hymn)", "(chant)" and "(the trunk)" are from the
  commentary, for which आत्मा is the middle of the body. The commentary makes the Dhishnya hearths meters too and the
  hooves the Yajus formulas; the plain order of the words pairs the hearths with the hooves and the Yajus formulas
  with the name, and the line follows that. सुवः is "heaven"; for the commentary it stands for all fourteen worlds.
- **12:** पुरोवाच is पुरा and उवाच, "spoke of old"; the speaker is not named, and passage 1 begins the line of
  teachers with Brahma. For the rest see passage 9.
- **13:** Stryam is a syllable: the commentary calls it the seed syllable that takes poison away. Anantaka is Ananta
  of passage 5, with an ending -ka that adds no sense; so with Karkotaka, Padmaka, Mahapadmaka and Shankhaka below.
  For the rest see passage 9.
- **14:** The frame is that of passage 13, with another Naga's name.
- **15:** The frame is that of passage 13, with another Naga's name.
- **16:** The frame is that of passage 13, with another Naga's name.
- **17:** The frame is that of passage 13, with another Naga's name.
- **18:** The frame is that of passage 13, with another Naga's name.
- **19:** The frame is that of passage 13, with another Naga's name; from here on the print adds विषहारिणी, "the
  remover of poison".
- **20:** The frame is that of passage 19, with another Naga's name.
- **21:** The frame is that of passage 19. Paundrakalika is one Naga here; passage 5 has two, Paundra and Kalika.
- **22:** The frame is that of passage 19. The editor's footnote says that this passage is found only in the printed
  book, not in his manuscripts.
- **23:** "(it is the poison)" is supplied for the bare genitives. लूता is "spider"; प्रलूता, from the same word,
  seems to be another or a larger kind, and is kept as a name. घोटक is "horse". For the rest see passages 9 and 19.
- **24:** One long run of genitives that depends on the closing words, those of passage 9. तुण्ड is "snout" here and
  "beak" where Garuda is meant. घ्रणास, in both prints, is not a known word; it may stand for घोणस, a kind of viper,
  and is kept as a name. कालानल is "the fire of time", as in passage 3, though among houses, caves and anthills it may
  mean a deadly fire. Vetalas, kushmandas, pishachas, rakshasas and yakshas are kinds of spirits and demons. The
  commentary says only that this passage gathers up all the rest.
- **25:** ग्राहयित्वा, "having made to grasp", is "having had (them) learn it", as in Akshi 1.1 and Ganapati 18. "(a
  person from poison)" is supplied; the commentary speaks only of leaving behind the fear of poison. The print has
  काष्ठान् मुञ्चन्ति, a slip of type, corrected here to काष्ठे न मुञ्चन्ति, "they do not let (them) loose in wood", as
  in the 1925 print: काष्ठ is neuter, so काष्ठान् is no regular form, and the two sentences before it have जले न and
  तृणे न. The commentary does not quote the words. Who "they" are is not said.

Places marked as uncertain:

- 3, 5, 6: विष्णुवल्लभ and हरिवल्लभ. The usual sense is "dear to"; the commentary's "whose lord is" was followed in
  all three places.
- 9 to 24: स चरति and तत्कारि मत्कारि are not explained by the commentary. Chosen: he moves; the doer of that, the
  doer of mine. Who "he" is stays open. हतं ते ब्रह्मणा: Chosen: slain for you by Brahman.
- 11: धिष्णियाः शफा यजूंषि नाम. The line goes against the commentary and pairs the words in their plain order.
- 24: घ्रणासानां is kept as a name; it may stand for घोणस, a viper. Both prints agree on the letters, so it is not
  listed as a slip.
- 25: काष्ठे न is stored for the print's काष्ठान्, with the 1925 print (see the note). Who lets the snakes loose is
  not said.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Garuda Upanishad is a rite
   against poison, addressed to Garuda, the bird that carries Vishnu, and it rests on the Upanishads' own belief; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group (Index B is empty); open [`garuda.md`](garuda.md), copy the Sanskrit exactly
   (a hyphen at a line end is the print's; leave it out), and give the reference and our meaning in the same message.
   Quote only the words the row gives. The meaning beside them is the part of our own line that goes with those words.
2. Format: `Garuda 11: "सुपर्णोऽसि गरुत्मान् त्रिवृत्ते शिरो गायत्रं चक्षुः" (you are the fair-winged bird, the winged one. The Trivrit (hymn) is your head, the Gayatra (chant) is the eye).`
3. Hard lines apply: a line supports the point and never labels a person. Never call anyone a serpent or a poison with
   these words.
4. **A bite, a sting or a poisoning is an emergency: go to a doctor or a hospital at once.** Nothing in this text is a
   treatment, and nothing in it makes snakes safe to be near. It may be read as belief and prayer; never offer it to
   someone who is hurt, and never let it delay help.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Garuda praised as a bird made of the Veda, among devotees of Vishnu | **11** | सुपर्णोऽसि गरुत्मान् त्रिवृत्ते शिरो गायत्रं चक्षुः | You are the fair-winged bird, the winged one. The Trivrit (hymn) is your head, the Gayatra (chant) is the eye. Quote these words only. The words belong to the Yajurveda, and they name no poison. Leave out the end, "go to the sky, fly to heaven", near anyone who is dying or in mourning |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

This index is empty. The text is a rite against poison, and its passages are mantras, a picture for meditation and a
promise of safety from snakes. It gives no counsel for a decision of one's own, and to offer one of its lines as help
would be unsafe.

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1, 2, 5 to 10, 12 to 23 | A rite and spells against poison: to anyone bitten, stung or poisoned, or caring for such a person, they can take the place of the treatment that is needed at once. A mantra is no treatment; go to a doctor or a hospital. Never guidance |
| 24 | The same, and also wounds, boils, sores and spirits: they need a doctor too, and to someone who believes that spirits are after them the list can feed the fear. Never guidance |
| 25 | Safety from snakes for life, and poison removed with a blade of grass, the eye or the mind: a false safety near snakes, and no treatment for a bite. Never guidance |

The rest of the text (3, 4, 11) carries no caution. 3 places the names of Garuda on the fingers and hands and 4 binds
the directions; neither names poison, and both only open the rite, so they are in no index. Rule 4 covers the whole
text.

**Leads tested.** No caution lead was dropped.

**MAP candidates.** None. The one line in Index A praises Garuda and fits no situation in the map.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 25 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 5; each place was looked at again on
  the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 19 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-27, doubtful words.** Every word that looked like a slip of type was looked at again on the page images of
  both prints: three slips corrected, each named with its ground on its Check line.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 25. There काष्ठान्, kept at first, is now counted as a
  slip of type and corrected to काष्ठे न with the witness. The notes on 9 and 25 were completed and a caution lead was
  added for 24.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (1 line), Index B (empty, with the reason), the
  do-not-use list, MAP candidates (no MAP row), and a caution line in the block of 22 passages (1, 2, 5 to 10, 12 to
  25), with the rows for `docs/caution-labels.tsv`. No caution lead was dropped. No Sanskrit, English line or status
  was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: the
  draft said "spiders, scorpions and other creatures" for 23 and 24, where 24 also names wounds and spirits; it now
  tells who Garuda is, what the spell says (9, 12) and the promise about snakes in the words of 25.
- **2027-01-02, second reading of stage 4.** A reader who had not written it tested the introduction, the indexes, the
  MAP candidates and the caution lines against every passage. Only the introduction changed: it says at the start who
  Garuda is, and its closing warning now covers stings, wounds and sores (23, 24). No Sanskrit, English line or status
  was changed. The introduction is approved after this cross review (Rajesh Namase, 2026-12-29: introductions are
  reviewed by a second reader and then approved).

## Not yet done

- **MAP rows:** none, and no candidate (see Do not use in groups).
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
