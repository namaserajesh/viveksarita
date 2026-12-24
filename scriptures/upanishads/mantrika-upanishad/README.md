# Mantrika Upanishad: the whole text

The *Mantrika Upanishad*: 20 numbered verses, all stored in one file, [`mantrika.md`](mantrika.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is not yet confirmed. Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP rows, caution lines) is
not done. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is a draft. The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text मन्त्रिकोपनिषत् (the 1925 print has अथ मन्त्रिकोपनिषत् ॥ ३४ ॥, with its number in
that book, and closes it इति यजुर्वेदान्तर्गता मन्त्रिकोपनिषत्समाप्ता), so the registry's Devanagari title is
मन्त्रिकोपनिषत्. The contents list of the 1925 print has यन्त्रिकोपनिषत्, against its own heading, opening verse and
closing line. The 1921 print closes with इत्युपनिषत् inside verse 20; the name stands again in the commentary's
closing line, मन्त्रिकोपनिषद्विवरणं, which counts the text as the 32nd.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> The Mantrika Upanishad speaks in twenty verses of one highest being, pictured as a swan. One may look on every side
> and still miss it (1); those who stand in sattva see it once the darkness is broken (2). Beside it stands the mother
> of changes, unborn and of eight forms, who brings forth the world under its rule (3 to 5). The one who does not
> understand drinks from her, and so does the god, at his own will (6, 7). Great ones see both the bird that eats the
> fig and the swan that sits apart (8). Priests of the Vedas recite and sing (9), the Bhargavas recite the hidden
> teaching of the mantras (10), and the Atharvans praise the highest being under many names, such as time, breath and
> Prajapati (11 to 13). Thinkers count it differently, as the twenty-sixth, as non-dual, as dual (14, 15), while
> others see it as one alone (16). All things are strung on Brahman, dissolve into it like rivers in the sea, and
> appear again like bubbles (17 to 19). Those who know Brahman dissolve right here (20).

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
"mother"; पुरुषार्थ is "the person's aim"; कुमारक is "little boy"; सुपर्ण is "the fair-winged bird"; क्रिया is
"action"; व्यक्त; अव्यक्त is "manifest; unmanifest"; अद्वैत; द्वैत is "non-dual; dual"; स्थावर; जंगम is "what stands
still; what moves"; लय, प्रली, लीन is "dissolution, dissolve, dissolved"; प्रोत is "strung"; इत्युपनिषत् is "This is
the Upanishad". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath". Words in
parentheses are supplied.

Notes on single lines:

- **1:** हंस, the swan, is the image for the highest self. The eight feet, three threads and three paths are not
  explained in the text. तेजसोऽहम् is read as तेजसः अहम्, "the I of radiance". The words for the swan are objects of
  "see"; "(though)" and "(it)" are supplied.
- **2:** सत्त्व is the quality of clearness, the first of the three qualities (गुण). तमस् is "darkness" here; it is
  also the name of the third quality. अतः is "then"; one manuscript has अन्तः, "within". गह्वर is a thicket or cave, a
  place hard to enter: "deep hiding place".
- **3:** The second half runs on into 4, where "the mother of changes" is the object of "meditates on". कुमारकैः is
  "by little boys", taken as the childish. अजा is "unborn"; the same word also means a she-goat.
- **4:** The sentence begins in 3. ध्यायते has no named subject; "someone" is supplied, following the print's section
  title, which speaks here of the one who does not know and is under the power of maya. "That one" (तेन) is the swan
  of 1. पुरुषार्थम् is "for the person's aim".
- **5:** गौरवाद्यन्तवती is read as गौरव, "weight", with आदि and अन्त, "beginning and end"; the variant गौरनाद्यन्तवती
  gives "a cow without beginning or end", which would suit दुघा, "giving milk". The three colors are not explained in
  the text; they are commonly matched with the three qualities, sattva, tamas and rajas.
- **6:** अविज्ञाता is read as "the one who does not understand", and कुमारकैः as "along with the little boys", the
  childish of 3. "Her" is the mother of 3 to 5, pictured as one who gives milk. वशानुगः is "following (his own)
  power"; the word more often means one who follows another's will.
- **7:** "Her" is the mother of 3 to 5. प्रसहत् is read as "with force". सर्वसाधारणी is "common to all", open to every
  being alike.
- **8:** पिप्पल is the fruit of the sacred fig. उदासीन is one who sits apart and takes no side. महात्मानः is "the
  great ones". स्नातक is a student who has taken the bath that ends the years of study. "(of them)" is supplied. Four
  manuscripts have ध्रुवम्, "firm", for परम्, "supreme".
- **9:** बह्वृच is a priest of the Rigveda. रथन्तर and बृहत् are two named Saman chants. वैध्र is obscure and is kept
  as a name. शंसन्तम् is "the one who recites"; it can also be "the one who praises".
