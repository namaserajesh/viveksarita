# Mantrika Upanishad: the whole text

The *Mantrika Upanishad*: 20 numbered verses, all stored in one file, [`mantrika.md`](mantrika.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (3 passages), Index B (1), the do-not-use list and 7 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text मन्त्रिकोपनिषत् (the 1925 print has अथ मन्त्रिकोपनिषत् ॥ ३४ ॥, with its number in
that book, and closes it इति यजुर्वेदान्तर्गता मन्त्रिकोपनिषत्समाप्ता), so the registry's Devanagari title is
मन्त्रिकोपनिषत्. The contents list of the 1925 print has यन्त्रिकोपनिषत्, against its own heading, opening verse and
closing line. The 1921 print closes with इत्युपनिषत् inside verse 20; the name stands again in the commentary's
closing line, मन्त्रिकोपनिषद्विवरणं, which counts the text as the 32nd.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Mantrika Upanishad speaks in twenty verses of one highest being, pictured as a swan (1, 8). One may look on
> every side and still miss it (1); those who stand in sattva, the quality of clearness, see it once the darkness is
> broken (2). Under its rule is the mother of changes, who is nature: unborn, of eight forms, she brings beings to be
> (3 to 5). The lord drinks from her, and the one god, free as he is, comes under her power (6, 7). Great ones see
> both the bird that eats the fig and the swan that sits apart (8). Priests of the Vedas recite and sing (9), the
> Bhargavas recite the hidden teaching of the mantras (10), sages see the highest being spread out in many ways (11),
> and it is praised as time, breath, Prajapati and more (12, 13). Thinkers count it differently, as the twenty-sixth
> or the twenty-seventh principle, as non-dual, as dual (14, 15), while the twice-born, those given the sacred thread,
> see it as one alone (16). All things are strung on the highest being, dissolve into it like rivers in the sea, and
> appear again like bubbles (17 to 19). The Brahmins who know it, saying Brahman, Brahman, dissolve right here (20).

## Numbering

By verse number (`Mantrika 14`): the 20 numbers of the base print (Adyar, 1921), which numbers every verse. The
printed number often falls after the first line of a couplet, so a sentence can run across two numbers: the second
line of 3 goes on into 4, and the list of names in 12 goes on into 13. Verse 20 includes the repeated closing words.
The 1925 Nirnaya Sagar print divides the verses in the same places and numbers them 1 to 19, but sets no number after
the last, and its wording differs in many of them.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 225 to 232. It is chosen as the base because it numbers all 20 verses, while the 1925
  Nirnaya Sagar print sets no number after the last.
- **The scan.** Read from archive.org `wg1243`, leaves n258 to n265 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 20 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः—इति शान्तिः), the editor's topic headings,
  his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing line.
- **Verses divided by the commentary:** in 3 and 6 the print sets commentary and a topic heading between the two lines
  of the verse. The two lines are stored together.
- **Kept as printed:** गौरवाद्यन्तवती in 5; पिबत्येनामविषयामविज्ञाता कुमारकैः in 6; सप्तवैध्रैस्तु in 9; व्रत्यश्च,
  with a short अ, in 11; शरावान् साधुरस्तथा in 12, whose first line ends in शर्वो with no danda. Both readers saw the
  same letters in each place.
- **Footnote variants of note:** in 2 अन्तः for अतः; in 5 गौरना for गौरवा; in 8 ध्रुवं for परं; in 12 मृत्युः for
  मन्युः, and शर्वो महेश्वरः । उग्रो; in 17 यान्ति for याति. The 1925 print has each of these.
- **The scan:** the भ of विभुः (13) and विभुं (16) is worn and looks like म; one reader notes this and reads भ, with
  the commentary, and the other read भ without a doubt. Braces drawn by hand beside verses 17 to 20 are left out.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 225 to 232, read from the page images of archive.org `wg1243` (leaves n258 to n265) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed p. 214 (leaf n226; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 9 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 11 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 2, 5, 6, 8, 9, 11, 12, 13, 14, 17, 19. Each reading is
on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: अव्यय is "unchanging"; तेजस् is "radiance"; विभु is "all-pervading, the all-pervading one";
भगवत् is "blessed one, blessed"; ध्रुव is "firm"; अध्यासित; अधिष्ठित is "overseen; presided over"; जननी, जनित्री is
"mother"; पुरुषार्थ is "the person's aim"; कुमारक is "boy sage"; सुपर्ण is "the fair-winged bird"; क्रिया is "action";
व्यक्त; अव्यक्त is "manifest; unmanifest"; अद्वैत; द्वैत is "non-dual; dual"; स्थावर; जंगम is "what stands still; what
moves"; लय, प्रली, लीन is "dissolution, dissolve, dissolved"; प्रोत is "strung"; इत्युपनिषत् is "This is the
Upanishad". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath". Words in
parentheses are supplied, or give the Sanskrit name beside its English (as in "the swan (Hamsa)"). "The commentary" in
the notes is that of Upanishad Brahmayogin, printed below the text in the base print.

Notes on single lines:

- **1:** हंस, the swan, is the image for the highest self. The eight feet, three threads and three paths are not
  explained in the text. तेजसोऽहम् is तेजसः अहम्; the commentary takes the genitive as an object, "the radiance", and
  अहम् as what is known by the thought "I". The words for the swan are objects of "see"; "(though)" and "(it)" are
  supplied.
- **2:** सत्त्व is the quality of clearness, the first of the three qualities (गुण). तमस् is "darkness" here; it is
  also the name of the third quality. अतः is "then"; one manuscript has अन्तः, "within". गह्वर is a thicket or cave, a
  place hard to enter: "deep hiding place". The commentary takes काले, "in the time that deludes beings", apart from
  "the harsh darkness", which breaks when the sun of right knowledge rises. It explains "the deep hiding place of the
  qualities" as the spread-out world.
- **3:** The second half runs on into 4, where "the mother of changes" is the object of "meditates on". कुमारकैः is
  "by the boys": the commentary names Sanaka and his fellows, the boy sages, and explains "in no other way" as by no
  means other than hearing the Vedanta. अज्ञाम् is taken with the commentary as "unknown": for those who see the truth
  she is no more real than the horn of a hare. By form it can also be "unknowing". अजा is "unborn"; the same word also
  means a she-goat.
- **4:** The sentence begins in 3. ध्यायते has no named subject; "the one who does not know" is supplied from the
  commentary and the print's section title. The commentary finds this subject in अध्यासिता, as "the one who
  superimposes", and takes तेन as "by that meditating"; the line keeps the plainer sense, "overseen by that one".
  "That one" (तेन) is the swan of 1. पुरुषार्थम् is "for the person's aim".
- **5:** गौरवाद्यन्तवती is read as गौरव, "weight", with आदि and अन्त, "beginning and end"; the variant गौरनाद्यन्तवती
  gives "a cow without beginning or end", which would suit दुघा, "giving milk". The three colors are not explained in
  the text; they are commonly matched with the three qualities, sattva, tamas and rajas. The commentary keeps the
  printed reading and divides it so: to the one who does not know she has weight; to the one who knows she has a
  beginning and an end.
- **6:** "Her" is the mother of 3 to 5, pictured as one who gives milk. "(The lord)" is supplied from the commentary
  (प्रभुः). अविज्ञाता कुमारकैः is taken with the commentary as a clause about her: "not known to the boy sages", who
  do not count her as real. वशानुगः is "following the power of another": the commentary says that the one god, the
  living being, though free, comes under her power.
- **7:** "Her" is the mother of 3 to 5. प्रसहत् is an irregular form; the commentary explains it as अवशात्, "not by
  his own power", so "cannot help enjoying". It takes the blessed one here as the living being. सर्वसाधारणी is "common
  to all", open to every being alike.
- **8:** पिप्पल is the fruit of the sacred fig. उदासीन is one who sits apart and takes no side. महात्मानः is "the
  great ones". स्नातक is a student who has taken the bath that ends the years of study. "(of them)" is supplied. Four
  manuscripts have ध्रुवम्, "firm", for परम्, "supreme".
- **9:** बह्वृच is a priest of the Rigveda. रथन्तर and बृहत् are two named Saman chants. वैध्र is obscure and is kept
  as a name; the commentary explains the seven Vaidhras as the Saman singers, who hold the Samaveda with its seven
  songs. शंसन्तम् is "the one who recites"; it can also be "the one who praises".
- **10:** मन्त्रोपनिषद् is "the hidden teaching of the mantras"; it is close to the name of this Upanishad. पद and
  क्रम are two ways of reciting the Veda, word by word and in overlapping steps. ब्रह्म is taken with the commentary
  as the Veda, the sacred text that is recited; it could also be Brahman.
- **11:** The commentary takes these as the names of sages: Vratya, a fellow student of Bhrigu, then Stambha, Phalita,
  Anadvan, Rohita and Ucchishta. They are the subject of पश्यन्तः, "seeing", which stands for "they see". The words
  can also be names under which the Atharvans praise the one god, and the verse could then be read as the start of the
  list in 12. रोहितोच्छिष्टः is taken as two names; it could also be one, "the leavings of the red one". "(these
  sages)" and "(it)" are supplied; the meanings of the names stand in parentheses.