- **10:** मन्त्रोपनिषद् is "the hidden teaching of the mantras"; it is close to the name of this Upanishad. पद and
  क्रम are two ways of reciting the Veda, word by word and in overlapping steps. ब्रह्म may also mean the sacred text
  itself here.
- **11:** These are names under which the Atharvans praise the one god; 11 to 13 are one list, closed by "is praised"
  in 13. पश्यन्तः, "seeing", has no main verb, so "(so they speak)" is supplied. व्रत्य is "the one of vows".
  रोहितोच्छिष्ट is "the leavings of the red one"; it may also hold two names, the red one and the leavings.
- **12:** The list goes on from 11 and into 13. शर्व, भव and रुद्र are names of one god or of close companions. One
  manuscript has मृत्युः, "death", for मन्युः, "wrath". शरावान् is read as "the one with arrows", and साधुरः, an
  unknown form, as "the good one".
- **13:** This closes the list begun in 11. पूष्णः is read as the god Pushan. "(names)" is supplied for the two
  adjectives, which have no noun.
- **14:** The numbers count the principles of which things are made, in the manner of the Sankhya. "(call)" and
  "(person)" are supplied. अथर्वशिरसः is "those of the Atharvashiras", who hold to the text of that name.
- **15:** "(Others call it)" is supplied from 14. The text only reports these views side by side.
- **16:** ब्रह्माद्यम् is read with ब्रह्मा, "Brahma", the first of beings. स्थावर is what does not move, such as
  plants and stones. द्विज, "twice-born", is one who has been given the sacred thread.
- **17:** प्रोत is "strung", like beads on a thread. ब्रह्म is taken as what the first clause names, with "(is)"
  supplied; it could also be read with "all this". One manuscript has the plural यान्ति, "they go".
- **18:** भाव is "thing", whatever has come to be. "They" is taken as those same things; the Sanskrit names no subject
  for "see".
- **19:** क्षेत्रज्ञ, the knower of the field, is the one who knows the body and all that belongs to it. "It" is the
  manifest world of 17 and 18; the Sanskrit names no subject. "(him)" is supplied, since the god stands in the
  nominative.
- **20:** "(saying)" stands for इति, which closes the doubled word Brahman. शालिन् is one who has or is rich in
  something, so अव्यक्तशालिनः is "they have the unmanifest as their own". The last words are said twice to mark the
  end.

Places marked as uncertain:

- 1: तेजसोऽहम् is obscure; read as तेजसः अहम्, "the I of radiance".
- 3 and 4: one sentence runs across the two passages, so neither line is whole alone. ध्यायते has no named subject;
  "someone" supplied. It could also be the god who meditates on her. कुमारकैः may be the childish or the Kumaras, the
  boy sages.
- 5: गौरवाद्यन्तवती is doubtful; read as "with weight, with a beginning and an end". This goes against अजाम्,
  "unborn", in 3, which the variant "without beginning or end" would suit.
- 6: अविज्ञाता कुमारकैः is read as "the one who does not understand, along with the little boys"; it could also be
  "unknown by the little boys", said of her. वशानुगः is read as following his own power.
- 7: प्रसहत् is taken as "with force".
- 9: सप्तवैध्रैः is an unknown word; kept as "the seven Vaidhras".
- 11: पश्यन्तः has no main verb; "(so they speak)" supplied. सब्रह्मचारी is "the fellow student"; if divided as स
  ब्रह्मचारी it would be "that student of the chaste life".
- 12: साधुरः is not a known word; read as "the good one". शरावान् is read as "the one with arrows", though as it
  stands it could also be "dishes" in the accusative.
- 13: पूष्णः would normally be "of Pushan"; read as the name in the nominative, like its neighbors.
- 14: सांख्यम् stands beside पुरुषम्; read as "the Sankhya (person)".
- 17: ब्रह्म may be the predicate, as chosen, or stand with "all this".
- 19: स भगवान् देवः is nominative where "see" needs an object; two clauses made of it.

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

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator,
  for whoever writes that list:
  - **5:** Never quote to a woman, or to a new or nursing mother, as a picture of her role: the mother here is nature.
  - **7:** Never quote to a woman or to anyone who has suffered abuse or assault: the image of a god who "enjoys with
    force" one who is "common to all" is about nature and its lord, and says nothing about women.
  - **16:** Never quote to anyone to suggest that birth or caste decides who can know: "twice-born" is a word of rank.
  - **17:** Never quote to the bereaved or to someone who is dying as a comfort or a promise: it speaks of the whole
    world going into Brahman.
  - **18:** Never quote to the bereaved or to someone who is dying, or about a child who has died: it likens births to
    bubbles.
  - **20:** Never quote to the bereaved or to someone who is dying as a promise about what follows death, or to anyone
    to suggest that only Brahmins can know Brahman.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1921 Adyar print as the base for this text
  is ours.