- **12:** The list runs on into 13 and gives the forms of the one god. शर्व, भव and रुद्र are names of one god or of
  close companions. One manuscript has मृत्युः, "death", for मन्युः, "wrath". शरावान् is read as "the one with
  arrows"; the commentary has "the one who protects living beings", taking शर as a living being. साधुरः is read with
  the commentary as "the one who gives to the good" (साधून् राति).
- **13:** This closes the list begun in 12. पूष्णः is read as the god Pushan; the commentary says that the genitive
  stands for the nominative. "(the gods)" is supplied from the commentary as the ones who praise, since the two
  adjectives have no noun.
- **14:** The numbers count the principles of which things are made, in the manner of the Sankhya. "(call)" and
  "(person)" are supplied. अथर्वशिरसः is "those of the Atharvashiras", who hold to the text of that name. The
  commentary counts twenty-four principles; the living being is the twenty-fifth, the Lord the twenty-sixth, and the
  witness the twenty-seventh. It explains सांख्यम् as the one in whose presence the principles are counted.
- **15:** "(Others call it)" is supplied from 14. The text only reports these views side by side. The commentary
  explains threefold as Brahma, Vishnu and Rudra, and fivefold as the five forms of Brahman.
- **16:** ब्रह्माद्यम् is read with ब्रह्मा, "Brahma", the first of beings. स्थावर is what does not move, such as
  plants and stones. द्विज, "twice-born", is one who has been given the sacred thread. The commentary takes it so too:
  they see him who stands as the ground of all this, from Brahma down. It explains द्विज here as the best knowers of
  Brahman.
- **17:** प्रोत is "strung", like beads on a thread. ब्रह्म is taken with "all this", as in the commentary: everything
  "from Brahma" to what stands still and what moves. It could also be what the first clause names: "that ... is
  Brahman". One manuscript has the plural यान्ति, "they go".
- **18:** भाव is whatever has come to be; the commentary explains it as the living beings, which come to be by their
  own karma. "They" is those same beings: the commentary has them reach the manifest state again at the time of
  creation.
- **19:** क्षेत्रज्ञ, the knower of the field, is the one who knows the body and all that belongs to it. "It" is the
  manifest world of 17 and 18; the Sanskrit names no subject. "(him)" is supplied, since the god stands in the
  nominative.
- **20:** "(saying)" stands for इति, which closes the doubled word Brahman. शालिन् is one who has or is rich in
  something, so अव्यक्तशालिनः is "they have the unmanifest as their own". The last words are said twice to mark the
  end. The commentary explains ब्राह्मणाः as the best of those who know Brahman, and "come" as said of others who
  reach the same end by repeated practice.

Places marked as uncertain:

- 1: तेजसोऽहम् is obscure; read with the commentary as "the radiance (known as) I". Word for word it is "I of
  radiance".
- 3 and 4: one sentence runs across the two passages, so neither line is whole alone. ध्यायते has no plain subject;
  "the one who does not know" is supplied. It could also be the god who meditates on her. अध्यासिता is read as
  "overseen"; the commentary makes it the subject.
- 5: गौरवाद्यन्तवती is doubtful; read with the commentary as "with weight, with a beginning and an end". This goes
  against अजाम्, "unborn", in 3, which the variant "without beginning or end" would suit.
- 6: अविज्ञाता कुमारकैः and वशानुगः follow the commentary. The first could also be "the one who does not understand,
  along with the boys", and the second "following his own power".
- 7: प्रसहत् is taken with the commentary as "not by his own power"; the root often means "by force".
- 9: सप्तवैध्रैः is an unknown word; kept as "the seven Vaidhras", with the commentary's sense in parentheses.
- 11: the names are taken with the commentary as those of sages who see; they could also be names of the highest
  being, and then पश्यन्तः has no subject. If सब्रह्मचारी is divided as स ब्रह्मचारी it would be "that student of the
  chaste life".
- 12: साधुरः is not a known word; read with the commentary as "the one who gives to the good". शरावान् is read as "the
  one with arrows", though as it stands it could also be "dishes" in the accusative.
- 13: पूष्णः would normally be "of Pushan"; read as the name in the nominative, like its neighbors. The commentary
  reads it so. मन्त्रसंस्तुत्यैः and अथर्वविदितैः have no noun; "(the gods)" could also be "(names)".
- 14: सांख्यम् stands beside पुरुषम्; read as "the Sankhya (person)".
- 17: ब्रह्म is taken with "all this", as in the commentary; it may also be the predicate: "that ... (is) Brahman".
- 19: स भगवान् देवः is nominative where "see" needs an object; two clauses made of it.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Mantrika speaks of one highest being, a swan, and of the mother of changes, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`mantrika.md`](mantrika.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Mantrika 8: "पश्यन्त्यस्यां महात्मानः सुपर्णं पिप्पलाशनम्" (In her the great ones see the fair-winged bird eating the fig).`
3. Hard lines apply: a line supports the point and never labels a person. Where thinkers count the highest being differently (14, 15), no count is quoted to rank one school or one faith over another.
4. **Never hand 17, 18 or 20, on dissolving into the highest being and births like bubbles, to someone bereaved or dying as a comfort or a promise,** and never quote 5 or 7, where the mother is nature, as a picture of a woman or a mother. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Two birds in one place: the one that eats the fig and the swan that sits apart | **8** | पश्यन्त्यस्यां महात्मानः सुपर्णं पिप्पलाशनम् । उदासीनं परं हंसं | In her the great ones see the fair-winged bird eating the fig, (and) the supreme swan who sits apart; (of them) the bathed graduates and the Adhvaryu priests have sung. Quote the words given, down to the swan (हंसं); the rest says the bathed graduates and the Adhvaryu priests have sung of them. "In her" is in the mother of changes of verses 3 to 5, who is nature, not a woman |
| Thinkers counting the same being differently, in a talk on schools of thought | **14** | तं षड्विंशक इत्येके सप्तविंशं तथाऽपरे । पुरुषं निर्गुणं सांख्यमथर्वशिरसो विदुः | Some (call) it the twenty-sixth, and others likewise the twenty-seventh. Those of the Atharvashiras know the person without qualities, the Sankhya (person). The whole verse. Some call it the twenty-sixth and others the twenty-seventh; never quote either count to settle a debate or rank a school |
| Non-dual, dual, threefold, fivefold: names given differently | **15** | चतुर्विंशतिसंख्यातं व्यक्तमव्यक्तमेव च । अद्वैतं द्वैतमित्याहुस्त्रिधा तं पञ्चधा तथा | (Others call it) counted as twenty-four, manifest and also unmanifest. They call it non-dual, dual; (they call) it threefold, and likewise fivefold. The whole verse. It reports what others call it, counted as twenty-four, manifest and unmanifest; never aim "dual" or "non-dual" at a person or a faith |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Looking on every side and still missing what is there | **1** | सर्वतः पश्यन् न पश्यति | The swan (Hamsa), eight-footed, pure, of three threads, minute, unchanging, of three paths, the radiance (known as) I: (though) seeing on every side, one does not see (it). Quote these words only; the rest of the verse describes the swan, eight-footed, pure, of three threads and three paths. It is about missing the highest being, never a verdict on anyone's sight or attention |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 5 | Nature as the mother who brings beings to be and gives milk: never a picture of a woman's or a mother's role. Never guidance |
| 6 | A lord drinking the mother, who is nature, and a god following her power: never a picture of a woman's or a mother's role. Never guidance |
| 7 | A god who "cannot help enjoying" her who is "common to all", of nature and the living being: heard by a woman, or by someone abused or assaulted, as leave for what was done. Never guidance |
| 16 | The twice-born seeing it as one alone: never to suggest birth or caste decides who can know. Never guidance |
| 17 | All dissolving into the highest being as rivers in the sea: no comfort or promise to the bereaved or dying. Never guidance |
| 18 | Births like bubbles: makes light of a life lost, above all a child's. Never guidance |
| 20 | Brahmins who know dissolving right here: a promise about death, and never to suggest only Brahmins can know. Never guidance |

The rest of the text (1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 14, 15, 19) carries no caution line. Of these, 2, 3, 4, 9, 10, 11, 12, 13 and 19 are in no index: 3 and 4 run on into each other, and the grammar of 19 is uncertain.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- Differing counts and names, without ranking a school: Mantrika 14 and Mantrika 15 (Index A).
- The two birds, for a group that shares the tradition: Mantrika 8 (Index A).
- Missing what is there: Mantrika 1 (Index B).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 20 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 11 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 4, 14, and the introduction. Notes changed: 3, 4, 14. Caution leads added: 5.
  Statuses changed: none; the counts stay 9 and 11. The terms list and the sentences on words shared with other stored
  texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The commentary settles most of this text, and the sense changed in 1 to 4, 6, 7, 10 to 13, 17 and 18:
  among them, the lord and the one god drink (6), the living being cannot help enjoying (7), the Bhargavas recite the
  Veda (10), and 11 is a list of sages who see. English changed as well in 9, and the draft introduction with 6, 7, 11
  to 13 and 17. The caution lead for 7 follows its new line. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (1), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 7 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): the swan, seen when the darkness breaks (1).
