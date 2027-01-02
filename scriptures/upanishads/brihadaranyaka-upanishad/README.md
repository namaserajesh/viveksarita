# Brihadaranyaka Upanishad: the whole text

The *Brihadaranyaka Upanishad*: six adhyayas, 47 brahmanas, 435 passages, all stored, one file per adhyaya:

| Adhyaya | File | Brahmanas | Passages | Print-checked | Witness-checked | Single-source |
|---|---|---|---|---|---|---|
| 1 | [`brihadaranyaka-1.md`](brihadaranyaka-1.md) | 6 | 80 | 43 | 37 | 0 |
| 2 | [`brihadaranyaka-2.md`](brihadaranyaka-2.md) | 6 | 66 | 43 | 23 | 0 |
| 3 | [`brihadaranyaka-3.md`](brihadaranyaka-3.md) | 9 | 92 | 66 | 24 | 2 |
| 4 | [`brihadaranyaka-4.md`](brihadaranyaka-4.md) | 6 | 92 | 59 | 33 | 0 |
| 5 | [`brihadaranyaka-5.md`](brihadaranyaka-5.md) | 15 | 30 | 15 | 15 | 0 |
| 6 | [`brihadaranyaka-6.md`](brihadaranyaka-6.md) | 5 | 75 | 46 | 29 | 0 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the Vani Vilas print of Shankara's text,
the print already chosen for the Katha, Mundaka, Prashna and Mandukya (Rajesh Namase, 2026-12-03); that the same
choice holds for the Brihadaranyaka was inferred from that decision and is now
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below.
Stage 5 (a fresh-context review) done 2026-12-27. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2027-01-02.

**Name.** The 1925 Nirnaya Sagar print heads the text बृहदारण्यकोपनिषत्, counts it number १० in its book and closes it
इति बृहदारण्यकोपनिषत्समाप्ता, so that is the registry's Devanagari title. The base print, an edition of the
commentary, has बृहदारण्यकम् on its title leaf and बृहदारण्यकोपनिषद्भाष्यम्, with its case endings, in its chapter
closings.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line. Three short excerpts of this Upanishad (1.3.28, 4.4.5 and 5.2.3) were already in the
Vedic selection (`scriptures/vedic/`); they stay there with their own numbers, print and English, and this copy does
not replace them.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The first adhyaya (chapter) opens by seeing the world as the horse fit for sacrifice: dawn is its head, the sun
> its eye, the air its breath, the year its body (1.1.1). Hunger, which is Death, covers everything in the beginning
> (1.2.1), creates all this and sets himself to eat it (1.2.5). His swollen body becomes a horse, which he offers
> up. From this the text explains the Ashvamedha, the horse sacrifice, a rite in which the horse and other animals
> are killed (1.2.7). The gods and the demons contend for these worlds (1.3.1). The demons pierce speech, smell,
> sight, hearing and mind with evil (1.3.2 to 1.3.6), but they are shattered against the breath in the mouth
> (1.3.7), and it carries the others beyond death (1.3.11 to 1.3.16). A prayer asks to be led from the unreal to the
> real, from darkness to light, from death to the deathless (1.3.28). The self, alone in the beginning, falls into
> two, a husband and a wife, and human beings are born from them (1.4.1, 1.4.3). She tries to hide, because he has
> begotten her himself, but he joins with her again in the shape of every kind of animal (1.4.4). The self has
> entered here to the very tips of the nails (1.4.7), and whoever knows, I am Brahman, becomes all (1.4.10). Then
> come the four classes of society, which the text ranks (1.4.11 to 1.4.13, 1.4.15), and dharma, which it sets above
> all and calls truth (1.4.14). The seven foods (1.5.1 to 1.5.3), what a dying father hands over to his son
> (1.5.17), and name, form and work (1.6.1 to 1.6.3) close the adhyaya.
>
> In the second adhyaya the proud Gargya offers to tell King Ajatashatru of Brahman (2.1.1). He names twelve things
> as Brahman, from the person in the sun to the person in the self, and the king answers each (2.1.2 to 2.1.13).
> Then, beside a sleeper, the king teaches that all breaths, worlds, gods and beings rise from the self (2.1.15 to
> 2.1.20). Breath is pictured as a young creature, with food as its rope (2.2.1). Brahman has two forms, what has
> shape and what has no shape (2.3.1), and the teaching is: not this, not this (2.3.6). Yajnavalkya, about to leave
> the householder's life, tells his wife Maitreyi that wealth gives no hope of deathlessness, and that husband,
> wife, sons and all else are dear for the sake of the self (2.4.1, 2.4.2, 2.4.5). Earth, waters, fire, air, the sun
> and the rest are each honey to all beings, and all beings are honey to them (2.5.1 to 2.5.14). This self is
> Brahman (2.5.19). A line of teachers closes the adhyaya (2.6.1 to 2.6.3).
>
> The third adhyaya is a debate at King Janaka's sacrifice. He has a thousand cows penned in for the one foremost in
> Brahman, and Yajnavalkya has his student drive them home (3.1.1, 3.1.2). Others then question him. Ashvala asks
> how the sacrificer gets free, beyond the reach of death (3.1.3). Artabhaga asks about the eight graspers, which
> are breath, speech, tongue, sight, hearing, mind, hands and skin (3.2.1 to 3.2.9), and where a person is after
> death; the answer speaks of the deed alone (3.2.13). Bhujyu asks where the Parikshitas came to be, and hears:
> where those who offer the horse sacrifice go (3.3.1, 3.3.2). Ushasta and Kahola ask about the self inside
> everything (3.4.1, 3.5.1). Gargi, the one woman to question him, asks what all is woven in, until she is told not
> to ask too far, or her head may fall off (3.6.1). Uddalaka asks about the thread and the inner controller (3.7.1
> to 3.7.3). Gargi comes back with two questions and hears of the imperishable (3.8.1, 3.8.8). Shakalya asks how
> many gods there are (3.9.1). Later he does not know the person Yajnavalkya asks him about, and his head falls off
> (3.9.26). Yajnavalkya's own question closes the debate: from what root does a mortal grow again, when cut down by
> death (3.9.28)?
>
> In the fourth adhyaya Janaka repeats what six teachers have told him: that speech, breath, sight, hearing, the
> mind or the heart is Brahman. Yajnavalkya answers that each of these has only one foot, and gives its dwelling and
> its foundation (4.1.2 to 4.1.7). He leads Janaka to the self that is not this, not this (4.2.4). The self is a
> person's light when sun, moon, fire and speech are gone (4.3.2 to 4.3.6). It moves between dream and waking as a
> great fish moves along both banks of a river (4.3.18), and it runs, as a tired hawk makes for its nest, to the
> state where, asleep, it wants no desire and sees no dream (4.3.19). Then come dying (4.3.35 to 4.4.4) and becoming
> what one does (4.4.5). One who desires comes back to this world; one without desire goes to Brahman (4.4.6).
> Whoever knows the great unborn self becomes Brahman (4.4.25). The talk with Maitreyi is told again (4.5.1 to
> 4.5.15), and a second line of teachers follows (4.6.1 to 4.6.3).
>
> The fifth adhyaya opens with the full that stays full (5.1.1). Prajapati says one syllable, da, to his children
> the gods, the humans and the demons, and they hear in it: restrain yourselves, give, be compassionate (5.2.1 to
> 5.2.3). Short passages follow on the heart (5.3.1), truth (5.4.1, 5.5.1), the person made of mind (5.6.1),
> lightning (5.7.1), speech (5.8.1) and the fire within a person (5.9.1). The text takes it as a sign of death when
> one no longer hears that fire in the ears; that is wrong. Then come the way after death (5.10.1) and illness,
> which the text calls the highest discipline (5.11.1); that is never a reason to go without treatment. Food and
> breath (5.12.1), the uktha, a recited hymn of praise (5.13.1), and the Gayatri, a verse of prayer and its meter
> (5.14.1 to 5.14.8), come next. The adhyaya ends with a prayer for the hour of death, which also stands in the Isha
> Upanishad (5.15.1).
>
> In the sixth adhyaya speech, sight, hearing, mind, seed and breath dispute which of them is best, and the others
> find that they cannot live without breath (6.1.7 to 6.1.13). Shvetaketu cannot answer a king's five questions
> (6.2.1 to 6.2.3). The king teaches his father the five fires, the last two of them man and woman, through which a
> person comes to be born, and the two paths after death (6.2.9 to 6.2.16). A rite with a mash, a stirred drink of
> ground herbs, follows for one who seeks greatness (6.3.1 to 6.3.13). Then come rites and formulas about union,
> begetting and birth, spoken to the man (6.4.1 to 6.4.28). If a woman refuses him, the text tells him to buy her
> over, and if she still refuses, to strike her with a stick or his hand and overpower her (6.4.7). That is violence
> and rape, and it is never guidance. There is a charm to make a woman mad for him (6.4.9), a charm against
> conceiving (6.4.10), a curse on a wife's lover (6.4.12) and a rule that no low-caste man or woman should touch a
> wife in her monthly course (6.4.13). Meals are named for begetting a fair, a brown or a dark son, a learned
> daughter, or a famous son, the last with the meat of a bull (6.4.14 to 6.4.18), and a newborn is fed curds, honey
> and ghee (6.4.25). None of this is medical fact. A charm neither prevents a pregnancy nor brings one, a meal does
> not choose a child's sex, color or gifts, and honey can make a baby gravely ill. No one is made impure by birth or
> by the monthly course. A line of teachers, many of them named as sons of their mothers, closes the book (6.5.1 to
> 6.5.4).

## Numbering

Adhyaya, brahmana and passage (`Brihadaranyaka 4.4.5`), as the base print divides the text: adhyaya 1 has 6 brahmanas
and 80 passages; adhyaya 2 has 6 brahmanas and 66 passages; adhyaya 3 has 9 brahmanas and 92 passages; adhyaya 4 has 6
brahmanas and 92 passages; adhyaya 5 has 15 brahmanas and 30 passages; adhyaya 6 has 5 brahmanas and 75 passages. The
passage numbers restart in each brahmana. Where the print sets no number after a passage (a bare double danda), or a
wrong one (5.11.1, printed ११), the passage is numbered by its place and its Check line says so. In 3.9.28 the print
numbers the seven verses १ to ७ and gives the passage no number of its own. The 1925 Nirnaya Sagar print has the same
435 passages with the same numbers.

## Edition and conventions

- **Base:** the passages of the Brihadaranyaka in the Vani Vilas print of Shankara's commentary (below), printed in
  large type among the commentary: adhyayas 1 and 2 in volume 8 (printed pp. 8 to 349), 3 and 4 in volume 9 (printed
  pp. 354 to 681), 5 and 6 in volume 10 (printed pp. 685 to 816). Only the Upanishad's text is taken; the commentary
  is not stored. This is the Kanva text, the one Shankara explains; the Madhyandina text of the same Upanishad differs
  and is not stored.
- **The scans.** Read from archive.org `dli.ernet.496574` (volume 8; leaf = printed page plus 20, and plus 19 from p.
  215), `dli.ernet.496575` (volume 9; printed page minus 331 up to p. 355, minus 333 from p. 358, minus 334 from p.
  493) and `dli.ernet.496568` (volume 10; printed page minus 671 in adhyaya 5, minus 672 in adhyaya 6). The title
  pages read THE WORKS OF SRI SANKARACHARYA, VOLUME 8 (9 and 10), SRI VANI VILAS PRESS, and show no year in the scans;
  the set was printed in 1910, the year on the title pages of its other volumes used in this library. Another scan
  cataloged as this text, archive.org `in.ernet.dli.2015.424459`, is a 1983 revised reprint in copyright and was not
  used.
- **A gap in the scans.** Printed pp. 356 and 357 of volume 9 are missing in `dli.ernet.496575` and in the two other
  scans of the volume that were found (archive.org `wg1064` and
  `CompleteWorksOfSriSankaracharyaIn20Volumes1910Edition`). They held the end of 3.1.2, from वाच of स होवाच on, and
  the whole of 3.1.3. Both are stored from the 1925 Nirnaya Sagar print, on which its two reads agree letter for
  letter, and both are marked single-source until a whole copy of the 1910 volume is found.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter in 430 of the 435 passages. The other five: 3.9.27, where the foot of the last word did
  not print: both readers saw the letters cut off below, and दधृषुः is stored, the word as it stands whole in 3.1.2
  and in the witness; 4.5.6, where one reader keyed क्षत्त्रं and the other क्षत्रं in its third place, and the page
  has क्षत्त्रं; 5.10.1, where one damaged letter was keyed as त्स and as त्य: it has the shape of त्स, and गच्छत्य is
  stored (see its Check line); 6.4.2, where one damaged letter was keyed as ष and as व, and the page shows एष; 6.4.9,
  where one reader keyed दिग्धविद्धामिव, the reading of the witness, and the page has दिग्धविद्धमिव.
- **A third reading, letters only** (2027-01-02). Ten fresh readers, each with one part, copied all 435 passages again
  from the enlarged page images, told to write the misprints too, and a script compared every letter with the stored
  text. Every passage was read, but for printed pp. 356 and 357, which the scan lacks; the end of 3.1.2 and the whole
  of 3.1.3 were read again in the 1925 print they are stored from, and agree. Where the reading differed from the
  stored text, another fresh reader looked at the page again without being told which reading is stored. Two letters
  changed, both among the five places above: 4.5.6 (क्षत्त्रं) and 6.4.2 (एष). Of the 15 slips of type listed below,
  14 were seen again as printed; in 1.3.4 the third reader keyed यश्चक्षुषि with a mark of doubt, so the भ may be a
  broken क्ष. Worn type that was looked at again and keeps its letter: a स without its tail, which looks like म, in
  2.1.6 and 2.1.8; the first letter of वृहेत् in संवृहेत्, 6.1.13, which can also be read as ब; and a dot that is a
  speck or too faint to count, over स्तान in 2.1.9, over स्प in 1.5.21, over य in दयध्वम् in 5.2.3, beside द्यौ in
  3.9.7 and over न्ति in 6.3.13.
- **Signs of this type.** The print has two forms of त्र, and the second looks like त्न in the scan (श्रोत्रं in 1.4.17,
  गौतमीपुत्रो in 6.5.1); beside a sure त्न (रत्नधा in 6.4.27) it is another sign. In लोकाञ्जित 5.4.1 and
  लोकान् 5.14.6 the moon and dot stand over ल्लो in the print; they are written on the letter before it. In 3.9.12 the
  ꣳ of परायणꣳ lacks its lower stroke.
- **Slips of type corrected with the help of the witness,** 15 in all, each named with its ground on its Check line:
  1.3.4 यश्चक्षुषि, printed यश्चभुषि; 1.4.8 योऽन्यमात्मनः, printed योऽन्यमात्मानः; 1.4.10 तद्धैतत्पश्यन्नृषिर्,
  printed तद्धैतत्पश्यनृषिर्; 1.5.20 भूतान्यवन्त्येवꣳ, printed भूतान्यवन्त्यैवꣳ; 2.6.2 पाराशर्यो, printed पारशर्यो;
  3.7.21 तिष्ठꣳ, printed तिष्टꣳ; 3.8.2 प्रश्नाभ्यामुपोदस्थां, printed प्रश्नाभ्यामुपादस्थां; 3.9.15 याज्ञवल्क्य वेद,
  printed याज्ञवल्क्यस्य वेद; 3.9.22 हृदय इति, printed हदय इति; 3.9.26 विवक्ष्यसि, printed विवक्ष्यति; 3.9.28
  कस्मान्मूला, printed कस्मन्मूला; 6.1.10 प्राणन्तः, printed प्राणान्तः; 6.3.3 सꣳस्रवमवनयति, printed सꣳस्रवमनयति;
  6.5.4 शाण्डिल्याच्छाण्डिल्यो, printed शाण्डिल्याच्छण्डिल्यो; 4.6.3 दैवादथर्वा, printed र्दैवादथर्वा. A letter is
  corrected only where the print's letters cannot be read as they stand. Two more places rest on the witness, because
  the type is damaged: 4.5.12 कर्मणां, where no clear nasal sign is printed after कर्मणा, and 5.10.1 गच्छत्य, where
  the damaged letter has the shape of त्स. Everything else is the base print's, odd forms included.
- **Edition lines.** The text's first edition in the registry is volume 8, which holds adhyayas 1 and 2. Every later
  passage carries an `Edition:` line naming volume 9 or 10, and 3.1.3 one naming the 1925 print, so each passage is
  credited to the volume it was copied from.
- **Vedic nasal sign:** the print writes ꣳ throughout; it is written ं, the library's rule, and each Check line names
  the words that carry the sign in the print. Where the print carries the sign over to the head of a new line, it is
  moved back to its letter. Where the print sets both an anusvara and ꣳ (सर्वेषांꣳ in 4.5.12) one ं is stored.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** Shankara's commentary, the headings and closing lines of the brahmanas and adhyayas, and the peace
  chant पूर्णमदः पूर्णमिदं, which the base print sets on a leaf of its own before the contents of volume 8 and the
  witness prints before and after the text (its verse is also the first passage of the fifth adhyaya, 5.1.1, and is
  stored there).
- **Doubled consonants:** the print often writes क्षत्त्र (for example in 2.4.6, 4.5.6, 4.5.7, 5.13.4 and 6.3.3)
  beside the plain क्षत्र, and सत्त्येन and सत्त्यं in 1.6.3; both spellings are kept.
- **Odd forms kept as printed,** because the letters can be read as they stand: पितृणाम् with a short vowel in 1.4.16,
  4.3.33 and 6.2.2; देवं in 1.4.17, where the witness has दैवं; उदानेनोदानिति beside व्यानीति in 3.4.1; तिष्ठꣳ
  स्त्वचो, with a space inside the joined words, in 3.7.21; कश्चिदब्रवीत्तछृणवाम in 4.1.2, with च्छ in the passages
  after it; वुद्धान्तायैव in 4.3.16; एतदप्रमयं in 4.4.20; न गृह्यते without हि in 4.5.15; परिदानस्य in 6.2.7, where
  the commentary and the witness have परिधानस्य; अङ्गारा once in 6.2.14; वान्तेवासिने without a negative in 6.3.12,
  where the witness has नानन्तेवासिने; दध्योदनं in 6.4.15; उरू in 6.4.21; and शाण्डली, twice, in 6.5.2.
- **Words divided at a line end without a hyphen** keep the space: असृ जताथ in 1.4.6, पि ता in 1.5.1, सा मैतद्धि in
  1.6.3, ते षामेष in 2.1.20, कौ शिकाच्च in 2.6.1 and आनभिम्ला तादानभिम्लात in 2.6.2. In 1.4.11 श्रेयां सं has the
  space inside a line.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vols. 8, 9 and 10 (the Brihadaranyaka with Shankara's commentary), Vani Vilas Press, Srirangam, 1910 (editions `vani-vilas-sankara-works-8-1910`, `vani-vilas-sankara-works-9-1910` and `vani-vilas-sankara-works-10-1910`), read from the page images of archive.org `dli.ernet.496574`, `dli.ernet.496575` and `dli.ernet.496568` | Public domain (published before 1930); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness, and base of 3.1.3 and the end of 3.1.2 | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925 (edition `nirnaya-sagar-108-upanishads-1925`), archive.org `Ishadi108Upanishads1925INirnaySagarPress`, the Brihadaranyaka on printed pp. 75 to 121 (leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded, and used only where a Check line says so |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 272 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 161 (the witness differs in words, with the base kept and the reading on the Check line; or, in 11 of them, the print has a slip of type or its two reads differed in a letter, settled on the page or, in 3.9.27 and 5.10.1, with the help of the witness) |
| single-source | 2 (3.1.2 and 3.1.3, for the missing pages) |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division or danda in the witness does not lower a status; a different
letter in a word does, a likely misprint in either print included (the stricter reading of the rule, as in the
Prashna). Many of the witness's differing readings are plain slips of its small type (पाश्यो for काश्यो in 3.8.2);
they are recorded all the same. The two transcriptions of the witness differed at fourteen places, each looked at
again on the enlarged page image. In 4.3.16 the print has द्रवत्ति, and that is counted. The others are not: a round
or square speck near a letter (1.1.2, 1.5.1, 3.7.9, 3.9.8), ब against व (1.4.4, 2.6.2, 2.6.3), a र stroke too faint to
judge (4.1.7), and अभि, which in five words cannot be told from अमि because the small letter closes at the top (4.2.3,
4.3.38 twice, 4.4.1, 4.4.11). The comparison was made by script over each whole adhyaya, and what it set aside as
sandhi or spelling was read through by hand (66 places).

**Adhyaya 1, witness-checked:** 1.1.1, 1.2.2, 1.2.3, 1.2.5, 1.2.7, 1.3.1, 1.3.3, 1.3.4, 1.3.6, 1.3.7, 1.3.8, 1.3.11,
1.3.13, 1.3.18, 1.3.22, 1.3.24, 1.3.25, 1.3.28, 1.4.1, 1.4.3, 1.4.4, 1.4.6, 1.4.7, 1.4.8, 1.4.10, 1.4.14, 1.4.16,
1.4.17, 1.5.1, 1.5.2, 1.5.11, 1.5.15, 1.5.17, 1.5.20, 1.5.21, 1.5.22, 1.5.23.

**Adhyaya 2, witness-checked:** 2.1.3, 2.1.9, 2.1.14, 2.1.17, 2.1.18, 2.1.19, 2.2.1, 2.2.4, 2.3.2, 2.3.3, 2.3.5,
2.3.6, 2.4.10, 2.4.13, 2.4.14, 2.5.2, 2.5.6, 2.5.11, 2.5.12, 2.5.13, 2.5.16, 2.5.17, 2.6.2.

**Adhyaya 3, witness-checked:** 3.1.6, 3.1.9, 3.3.1, 3.3.2, 3.4.1, 3.4.2, 3.7.1, 3.7.11, 3.7.21, 3.7.22, 3.7.23,
3.8.2, 3.8.4, 3.8.9, 3.9.1, 3.9.3, 3.9.7, 3.9.9, 3.9.15, 3.9.18, 3.9.22, 3.9.26, 3.9.27, 3.9.28.

**Adhyaya 4, witness-checked:** 4.1.1, 4.1.5, 4.1.6, 4.2.3, 4.2.4, 4.3.1, 4.3.5, 4.3.9, 4.3.11, 4.3.16, 4.3.33,
4.3.35, 4.3.36, 4.3.37, 4.4.2, 4.4.4, 4.4.7, 4.4.13, 4.4.14, 4.4.22, 4.5.2, 4.5.4, 4.5.5, 4.5.6, 4.5.7, 4.5.8, 4.5.10,
4.5.11, 4.5.12, 4.5.13, 4.5.15, 4.6.1, 4.6.3.

**Adhyaya 5, witness-checked:** 5.2.1, 5.3.1, 5.4.1, 5.5.1, 5.5.4, 5.7.1, 5.8.1, 5.10.1, 5.11.1, 5.12.1, 5.13.4,
5.14.2, 5.14.4, 5.14.6, 5.15.1.

**Adhyaya 6, witness-checked:** 6.1.1, 6.1.6, 6.1.10, 6.1.14, 6.2.1, 6.2.2, 6.2.3, 6.2.7, 6.2.8, 6.2.14, 6.2.15,
6.3.3, 6.3.9, 6.3.10, 6.3.12, 6.3.13, 6.4.2, 6.4.3, 6.4.6, 6.4.9, 6.4.12, 6.4.19, 6.4.21, 6.4.22, 6.4.23, 6.4.27,
6.5.2, 6.5.3, 6.5.4.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), drafted from the Sanskrit on 2026-12-24 by five
translators, each working from the transcription and, for hard places, from Shankara's commentary as printed in the
base print. No translation was opened while writing, and the lines have not yet been compared with a public-domain
translation; that comparison is listed under Not yet done.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman";
प्राण is "breath"; पुरुष is "person"; अमृत is "deathless". Words in parentheses are supplied; a Sanskrit word in
parentheses, such as "(yujyante)" or "(sat)", is the word behind the English beside it.

Terms fixed for this text: मेध्य is "fit for sacrifice" (of the horse and of the body (1.1.1, 1.2.7)); दिश्,
अवान्तरदिश् is "direction, direction between" (of space, as in the Chandogya); योनि is "source" (of the horse, of fire
and of the ruling power; the womb in one clause of 1.4.6 is "the source (of birth)"; "womb" in 6.2.13 and 6.4.21, of a
woman's body); अर्क is "arka" (kept as a name, since 1.2.1 explains it by sound; the fire of the horse sacrifice);
आत्मन्विन् is "having a self" (1.2.1 and 1.2.7); श्रम्, तप्त is "toil, grown hot" (1.2.2 and 1.2.6; in 1.5.21, of the
senses, the same root is "grow weary, weariness"); सृज्, सृष्टि is "create, creation" ("brought it forth" only in
1.2.4, of a birth); अतिसृज्, अतिसृष्टि is "create beyond (itself), creation beyond (himself)" (one phrase in 1.4.6,
1.4.11 and 1.4.14); मिथुन is "couple" (as in the Chandogya; "pairs" in 1.4.4, of all kinds of animals); उद्गायति,
आगायति is "sing aloud, win by singing" (as in Chandogya adhyaya 1); अन्नाद्य is "food to eat" (as in the Kaushitaki;
अन्न is "food"); भ्रातृव्य, सपत्न is "rival" (two words of one sense (1.3.7, 1.5.12)); अप्रतिरूप, कल्याण is
"unfitting, good" (the pair in 1.3.2 to 1.3.6); स्वर is "tone" (the quality of the singing voice (1.3.25, 1.3.26); in
the Chandogya, where it is explained otherwise, "sound"); प्रतिष्ठा, प्रतिष्ठित, प्रतितिष्ठति is "foundation, founded;
stand firm" ("feet" in 1.1.1, of the horse, and in 5.5.3 and 5.5.4, where there are two of them; in 3.9.19 to 3.9.26
question and answer turn on the same word); सायुज्य, सलोकता is "union, the same world" (as in Chandogya 2.20.2
(1.3.22, 1.5.23)); अभ्यारोह is "ascent" (the soft reciting of 1.3.28); ईक्षां चक्रे, ऐक्षत is "considered, thought"
(1.4.2 and 1.4.4; 1.2.5, as in Chandogya 6); नामरूपाभ्यां व्याकृ is "make distinct by name and form" (the verb as in
Chandogya 6.3.2, where name and form are what is made distinct); कृत्स्न, कृत्स्नता is "whole, wholeness" (1.4.7 and
1.4.17); कर्मन् is "work; deed" ("work" of rites, of the works of a life and of what the hands do in 3.2.8; "deed" in
1.4.7, 2.4.11, 3.2.13, 4.3.33, 4.4.5, 4.4.22 and 4.5.12, of single acts and where good and evil are said of it); विश्
is "the people" (the third class, set beside the ruling power (1.4.12, 1.4.15)); वर्ण is "class" (1.4.13); धर्म is
"dharma" (as in the library's other Upanishads; also in 2.5.11 and 4.4.5); भुज् is "support" (of animals and human
beings, of one's own world, of the son (1.4.10, 1.4.15, 1.5.17)); अव् is "protect" (1.5.8 to 1.5.10 and 1.5.20);
अक्षिति is "not running out" (answers क्षीयन्ते, "run out" (1.5.1, 1.5.2)); मेधा is "intellect" (as in the Katha and
the Mundaka); धी is "thought" (1.5.2 and 1.5.3); वित्त is "wealth" (kept apart from स्व, "what is one's own"
(1.3.25)); पाङ्क्त is "fivefold" (as in the Taittiriya); कला is "part" (1.5.14 and 1.5.15); संप्रत्ति is "the handing
over" (as संप्रदान in Kaushitaki 2.15); धृ (दध्रे, दध्रिरे, अध्रियन्त) is "resolve" (1.5.21 to 1.5.23; "set himself
to" and "began to" with an infinitive in 1.2.5 and 1.2.6); व्रत is "vow" (1.5.21 and 1.5.23); अध्यात्मम्, अधिदैवतम् is
"with regard to the self, with regard to the gods" (as in the Chandogya); संवद् (मा संवदिष्ठाः) is "discuss" (the
stored Kaushitaki wording); मूर्त, अमूर्त is "what has shape, what has no shape" (रूप is "form" in the same sentence
(2.3.1)); स्थित, यत् is "still, moving" (a pair of opposites in 2.3); सत्, त्यत् (2.3) is "the real (sat), the beyond
(tyat)" (सत् as "the real" follows the terms file and Kaushitaki 1.6; the Sanskrit is given because the pair sounds
the word सत्य); रस is "essence (2.3); taste (2.4.11, 3.2.4, 4.5.12, 4.5.13); sap (3.9.28)" (the second where the
tongue or salt is named, the third of a tree); भूत is "being; elements in 2.4.12 and 4.5.13" (there the body and
senses made of the elements are meant); महद्भूतम् is "great being" (as in Subala 2.2); संज्ञा is "awareness" (kept
apart from ज्ञान, विज्ञान and प्रज्ञान); प्रेत्य is "after departing" (the library has "depart" for प्र + इ of a
life); विज्ञानघन, प्रज्ञानघन is "a solid mass of understanding, a solid mass of knowing" (as in Skanda 1 and Akshi
2.48); मोह is "bewilderment; delusion" (the first is Maitreyi's in 2.4.13 and 4.5.14, and संमोह of the dying in 4.4.1,
where Kaushitaki has "unconsciousness"; the second in 3.5.1, in the list with sorrow, old age and death); एकायन is
"the one meeting place" (where all of one kind come together); पायु; विसर्ग is "the organ of excretion; what is let
go" (as in Prashna 4.8); ब्रह्म, क्षत्र (2.4.5, 2.4.6, 4.5.6, 4.5.7) is "the sacred power, the ruling power" (where
the two are set side by side; क्षत्त्र is "the ruling power" in 5.13.4 and 6.3.3 too); परादात् is "abandons" (of what
is known as apart from the self); स्थान (2.4.1, 4.5.2) is "state" (the householder's state of life); अनुशासन is
"instruction" ("teaching" is taken by आदेश); इतिहास, पुराण, अथर्वाङ्गिरसः is "history, ancient lore, the (verses of)
Atharvan and Angiras" (as in Chandogya 3.4.1); अनुव्याख्यान, व्याख्यान is "further explanation, explanation" (as in
Subala 2.2); आधान, प्रत्याधान, स्थूणा, दामन् is "resting place, second resting place, post, rope" (the image of the
young one in 2.2.1); अक्षिति is "that never runs out" (2.2.2); तेजोमय, अमृतमय is "made of brilliance, made of the
deathless" (the terms file's frame for 2.5); अयमेव स योऽयमात्मा is "this very one is what this self is" (the frame of
2.5); अधिपति is "overlord" (1.3.18, 2.5.15, 4.3.33, 4.4.22, 5.6.1 and 6.3.5; "the Lord" is ईशान and "the master" is
वशिन्); पुर् is "town (the body)" (as in Prashna 5.5); माया is "maya" (the library keeps the word); वंश is "the line
(of teachers)" (2.6 and 4.6); स्वयंभु is "self-existent" (as in Katha 2.1.1); दृप्त; अनूचान is "proud; learned (in the
Veda)" (2.1.1, the second as in Kaushitaki 4.1); ब्रह्मिष्ठ is "foremost in Brahman" (the prize goes to the one who
excels the others (3.1.2); Prashna 3.2 has "most set on Brahman", said of one who asks); आप्त, आप्ति is "reached,
reach" (one root in question and answer (3.1.3 to 3.1.5)); पूर्वपक्ष, अपरपक्ष is "the bright fortnight, the dark
fortnight" (the two halves of the lunar month (3.1.5)); संपद् is "correspondence" (a likeness by which a rite is made
to yield a greater fruit, after Shankara (3.1.6)); पुरोनुवाक्या, याज्या, शस्या is "the verse before the offering, the
verse of the offering, the verse of recitation" (three kinds of Rig verse (3.1.7, 3.1.10)); स्तोत्रिया is "verse of
praise" (the sung verse, kept apart from शस्या (3.1.10)); उपरराम is "stopped (asking)" (closes each questioner's part,
from 3.1.10 to 3.8.12); पप्रच्छ is "questioned" (opens each questioner's part; "asked" where a single question
follows); अप पुनर्मृत्युं जयति is "overcomes dying again" (the same words in 3.2.10 and 3.3.2); साक्षादपरोक्षात् is
"directly present, not out of sight" (the two halves say one thing twice (3.4.1, 3.4.2, 3.5.1)); एषणा is "longing"
(kept apart from काम, "desire" (3.5.1, 4.4.22)); पाण्डित्य, बाल्य is "learning, childlikeness" (as in Subala 13.1
(3.5.1)); मुनि, मौन is "silent sage, silence" (the two words belong together (3.5.1)); आर्त is "wretched" (given in
the fixed wording; kept apart from कृपण, "pitiable" (3.8.10)); ओत, प्रोत is "woven, warp and weft" (as in Subala 10.1
(3.6.1, 3.8.3 to 3.8.7, 3.8.11)); अतिप्रछ्, अनतिप्रश्न्या is "ask too far, about whom one must not ask too far" (one
phrase for verb and adjective (3.6.1)); सूत्र, संदृब्ध is "thread, strung together" (one image (3.7.1, 3.7.2)); अन्तर,
यमयति is "inside, controls" (the parts of अन्तर्यामिन्, "the inner controller" (3.7)); अधिदैवतम्, अधिभूतम्, अध्यात्मम्
is "with regard to the gods, with regard to beings, with regard to the self" (as in the Chandogya and the Subala
(3.1.10, 3.7.14, 3.7.15)); ब्रह्मोद्य is "a debate on Brahman" (3.8.1 and 3.8.12); प्रशासन is "rule" (the refrain of
3.8.9); अन्वायत्त is "attached to" (as in the Chandogya (2.2.2, 3.8.9)); आयतन is "dwelling" (as in Chandogya 5.1.5
(3.9.10 to 3.9.17, 3.9.26)); परायण is "the highest refuge" (as in Maha 2.9 (3.9.10 to 3.9.17, 3.9.28)); महिमन् is
"greatness" (as elsewhere in the library (3.9.2)); असु is "the breath of life" (kept apart from प्राण, "breath", and
आयुस्, "life" (2.1.10, 3.9.15)); दक्षिणा is "the gift to the priests" (3.9.21; also behind "many gifts (for the
priests)" in 3.1.1); दीक्षा is "consecration" (as in the Chandogya and the Garbha (3.9.23)); औपनिषद is "of the hidden
teachings" (from उपनिषद्, "hidden teaching" (3.9.26)); एकपाद् is "has only one foot" (4.1: a Brahman of which three
parts of four are missing); अभिक्षरन्ति is "flow toward" (refrain of 4.1.2 to 4.1.7); प्रज्ञता, प्रियता, सत्यता,
अनन्तता, आनन्दता, स्थितता is "knowingness, dearness, truth, endlessness, blissfulness, steadiness" (abstract nouns
made in 4.1 from the name under which each organ is meditated on); किंज्योतिः, स्वयं ज्योतिः is "what light does it
have; itself the light" (4.3.2 to 4.3.6; 4.3.9 and 4.3.14); आस्ते पल्ययते कर्म कुरुते विपल्येति is "sits, goes about,
does work and comes back" (refrain of 4.3.2 to 4.3.6); पुरुष in 4.3 is "person" (taken up as "it", since there it is a
name of the self); अन्त in स्वप्नान्त, बुद्धान्त, एतस्मा अन्ताय is "state" (one word in 4.3.17 to 4.3.19); आक्रम is
"foothold" (4.3.9 and 4.4.3); प्रतिन्यायं प्रतियोनि is "the way it went, to the place it came from" (refrain of 4.3.15
to 4.3.17, 4.3.34 and 4.3.36); अनन्वागत is "not followed" (4.3.15, 4.3.16, 4.3.22); असङ्ग is "unattached" (agrees with
the fixed line of 4.2.4); कर्तृ is "maker" (4.3.10 and 4.4.13); हंस is "swan" (as in Shvetashvatara 6.15); विपरिलोप is
"cutting off" (refrain of 4.3.23 to 4.3.30); मात्रा is "measure" (4.3.9, 4.3.32, 4.4.1, 4.4.4); गति, संपद् is "goal,
fulfillment" (4.3.32; the second as in Chandogya 5.1.4); श्रोत्रिय, अवृजिन, अकामहत is "learned in the Veda, without
crookedness, not struck by desire" (the third as in Taittiriya 2.8, which has "a learned person" for the first);
आजानदेव, कर्मदेव is "gods by birth, gods by deeds" (4.3.33); विमोक्ष is "liberation" (4.3.14 to 4.3.16 and 4.3.33; the
library's word); अकाम, निष्काम, आप्तकाम, आत्मकाम is "without desire, free of desire, whose desires are fulfilled, who
desires the self" (4.3.21 and 4.4.6; the last two as in Subala 13.1, where निष्काम is "without desire", the word
needed here for अकाम); पूर्वप्रज्ञा is "former knowing" (4.4.2; keeps प्रज्ञा as "knowing"); सेतु is "causeway"
(4.4.22, as in Chandogya 8.4.1); मुनि is "sage" (4.4.22; ऋषि is "seer"); तरति is "overcome; cross over" ("overcome" of
evil and deeds in 4.4.22 and 4.4.23; "cross over" of sorrow in 4.3.22); ध्रुव, नित्य is "constant" (4.4.20 and
4.4.23); ख is "space; hole" ("space" in 5.1.1, "hole" (of a wheel, of a drum) in 5.10.1); अक्षर is "syllable" (5.2,
5.3, 5.5 and 5.14: always of a syllable here); ओम् (assent) is "yes" (5.2.1 to 5.2.3 and 6.2.1; "Om" where the
syllable itself is meant); दम, दान, दया is "self-restraint, giving, compassion" (5.2.3; the stored English of the
excerpt in the Vedic selection); यक्ष is "wondrous being" (5.4.1; as in the Kena); श्रैष्ठ्याय is "for being the best"
(5.13.2 and 5.13.3; as in Kaushitaki 2.6); गायत्री, सावित्री, अनुष्टुभ् is "the Gayatri, the Savitri, an Anushtubh"
(names of meters and of the verse to Savitar); पद (of the Gayatri) is "foot" (5.14; one word for the foot of a verse
and the likeness of a body); तुरीय, दर्शत, परोरजस् is "fourth, visible, beyond the dust" (5.14.3 to 5.14.7, the same
words each time); तपति is "gives heat" (5.14; as in Chandogya 1.3.1); श्री, यशस् is "prosperity, glory" (5.14.3, 6.4.6
and 6.4.28; as in Chandogya 3.13.2); उपस्थान, उपतिष्ठते is "worship" (5.14.7 and 6.3.6); ज्येष्ठ, श्रेष्ठ, वसिष्ठ is
"the eldest, the best, the most excellent" (6.1; as in Chandogya 5.1); संपद्, आयतन is "fulfillment, dwelling" (6.1; as
in Chandogya 5.1); प्रजाति is "begetting" (6.1.6, 6.1.14 and 6.3.2, the quality that belongs to seed); बलि is
"tribute" (6.1.13; as in Kaushitaki 2.2); अन is "ana (breath)" (6.1.14; as in Chandogya 5.2.1); देवयान, पितृयाण is
"the way of the gods, the way of the ancestors" (6.2.2; as in Chandogya 5.3.2); अभिसंभवन्ति is "go into" (6.2.15 and
6.2.16; as in Chandogya 5.10); मन्थ is "mash" (6.3; as in Chandogya 5.2.4); संस्रव is "the remains" (6.3.2 and 6.3.3;
as संपात in Chandogya 5.2.4); कंस, चमस, स्रुव is "goblet, cup, ladle" (6.3 and 6.4; as in Chandogya 5.2.7 and
Kaushitaki 2.3); संवर्ग is "the gatherer" (6.3.4; as in Chandogya 4.3); अधोपहास is "union" (6.4.3 and 6.4.4, sexual
union); अर्थ is "organ" (6.4.9 to 6.4.11 and 6.4.21, the male organ, with the commentary); इन्द्रिय is "vigor" (6.4,
where it can be given, taken or lost; "sense" does not fit); सुकृत is "good deeds" (6.4.3 to 6.4.6 and 6.4.12, for the
merit they bring); रस is "essence" (6.4.1; as in Chandogya 1.1.2); गर्भ is "embryo" (6.4.10 and 6.4.21 to 6.4.23); असौ
(in a formula) is "so-and-so" (5.14.7, 6.4.9, 6.4.12 and 6.4.22, where a name is spoken; as in Kaushitaki 2.11);
X-पुत्र is "the son of X" (6.5, teachers named by their mothers).

**Words shared with other stored texts.** Many lines stand in other stored texts, and their English is the same here:
the prayer असतो मा सद्गमय (1.3.28; in the Akshi 1.1 without the verb repeated); Gargya and Ajatashatru (2.1, told with
more names in Kaushitaki 4); the dispute of the breaths and the five fires (6.1 and 6.2, close to Chandogya 5.1 and
5.3 to 5.10); 4.4.7 (Katha 2.3.14), 4.4.10 and 4.4.11 (Isha 9 and 3), 4.4.14 (Shvetashvatara 3.10), 4.4.15 and 4.4.19
(Katha 2.1.5 and 2.1.10), 4.4.21 (Annapurna 4.37), 4.4.23 (Subala 9.16), 5.9.1 (Maitrayani 2.8) and 5.15.1 (Isha 15 to
18). In part the same words stand in 1.5.23 (Katha 2.1.9), 2.4.10 and 4.5.11 (Subala 2.2), 3.8.8 (its end, Subala
3.2), 3.9.28 (its last verse, Maha 2.9), 4.2.2 (Aitareya 1.3.14), 4.3.19 (Mandukya 5, Subala 4.4), 4.4.18 (Kena 1.2)
and 4.4.22 (Kaushitaki 3.9, Chandogya 8.4.1). Inside the text the talk with Maitreyi is told twice (2.4 and 4.5), and
the lines of teachers 2.6 and 4.6 are nearly the same; where the Sanskrit is the same the English is the same.

### Adhyaya 1: notes on single lines

- **1.1.1:** आत्मन् is "body" here, the trunk among the other parts of the horse (Shankara: आत्मा शरीरम्). पाजस्य,
  "the place of its hooves", प्रतिष्ठा, "feet", नभस्, "clouds", and "(half digested)" follow Shankara, who also
  supplies the sun as what rises and sets. क्लोमन् is given as "lungs"; Shankara has two lumps of flesh, the liver and
  the kloman, on the two sides below the heart. वात is "air", like वायु.
- **1.1.2:** महिमन्, "greatness", is by Shankara the name of two vessels, one of gold and one of silver, set before
  and behind the horse at the rite; hence "(set)". अनु is taken with अश्वम्, "for the horse", as he takes it; word for
  word it could be "was born after the horse". हय, वाजिन्, अर्वन् and अश्व are four words for a horse and are left as
  names. योनि is "source"; समुद्र is the sea (Shankara: the highest self).
- **1.2.1:** The name अर्क is explained by its sound: अर्च्, to worship, and क. The word क means both water and joy;
  Shankara takes the first as water and allows either for the second, and the line gives one of each. For him arka is
  the fire of the horse sacrifice. आत्मन्वी is "having a self". Death is "he" here because he acts as a person.
- **1.2.2:** शर is the skin or froth that forms on a liquid; Shankara compares the cream of curds. तेजोरसः is taken as
  one thing, the essence that is heat. "He" is Death, as in 1.2.1.
- **1.2.3:** "(and fire a third)" and the four directions between are supplied from Shankara; the Sanskrit only
  points: असौ चासौ च. ईर्मौ, "forelegs", follows him (बाहू, arms). What stands in the water is for him the fire.
- **1.2.4:** मिथुन is "couple", as in the Chandogya. असृजत is "brought it forth" here, since it is said of a birth;
  elsewhere the verb is "create". भाण् is the cry of the newborn and is written as a sound.
- **1.2.5:** The name अदिति is explained by the verb अत्ति, "eats". अभिमंस्ये is "I kill", after Shankara (हिंसिष्ये).
  प्रजाः is "creatures", said of what he created.
- **1.2.6:** भूयः is "again" (Shankara: पुनरपि). श्वयितुम्, to swell, prepares the name of the horse in 1.2.7. The
  word for body is शरीर. "(Still)" follows him: the mind stayed in that very body though he had gone out of it, as
  one's mind stays with a dear thing when one has gone far away.
- **1.2.7:** The names are explained by sound: अश्व and अश्वत्, "had swelled"; मेध्य, "fit for sacrifice". "By it" and
  "the body" follow Shankara, who also takes आत्मन् here twice as body. अनवरुध्य is letting the horse go loose. आलभते,
  "offers up", is the word for killing the animal at the rite. "(Whoever knows this)" is supplied, since the closing
  verbs have no subject.
- **1.3.1:** कानीयसाः and ज्यायसाः are "the fewer" and "the more" after Shankara (अल्पाः); the words can also mean the
  younger and the elder. He reads the gods and the demons as two bents of the same breaths, speech and the rest.
  "Offspring of Prajapati" as in Chandogya 1.2.1. एषु लोकेषु is "for these worlds" after him (निमित्तभूतेषु): the
  worlds are what they vied over.
- **1.3.2:** उद्गायति, "sings aloud", is the verb behind the words Udgitha and Udgatri; आगायति is "wins by singing";
  both as in Chandogya adhyaya 1. "(The demons)" is supplied; the Sanskrit has only "they". The same sentences return
  in 1.3.3 to 1.3.6. कल्याण is "good" and अप्रतिरूप "unfitting". The good that "it" speaks is speech's own act, by
  Shankara (वाग्देवतायाः कर्म), and so with the others through 1.3.6; the unfitting thing is what people speak, so
  "one".
- **1.3.3:** प्राण is the sense of smell here, as the verb जिघ्रति shows, and "(in the nose)" is supplied to keep it
  apart from the breath in the mouth (1.3.7).
- **1.3.4:** The print has यश्चभुषि, which gives no sense; it is translated as यश्चक्षुषि, "in sight", which the
  pattern of the passage requires.
- **1.3.6:** संकल्पयति is "intends", to match संकल्प, "intention". उपासृजन् is "touched": brought them into contact
  with evils.
- **1.3.7:** आसन्य is "in the mouth". अभवन् and परा (अभवन्) are "came to be" and "came to nothing", two forms of one
  verb. The image of the clod is the one of Chandogya 1.2.7, where the clod has to be supplied; here the Sanskrit
  names it (लोष्टः).
- **1.3.8:** The names are explained by sound: अयम् आस्ये, "this one in the mouth", and अङ्गानां रसः, "the essence of
  the limbs". असक्त, "joined to itself", follows Shankara (सञ्जितवान्), who explains that the breath brought the
  others to their state as gods. "(So)" and "(and it is)" are supplied.
- **1.3.9:** The name दूर् is explained by दूरम्, "far".
- **1.3.10:** पाप्मानं मृत्युम् is taken as one thing, "evil, which is death", as Shankara takes it. "(such)" is
  supplied from him: he explains the end of the directions as the places where people live who are opposed to Vedic
  knowledge. नेत् carries the fear, so "(fearing)".
- **1.3.11:** The opening is worded as in 1.3.10.
- **1.3.12:** अत्यमुच्यत is "was freed", with मृत्युम्, "from death"; the prefix gives the sense of going beyond. The
  same frame returns through 1.3.16.
- **1.3.13:** "(in the nose)" is supplied as in 1.3.3, since the breath in the mouth is the one that carries.
- **1.3.15:** दिशः is "the directions" of space.
- **1.3.17:** अन्नाद्य is "food to eat", as in the Kaushitaki. इह, "here", is given as "in this", meaning the food.
- **1.3.18:** The speakers are "(It said:)" the breath and "(they said)" the gods, that is, speech and the rest. भार्य
  is "dependent", one who is to be supported (Shankara: भरणीय). प्रतिः is "a rival", one who stands against (Shankara:
  प्रतिकूलः).
- **1.3.19:** The first sentence repeats the end of 1.3.8. The Sanskrit itself says "the essence of the limbs" four
  times. "Yes" gives the force of हि in the second statement.
- **1.3.20:** The name is explained by its parts, बृहती and पति; "the great one" and "her lord" as in Chandogya
  1.2.11.
- **1.3.21:** ब्रह्मन् is the sacred word here, the Veda as speech, which gives the name its first part. The pattern
  is that of 1.3.20.
- **1.3.22:** The name is explained twice by its sound: सा and अमः (as in Chandogya 1.6.1), and समः, "equal". "(she)"
  and "(he)" follow Shankara, for whom सा stands for all feminine words and अमः for all masculine ones. प्लुषि is "a
  white ant" after him (पुत्तिका).
- **1.3.23:** The word उद्गीथ is explained by its sound.
- **1.3.24:** "The king" is Soma (Shankara: राजानं सोमम्). त्यस्य, "that man's", Brahmadatta says of himself, as
  Shankara explains: he swears an oath on his own head. इतः, "than this", is the breath joined with speech. The last
  sentence is the text's own conclusion for Shankara; it could also belong to the speech.
- **1.3.25:** स्व is what is one's own, one's property; the line keeps the plain word. स्वर is "tone" here and in
  1.3.26, since it is the quality of a good singing voice; in the Chandogya, where it is explained otherwise, it is
  "sound".
- **1.3.26:** सुवर्ण is gold and, by its sound, a good (सु) syllable or sound (वर्ण); the passage plays on the two.
- **1.3.27:** प्रतिष्ठा is "foundation" and प्रतितिष्ठति "stands firm", from one root. गीयते, "is sung", is said of
  the breath, which becomes the song.
- **1.3.28:** सत् is "the real" here, against असत्, "the unreal". The three prayers are worded as fixed for the
  library (stored with the Akshi Upanishad, 1.1). अभ्यारोह is "ascent"; by Shankara it is the name of this soft
  reciting, by which the one who knows rises to the state of a god, and the one who recites is the sacrificer. "(the
  Udgatri priest)" and "(the sacrificer)" are supplied from him. आशा is "prospect": he reads it as looking toward a
  thing, and अलोक्यता as being unfit for a world.
- **1.4.1:** The masculine सः stands for the self and is "it", as fixed for the library. The name पुरुष, "person", is
  explained by its sound: पूर्व, "before", and उष्, "burn".
- **1.4.2:** "(thought)" is supplied after ततः, "from that". यत् is "since".
- **1.4.3:** पति, "husband", and पत्नी, "wife", are explained by the sound of अपातयत्, "made fall". अर्धबृगल is "one
  half of a split seed" after Shankara (अर्धविदल), who takes स्वः as "of oneself" and इदम् as the body before
  marriage. आकाश is "space", the empty half. स्त्री is "a woman" beside the man, and "a wife" where the husband's half
  is filled. From here on the first being is "he", since it has become a husband.
- **1.4.4:** The animals of the first two groups are worded as in Subala 2.3, where the same three pairs stand. मिथुन
  is "pairs" here, said of all kinds at once ("couple" in 1.2.4). गावः is "cows", as a kind of animal.
- **1.4.5:** सृष्टि is "creation" and सृज् "create". The pronoun stays "he", as in 1.4.3 and 1.4.4.
- **1.4.6:** "Like this" gives अथ इति, a gesture: Shankara has him put his hands to his mouth and rub. योनि is
  "source", and in the second place the womb, hence "(of birth)". ब्रह्मणः is taken as Brahma, the creator, after
  Shankara (प्रजापतेः). विसृष्टि is "separate creation"; अतिसृष्टि is "creation beyond", and "(himself)" follows him
  (आत्मनोऽप्यतिशया).
- **1.4.7:** व्याकृ is "make distinct", as in Chandogya 6.3.2; there name and form are what is made distinct, here
  they are the means (नामरूपाभ्याम्). The razor and the bearer of all (विश्वंभर) are worded as in Kaushitaki 4.19.
  पदनीय, "to be traced", and पद, "footprint", are one word; "(a lost animal)" and "out of all this" follow Shankara.
  कर्मन् is "deed" here.
- **1.4.8:** The print has अन्यमात्मानः, which cannot be construed; it is translated as अन्यमात्मनः, "other than the
  self". रोत्स्यति, "will be stopped", is "will perish" after Shankara (विनङ्क्ष्यति), and he takes ईश्वरः as "has the
  power (to say so)". The threat is said to the one who holds something else dear.
- **1.4.9:** The answer is in 1.4.10.
- **1.4.10:** ब्रह्मन् is "it". "The self" (आत्मानम्) can also be read "itself". The print has पश्यनृषिः for
  पश्यन्नृषिः. अभूत्यै, "to keep that person from it", is word for word "for (its) not coming to be". भुज् is
  "support" here, in 1.4.15 and in 1.5.17. अप्रिय, "unpleasant", and प्रिय, "dear", are one word and its opposite.
- **1.4.11:** ब्रह्मन् is set against क्षत्र, "the ruling power", and is "the sacred power" here and in 1.4.15
  (Shankara: the class of Brahmins); the first sentence keeps "Brahman" beside it, since it opens like 1.4.10. न
  व्यभवत् is "was not strong enough" after Shankara (कर्मणे नालम्). अत्यसृजत is "created beyond (itself)", as
  अतिसृष्टि in 1.4.6. The Rajasuya is the king's consecration; "from a lower seat" gives अधस्तात्. उपास्ते is "does
  reverence to" here, since it is said of one person before another. एनम् is masculine, so it is the Brahmin whom one
  harms.
- **1.4.12:** विश्, "the people", is the third class, the Vaishyas.
- **1.4.13:** The name पूषन् is explained by the verb पुष्यति, "nourishes". "(earth)" is supplied for इयम्. वर्ण is
  "class".
- **1.4.14:** धर्म stays "dharma", as in the library's other Upanishads. आशंसते is "has hopes against", that is, hopes
  to win.
- **1.4.15:** ब्रह्मन् is "the sacred power" as in 1.4.11. "Their own world" is the self, as Shankara explains and the
  last sentences show. न भुनक्ति is "does not support" (Shankara: न पालयति); the same verb is in 1.4.10. कर्मन् is
  "work" here; पुण्य is "good".
- **1.4.16:** आत्मन् is the self as one living person; Shankara takes it as the householder, and "world" as what
  others enjoy and live on. "(in the fire)" and "(the Veda)" follow him. अरिष्टि is "safety", freedom from harm.
- **1.4.17:** कर्मन् is "work", which takes in the rites. In "The self itself is their work" आत्मन् is the body for
  him; "self" is kept, since the same word stands a line earlier for the mind. The print has देवम् for दैवम्,
  "divine".
- **1.5.1:** The verses are explained phrase by phrase in 1.5.2 and 1.5.3. मेधा is "intellect", as in the Katha and
  the Mundaka; Shankara takes मेधा as knowledge and तपस् as work. "To all" gives अस्य, by Shankara the whole company
  of those who eat. अक्षिति is "not running out". प्रतीक is "the face"; 1.5.2 explains it as the mouth.
- **1.5.2:** The words of 1.5.1 are repeated and each is followed by its explanation after a colon. हुत and प्रहुत are
  "the offering in the fire" and "the offering given after it". "For wishes" follows Shankara, who takes इष्टि here as
  a rite done for a wish. "Mixed" is said of food that belongs to everyone. पुरुष is "person", the one who eats; धिया
  धिया is "by thought upon thought". The three foods left over are explained in 1.5.3.
- **1.5.3:** "(People say:)" is supplied. एषा ह्यन्तमायत्तैषा हि न is very short; Shankara takes "the end" as the
  thing that speech makes known, while speech itself is not made known by anything else, and "(itself reached)"
  follows him. धी is "thought", as in 1.5.2; अन, "breathing", is for him the common activity behind the five. संकल्प
  is "intention".
- **1.5.4:** "These same (three)" are speech, mind and breath, here and through 1.5.10. "That world" is the sky.
- **1.5.8:** "That person" (एनम्) is by Shankara the one who knows these forms of speech. अवति is "protects"
  (Shankara: पालयति), here and through 1.5.10.
- **1.5.11:** The word for body in 1.5.11 to 1.5.13 is शरीर.
- **1.5.12:** "These two" are speech and mind, the mother and the father of 1.5.7, with fire and the sun as their
  forms of light. मिथुन is "couple", as in 1.2.4. सपत्न is "rival", as भ्रातृव्य in 1.3.7.
- **1.5.14:** Prajapati is the moon here, whose fifteen nights fill and waste, as Shankara explains. प्राणभृत् is
  "what bears breath", a living thing. कृकलास is a lizard (a chameleon).
- **1.5.15:** नभ्य is "the hub" and प्रधि "the rim" of a wheel; Shankara takes आत्मन् as the living body, which lasts
  like the hub while spokes and rim can be restored. प्रधिनागात् is short, "has gone by the rim"; "(the loss of)"
  follows him.
- **1.5.16:** कर्मन् is "work", by which the rites are meant. विद्या is "knowledge".
- **1.5.17:** संप्रत्ति is "the handing over"; Kaushitaki 2.15 has the same rite under a kindred name. ब्रह्मन् is the
  Veda here (Shankara), what the father has recited or left to be recited. "(the word)" and "(The father thinks:)"
  follow him; so does "will support" for the past form अभुनजत्. For the name पुत्र he explains that the son fills
  (पूरण) the gap and so saves (त्रायते) the father. लोक्य is "good for (winning) the world". अक्ष्णयाकृतम् is divided
  as अक्ष्णया अकृतम्, "left undone through a slip"; it could also be अक्ष्णया कृतम्, "done amiss".
- **1.5.18:** "Him" is the father of 1.5.17, after the handing over.
- **1.5.19:** आनन्दिन् is "blissful", having bliss.
- **1.5.20:** न व्यथते and न रिष्यति are "does not waver" and "is not harmed", as in the refrain of 3.9.26. The print
  has अवन्त्यैवं, which is no word; the text is corrected to अवन्त्येवं. अवन्ति is "protect", as in 1.5.8; Shankara
  adds that beings honor the deity with worship. अमा is "with them", at home.
- **1.5.21:** कर्माणि, "the works", are speech, sight, hearing and the rest, named after what they do (Shankara:
  करणानि). दध्रे is "resolved". श्रम is "weariness" here; its verb is "toil" in 1.2.2 and 1.2.6. "The middle breath"
  is the breath of 1.3.7.
- **1.5.22:** The opening words, "with regard to the gods", answer the close of 1.5.21, "with regard to the self".
- **1.5.23:** The verse is quoted in two halves, on the sun and on the dharma of the gods, and each half is followed
  by the text's own comment. प्राणिति and अपानिति are "breathe out" and "breathe in", as in Chandogya 1.3.3. नेत्
  carries the fear, as in 1.3.10. सायुज्य and सलोकता are "union" and "the same world", as in 1.3.22. The first half of
  the verse is also the first half of Katha 2.1.9.
- **1.6.1:** Three names are explained by sound: उक्थ by उत्तिष्ठन्ति, "rise up", सामन् by सम, "equal", and ब्रह्मन्
  by बिभर्ति, "bears". कर्मन् is "work" here and in 1.6.3.
- **1.6.2:** The pattern is that of 1.6.1.
- **1.6.3:** आत्मन् is the body for Shankara here, since work is done with it; "self" is kept because the passage goes
  on to call this self the one that is the triad. The print writes सत्त्य with a doubled त for सत्य, "truth".

### Adhyaya 2: notes on single lines

- **2.1.1:** दृप्तबालाकि is "the proud Balaki"; अनूचान is "learned (in the Veda)", as in Kaushitaki 4.1, whose stored
  English is used for the shared words. "Cows" and "to him" are supplied: people run to King Janaka of Videha as the
  famous giver.
- **2.1.2:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. In अतिष्ठाः सर्वेषां भूतानां मूर्धा the one genitive is
  taken with both words, as in Kaushitaki 4.2. The doubled मा is one strong refusal, "do not, do not", as Shankara's
  commentary says (द्विर्वचनम्); "(with me)" is supplied.
- **2.1.3:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. सुतः प्रसुतो भवति is short: "Soma" is supplied from
  Shankara's commentary, which takes सुत of the pressing in the main sacrifice and प्रसुत of the fuller pressing in
  the rites modeled on it.
- **2.1.4:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. तेजस्विन् is "brilliant", from तेजस् "brilliance".
- **2.1.5:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. अप्रवर्ति is "unchanging", as in Kaushitaki 4.6.
  उद्वर्तते is "passes away out of"; Shankara's commentary explains that the line of descendants is not broken.
- **2.1.6:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. अन्यतस्त्यजायी is "a conqueror of rivals", literally of
  those who come from the other side; the commentary explains the word by "rivals" (सपत्न).
- **2.1.7:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here.
- **2.1.8:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. प्रतिरूप is "likeness, like", as in Kaushitaki 4.10;
  Shankara's commentary takes it as "in keeping" (with scripture and tradition).
- **2.1.9:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here.
- **2.1.10:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. असु is "the breath of life", as in 3.9.15; Kaushitaki
  4.12 has "life".
- **2.1.11:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. गण is "company", the people around a person.
- **2.1.12:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here.
- **2.1.13:** The frame (the person named, the reply मा मैतस्मिन्संवदिष्ठाः, the closing formula) has the stored
  English of Kaushitaki 4.2 to 4.13, fitted to the words here. आत्मनि is kept as "in the self" (Kaushitaki 4.14 has
  शरीरे, "in the body", at this step); the commentary names Prajapati, the intellect and the heart. आत्मन्विन् is "one
  who has a self".
- **2.1.14:** The speakers of the short replies are supplied; the figure ३ in नू ३ marks the drawn-out vowel of the
  question. उप त्वा यानि, "let me come to you", is the set phrase for becoming a student.
- **2.1.15:** प्रतिलोम is "against the grain", as in Kaushitaki 4.18. एव in व्येव त्वा ज्ञपयिष्यामि is carried by
  "still". "Again and again" is supplied from Shankara's commentary on पाणिनापेषम् (आपिष्य आपिष्य). The names called
  out are those of 2.1.3.
- **2.1.16:** The person made of understanding (विज्ञानमयः पुरुषः) is "it", as the self is. एतत् is taken as "like
  this" both times. न मेने is literally "did not think", here "did not know", as in 3.9.26.
- **2.1.17:** स्वपिति is "sleeps", with the Sanskrit word kept as in Chandogya 6.8.1. तानि, "them", has no noun; the
  commentary takes it as the powers of understanding of speech and the rest. शेते "lies" is present tense in the
  Sanskrit.
- **2.1.18:** स्वप्न्यया is "in dream", literally "by dreaming". "States" is supplied with उच्चावचम्. एतत् in एवमेवैष
  एतत्प्राणान् is an adverb ("thus"), carried by "just so". गृहीत्वा is "taking with", the verb that is "grasps" in
  2.1.17.
- **2.1.19:** हिता and पुरीतत् keep their names; the wording follows Kaushitaki 4.19. अतिघ्नीम् is a rare word:
  Shankara's commentary explains it as the state of bliss that utterly destroys pain, from which "(state)" and "(all
  pain)" are supplied.
- **2.1.20:** उच्चरेत् and व्युच्चरन्ति are one verb, "rise up", the second with "on every side" for वि. The closing
  words return in 2.3.6. The print breaks तेषाम् at a line end without a hyphen.
- **2.2.1:** शिशु is "the young one"; the commentary thinks of a tethered calf. "Body" and "head" are supplied from
  Shankara's commentary on आधान and प्रत्याधान. It explains the seven rivals as the attachments born of the seven
  openings of the head, and the breath that is the post as strength.
- **2.2.2:** अक्षिति is "that which never runs out". The gods are named here, so आदित्य is "Aditya" and अग्नि "Agni".
  वर्तनी is "lashes", after Shankara's commentary (पक्ष्मणा); the word by itself can mean the rim or lid.
- **2.2.3:** संविदाना and संवित्ते are "conversing, converses", after Shankara's commentary (संवादं कुर्वती). "It says
  this" is the verse: एतदाह. ब्रह्मणा can also be the Veda, the sacred word.
- **2.2.4:** The speaker points; "ears", "eyes" and "nostrils" are supplied from Shankara's commentary. The name अत्रि
  is explained from अत्ति, "eats". वाच् is kept as "speech", though the organ meant is the tongue.
- **2.3.1:** मूर्त and अमूर्त are "what has shape, what has no shape", because रूप is "form" in the same sentence
  (Prashna 1.5 has "what has form and what has no form"). यत् is "the moving", from इ "go". सत् is "the real", set
  against त्यत्, "that yonder", here "the beyond"; together the two sound the word सत्य, "truth".
- **2.3.2:** "The sun" explains य एष तपति, "this one that gives heat". रस is "essence" here and "taste" in 2.4.11 and
  4.5.13, where salt and the tongue are named. The wording is the same as in 2.3.4.
- **2.3.3:** "Of the sun" is supplied with मण्डल, "disk", from 2.3.2.
- **2.3.4:** अन्तरात्मन् is "within the self"; what is meant is the space inside the body. चक्षुस् is "the eye", the
  bodily eye, as 2.3.5 shows.
- **2.3.6:** माहारजन is "dyed with turmeric", after Shankara's commentary (हरिद्रा); इन्द्रगोप is a bright red insect,
  its name kept. श्री is "splendor" here because it is compared with lightning. न ह्येतस्मादिति नेत्यन्यत्परमस्ति is
  hard: it follows the commentary, which supplies "teaching" (निर्देशन): no other way of pointing to Brahman is higher
  than "not this".
- **2.4.1:** स्थान is "state": the commentary explains it as the householder's life, which he leaves to become a
  wandering monk. अन्तं करवाणि is literally "let me make an end"; the commentary explains it as ending the tie between
  the two wives by dividing the property.
- **2.4.2:** भगोः is "sir", a form of भगवन्. The commentary allows कथम् as a doubt ("in no way") or as a real
  question; "how" keeps both open. उपकरणवत् is "who have ample means".
- **2.4.3:** The two एव are carried by "just".
- **2.4.4:** बत is "ah". नः is plural in form, "to us", and means the speaker. निदिध्यासस्व is the verb of "to be
  meditated on deeply" in 2.4.5.
- **2.4.5:** काम in कामाय is "sake", elsewhere "desire". ब्रह्म and क्षत्र stand side by side, so they are "the sacred
  power" and "the ruling power"; the commentary on 2.4.6 takes them as the Brahmin and the Kshatriya class.
- **2.4.6:** परादात् (plural परादुः) is a past form, "has given up"; it states what always holds, and the commentary
  explains it as "would cast off". ब्रह्म and क्षत्त्र are "the sacred power" and "the ruling power", as in 2.4.5.
- **2.4.7:** दुन्दुभ्याघात is "the striking of the drum", after Shankara's commentary (आहननम्); the compound can also
  mean the one who strikes it. The passage has no main clause; "it is" is supplied.
- **2.4.8:** शङ्खध्म is "the one who blows the conch". The passage has no main clause; "it is" is supplied. The word
  can only name the blower: ध्म is "one who blows", while आघात in 2.4.7 is "striking".
- **2.4.9:** वीणावाद is "the one who plays the vina", to match the blower of the conch; it can also mean the playing.
- **2.4.10:** The words shared with Subala 2.2 have its stored English ("this is what has been breathed out by this
  great being"), and अथर्वाङ्गिरसः, इतिहास and पुराण have that of Chandogya 3.4.1. विद्या is "the branches of
  knowledge" in this list. एधस् is "wood" (fuel).
- **2.4.11:** एकायन is "the one meeting place", literally "the one going, the one way" ("the one path" in Chandogya
  7.1.2, where it names a science). विद्यानाम्, कर्मणाम् and आनन्दानाम् are plural: all kinds of knowledge, all deeds,
  all kinds of bliss. कर्मन् is "deed", the work of the hands.
- **2.4.12:** भूतेभ्यः is "elements" (the body and senses made of them), while महद्भूतम् is "great being", as in
  2.4.10. प्रेत्य is "after departing". संज्ञा is "awareness"; the commentary on 2.4.13 limits it to the particular
  awareness of one thing as other than another. विज्ञानघन is "a solid mass of understanding", as in Skanda 1. The
  words from विज्ञानघन to संज्ञास्ति are quoted in the Sarvadarshanasangraha (the Charvaka chapter) as a proof text of
  the materialists, with older English there.
- **2.4.13:** अलं वा अर इदं विज्ञानाय is open: the commentary takes इदम् as the great being of 2.4.12, which is
  sufficient for understanding. "This" is left as open as the Sanskrit.
- **2.4.14:** वै in यत्र वा अस्य is "indeed"; the parallel 4.5.15 has तु there. Both carry the contrast with the first
  clause, given as "but". कम् is "whom", and can cover things as well.
- **2.5.1:** शारीर is "in the body". The frame अयमेव स योऽयमात्मा is "this very one is what this self is"; the same
  words are used in all fourteen passages, 2.5.1 to 2.5.14.
- **2.5.2:** रैतस is "in the seed" (रेतस्).
- **2.5.5:** चाक्षुष is "in the eye", as with the person in the eye in 2.3.5.
- **2.5.6:** प्रातिश्रुत्क is "in the echo" (प्रतिश्रुत्का), as in Kaushitaki 4.11; the commentary explains it as the
  moment when a sound is heard in answer.
- **2.5.8:** तैजस is "in brilliance", from the same तेजस् as तेजोमय, "made of brilliance"; it could also be the heat
  of the body.
- **2.5.9:** सौवर is "in the voice", from स्वर, "tone, voice".
- **2.5.11:** धार्म is "in dharma"; धर्म keeps its name.
- **2.5.12:** सात्य is "in truth".
- **2.5.13:** मानुषम् (neuter) is "humankind"; मानुषः in the second half is "human".
- **2.5.14:** The words अध्यात्मम् ("with regard to the self") are absent here, because the passage is about the self.
- **2.5.15:** अधिपति is "overlord", as in Kaushitaki 3.9; समर्पित is "fixed", as in the wheel image of Prashna 2.6.
- **2.5.16:** A Rigveda verse. आथर्वण is "son (or descendant) of Atharvan", kept as part of the name. Shankara's
  commentary tells the story behind it: Indra had threatened to cut off Dadhyach's head if he taught the honey; the
  Ashvins replaced it with a horse's head, by which he taught them, Indra cut that off, and they gave him back his
  own. The commentary reads न after तन्यतुः as "as". नरा is "you two heroes", the Vedic word for gods addressed as
  men; the commentary takes it as "in the shape of men". It gives उग्र as "cruel" (क्रूर), here "terrible", and says
  that ईम् has no sense of its own.
- **2.5.17:** A Rigveda verse. ऋतायन् is "keeping true (to his word)", after the commentary. दस्र is "worker of
  wonders"; the commentary takes it as "destroyer of foes". अपि कक्ष्यं वाम् follows the commentary: a second honey,
  the secret one, about the highest self. It could also be read of the same honey.
- **2.5.18:** The verse names no doer; the commentary supplies the Lord, here "it". The towns (पुर्) are bodies. The
  text explains पुरुष, "person", from पुरिशय, "lying in the town", as in Prashna 5.5. पुरः before स पक्षी is "first",
  after the commentary (पुरस्तात्).
- **2.5.19:** A Rigveda verse with its explanation. रूपं रूपं प्रतिरूपो बभूव stands also in Katha 2.2.9 and 2.2.10,
  where it is "takes the shape of each thing"; here रूप is "form", because the word returns twice in the verse.
  अनन्तरम् and अबाह्यम् are "no inside and no outside" here and in 4.5.13; 3.8.8 has the stored English of Subala 3.2.
  शता दश is "hundreds and ten", after the commentary; it can also be read "ten hundreds". The commentary takes the
  horses as the senses. अयमात्मा ब्रह्म has the stored English of Shukarahasya 22. अनुशासन is "instruction"
  ("teaching" is आदेश).
- **2.6.1:** वंश is "the line (of teachers)"; each name learned from the one after it, and "learned it" is supplied.
  The list runs across the passages, so Gautama's own teacher, Agniveshya, stands in the next one.
- **2.6.2:** The first words finish the sentence of 2.6.1, whose last name is Gautama, and the last name's own teacher
  stands in 2.6.3. The print has पारशर्यः once for पाराशर्यः; the name is the same. The repeated names (Anabhimlata
  three times) are the print's.
- **2.6.3:** The first words finish the sentence of 2.6.2, whose last name is Kaushikayani. मृत्यु प्राध्वंसन is kept
  as a name, Mrityu Pradhvamsana; it means "Death, son of Pradhvamsana"; पन्थाः is given by its stem, Pathin. स्वयंभु
  is "self-existent", as in Katha 2.1.1. The text names no teacher for Yaska.

### Adhyaya 3: notes on single lines

- **3.1.1:** पाद is "quarter-weight": the fourth part of a pala, and of gold, as Shankara explains; he adds that five
  were tied to each horn. बहुदक्षिण is "with many gifts (for the priests)", from दक्षिणा, the gift of 3.9.21.
- **3.1.2:** The end, from "He said: We bow", is from the 1925 Nirnaya Sagar print, since a page is missing in the
  base scan. ब्रह्मिष्ठ is "foremost in Brahman"; in Prashna 3.2, where it praises one who asks, the library has "most
  set on Brahman". ब्रह्मचारिन् is "student", one living the student's life of chastity. "home" gives the sense of
  उद्-अज्, to drive out and away.
- **3.1.3:** The passage is from the 1925 Nirnaya Sagar print, since the pages are missing in the base scan. आप्त and
  आप्ति are "reached" and "reach". मुक्ति is "freedom", अतिमुक्ति "freedom beyond", and अतिमुच्यते "gets free,
  beyond".
- **3.1.5:** पूर्वपक्ष and अपरपक्ष, literally the earlier and the later half (of the month), are the bright and the
  dark fortnight.
- **3.1.6:** संपदः is "correspondences": Shankara explains संपद् as making a rite yield the fruit of a greater one by
  some likeness between them, which is what 3.1.7 to 3.1.10 do. अनारम्बण is "nothing to hold on to"; Shankara says the
  word "as it were" hints that there is a support, though it is not known.
- **3.1.7:** पुरोनुवाक्या, याज्या and शस्या are three kinds of Rig verse: said before the offering, said with it, and
  used in the recitation, as Shankara explains. The one who wins is not named; "(the sacrificer)" is supplied here and
  in the next passages.
- **3.1.8:** अतिनेदन्ते is taken with Shankara as "roar to excess" (he names flesh offerings), and अधिशेरते as "sink
  down and lie" on the ground (milk and soma). अतीव, "in excess", answers the अति of the verb; Shankara refers it to
  the cries of those punished in Yama's city, which the text itself does not say.
- **3.1.9:** "(seated)" follows Shankara: the Brahman priest guards the sacrifice from his seat on the south. The last
  three clauses return in 3.2.12.
- **3.1.10:** स्तोत्रिया is "verse of praise", the verse that is sung. उपरराम, "stopped (asking)", closes each
  questioner's part up to 3.8.12.
- **3.2.1:** जारत्कारव is "of the line of Jaratkaru". ग्रह, "grasper", is what takes hold (the senses); अतिग्रह or
  अतिग्राह, "overgrasper", is what in turn takes hold of it (their objects).
- **3.2.2:** Shankara takes "breath" here as the nose, and "down-breath" as smell, which the breath drawn in carries.
- **3.2.4:** विजानाति, elsewhere "understand", is "tells apart" here, because it is said of tastes.
- **3.2.7:** काम stands both for the desire and for what is desired (कामान्कामयते).
- **3.2.8:** कर्मन् is "work" here, the doing of the hands; in 3.2.13 it is "deed".
- **3.2.10:** "(Whoever knows this)" is supplied: the Sanskrit has only अप पुनर्मृत्युं जयति, and 3.3.2 gives the same
  words with य एवं वेद.
- **3.2.11:** Shankara takes "this person" as one who knows and is set free, whose breaths do not depart but become
  one with the highest self. The text itself says only "this person". The swelling is the body's.
- **3.2.12:** The last three clauses are those of 3.1.9, with "name" for "mind".
- **3.2.13:** कर्मन् is "deed" here, since good and evil are said of it. पुण्य and पाप are "good" and "evil". आत्मा,
  "the self", goes into space; Shankara takes it as the space in the heart, and all the parts as the deities that
  govern them. सजने, literally where there are people, is "among a crowd". "(to settle)" follows Shankara
  (निर्णेतुम्).
- **3.3.1:** तम् and स, "him" and "he", are the gandharva who speaks through the daughter. चरक is "wandering student".
  अभवन् is kept as "came to be", because 3.3.2 answers with the same verb. The witness has the name as Patanchala
  (पतञ्चल), here and in 3.7.1.
- **3.3.2:** "That one" is the gandharva. देवरथ, "the god's chariot", is the sun's, and the measure is the distance it
  covers in a day; so Shankara. He places the narrow space between the two halves of the shell of the world. वायु is
  written Vayu throughout, because he acts as a person; the word is also "air". व्यष्टि and समष्टि are "the single
  things" and "the whole together". द्विस्तावत् is "twice as wide": Shankara explains it as double in extent.
- **3.4.1:** साक्षादपरोक्षात् is "directly present, not out of sight". The question and the answers use the same word,
  सर्वान्तर, "inside everything".
- **3.4.2:** The verbs पश्येः, शृणुयाः, मन्वीथाः and विजानीयाः are optatives, taken as "you cannot"; they could also
  be heard as "do not try to". आर्त, "wretched", is said of everything other than the self.
- **3.5.1:** निर्विद्य is taken with Shankara as "having come to the end of", that is, having done it completely; it
  can also mean "having grown weary of". बाल्य is "childlikeness", as in Subala 13.1; Shankara derives it from बल,
  strength, and means the strength of knowledge. "(way of living)" follows Shankara's चरण. "Brahmin" at the end is one
  who has reached this, not a class by birth.
- **3.6.1:** ओत and प्रोत are "woven, warp and weft", as in Subala 10.1. अनतिप्रश्न्या is said of a deity about whom
  one must not ask too far; the same verb gives "ask too far". "may fall off" is मा व्यपप्तत्, a warning.
- **3.7.1:** "him" and "he", who asks and teaches, are the gandharva who speaks through the wife. याज्ञिक is "student
  of the sacrifice", one versed in it. ब्रह्मगवीः is "the cows of Brahman", the cows set aside for the one foremost in
  Brahman (3.1.2). अन्तरः यमयति is "controls from inside", the phrase behind अन्तर्यामिन्, "the inner controller".
  Gautama is Uddalaka's family name.
- **3.7.2:** Shankara compares beads that slip off when the thread is gone. एवमेवैतत्, "That is just so", returns in
  3.9.20 to 3.9.23 and in 4.3.2 to 4.3.5, 4.3.15 and 4.3.16.
- **3.7.3:** The relative clauses (यः ... यम् ... यस्य) are given as short sentences, the same way in 3.7.3 to 3.7.23;
  "it" is the self. पृथिव्या अन्तरः is "inside the earth", as Shankara explains it; the words could also mean "other
  than the earth". Subala 7.1 has a like list.
- **3.7.11:** चन्द्रतारक, "moon and stars", is one word and singular in the Sanskrit.
- **3.7.14:** तेजस् is "brilliance" here, since it stands against the darkness of 3.7.13. अधिदैवतम् and अधिभूतम् are
  "with regard to the gods" and "with regard to beings".
- **3.7.15:** अध्यात्मम् is "with regard to the self". The frame is changed in one clause, because "all beings do not
  know it" could mean that some do.
- **3.7.21:** The print has तिष्टन्, a slip for तिष्ठन्, the word of every other passage in the list; the text is
  corrected.
- **3.7.23:** The four pairs are given again in 3.8.11, there of the imperishable. आर्त is "wretched", as in 3.4.2 and
  3.5.1.
- **3.8.1:** Vachaknavi is Gargi. ब्रह्मोद्य is "a debate on Brahman". "(they said)" is supplied; the permission is
  the Brahmins'.
- **3.8.2:** बाणवन्तौ, "pointed arrows": Shankara explains बाण as the piece of bamboo fixed to the tip. उग्रपुत्र is
  "a warrior's son", one of a line of heroes. The print has उपादस्थाम्, the commentary उपोदस्थाम्; which means "I have
  stood up close"; the text is corrected.
- **3.8.3:** द्यावापृथिवी is "sky and earth". 3.8.6 repeats the question word for word.
- **3.8.4:** The answer repeats the words of the question (3.8.3).
- **3.8.6:** The same words as 3.8.3.
- **3.8.7:** The words of 3.8.4 with एव, "itself"; the new question follows at once.
- **3.8.8:** The words shared with Subala 3.2 (from अनन्तरमबाह्यम् to the end, and अस्थूलम्, अनणु, अह्रस्वम्,
  अदीर्घम्, अलोहितम्, अचक्षुष्कम्, अश्रोत्रम्, अवाक्, अमनः, अतेजस्कम्, अप्राणम् and अमुखम्) keep the English stored
  there; "without brightness" stands for तेजस् for that reason. "not oily" is अस्नेहम् here, अस्निग्धम् there.
- **3.8.9:** निमेष is "blink of an eye"; मुहूर्त, a thirtieth of a day and night, keeps its name, as in Atmabodha
  2.31. अन्वायत्त is "attached to", as in the Chandogya; Shankara explains that the gods and the ancestors get their
  living this way. "(offering)" follows his दर्वीहोम.
- **3.8.10:** अन्तवत्, literally "having an end", is "comes to an end". कृपण is "pitiable", as in Mandukya Karika 3.1
  and 4.94, and is kept apart from आर्त, "wretched". "Brahmin" is said here of one who knows.
- **3.8.11:** The same thought as 3.7.23. There the words are masculine ("no one"), here neuter ("nothing").
- **3.8.12:** मुच्येध्वम् is "get free": to come away from him with no more than a bow. The second sentence is that of
  3.8.1.
- **3.9.1:** निविद् keeps its name: a short formula, set in the recitation to the All-Gods, that gives the number of
  the gods, as Shankara explains. ओम् is a word of assent here, "Yes"; it is Shakalya who says it. एव gives "just" how
  many.
- **3.9.2:** महिमानः is a plural, "greatnesses"; "(the forms of)" carries it into English.
- **3.9.3:** The name is explained by its sound. Shankara derives वसु from the verb वस्, "dwell": they give all this a
  place to dwell and dwell in it.
- **3.9.4:** The name is explained from रुद्, "weep"; Chandogya 3.16.3 does the same. Shankara takes the ten breaths
  as the senses and the organs of action, and "the self" as the mind. "(people)" are the family, as he says.
- **3.9.5:** The name is explained from आददानाः, "taking"; Shankara says they take away the lives of living beings and
  the fruit of their deeds.
- **3.9.6:** Shankara: the animals are called the sacrifice because they are the means of it.
- **3.9.8:** "The one that blows here" is air (the wind).
- **3.9.9:** The answer plays on sound: अध्यार्ध्नोत्, "grew further", explains अध्यर्ध, "one and a half". त्यत् is
  "That", a word for what is out of sight.
- **3.9.10:** The same frame returns in 3.9.11 to 3.9.17. आयतन is "dwelling". लोक is kept as "world"; Shankara takes
  it as that by which one sees. सर्वस्यात्मनः is "of the whole self", the body with its organs, as he explains; it
  could also be "of every self". The vocative याज्ञवल्क्य is joined to Shakalya's sentence, as in the commentary,
  although the print sets a danda before it in all eight passages. By "the deathless" he understands the essence of
  food.
- **3.9.11:** Shankara takes desire here as sexual desire, which he says women kindle.
- **3.9.13:** श्रौत्रः प्रातिश्रुत्कः is "in hearing and in the echo": the person who belongs to hearing and to the
  sound that answers.
- **3.9.15:** असु is "the breath of life", to keep it apart from प्राण, "breath". The print has याज्ञवल्क्यस्य once,
  where every other passage of the set has the address याज्ञवल्क्य; the text is corrected to the address.
- **3.9.17:** पुत्रमय is "made of a son", in the form of a son. Shankara takes Prajapati here as the father.
- **3.9.18:** अङ्गारावक्षयण, literally that in which coals burn away, is "tongs for burning coals", after Shankara:
  they let him take the heat, and he does not notice that he is being burned.
- **3.9.19:** The sentence runs on into 3.9.20. किं ब्रह्म विद्वान् is "what Brahman do you know"; it could also be
  "is it because you know Brahman".
- **3.9.20:** The sentence begins in 3.9.19. किंदेवतोऽसि, literally "having what deity are you", is "what deity is
  yours". प्रतिष्ठित is "founded", answering प्रतिष्ठा, "foundation". Shakalya asks, Yajnavalkya answers; "That is
  just so" is Shakalya's.
- **3.9.21:** दक्षिणा is "the gift to the priests"; the same word means "southern", and the passage uses both.
- **3.9.22:** "(a son)" and "(of his father)" follow Shankara. The print has हदय once, a slip for हृदय, "heart"; the
  text is corrected.
- **3.9.23:** दीक्षा is "consecration", the rite that prepares a person for the sacrifice.
- **3.9.24:** ध्रुवा, "the fixed" direction, is the upward one, Shankara says: it stays the same for all who live
  around Mount Meru. The question is answered in 3.9.25.
- **3.9.25:** अहल्लिक is a word of scorn whose sense is not known; Shankara says only that he calls him by another
  name, so it is left as it stands. "(heart)" and "(body)" follow him: the heart is founded in the body.
- **3.9.26:** The words on the self return in 4.2.4, 4.4.22 and 4.5.15. औपनिषद is "of the hidden teachings", known
  only from the Upanishads. निरुह्य and प्रत्युह्य are "led apart" and "led back together"; Shankara explains the
  first of the eightfold division and the second of the gathering into the heart. The print has विवक्ष्यति, "he will
  tell"; the commentary has विवक्ष्यसि, "you will tell", which the sentence needs; the text is corrected.
- **3.9.27:** The foot of the last word did not print; दधृषुः, the word of 3.1.2 and of the commentary, "did not
  dare", is stored.
- **3.9.28:** Seven verses. शकर and किनाट are taken with Shankara as the layers of the wood and the inner bark next to
  it. रेतस् and धाना, both "seed" in English, are kept apart as "seed" and "grain"; the इव beside धानारुह has no sense
  of its own, he says. In verse 7 he hears जात एव as an objection (one is simply born already) and न जायते as the
  reply (no, the dead are born again: from whom?); the line keeps to the plain order of the words. रातिः is read for
  the genitive रातेः, as he does and as Maha 2.9 has it, and the words shared with that verse keep its stored English.
  In verse 2 "(the blood)" follows him. In verse 5 अञ्जसा is "plainly" (he has साक्षात्), as in Muktika 1.1.8; in
  4.4.15, of seeing, it is "directly".

### Adhyaya 4: notes on single lines

- **4.1.1:** अण्वन्तान् is literally "things with subtle ends"; "(questions with)" is supplied, since a debate
  follows. आसांचक्रे says only that he sat; "(to receive visitors)" is supplied for sense.
- **4.1.2:** The frame of this passage returns word for word in 4.1.3 to 4.1.7. एकपाद् is "has only one foot":
  Shankara counts four feet of this Brahman, the organ, its dwelling, its foundation and the name under which it is
  meditated on, so that three are missing. प्रज्ञा is "knowing" and प्रज्ञायते, from the same root, "is known";
  प्रज्ञता is "knowingness", one of the abstract nouns of 4.1.2 to 4.1.7. इष्टम्, हुतम्, आशितम्, पायितम् are
  sacrifice, offering, and gifts of food and drink, as Shankara explains them. "(cows)" and "like an elephant"
  (हस्त्यृषभम्) follow Shankara. अभिक्षरन्ति is "flow toward"; Shankara: with gifts and tribute. The library's
  Chandogya uses "quarter" for पाद; "foot" is kept here because the text says that it stands on one alone.
- **4.1.3:** The frame is that of 4.1.2. प्राणस्य कामाय is "out of desire for breath", that is, for the sake of
  staying alive.
- **4.1.4:** The frame is that of 4.1.2. सत्यता, the abstract of सत्य, is given as "truth" too.
- **4.1.5:** The frame is that of 4.1.2. Hearing is called endless by way of the directions, which the text makes one
  with it.
- **4.1.6:** The frame is that of 4.1.2. "A man" is supplied from the sense of स्त्रियमभिहार्यते, "is drawn to a
  woman". प्रतिरूपः is "like him".
- **4.1.7:** The frame is that of 4.1.2. स्थिति and its abstract स्थितता are both "steadiness".
- **4.2.1:** कूर्च is a seat, properly one of grass. समाहितात्मा is "your self is well provided with", in keeping with
  समाददीत in the comparison; Shankara: joined to them completely. "Released from here" is release from this body, as
  Shankara says.
- **4.2.2:** The words from "they call him Indra" to "love what is hidden" are those of Aitareya 1.3.14, given in the
  same English. "(the kindler)" explains the name इन्ध, from the root for kindling; Shankara takes it as one who has
  the quality of shining. प्रत्यक्ष is "what is open", what stands before the eyes.
- **4.2.3:** "His wife" is the wife of Indra (4.2.2). संस्ताव, "the place where the two sing praise together", follows
  Shankara: the place where they meet and praise each other. "(the food)" is supplied from him. प्रविविक्त is "finer".
  Shankara takes "this one" as the self of dream and शारीर आत्मा, "self of the body", as the self of waking.
- **4.2.4:** "This self is not this, not this" to "it is not harmed" is a fixed line (3.9.26, 4.4.22, 4.5.15). अभय is
  "fearlessness". "The Videhas" are the people of Janaka's kingdom, whom he offers together with himself, as in
  4.4.23.
- **4.3.1:** The print has न वदिष्ये, "I will not speak", and Shankara explains it so. "(once)" and the past tenses
  follow him: the boon belongs to an earlier talk. अग्निहोत्रे is "about the Agnihotra", also with him: he says that
  Yajnavalkya was pleased with what Janaka knew of it (अग्निहोत्रविषयं विज्ञानम्). कामप्रश्न is a question of one's
  own wish. The king is first because Yajnavalkya had meant to stay silent.
- **4.3.2:** किंज्योतिः is "having what as light". The answer keeps the same words in 4.3.3 to 4.3.6, with only the
  light changed.
- **4.3.3:** The answer is worded as in 4.3.2.
- **4.3.4:** The answer is worded as in 4.3.2.
- **4.3.5:** The answer is worded as in 4.3.2. शान्त, said of fire here and of speech in 4.3.6, is "gone out" and
  "fallen silent". वाच् is "speech" throughout: here it is the sound of a voice in the dark.
- **4.3.6:** The answer is worded as in 4.3.2.
- **4.3.7:** From here to 4.3.38 पुरुष, "person", is a name of the self, and so it is "it". समानः is "the same".
  मृत्यो रूपाणि, "the forms of death", stands beside "this world" as what is passed beyond.
- **4.3.8:** पाप्मानः is "evils". Shankara, looking back on this passage at 4.3.21, takes the word as right and wrong
  deeds alike.
- **4.3.9:** संध्य is what lies at the joining of two things. आक्रम is "foothold", what one steps on, as in 4.4.3;
  Shankara takes it as the knowledge, work and former knowing with which one goes to the other world. आनन्दाः, the
  plural of "bliss", is "blisses"; Shankara takes the two as the pains and pleasures that come of works. "It" in
  "strikes it down" and "builds it up" is the measure of the world, or the body: the Sanskrit has no object. स्वयं
  ज्योतिः is "itself the light", also in 4.3.14.
- **4.3.10:** "There" is in dream. रथयोगाः are what is yoked to chariots, the horses, as Shankara says. कर्तृ is
  "maker" here and in 4.4.13.
- **4.3.11:** स्वप्न is "dream", the word of this section; it can also mean sleep. शुक्र is "the bright": in his gloss
  on 4.3.14 Shankara takes it as the powers of the senses, which the self takes along and brings back. हंस is "swan",
  as in Shvetashvatara 6.15.
- **4.3.12:** The "lower nest" is the body. यत्र कामम् is "where it desires".
- **4.3.13:** जक्षत् is "laughing", as Shankara reads it and as in Chandogya 8.12.3; it could also be "eating". "As
  if" is इव, which Shankara joins with each of the three.
- **4.3.14:** The first line closes the verses begun in 4.3.11. आयतम् is "suddenly", and "(a part of the body)" and
  "(body)" are supplied, all from Shankara, who takes यम् as the place of a sense and अस्मै as the body: waked with a
  start, the self may miss the place of a sense, and blindness or deafness follows, which is hard to heal. "(That is
  not so:)" is also supplied from his reading, since the next words answer the view just told.
- **4.3.15:** संप्रसाद, "serenity", is the calm of deep sleep, the state of 4.3.19. दृष्ट्वैव is "having only seen":
  it has not done them. प्रतिन्यायं प्रतियोनि is "the way it went, to the place it came from". अनन्वागतः, "does not
  follow it", returns in 4.3.22. The same words return in 4.3.16.
- **4.3.16:** The words are those of 4.3.15, with dream and waking in place of serenity and dream. The print has
  वुद्धान्तायैव with व for ब; it is kept, since ब and व are a matter of spelling here, and is read as बुद्धान्तायैव
  (4.3.17, 4.3.18, 4.3.34).
- **4.3.17:** The words are those of 4.3.15, and return in 4.3.34.
- **4.3.18:** अनुसंचरति is "moves along", as in 4.3.7. पूर्वं चापरं च, literally "the first and the other", is "the
  near one and the far one".
- **4.3.19:** सुपर्ण, "fine-winged", is a great bird of prey, here "an eagle". अन्त is "state", as in "dream state".
  The closing words are shared with Mandukya 5 and Subala 4.4 and given in the same English.
- **4.3.20:** The channels are named as in 4.2.3. हरित is "green", where Chandogya 8.6.1 has पीत, "yellow". जिनन्ति is
  "overpower" and विच्छाययति "chase", both as Shankara explains them. मन्यते is "imagines" of the fear and "thinks" of
  the last thought. अहमेवेदं सर्वोऽस्मि is "I alone am all this"; the word सर्वः agrees with "I".
- **4.3.21:** अतिच्छन्दाः is "beyond desire"; Shankara notes that छन्द here is a word for desire. शोकान्तरम् is "free
  of sorrow", literally set apart from sorrow. आप्तकाम and आत्मकाम are given with the words of Subala 13.1; they
  return with अकाम in 4.4.6. "A man" is supplied from प्रियया स्त्रिया, "by a beloved woman".
- **4.3.22:** "Here" is in deep sleep. अनन्वागतम् is neuter and goes with the "form" of 4.3.21, as Shankara's opening
  words on this passage show. भ्रूणहन् is "a killer of an unborn child", as in Kaushitaki 3.1. Chandala and Paulkasa
  are names of groups held lowest by birth; श्रमण is a wandering renouncer, तापस one who lives by disciplines.
- **4.3.23:** "There" is in deep sleep. यद्वै तन्न पश्यति is literally "as to its not seeing there". विपरिलोप is
  "cutting off", a breaking off that would leave a gap. The words from "but there is no second thing" are a fixed
  line. 4.3.24 to 4.3.30 repeat this passage with other verbs.
- **4.3.24:** The words are those of 4.3.23, with the verb changed.
- **4.3.25:** The words are those of 4.3.23, with the verb changed.
- **4.3.26:** The words are those of 4.3.23, with the verb changed. English needs "of" with the last verb; the
  Sanskrit has a plain object.
- **4.3.27:** The words are those of 4.3.23, with the verb changed.
- **4.3.28:** The words are those of 4.3.23, with the verb changed. English needs "of" with the last verb; the
  Sanskrit has a plain object.
- **4.3.29:** The words are those of 4.3.23, with the verb changed.
- **4.3.30:** The words are those of 4.3.23, with the verb changed.
- **4.3.31:** अन्यदिव is "another, as it were": something else that only seems to be. The Sanskrit doubles the word,
  अन्योऽन्यत्, "one, another". The eight verbs are those of 4.3.23 to 4.3.30.
- **4.3.32:** "(Like)" is supplied: सलिलः is simply "water", as in Subala 4.4. Shankara takes ब्रह्मलोक as the world
  that is Brahman itself. गति is "goal" and संपद् "fulfillment", as in Chandogya 5.1.4.
- **4.3.33:** The scale is that of Taittiriya 2.8, with fewer steps. कर्मन् is "deeds", for Shankara rites such as the
  Agnihotra. "The gods by birth" are आजानदेवाः, gods from their very beginning, as he explains. अवृजिन is "without
  crookedness"; Shankara: free of evil. In the scale he takes "the world of Brahman" as that of Hiranyagarbha, but at
  the end as the highest bliss itself. सर्वेभ्यो मान्तेभ्य उदरौत्सीत् is "he has shut me in from every end", with
  Shankara, who takes the ends as the settled answers: the king keeps asking for more under the one boon.
- **4.3.34:** The words are those of 4.3.17, with the two states changed about.
- **4.3.35:** उत्सर्जत् and उत्सर्जन् are one word, "letting out (a sound)": "creaking" of the cart and "groaning" of
  the self, as Shankara explains them. अन्वारूढ is "mounted", as a cart is by its driver. ऊर्ध्वोच्छ्वासी is the
  gasping of one who is dying.
- **4.3.36:** "(body)" is supplied. बन्धन, "what binds", is the "stalk", as Shankara explains it. The words "runs back
  again" to "came from" are those of 4.3.15. "To breath itself" is to life in another body.
- **4.3.37:** उग्राः, "fierce ones", are "the guards"; Shankara takes them as a group by birth, or as men of harsh
  work. प्रत्येनसः, "the officers set over crimes", follows him: those who punish thieves and the like. He takes सूताः
  too as a group by birth; the word also means "charioteers".
- **4.3.38:** The attendants are those of 4.3.37, and the closing words those of 4.3.35.
- **4.4.1:** तेजोमात्राः is "measures of brilliance": Shankara takes them as sight and the other organs, which light
  up form and the rest. He takes "this person in the eye" as the share of the sun that helps the eye and leaves it at
  death.
- **4.4.2:** "They say" is what those standing by the dying say. सविज्ञानमेवान्ववक्रामति is "it goes on to just what
  has understanding"; the object is not named; Shankara supplies "the place it is to go to" (गन्तव्यम्). समन्वारभेते
  is "take hold from behind", that is, go along with it. विद्या is "knowledge", कर्मन् "work", पूर्वप्रज्ञा "former
  knowing", what remains of earlier experience.
- **4.4.3:** तृणजलायुका is a "grass leech"; Shankara gives the word तृणजलूका. "Sends it into unconsciousness" is
  अविद्यां गमयित्वा, literally "into ignorance", which he explains as making the body without consciousness. आक्रम is
  "foothold", as in 4.3.9: the next blade of grass, the next body.
- **4.4.4:** पेशस्कारी and पेशस् are "goldsmith" and "gold", as Shankara explains them. ब्राह्म is taken as "of
  Brahma", the god, since it stands in a list after Prajapati.
- **4.4.5:** Shankara takes "this" as what is seen and "that" as what is inferred. धर्म is "dharma". साधु and पुण्य
  are both "good" here, and कर्मन् is "deed", as in 3.2.13, which has the same sentence. क्रतु is "resolve", which
  Shankara explains as a settled decision that action follows. अथो खल्वाहुः is "now others say", as in 4.3.14.
- **4.4.6:** लिङ्ग is kept as "linga", as in Adhyatma 2.9: the mark of a person, or the subtle body, which is here the
  mind. कर्मन् is "work": Shankara speaks of its fruit, which comes to an end in the other world. आप्तकाम and आत्मकाम
  are given with the words of Subala 13.1; there निष्काम is "without desire", the word needed here for अकाम.
- **4.4.7:** The verse is Katha 2.3.14, given in the same English; there अमृत is "immortal", while in the prose after
  it the word is "deathless", as elsewhere in this Upanishad.
- **4.4.8:** अणुः is "subtle". मां स्पृष्टः is "it has touched me"; Shankara: I have reached it. स्वर्ग लोक is "the
  world of heaven", which Shankara takes here as liberation.
- **4.4.9:** The colors are those of the channels in 4.3.20. ब्रह्मणा is "by Brahman"; Shankara: by a Brahmin who has
  become the highest self. तैजस is "made of brilliance"; it is also the name of the self in dream (Mandukya 4), which
  is not meant here.
- **4.4.10:** The verse is Isha 9, given in the same English. उपासते is "worship" there and so here, where this
  Upanishad has "meditate on" elsewhere. "Only" is part of that stored line; the Sanskrit has just उ.
- **4.4.11:** The words shared with Isha 3 are given in the same English. The print has अनन्दाः, "without bliss",
  where Isha has another name. अबुधः is "who are not awake", from the root for waking and understanding.
- **4.4.12:** "Thinking" gives the force of इति. कस्य कामाय is "out of desire for what", or "for whose sake": Shankara
  explains that nothing and no one other than the self is left to want for. अनुसंज्वरेत् is "burn with fever along
  with": to suffer because the body suffers.
- **4.4.13:** संदेह्ये is "heaped-up": Shankara explains it as the body, piled up of many troubles. गहने is "tangled",
  hard to pass, like a thicket. The Sanskrit says "by whom the self is found and awakened to". विश्व and सर्व are
  "all" and "everything".
- **4.4.14:** अवेदिः is "without knowledge", as Shankara explains the word: a person who has no knowing. "(I am)" is
  supplied; the singular beside "we" is in the Sanskrit. "The loss is great" is worded as in Kena 2.5, and the last
  sentence as in Shvetashvatara 3.10.
- **4.4.15:** The second half is shared with Katha 2.1.5 and given in the same English. ततः, "from that" or "after
  that", is covered by "no longer". Shankara reads विजुगुप्सते as wishing to guard oneself against it, and also allows
  "finds fault with no one".
- **4.4.16:** अर्वाक् is "below", on this side of it: Shankara says that time does not limit it. आयुस् is "life", its
  length.
- **4.4.17:** पञ्च पञ्चजनाः is "the five fivefold peoples". Shankara counts gandharvas, ancestors, gods, demons and
  rakshasas, or the four classes with the Nishadas as the fifth. The second line has no verb of its own: he reads it
  "I hold that very self to be Brahman, the deathless; knowing (it), I am deathless".
- **4.4.18:** The phrases are worded as in Kena 1.2, and so चक्षुस् and श्रोत्र are "eye" and "ear" here. निचिक्युः is
  "have made sure of", with Shankara. अग्र्यम् is "the first", what was there in the beginning.
- **4.4.19:** The words shared with Katha 2.1.10, Katha 2.1.11 and Atmabodha 1.5 are given in the same English.
- **4.4.20:** The print has अप्रमयम्, and Shankara explains it by अप्रमेयम्, "that cannot be measured". विरजः is "free
  of dust"; Shankara takes the dust as the stain of right and wrong deeds. पर आकाशात् is "beyond space".
- **4.4.21:** The verse is Annapurna 4.37, given in the same English. The इति at the end closes the verses begun in
  4.4.8.
- **4.4.22:** कर्मन् is "deed" here, as in Kaushitaki 3.9, which has nearly the same words; "causeway" is worded as in
  Chandogya 8.4.1. ईशान is "the Lord" and सर्वेश्वर "the lord of all". अनाशक is "fasting", literally not eating.
  प्रव्रजन्ति is "go forth", to leave home for good. येषां नोऽयमात्मायं लोकः is "we whose world is this self",
  literally "of whom this self is this world": Shankara takes the self as the world, the fruit, that they want. "This
  self is not this, not this" to "it is not harmed" is a fixed line (3.9.26, 4.2.4, 4.5.15). "(who knows this)" is
  supplied from Shankara, who explains न तरतः as "do not reach"; the same verb is "overcomes" in the next sentence and
  in 4.4.23.
- **4.4.23:** The words from "having become peaceful" to "in the self alone" are shared with Subala 9.16 and given in
  the same English. नित्य is "constant". पदवित् is one who knows the track, or foot, of a thing. पाप्मन् is "evil".
  "The Videhas" are Janaka's people, as in 4.2.4. दास्याय is "to serve", literally "for servitude".
- **4.4.24:** वसुदान is "the giver of wealth", and वसु "wealth".
- **4.4.25:** अमर is "undying" and अमृत "deathless", two words for one thing. अभय is "without fear". हि is carried by
  "indeed".
- **4.5.1:** The sentence runs on into 4.5.2. ब्रह्मवादिनी is "one who spoke of Brahman", as in Chandogya 2.24.1.
  स्त्रीप्रज्ञा is literally "having a woman's knowing"; the commentary explains it as a concern with the needs of the
  house. अन्यद्वृत्तम् is "another way of life", that of the wandering monk.
- **4.5.2:** The same words as 2.4.1, with प्रव्रजिष्यन् ("about to go forth", as a wandering monk) for उद्यास्यन्
  ("about to go up").
- **4.5.3:** As 2.4.2, but the question is स्यां न्वहं तेनामृताहो३ न, "would I be deathless by it, or not?"; the
  figure ३ marks the drawn-out vowel of आहो. The first न इति ends the question and the second is the answer.
- **4.5.4:** The same words as 2.4.3.
- **4.5.5:** भवती and भवति are a respectful form of address, "lady". अवृधत् is "you have made grow", after the
  commentary (वर्धितवती). "Already" carries सती and the commentary's पूर्वम्.
- **4.5.6:** As 2.4.5, with the animals and the Vedas added to the list, and with "when the self is seen" (आत्मनि
  दृष्टे) for "by the seeing of the self". ब्रह्म and क्षत्त्र are "the sacred power" and "the ruling power".
- **4.5.7:** As 2.4.6, with the Vedas added.
- **4.5.8:** The same words as 2.4.7. दुन्दुभ्याघात is "the striking of the drum", after Shankara's commentary
  (आहननम्); the compound can also mean the one who strikes it.
- **4.5.9:** The same words as 2.4.8. शङ्खध्म is "the one who blows the conch". The passage has no main clause; "it
  is" is supplied.
- **4.5.10:** The same words as 2.4.9. वीणावाद is "the one who plays the vina", to match the blower of the conch; it
  can also mean the playing.
- **4.5.11:** As 2.4.10, with the list carried further. इष्ट is "what is sacrificed" and हुत "what is offered" (in the
  fire). The words shared with Subala 2.2 have its stored English ("this is what has been breathed out by this great
  being"), and अथर्वाङ्गिरसः, इतिहास and पुराण have that of Chandogya 3.4.1. विद्या is "the branches of knowledge" in
  this list. एधस् is "wood" (fuel).
- **4.5.12:** The same words as 2.4.11. एकायन is "the one meeting place", literally "the one going, the one way" ("the
  one path" in Chandogya 7.1.2, where it names a science). विद्यानाम्, कर्मणाम् and आनन्दानाम् are plural: all kinds
  of knowledge, all deeds, all kinds of bliss. कर्मन् is "deed", the work of the hands.
- **4.5.13:** घन is "a solid mass" all three times. प्रज्ञानघन is "a solid mass of knowing" where 2.4.12 has
  विज्ञानघन, "of understanding". The last two sentences are those of 2.4.12: भूतेभ्यः "elements", संज्ञा "awareness"
  (of one thing as other than another, as the commentary explains).
- **4.5.14:** मोहान्तम् is "the midst of bewilderment", after the commentary (मोहमध्यम्). इमम् is masculine and means
  the self. अनुच्छित्तिधर्मा is "by nature not to be cut off".
- **4.5.15:** As 2.4.14, with taste and touch added and in another order. The sentence on the self is the library's
  fixed wording (3.9.26, 4.2.4, 4.4.22); the print here has अगृह्यो न गृह्यते without हि, "for", which the other
  places have, so "for" stands in parentheses. अनुशासन is "instruction".
- **4.6.1:** The same words as 2.6.1. वंश is "the line (of teachers)"; each name learned from the one after it, and
  "learned it" is supplied. The list runs across the passages, so Gautama's own teacher, Agniveshya, stands in the
  next one.
- **4.6.2:** The first words finish the sentence of 4.6.1, whose last name is Gautama, and the last name's own teacher
  stands in 4.6.3. This part of the list differs from 2.6.2.
- **4.6.3:** The same words as 2.6.3. The first words finish the sentence of 4.6.2, whose last name is Kaushikayani.
  मृत्यु प्राध्वंसन is kept as a name, Mrityu Pradhvamsana; it means "Death, son of Pradhvamsana"; पन्थाः is given by
  its stem, Pathin. स्वयंभु is "self-existent", as in Katha 2.1.1. The print has र्दैवात् where 2.6.3 has दैवात्, a
  slip of the press.

### Adhyaya 5: notes on single lines

- **5.1.1:** खम् is "space" here, the usual word of the library for आकाश; in 5.10.1 the same word is the "hole" of a
  wheel or a drum. खं पुराणम्, "the ancient space", is the space that is the highest self, as Shankara says; the son
  of Kauravyayani differs and means common space, वायुरम्, "where the air is". "Om" in the last sentences is supplied:
  वेदोऽयम्, "this is the Veda", points back to the syllable. The verse पूर्णमदः is also the peace chant of several
  Upanishads of the library, where it is named and not translated.
- **5.2.1:** ब्रवीतु नो भवान् is literally "let your honor speak to us". ओम् is the word of assent here, "yes", as
  Chandogya 1.1.8 explains it. The syllable द is the first of दाम्यत "restrain yourselves", दत्त "give" and दयध्वम्
  "be compassionate". The figure ३ marks a vowel drawn out in the question.
- **5.2.2:** See 5.2.1.
- **5.2.3:** The words from "the divine voice" on are the library's stored English for the excerpt of this passage in
  the Vedic selection, fitted to the sentence. In the Sanskrit "the divine voice" and "the thunder" stand side by
  side: the thunder is that voice.
- **5.3.1:** The three syllables are heard as three verbs: अभिहरन्ति "bring", ददति "give" and एति "goes".
- **5.4.1:** "Heart" and "enemy" are supplied from the commentary (हृदयं ब्रह्म, असौ शत्रुः), and so is "in the same
  way", its gloss of इन्नु (इत्थम्). असत् is "be no more", also with it (असद्भवेत्). यक्ष is "wondrous being", as in
  the Kena.
- **5.5.1:** सत्यं ब्रह्म is read as a sentence of its own, as the commentary reads it; the words could also be joined
  to what follows ("truth created Brahman"). सत्यभूयम् एव भवति is "it is truth that has the greater share", with the
  commentary (सत्यबाहुल्यम्); by its form the word can also mean "it comes to be truth itself".
- **5.5.2:** "Quite clear" is शुद्धम् एव: without rays, as the next sentence shows.
- **5.5.3:** प्रतिष्ठा, elsewhere "foundation", is "feet" here, since there are two of them and they are set beside
  the head and the arms. स्वर् counts as two syllables when it is said su-var. अहर् "day" is heard in हन्ति "destroys"
  and जहाति "leaves behind". उपनिषद् "hidden teaching" is a secret name here.
- **5.5.4:** Worded as 5.5.3. अहम् "I" stands where अहर् "day" stood.
- **5.6.1:** भाःसत्यः is taken as one word, "whose truth is light". ईशान is "the Lord" and अधिपति "overlord".
- **5.7.1:** The Sanskrit derives विद्युत् from the root दा with वि, "cut apart". In विद्यत्येनं पाप्मनः the
  commentary takes the one who knows as the one who cuts, पाप्मनः as the evils, and एनम् as the self they stand
  against.
- **5.8.1:** The four are ritual calls: svaha and vashat go with offerings to the gods, hanta with food given to
  people, svadha with offerings to the ancestors.
- **5.9.1:** The same words stand in Maitrayani 2.8, and the English is the library's English there.
- **5.10.1:** One letter is damaged in the print and has the shape of त्स; गच्छत्य is stored, so the word is अशोकम्
  "without sorrow", as the sense, the witness and the commentary (अशोकम् मानसेन दुःखेन विवर्जितम्) have it. The
  commentary explains लम्बर as a kind of musical instrument, and says that the traveler here is one who knows. अहिमम्
  is "without cold"; हिम is also "snow", and the commentary takes it as pain of the body.
- **5.11.1:** तप्यते is "suffers", literally "is heated", from the root of तपस् "discipline". The print gives the
  number ११ to this only passage of its brahmana.
- **5.12.1:** "A wave of" the hand follows the commentary (हस्तेन निवारयन्, "checking him with the hand"). Pratrida
  means that one who knows this is complete and can be neither helped nor harmed. वि and रम् are heard in विष्टानि
  "entered" and रमन्ते "delight"; together they make विरम्. एकधाभूयं भूत्वा is "having become one".
- **5.13.1:** उक्थ is the recited hymn of praise, kept as a name. वीर "hero" is a son, as the commentary and common
  use have it. सायुज्य is "union" and सलोकता "the same world", as in Chandogya 2.20.2.
- **5.13.2:** यजुस् is heard in युज्यन्ते "are joined". "For being the best" is श्रैष्ठ्याय, as in Kaushitaki 2.6,
  which has the same thought.
- **5.13.3:** सामन् is heard in सम्यञ्चि "come together". कल्पन्ते is "are made fit", with the commentary
  (समर्थ्यन्ते).
- **5.13.4:** क्षत्त्र is heard in क्षणितोः "from wounding" and त्रायते "protects". अत्रम् is explained in the
  commentary as what is not protected by any other; it also names another reading, क्षत्त्रमात्रम्, "the ruling power
  alone".
- **5.14.1:** The Gayatri has three feet of eight syllables. The names make eight when द्यौः is said di-yauh, as the
  count needs. पद is "foot", the foot of a verse and of a body.
- **5.14.2:** Worded as 5.14.1. त्रयी विद्या is "the threefold knowledge", the three Vedas.
- **5.14.3:** व्यान makes three syllables here, vi-ya-na. तुरीय is an old word for चतुर्थ "fourth". रजस् is "dust";
  the commentary takes it as the whole world, born of dust (रजोजातं समस्तं लोकम्). तपति "gives heat" is said of the
  sun as in Chandogya 1.3.1, and the same verb of the knower. The print joins एषतपति; two words are meant.
- **5.14.4:** ओगीयः stands for ओजीयः "mightier", as the commentary says. गय and त्रायते "protects" are heard in the
  name गायत्री. सावित्री is the verse to Savitar (Rigveda 3.62.10), taught to a student at the start of study;
  "teacher" and "student" are supplied from the sense and from the commentary on 5.14.5.
- **5.14.5:** The Savitri can be a verse in the Gayatri meter, of three feet of eight syllables, or one in the
  Anushtubh, of four. "Gifts" is supplied from the sense of प्रतिगृह्णाति and the commentary (प्रतिग्रह).
- **5.14.6:** "Of riches" and "only" are supplied from the sense. केनचन is "by anything", by any gift, as the
  commentary takes it; it could also be "by anyone".
- **5.14.7:** न हि पद्यसे is "you are not reached", as the commentary has it (पद्यसे ज्ञायसे, "you are reached, you
  are known"); पद्यसे and पद "foot" are one root. "So-and-so" is असौ in the second wish, where the name is spoken, as
  the commentary says; in the first it takes असौ as the enemy, evil. यस्मै is "against whom", also with it (तं प्रति).
  प्रापम् is taken as a wish; by its form it could also be "I have reached". उपस्थान is "worship", literally standing
  before.
- **5.14.8:** The commentary says that Budila became an elephant through the fault of accepting gifts, and that the
  evil meant is of that kind. "Janaka said" is supplied: the commentary gives the answer about the fire to him (शृणु
  तर्हि, "then listen"). "Pure, clean" is शुद्धः पूतः, as in Chandogya 5.10.10. सम्राट् is "Your Majesty".
- **5.15.1:** The four verses are Isha 15 to 18, and the English is the library's English there, so a few words differ
  from the terms of this text ("wind" for वायु, "sin" for एनस्).

### Adhyaya 6: notes on single lines

- **6.1.1:** The first sentence and the second share the words of Chandogya 5.1.1 and its stored English. बुभूषति is
  "wish to be".
- **6.1.2:** वसिष्ठ is the plain superlative "most excellent", as in Chandogya 5.1.2.
- **6.1.3:** प्रतिष्ठा "foundation" and प्रतितिष्ठति "stands firm" are one root, as in Chandogya 5.1.3. दुर्गे is
  ground that is hard to cross.
- **6.1.4:** संपद् "fulfillment", संपद्यते "is fulfilled" and अभिसंपन्नाः "come to fulfillment" are one root: the
  Vedas are gained by hearing them.
- **6.1.5:** आयतन is "dwelling", as in Chandogya 5.1.5. जनानाम् is "of people", set against स्वानाम् "of one's own".
- **6.1.6:** प्रजाति "begetting" and प्रजायते "increases", literally "is born onward", are one root.
- **6.1.7:** अहंश्रेयसे is literally "for (the claim) I am better". In Chandogya 5.1.7 the breaths go to Prajapati;
  ब्रह्म is neuter here, so "it".
- **6.1.8:** Fitted to the library's English for Chandogya 5.1.8, whose words this passage largely shares. विद्वांसः
  is "knowing", where the Chandogya has ध्यायन्तः "thinking". The print sets यथाकला as one word: यथा and अकला (or
  कला), "like the mute".
- **6.1.9:** Fitted to the library's English for Chandogya 5.1.9 and 5.1.10.
- **6.1.10:** Fitted to the library's English for Chandogya 5.1.10. The print has प्राणान्तः where the neighboring
  passages have प्राणन्तः "breathing"; the latter is meant.
- **6.1.11:** Fitted to the library's English for Chandogya 5.1.11, which has "like children" (बालाः) where this has
  मुग्धाः, "the simple", people without understanding.
- **6.1.12:** Fitted to the library's English for Chandogya 5.1.10 and 5.1.11, which have no such passage on seed.
- **6.1.13:** The likeness of the horse is worded as in Chandogya 5.1.12. बलि is "tribute", as in Kaushitaki 2.2.
- **6.1.14:** The exchange is worded as in Chandogya 5.1.13 and 5.1.14. अन "ana" is the root-name of breath, kept as
  in Chandogya 5.2.1; अनन्नम् "not food" plays on it. तस्यो मे is literally "of me, being such".
- **6.2.1:** The same story stands in Chandogya 5.3, and shared words are given alike. The figure ३ marks a vowel
  drawn out in calling. ओम् is "yes", as in 5.2.1.
- **6.2.2:** Here पुरुषवाचः stands with "rises up and speaks", so it is "having a person's voice"; in Chandogya 5.3.3
  पुरुषवचसः is "called a person". The commentary allows both. The verse is a Rig verse (10.88.15); its father and
  mother are the sky and the earth, as the commentary says. "Again" in "he said again" gives the एव of हैव.
- **6.2.3:** राजन्यबन्धु is a slighting word, as in Chandogya 5.3.5. सुमेधः is "wise one", said to the son. The son's
  first words are literally: "Such, it seems, did you before call us: taught."
- **6.2.4:** तात is a fond word for a son. अर्घ्य is the water of welcome for an honored guest. Gautama is the father,
  Uddalaka Aruni.
- **6.2.5:** Worded as in Chandogya 5.3.6.
- **6.2.7:** The print has परिदानस्य, "of giving away"; the commentary reads परिधानस्य, "of clothing", which suits the
  list and is translated. अभ्यवदान्यः is "ungenerous", with the commentary (कदर्यः, अदाता); the form is disputed, and
  it has also been taken as "too generous", a refusal of more wealth. तीर्थेन is "in the proper way", with the
  commentary (न्यायेन शास्त्रविहितेन). A Brahmin coming to a Kshatriya as a student does so by word only, without the
  usual service.
- **6.2.8:** The first sentence is very short in the Sanskrit; "did not" and "you know" follow the commentary, in
  which the king asks for the same forbearance that Gautama's grandfathers showed to his own.
- **6.2.9:** Worded as in Chandogya 5.4.1, 5.4.2 and 5.6.1.
- **6.2.10:** Worded as in Chandogya 5.5.1 and 5.5.2.
- **6.2.11:** Worded as in Chandogya 5.4.1 and 5.6.2.
- **6.2.12:** Worded as in Chandogya 5.7.1 and 5.7.2. पुरुष is "man" here, set against the woman of 6.2.13.
- **6.2.13:** Worded as in Chandogya 5.8.1 and 5.8.2, with "organ of generation" for उपस्थ, the fixed word of this
  text. The last sentence runs on into 6.2.14.
- **6.2.14:** The fire is the funeral fire, and nothing in it is a likeness any more. The print has अङ्गारा "embers"
  only once; the second is supplied from the commentary (अङ्गारा अङ्गाराः).
- **6.2.15:** Worded as in Chandogya 4.15.5 and 5.10.1 where the words are the same. श्रद्धां सत्यमुपासते is "with
  faith, meditate on truth", with the commentary, which says that they do not meditate on faith too (न पुनः श्रद्धां
  चोपासते); the bare words could also be "are devoted to faith and to truth". पराः परावतः follows the commentary:
  "exalted" (प्रकृष्टाः), "for many years" (संवत्सराननेकान्); literally परावतः speaks of far distances. "Made of mind"
  is मानसः; the commentary says, created by Brahman with the mind.
- **6.2.16:** Shared words as in Chandogya 5.10.3 to 5.10.6. "Priests" is from the commentary, which says that "swell,
  wane" is no formula: as the Soma cup is filled and emptied again and again, so are they. "That" which comes to an
  end is the work that brought them there. आप्यायस्व "swell" is given as in Kaushitaki 2.8.
- **6.3.1:** मन्थ "mash" is the stirred drink of ground herbs, as in Chandogya 5.2.4. The Upasad vow is living on
  milk, as the commentary says. Jatavedas is Agni. The second verse is addressed to a goddess who blocks the way and
  is asked to bring success instead.
- **6.3.2:** The remains (संस्रव) are what still drips from the ladle. The names are those of 6.1.1 to 6.1.6, each
  followed by its own breath, so that one offering joins a breath with the next name.
- **6.3.3:** Worded as 6.3.2. In the fifth line the print has संस्रवमनयति, a slip for संस्रवमवनयति. ब्रह्म and
  क्षत्त्र stand side by side here and are "the sacred power" and "the ruling power". विश्व is "everything" and सर्व
  "all".
- **6.3.4:** The mash is praised as breath and as the parts of the rite. "Cloud" is supplied: fire alight in what is
  wet is the lightning. निधनम् is "the end", also the name of the last part of a Saman. संवर्ग is "the gatherer", as
  in Chandogya 4.3.
- **6.3.5:** The words आमं स्यामं हि ते महि are obscure and the commentary only repeats them, without the break the
  print sets in them (आमंस्यामंहि). They are taken here as two old forms of मन् "think, know" with आ: "you know; we
  know, indeed, your greatness".
- **6.3.6:** The three feet of the Savitri (Rigveda 3.62.10), in the library's English as in the Savitri and the Surya
  Upanishads, are set between the three honey verses (Rigveda 1.90.6 to 1.90.8). वंश is the line of teachers, 6.5
  here. जघनेन is "behind", as in Chandogya 2.24.3: on the west side, as the commentary says (पश्चात्).
- **6.3.7:** "It" is the mash. The same praise stands in Chandogya 5.2.3, where it is told, and not poured, to a
  stump.
- **6.3.8:** Worded as 6.3.7.
- **6.3.9:** Worded as 6.3.7.
- **6.3.10:** Worded as 6.3.7. The print has जानकाय here and जानकिः in 6.3.11; the name is given as Janaki in both.
- **6.3.11:** Worded as 6.3.7.
- **6.3.12:** Worded as 6.3.7. In the last sentence the print has वान्तेवासिने, "or to a student", which would forbid
  telling a student. The negative of अपुत्राय is carried over to it, "neither a son nor a student", as the sense needs
  and as the witness's अनन्तेवासिने shows.
- **6.3.13:** चतुरौदुम्बरः is literally "(the rite) is fourfold in udumbara wood". The exact plants meant by अणु,
  प्रियंगु, खल्व and खलकुल are uncertain: "millet", "panic seed", "pulses" and "vetches" are the usual guesses.
- **6.4.1:** Set out like Chandogya 1.1.2, which begins the same way. The word रसः "essence" stands once in the
  Sanskrit and is understood each time.
- **6.4.2:** "It" is the seed. अध उपास्त is "attended on below"; the commentary explains it as sexual union, and the
  pressing stone (ग्रावन्, the stone that presses Soma) as the male organ. आत्मन एष is "from himself, this one"; "he"
  in the line stands for स and एष together. Its last letter is damaged in the print and was settled on the enlarged
  page; the witness has आत्मन एव, "from himself indeed", and the line fits both. अभ्यसृजत् is taken with the
  commentary (अभिसंसर्गं कृतवान्).
- **6.4.3:** चर्माधिषवणे is one word, broken at the line in the print. The commentary joins the two मुष्कौ, here the
  lips of the woman's organ, with the boards on which Soma is pressed, and understands the fire as lit in the middle;
  the construction is uncertain. अधोपहास is "union". सुकृत "good deeds" is the merit they bring. The Vajapeya is a
  great Soma sacrifice.
- **6.4.4:** "Only" and "or little" follow the commentary (जातिमात्रोपजीविनः; बहु वा अल्पं वा), which also joins the
  last sentence to 6.4.5. इन्द्रिय is "vigor".
- **6.4.5:** The sentence begins in 6.4.4. तेजस् is "brilliance", a quality. अग्निर्धिष्ण्या is taken as "the fires in
  their hearths", with the plural verb.
- **6.4.6:** "Oneself" is one's reflection, as the commentary says. The stained clothes are those of the monthly
  course, put off with the bath after three nights. The woman is the wife (पत्नी), and the invitation is to beget a
  child, both from the commentary.
- **6.4.7:** The Sanskrit says this plainly and it is given as it stands. अवक्रीणीयात् is "buy over"; the commentary
  speaks of ornaments. कामम् is "if he likes". इन्द्रियेण ते यशसा यश आददे could also be "with your vigor, with your
  glory".
- **6.4.8:** The counterpart of 6.4.7, with आदधामि "I place" for आददे "I take away".
- **6.4.9:** अर्थ is the male organ, as the commentary explains; the woman is his own wife (स्वभार्या) there. The
  first words of the verse are those of Kaushitaki 2.11, said there to a son; here they are said to the seed. कषाय is
  "essence", the drawn-out juice.
- **6.4.10:** गर्भं दधीत is "conceive", literally "hold an embryo". अभिप्राण्य and अपान्यात् are taken as breathing
  out (into her) and drawing the breath in, as in Chandogya 1.3.3; in 3.2.2 too one smells by the अपान. The words said
  agree: the breath is drawn in last with "I take", and let out last with "I place" (6.4.11). The commentary gives
  only the order.
- **6.4.11:** The reverse of 6.4.10.
- **6.4.12:** "So-and-so" is असौ, where the man's name is spoken. "My kindled (fire)" is the wife. In
  एवंविच्छ्रोत्रियस्य the word एवंविद् "who knows this" is taken with the learned man; the commentary leaves it open
  whether it goes with the one who is warned. परः is "enemy", with the commentary (शत्रुः).
- **6.4.13:** The print divides कंसेन पिबेत्, "should drink from a goblet", and the commentary has the same; the
  letters could also be divided कंसे न पिबेत्, "should not drink from a goblet". अहतवासाः is "in new, unwashed
  clothes"; the commentary joins it to the bath. वृषल and वृषली are contemptuous words for a man and a woman of low
  caste.
- **6.4.14:** शुक्ल "fair" is said of the color, as the commentary notes. "One" Veda is supplied from the series that
  follows. "The two" are husband and wife.
- **6.4.15:** कपिल and पिङ्गल are two shades of reddish brown; the second is often taken of the eyes.
- **6.4.16:** Worded as 6.4.14 and 6.4.15.
- **6.4.17:** पण्डिता is "learned", the same word as for the son in 6.4.18. The commentary narrows it to the affairs
  of the house; the text does not.
- **6.4.18:** विगीत is "famous", with the commentary (प्रख्यात). औक्षेण and आर्षभेण are "of a young bull" and "of a
  grown bull", whose meat the commentary names plainly.
- **6.4.19:** Anumati is the goddess of consent. Vishvavasu is a gandharva who was thought to have a claim on brides.
  प्रपूर्व्याम् is taken as "a young woman"; it is a rare word (the witness has प्रफर्व्याम्) and the commentary does
  not explain it. The end of the verse is very short; "unite" is supplied from the Rigveda form of the verse
  (10.85.22), which ends सं जायां पत्या सृज, "join the wife with her husband".
- **6.4.20:** Sa and ama together make the name Saman, as in Chandogya 1.6.1; by themselves they can be heard as "she"
  and "he".
- **6.4.21:** "In the direction of the hair" is from the head downward, as the commentary says. Tvashtri, the maker of
  forms, Dhatri, the one who sets in place, and Sinivali, the goddess of the new moon, are gods of birth. The verses
  are Rigveda 10.184.1 and 10.184.2.
- **6.4.22:** The verses go on from 6.4.21. "So-and-so" is असौ, where the wife's name is spoken, as the commentary
  says.
- **6.4.23:** वायु is "wind" here, since it moves the water of a pond. व्रज is a "pen" for cattle, here the womb.
  सावराम् is taken as the afterbirth that follows; the grammar of the line is hard. जरायु is "the membrane".
- **6.4.24:** पृषदाज्य is curds mixed with ghee, as the commentary says. The print has उपसन्द्याम्, an unknown form;
  it is taken as "line, succession", which the sense calls for.
- **6.4.25:** "His mouth" is from the commentary (स्वं मुखम्). अनन्तर्हितेन "with nothing laid between" is said of the
  gold with which the food is given.
- **6.4.26:** वेद is "Veda", also "knowledge"; it is kept as the name.
- **6.4.27:** The verse is Rigveda 1.164.49, spoken to the goddess Sarasvati. शशय is "never running dry", one of the
  senses given to a rare word.
- **6.4.28:** The verbs अजीजनत् and अकरत् are in the third person, "she has borne", "she has made"; they are turned to
  "you" with the rest of the verse. "Daughter of" Mitra and Varuna is the sense of मैत्रावरुणी. वीर "hero" is a son.
- **6.5.1:** These teachers are named by their mothers. The last name is the subject of 6.5.2.
- **6.5.2:** Begins with the last name of 6.5.1, and its own last name is the subject of 6.5.3. The son of Varkaruni
  stands twice, for two teachers of that name. आसुरिवासिन् is taken as "the student of Asuri", one who lived with him.
  The print has शाण्डली, given as printed.
- **6.5.3:** Begins with the last name of 6.5.2. वाच् "Speech" and Ambhini are named as teachers here, and आदित्य is
  "the sun". The white Yajus formulas are those of the school to which this Upanishad belongs.
- **6.5.4:** The son of Samjivi stands in 6.5.2; from him a second line goes back to Brahman. ब्रह्म स्वयंभु is
  neuter, so "Brahman".

Places marked as uncertain:

- 1.1.1: पाजस्य is uncertain (a part of the belly, or the place of the feet); chose "the place of its hooves" after
  Shankara, since the belly is already named. क्लोमन् is given as "lungs".
- 1.1.2: अनु with अश्वम् may be "after the horse" or "with regard to the horse"; chose "for the horse" after Shankara.
- 1.2.1: क is water or joy; chose water in the first place and joy in the second. Shankara allows either in the
  second.
- 1.2.2: तेजोरसः may be "heat, (his) essence" or "the essence of heat"; chose "the essence that is heat".
- 1.3.1: कानीयसाः, ज्यायसाः may be fewer and more, or younger and elder; chose number, after Shankara.
- 1.3.8: असक्त is a rare form; chose "joined us to itself" after Shankara.
- 1.3.24: the last sentence (वाचा च ह्येव) may be Brahmadatta's or the text's own; the line leaves it open. त्यस्य
  taken as Brahmadatta's own head, after Shankara.
- 1.3.28: आशास्ति is read as आशा अस्ति, "there is prospect", after Shankara; it could be read as a verb, "hope for".
- 1.4.3: अर्धबृगलमिव स्वः is obscure; chose "like one half of a split seed of oneself" after Shankara.
- 1.4.6: अथ इति is taken as pointing to a gesture, after Shankara; ब्रह्मणः as Brahma, the creator, where the grammar
  also allows Brahman.
- 1.4.8: रोत्स्यति and ईश्वरः follow Shankara.
- 1.4.11: न व्यभवत् is literally "did not spread out"; chose "was not strong enough" after Shankara. ब्रह्मन् is given
  as both "Brahman" and "the sacred power" in the first sentence.
- 1.5.3: एषा ह्यन्तमायत्तैषा हि न is very terse; the supplied "(itself reached)" follows Shankara.
- 1.5.17: सर्वꣳ सन्नयम् is read as सर्वं सन् अयम्, "this one, being all this", and अभुनजत् as a future sense, after
  Shankara.
- 2.1.3: सुतः प्रसुतो भवति has no named subject; Soma is supplied from Shankara's commentary.
- 2.1.8: प्रतिरूप is kept as "likeness, like" (Kaushitaki 4.10), though the commentary takes it as "in keeping with
  scripture".
- 2.1.13: आत्मनि could mean "in the body"; "in the self" is kept because आत्मन्विन् in the same passage plays on it.
- 2.1.17: तानि has no noun; "them" is left open (the commentary: the powers of understanding of speech and the rest).
  प्राण in the last list may be the sense of smell; kept as "breath".
- 2.1.19: अतिघ्नी is a rare word; "the (state) of bliss that utterly destroys (all pain)" follows the commentary.
- 2.2.1: आधान and प्रत्याधान are rendered from the image; body and head come from the commentary.
- 2.2.2: वर्तनी is taken as the eyelashes with the commentary; it may be the lid or rim.
- 2.3.6: न ह्येतस्मादिति नेत्यन्यत्परमस्ति: the construction is disputed; the commentary's is followed.
- 2.4.7 to 2.4.9 and 4.5.8 to 4.5.10: दुन्दुभ्याघात is taken as the act (commentary), शङ्खध्म and वीणावाद as the
  player.
- 2.4.12 and 4.5.13: तान्येवानुविनश्यति is "it perishes after them"; संज्ञा is "awareness", with the commentary's
  limit in the note.
- 2.4.13: अलं वा अर इदं विज्ञानाय may mean "this is enough to be understood" or "this (great being) is able to
  understand"; left open.
- 2.5.17: अपि कक्ष्यं वाम् is read with the commentary as a second, secret honey; it could be the same honey.
- 2.5.18: पुरः before स पक्षी is "first" with the commentary; it could be "the towns" again.
- 2.5.19: शता दश is "hundreds and ten" with the commentary; "ten hundreds" is also possible.
- 3.1.6: संपदः: "correspondences", with Shankara; the word can also mean "attainments".
- 3.1.8: अतिनेदन्ते: "roar to excess", with Shankara; it might be "overflow". अतीव of the ancestors' world is kept as
  "in excess".
- 3.2.2: "down-breath" stands as the overgrasper where the list expects smell; translated as printed, Shankara's
  reading in the note.
- 3.2.13: "the self" that goes into space: kept as "self"; Shankara takes it as the space in the heart.
- 3.4.2: the four optatives are taken as "you cannot"; "you should not try to" is possible.
- 3.5.1: निर्विद्य: "having come to the end of", with Shankara; "having grown weary of" is possible. बाल्य:
  "childlikeness" as stored in Subala 13.1, against Shankara's "strength". केन स्याद्येन स्यात् follows Shankara.
- 3.7.3 to 3.7.23: पृथिव्या अन्तरः and its like: "inside", with Shankara; "other than" is possible.
- 3.7.14: तेजस्: "brilliance", not "heat", because it is set against darkness.
- 3.8.9: "attached to the ladle (offering)" rests on Shankara.
- 3.9.10 to 3.9.17: सर्वस्यात्मनः: "of the whole self", with Shankara; "of every self" is possible. Who speaks each
  sentence is not marked in the Sanskrit.
- 3.9.18: अङ्गारावक्षयण: "tongs for burning coals", with Shankara.
- 3.9.19: किं ब्रह्म विद्वान्: "what Brahman do you know"; "is it because you know Brahman" is possible.
- 3.9.25: अहल्लिक is left untranslated.
- 3.9.26: निरुह्य and प्रत्युह्य follow Shankara in part.
- 3.9.28: verse 3 (शकर, किनाट), verse 5 (धानारुह इव) and verse 7 (जात एव न जायते, रातिः) are uncertain; the note gives
  each choice.
- 4.2.3: संस्ताव and what flows in the channels are uncertain; Shankara is followed (the place of joint praise; the
  food).
- 4.3.1: the print reads न वदिष्ये, "I will not speak"; a different division of the letters (समेनेन वदिष्ये, "I will
  speak with him") is known. The print and its commentary are followed.
- 4.3.9: आक्रम, and the object of विहत्य and निर्माय, which the Sanskrit does not name; "foothold" and "it" are
  chosen.
- 4.3.14: दुर्भिषज्यं हास्मै भवति: अस्मै is taken as the body, with Shankara; it could also be the person to whom the
  self does not come back. "(That is not so:)" is supplied, since the text does not mark where the other view ends.
- 4.3.22: अनन्वागतम् is neuter; "(This form)" is supplied from 4.3.21. भ्रूणहन् is given literally, as in Kaushitaki
  3.1.
- 4.3.32: सलिल एको द्रष्टा can be "in the water, one seer" or "water, one, the seer"; the second is chosen, with
  "(Like)" supplied.
- 4.3.33: उदरौत्सीत् with "from all ends" is doubtful: "shut in" (Shankara) or "driven out"; Shankara is followed.
- 4.4.2: सविज्ञानमेवान्ववक्रामति: what it goes on to is not named; that is kept open.
- 4.4.3 and 4.4.4: अविद्यां गमयित्वा can be "having sent it into ignorance" or "having dispelled ignorance"; Shankara
  is followed, who takes it as making the body unconscious.
- 4.4.6: "linga, the mind" keeps लिङ्ग untranslated, as the library's Adhyatma does.
- 4.4.13: संदेह्ये is a rare word; Shankara is followed (the piled-up body).
- 4.4.14: अवेदिः is a rare form; Shankara is followed ("without knowledge", a noun); "(I am)" is supplied.
- 4.4.17: पञ्च पञ्चजनाः is left as it stands, and the syntax of the second line is open; Shankara is followed.
- 5.4.1: जित इन्न्वसावसत् has no noun; "enemy" and "in the same way" follow the commentary.
- 5.5.1: सत्यं ब्रह्म is taken as "Truth is Brahman" with the commentary; "truth created Brahman" is also possible.
- 5.7.1: विद्यत्येनं पाप्मनः can take पाप्मनः as "evils" (chosen, with the commentary) or as "from evil": "it cuts
  that one off from evil".
- 5.13.4: अत्रम् is "that needs no protector", with the commentary.
- 5.14.7: न हि पद्यसे is "you are not reached", with the commentary; the bare verb could be "you do not walk" or "you
  do not fall".
- 6.2.7: परिदानस्य is printed; "clothing" follows the commentary's परिधानस्य.
- 6.2.8: the clause on the grandfathers has no verb; it is completed from the commentary.
- 6.2.15: पराः परावतः, "exalted, through long ages", follows the commentary; literally it speaks of far distances.
- 6.3.4: the short praises (प्रस्तब्धम्, एकसभम्, आर्द्रे संदीप्तम्) are not explained in the commentary; "cloud" is
  supplied.
- 6.3.5: आमं स्यामं हि ते महि is obscure and seems wrongly divided in the print; taken as two forms of मन्, "you know;
  we know your greatness".
- 6.3.12: वान्तेवासिने is printed without a negative; "nor a student" follows the sense and the witness.
- 6.3.13: the plants अणु, प्रियंगु, खल्व and खलकुल are uncertain.
- 6.4.3: the construction of चर्माधिषवणे समिद्धो मध्यतस्तौ मुष्कौ is uncertain; the commentary is followed.
- 6.4.7: कामम् is taken as "if he likes"; it could also be "by all means". The violence is in the Sanskrit and is not
  softened.
- 6.4.12: एवंविच्छ्रोत्रियस्य may be one compound (chosen) or two words, "one who knows this ... of a man learned in
  the Veda".
- 6.4.13: कंसेन पिबेत् "should drink from a goblet" as the print and its commentary divide it; the same letters give
  कंसे न पिबेत्, the opposite.
- 6.4.23: गर्भेण सावरां सह is hard to construe; "the afterbirth together with the embryo" is chosen.
- 6.4.24: उपसन्द्याम् is an unknown form, taken as "line"; अस्मिन् "in this" is taken of the son and could be of the
  house.
- 6.4.27: शशय, "never runs dry", is a rare word of uncertain sense.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Brihadaranyaka is a
   teaching on the self and Brahman, and it rests on the Upanishads' own belief about sacrifice, rebirth and
   worlds after death; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the adhyaya file, copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the
   row gives, unless the row says otherwise.
2. Format: `Brihadaranyaka 4.4.21: "नानुध्यायाद्बहूञ्छब्दान्वाचो विग्लापनं हि तदिति" (let (him) not dwell on many words, for that is a wearying of speech).`
3. Hard lines apply: a line supports the point and never labels a person. Much of this text is in the
   do-not-use list below, among it the classes ranked by birth (1.4.11 to 1.4.13, and 1.4.15), most passages on
   death and what follows it (4.3.35 to 4.4.14), and the sixth adhyaya's rites about union and begetting (6.4.1 to
   6.4.28). In 6.4.7 a man is told to buy, strike and overpower a wife who refuses him: that is violence and
   rape, it is never guidance, and affection and touch need the free consent of both, in marriage too.
4. Never hand a passage on death, rebirth or a world after death to someone who is grieving, ill or in crisis
   as if their pain did not matter, and never use "I am Brahman" (1.4.10) or "not this, not this" (2.3.6) to
   rank one person's knowing or worship over another's.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Power set against right: nothing stands above dharma, and the weaker has hopes against the stronger by it | **1.4.14** | धर्मात्परं नास्त्यथो अबलीयान्बलीयांसमाशंसते धर्मेण | It was still not strong enough. It created beyond (itself) a better form, dharma. This is the ruling power of the ruling power: dharma. So nothing is higher than dharma. And so a weaker one has hopes against a stronger one by dharma, as (one does) by a king. What dharma is, that is indeed truth. Quote these words only; the passage goes on to say that speaking truth and speaking dharma are the same thing |
| Everything rising from the self, as sparks from a fire | **2.1.20** | स यथोर्णनाभिस्तन्तुनोच्चरेद्यथाग्नेः क्षुद्रा विस्फुलिङ्गा व्युच्चरन्त्येवमेवास्मादात्मनः सर्वे प्राणाः सर्वे लोकाः सर्वे देवाः सर्वाणि भूतानि व्युच्चरन्ति | As a spider would rise up by its thread, as small sparks rise up on every side from a fire, just so from this self all breaths, all worlds, all gods, all beings rise up on every side. Its hidden teaching is: the truth of truth. Quote the first sentence only; "the truth of truth" is explained by the breaths in the words that follow |
| The teaching that will not name what it points to | **2.3.6** | आदेशो नेति नेति | The form of this person is like a cloth dyed with turmeric, like pale wool, like an indragopa (a red insect), like a flame of fire, like a white lotus, like a single flash of lightning. Whoever knows this, that person's splendor is indeed like a single flash of lightning. Now, then, the teaching: not this, not this. For there is no other (teaching) beyond this one: not this. Quote the teaching only; the forms before it, and the splendor promised to the one who knows, stay out of the quote |
| The self and all beings, each honey to the other | **2.5.14** | अयमात्मा सर्वेषां भूतानां मध्वस्यात्मनः सर्वाणि भूतानि मधु | This self is honey to all beings, and all beings are honey to this self. This person made of brilliance, made of the deathless, who is in this self, and this person made of brilliance, made of the deathless, who is this self: this very one is what this self is. This is the deathless, this is Brahman, this is all. Quote the first sentence only; the rest names this self as Brahman and as all |
| What cannot be described by size or color | **3.8.8** | तदक्षरं गार्गि ब्राह्मणा अभिवदन्त्यस्थूलमनण्वह्रस्वमदीर्घमलोहितमस्नेहमच्छायमतमो | He said: That, Gargi, is indeed the imperishable of which the Brahmins speak. It is not gross, not minute, not short, not long, not red, not oily, without shadow, not darkness, not air, not space, unattached, without taste, without smell, without sight, without hearing, without speech, without mind, without brightness, without breath, without mouth, without measure, with nothing inside, with nothing outside. It eats nothing at all; no one at all eats it. Quote the opening words only, to "not darkness"; Yajnavalkya says them to Gargi, and "the Brahmins speak" names the speakers of that time, never a rank for anyone now |
| When every outer light is gone, the self is the light | **4.3.6** | किंज्योतिरेवायं पुरुष इत्यात्मैवास्य ज्योतिर्भवतीत्यात्मनैवायं ज्योतिषास्ते पल्ययते कर्म कुरुते विपल्येतीति | (Janaka said:) When the sun has set, Yajnavalkya, and the moon has set, and the fire has gone out, and speech has fallen silent, what light does this person have? (Yajnavalkya said:) The self itself is this person's light. By the self itself as light this (person) sits, goes about, does work and comes back. Quote the question and the answer together, as they stand joined in the passage; they answer Janaka's question, and they are never a word to someone who has lost their sight |
| Too many words weary speech | **4.4.21** | नानुध्यायाद्बहूञ्छब्दान्वाचो विग्लापनं हि तदिति | Having understood that one alone, let the wise Brahmin bring about knowing. Let (him) not dwell on many words, for that is a wearying of speech. Quote the second sentence only; the first speaks of the wise Brahmin, and that is never a rank for anyone now |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| My mind was elsewhere, and I did not see or hear | **1.5.3** | मनसा ह्येव पश्यति मनसा शृणोति | Three he made for himself: mind, speech and breath, these he made for himself. (People say:) My mind was elsewhere, I did not see; my mind was elsewhere, I did not hear. For it is with the mind alone that one sees, with the mind that one hears. Quote only the last words, for oneself: "with the mind alone that one sees, with the mind that one hears". The words before them are what people say, and the passage goes on to name desire, doubt, faith, shame, thought and fear as mind |
| Running after each effect, when I could go to the source | **2.4.7** | न बाह्याञ्शब्दाञ्शक्नुयाद्ग्रहणाय दुन्दुभेस्तु ग्रहणेन दुन्दुभ्याघातस्य वा शब्दो गृहीतः | (It is) as with a drum that is being struck: no one could grasp the sounds outside it, but by the grasping of the drum, or of the striking of the drum, the sound is grasped. Quote these words only, for oneself; Yajnavalkya says them to Maitreyi about the self, which is not grasped by grasping its sounds |
| Tired, and folding my wings for rest | **4.3.19** | तद्यथास्मिन्नाकाशे श्येनो वा सुपर्णो वा विपरिपत्य श्रान्तः संहत्य पक्षौ संलयायैव ध्रियत | As a hawk or an eagle, having flown about in this space, grows tired, folds its wings and makes for its nest, just so this person runs to that state where, asleep, it wants no desire and sees no dream. Quote the hawk words only, for oneself; they are an image for deep sleep, never advice about sleep and never a word to someone who is ill or grieving |
| Telling a student or a child all that I know | **6.2.4** | यदहं किंच वेद सर्वमहं तत्तुभ्यमवोचं | (The father) said: You should know us, my son, to be such that whatever I know, I have told you all of it. But come, let us go there and live the student's life of chastity. Quote these words only, for oneself; the father says them to Shvetaketu before going himself to learn from the king |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped. Two leads that named a whole range were
narrowed to the passage they stand in: 1.3.2 to 1.3.5, where each passage pierces one sense and not the four
together, and 3.7.3 to 3.7.23, where each passage says the self controls one thing from inside and not mind,
speech and body together. The lead for 2.5.16 and 2.5.17 said the story behind the verse is a beheading; the
passages themselves speak of a horse's head set on Dadhyach Atharvana, and the caution lines say that instead.
The caution line for 6.3.12 also names its closing rule about a son or a student, which the lead did not.
Two passages listed here also give a line to Index A of the Vedic selection (`scriptures/vedic/README.md`): 1.3.28, the
prayer alone, and 5.2.3, its last sentence. The caution here is about the rest of each passage and about how it is
aimed; that index stays as it is, and so does its note on 4.4.5.

| Passages | Why |
|---|---|
| 1.1.1 | Never quote to someone distressed by the killing of animals: it describes, limb by limb, the horse of the sacrifice. Never guidance |
| 1.2.1 | Never quote to someone who is dying or in mourning: it says that Death covered everything in the beginning. Never guidance |
| 1.2.4 | Never quote to parents who have lost a newborn or fear for one: here the one who gives birth opens his mouth toward the child, to eat it, as 1.2.5 shows. Never guidance |
| 1.2.5 | Never quote to parents of a sick or lost child: the newborn is spared here only because eating it would leave less food. Never guidance |
| 1.2.6 | Never quote to someone who has lost a person or is caring for the dying: it describes a dead body swelling. Never guidance |
| 1.2.7 | Never quote to someone who is dying, in mourning or in fear of death: it promises that Death does not reach the one who knows. Never quote to someone distressed by the killing of animals. Never guidance |
| 1.3.2 | Never quote to or about someone who has difficulty in speaking: it says that speech was pierced with evil, and that the unfitting thing one speaks is that evil. Never guidance |
| 1.3.3 | Never quote to or about someone who has lost the sense of smell: it says that the breath in the nose was pierced with evil, and that the unfitting thing one smells is that evil. Never guidance |
| 1.3.4 | Never quote to or about someone who is blind or losing their sight: it says that sight was pierced with evil, and that the unfitting thing one sees is that evil. Never guidance |
| 1.3.5 | Never quote to or about someone who is deaf or losing their hearing: it says that hearing was pierced with evil, and that the unfitting thing one hears is that evil. Never guidance |
| 1.3.6 | Never quote to someone tormented by unwanted thoughts: it calls the unfitting thing the mind intends evil. Never guidance |
| 1.3.7 | Never quote to someone in a quarrel, or about an opponent who has suffered: it promises that a rival comes to nothing. Never guidance |
| 1.3.9 | Never quote to someone who is dying, gravely ill or in mourning: it promises that death is far from the one who knows. Never guidance |
| 1.3.10 | Never quote to or about people of any region, community or caste, or people who live far off: it tells the hearer to shun the people at the ends of the earth as places of evil. Never guidance |
| 1.3.11 to 1.3.15 | Never quote to someone who is dying or in mourning: it speaks of being carried beyond death. Never guidance |
| 1.3.16 | Never quote to someone who is dying or in mourning: it promises to carry the one who knows beyond death. Never guidance |
| 1.3.18 | Never quote to someone in a family quarrel, or to someone who cannot support their family: it says that one who opposes the knower is unable to support dependents. Never guidance |
| 1.3.19 | Never quote to someone with a paralyzed, wasted or lost limb: it says that a limb dries up when breath leaves it, and that is no medical cause. Never guidance |
| 1.3.24 | Never quote to anyone as a threat or a curse, or to someone with an injury of the head: it calls for a head to fall off. Never guidance |
| 1.3.25 | Never quote to someone who has lost their voice or who has difficulty in speaking: it asks for a fine tone in the one who serves. Never guidance |
| 1.3.26 | Never quote to someone in want of money as a means to it: it promises gold to the one who knows. Never guidance |
| 1.3.28 | Never quote the closing promises to someone who hopes to gain a wish by paying for a rite: they say the priest wins whatever he desires by singing. Never quote the lines on death to someone who is dying as a promise that they will not die. Never guidance |
| 1.4.1 | Never quote to someone in a contest or a quarrel, or about a person who has suffered burns: it promises that the knower burns up whoever wishes to be ahead. Never guidance |
| 1.4.2 | Never quote to someone who lives alone in fear, or who has been harmed by another person: it treats the fear as something a thought removes. Never guidance |
| 1.4.3 | Never quote to someone who is unmarried, widowed, divorced or childless, or to a woman as her measure: it calls a person alone a half without delight. It also speaks of sexual union. Never guidance |
| 1.4.4 | Never quote to anyone who has suffered abuse, above all within the family: it tells of a father who joins again and again with the one he begot, while she tries to hide. Never guidance |
| 1.4.6 | Never quote to a woman or a girl, or in any talk about someone's body: it compares the mouth and the hands with the womb and speaks of seed. Never guidance |
| 1.4.8 | Never quote to someone in mourning, to the parent of a sick or lost child, or to anyone afraid for a person they love: it says that what is dear will perish for one who holds anything but the self dear. Never guidance |
| 1.4.10 | Never quote to someone devoted to a chosen god, or about people of any faith: it says that one who worships a deity as other does not know and is like an animal to the gods. Never guidance |
| 1.4.11 | Never quote to or about people of any caste: it ranks the Brahmin and the Kshatriya, one above the other. Never quote it to rank harm: it warns against harming a Brahmin and names no one else. Never guidance |
| 1.4.12 | Never quote to or about people of any caste: it ranks the classes by the order in which they were created. Never guidance |
| 1.4.13 | Never quote to or about people of any caste, above all to someone called a Shudra: it places that class last. Never guidance |
| 1.4.15 | Never quote to or about people of any caste: it ranks the four classes and favors the Brahmin. Never quote to someone who is dying or in mourning: it says that a person who departs without knowing the self is not supported and that their good work wastes away. Never guidance |
| 1.4.16 | Never quote to someone who is childless: it names the wish for offspring as what is owed to the ancestors. Never guidance |
| 1.4.17 | Never quote to someone who is unmarried, widowed, childless or poor: it says that a person without wife, children and wealth thinks themselves not whole. Never guidance |
| 1.5.1 | Never quote to someone who is hungry or in want: it speaks of foods that do not run out. Never guidance |
| 1.5.2 | Never quote to someone who is dying or in mourning: it promises to conquer dying again by an offering. Never quote to a mother who cannot nurse her child, or as advice on feeding a newborn. It has a newborn lick ghee first: a newborn should be given nothing but milk unless a doctor says so. Never guidance |
| 1.5.12 | Never quote to someone in a marriage troubled by another person, or in a contest: it promises that the knower has no rival. Never guidance |
| 1.5.15 | Never quote to someone who has lost their money, home or livelihood: it makes light of the loss of everything as the loss of a rim. Never guidance |
| 1.5.16 | Never quote to someone who is childless, who has lost a son or who has daughters only: it says that this world is won by a son alone. Never guidance |
| 1.5.17 | Never quote to someone who is dying, or to a person who is childless, has lost a son or has daughters only: it tells what a dying father hands to a son and says that by a son alone he stands firm in this world. Never quote to a son or a daughter in mourning as a debt they owe. Never guidance |
| 1.5.18 | Never quote to someone who fears that their words or thoughts brought harm to another: it says that whatever one speaks with divine speech comes to be. Never guidance |
| 1.5.19 | Never quote to someone in mourning or in depression: it says that one with the divine mind does not grieve. Never guidance |
| 1.5.20 | Never quote to someone in mourning or in pain: it says that the grief of creatures stays with them alone and that evil does not reach the gods. Never guidance |
| 1.5.21 | Never quote to or about someone who is wasting away, dying or in mourning, or in a quarrel: it says that one who vies with the knower withers and dies. Never guidance |
| 1.5.23 | Never quote to someone with an illness of the breath, or to someone who is dying: it makes breathing a vow that keeps death away. Never guidance |
| 2.1.3 | Never quote to someone who is hungry or in want: it promises food that does not run out in return for a meditation. Never guidance |
| 2.1.4, 2.1.5, 2.1.7, 2.1.9, 2.1.13 | Never quote to someone who longs for a child, has lost one, or worries over a child: it promises gifts to one's offspring in return for a meditation. Never guidance |
| 2.1.6 | Never quote to someone in a quarrel, a lawsuit or a contest: it promises victory over rivals in return for a meditation. Never guidance |
| 2.1.8 | Never quote to someone who longs for a child, or whose child is adopted, disabled or simply different from the parent: it promises a child who is like the parent. Never guidance |
| 2.1.10, 2.1.12 | Never quote to someone who is seriously ill or to the bereaved: it promises a full span of life in return for a meditation, as if those who die early had failed in something. Never guidance |
| 2.1.11 | Never quote to someone who is lonely, widowed or left by a partner: it promises a companion who never goes away. Never guidance |
| 2.1.15 | Never quote to anyone as a rule about who may teach or learn by birth: it speaks of a Brahmin going to a Kshatriya as the reverse of the usual order. Never guidance |
| 2.1.19 | Never quote as an account of sleep or of the body: the seventy-two thousand channels from the heart are an old picture, not anatomy. Never guidance |
| 2.2.1 | Never quote to someone in a family quarrel: भ्रातृव्य, "rival", is also the word for a father's brother's son, and the line could be heard as being about relatives. Never guidance |
| 2.2.2 | Never quote to someone who is hungry or in want: it promises food that does not run out to one who knows this. Never guidance |
| 2.4.1, 4.5.2 | Never quote to someone whose husband, wife or parent has left or is leaving them: a man tells his wife that he is going away. Never guidance |
| 2.4.2, 4.5.3 | Never quote to someone who is dying or poor: it says that there is no hope of deathlessness through wealth, and without what follows it is only the loss of hope. Never guidance |
| 2.4.5, 4.5.6 | Never quote to someone whose marriage is in trouble, or who has lost a husband, a wife or a child: heard alone, it seems to say that no one is loved for their own sake. Never guidance |
| 2.4.6, 4.5.7 | Never quote to someone devoted to a chosen god, about people of any faith, or to someone who feels abandoned: it says that the gods, and all beings, abandon whoever knows them as apart from the self. Never guidance |
| 2.4.11, 4.5.12 | Never quote to a child or in mixed company without need: it names the organs of generation and excretion. Never guidance |
| 2.4.12, 2.4.13, 4.5.13 | Never quote to the bereaved or the dying: it says that after departing there is no awareness, words that troubled Maitreyi herself. Never guidance |
| 2.4.14 | Never quote to the bereaved who hope to see or speak with the dead again: it asks whom one would see or speak to, and with what. Never guidance |
| 2.5.16 | Never quote to a child or to someone who has met with violence: it speaks of the honey Dadhyach Atharvana told by the head of a horse, and of a terrible deed of the two Ashvins. Never guidance |
| 2.5.17 | Never quote to a child or to someone who has met with violence: it says the two Ashvins set the head of a horse on Dadhyach Atharvana and that he then told them the honey. Never guidance |
| 3.1.3 to 3.1.5, 3.1.7, 3.1.9, 3.1.10 | Never quote to someone hoping for a result from a rite, or paying for one, as if this were a promise: it is an old account of how a sacrifice was understood. Never guidance |
| 3.1.6 | Never quote to a grieving or dying person, or to someone paying for a rite, as a promise of heaven: it is an old account of how a sacrifice was understood. Never guidance |
| 3.1.8 | Never quote to a bereaved person, because of what it says of the world of the ancestors, or to someone hoping for a result from a rite: it is no promise. Never guidance |
| 3.2.10 | Never quote to a dying or bereaved person: death as an eater may wound, and the last words are no promise about a particular death. Never guidance |
| 3.2.11 | Never quote to a dying or bereaved person: it describes the dead body. Never guidance |
| 3.2.12 | Never quote to a bereaved person as if only a name were left of the one who died, or as a promise of a world. Never guidance |
| 3.2.13 | Never quote to a dying or bereaved person, or to someone ill or in misfortune: it describes the parts of the dead and could be heard as blame for their deeds. Never guidance |
| 3.3.1 | Never quote to someone with a mental illness, or to that person's family: the daughter is said to be seized by a spirit. Illness of the mind is not the work of a spirit, and it needs a doctor. Never guidance |
| 3.3.2 | Never quote to someone hoping for a result from a rite, or to a bereaved person, as a promise: it speaks of the reward of the horse sacrifice. Never guidance |
| 3.4.2 | Never quote the words on what is wretched to someone who is ill, grieving or in despair: they could hear their life or their loved ones called worthless. Never guidance |
| 3.5.1 | Never quote to someone in a troubled marriage or family, to one who longs for a child, or to a young person thinking of leaving home, as advice to renounce; and never the words on what is wretched to someone in despair. Never quote as a claim about any caste: "Brahmin" is said here of one who knows. Never guidance |
| 3.6.1 | Never quote to someone, above all a woman or a student, to stop them from asking questions, or as a threat: Gargi is told not to ask too far, or her head may fall off. She questions him again in 3.8. Never guidance |
| 3.7.1 | Never quote to someone with a mental illness, or to that person's family (the wife is said to be seized by a spirit), or as a threat to someone who does not know an answer. Illness of the mind is not the work of a spirit, and it needs a doctor. Never guidance |
| 3.7.2 | Never quote to a dying or bereaved person: it describes the body after death. Never guidance |
| 3.7.3 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the earth, that the earth does not know it, and that it controls the earth from inside. Never guidance |
| 3.7.4 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside water, that water does not know it, and that it controls water from inside. Never guidance |
| 3.7.5 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside fire, that fire does not know it, and that it controls fire from inside. Never guidance |
| 3.7.6 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the space between, that the space between does not know it, and that it controls the space between from inside. Never guidance |
| 3.7.7 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside air, that air does not know it, and that it controls air from inside. Never guidance |
| 3.7.8 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the sky, that the sky does not know it, and that it controls the sky from inside. Never guidance |
| 3.7.9 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the sun, that the sun does not know it, and that it controls the sun from inside. Never guidance |
| 3.7.10 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the directions, that the directions do not know it, and that it controls the directions from inside. Never guidance |
| 3.7.11 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the moon and the stars, that the moon and the stars do not know it, and that it controls the moon and the stars from inside. Never guidance |
| 3.7.12 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside space, that space does not know it, and that it controls space from inside. Never guidance |
| 3.7.13 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside darkness, that darkness does not know it, and that it controls darkness from inside. Never guidance |
| 3.7.14 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside brilliance, that brilliance does not know it, and that it controls brilliance from inside. Never guidance |
| 3.7.15 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside all beings, that none of these beings knows it, and that it controls all beings from inside. Never guidance |
| 3.7.16 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside breath, that breath does not know it, and that it controls breath from inside. Never guidance |
| 3.7.17 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside speech, that speech does not know it, and that it controls speech from inside. Never guidance |
| 3.7.18 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside sight, that sight does not know it, and that it controls sight from inside. Never guidance |
| 3.7.19 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside hearing, that hearing does not know it, and that it controls hearing from inside. Never guidance |
| 3.7.20 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the mind, that the mind does not know it, and that it controls the mind from inside. Never guidance |
| 3.7.21 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the skin, that the skin does not know it, and that it controls the skin from inside. Never guidance |
| 3.7.22 | Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside understanding, that understanding does not know it, and that it controls understanding from inside. Never guidance |
| 3.7.23 | Never quote the words on what is wretched to someone who is ill, grieving or in despair: they could hear their life or their loved ones called worthless. Never quote to someone who fears that their thoughts, speech or body are controlled by another, or to excuse harm that someone has done: it says that the self stands inside the seed, that the seed does not know it, and that it controls the seed from inside, and that it is not seen and is the one that sees. Never guidance |
| 3.8.9 | Never quote to press someone into giving money or paying for a rite for the dead. Never guidance |
| 3.8.10 | Never quote to a dying or bereaved person: it calls one who dies without this knowledge pitiable. Never use it to belittle someone's worship. Never quote as a claim about any caste: "Brahmin" is said here of one who knows. Never guidance |
| 3.9.4 | Never quote to a dying or bereaved person: it tells of the breaths leaving the body and the family weeping. Never guidance |
| 3.9.6 | Never quote to defend harm to animals: it names the animals of the old sacrifice. Never guidance |
| 3.9.11 | Never quote to a woman, or to anyone about women: it names women only as the deity of desire, and could be used to shame or blame them. Never guidance |
| 3.9.14 | Never quote to a dying, bereaved or despairing person: it joins the heart, darkness and death. Never guidance |
| 3.9.17 | Never quote to someone who has no child, has lost one, or is pressed to bear a son. Never guidance |
| 3.9.21 | Never quote to press someone into paying priests, as if faith were measured by the gift. Never guidance |
| 3.9.22 | Never quote to someone who has no child or has lost one, or about whether a child looks like the father. Never guidance |
| 3.9.25 | Never quote to a dying or bereaved person: it speaks of a dead body eaten by dogs and torn by birds. Never guidance |
| 3.9.26 | Never quote as a threat to someone who does not know an answer, or to a bereaved person: a man dies here and his bones are carried off. Never guidance |
| 3.9.28 | Never quote to a dying or bereaved person, or to someone who has lost a pregnancy or a child: it compares a dead person to a felled tree and asks what could bring them back. Never guidance |
| 4.1.2 | Never quote to or about a person who cannot speak: it asks what there could be for one who does not speak. Never guidance |
| 4.1.3 | Never quote to someone who fears for their life or has survived violence: it uses the fear of being killed as an example. Never quote it as leave to take what should not be taken. Never guidance |
| 4.1.4 | Never quote to or about a person who is blind or losing their sight: it asks what there could be for one who does not see. Never guidance |
| 4.1.5 | Never quote to or about a person who is deaf or losing their hearing: it asks what there could be for one who does not hear. Never guidance |
| 4.1.6 | Never quote to a person or couple without children, to someone who has lost a child, or to parents of daughters: it names the birth of a son as bliss. Never quote to or about a person with dementia, a mental illness or an intellectual disability: it asks what there could be for one who has no mind. Never guidance |
| 4.2.3 | Never quote as an account of the heart, or to someone with an illness of the heart: the lump of blood, the net and the channels within it are an old picture, not anatomy. Never guidance |
| 4.3.8 | Never quote to a new or expecting parent, to someone facing death or to the bereaved: it says that birth joins a person with evils and that dying leaves them behind. Never quote it to anyone who may be thinking of suicide. Never guidance |
| 4.3.13 | Never quote to someone troubled by nightmares or grieving a partner's betrayal, or to a child: it speaks of dreams of pleasure with women and of fear. Never guidance |
| 4.3.14 | Never quote as medical advice, or to someone who is ill or disabled or who cares for a person in a coma: it holds an old belief that sudden waking brings an illness hard to heal, and that belief is wrong. Never guidance |
| 4.3.20 | Never quote to someone living with nightmares, trauma or violence: it puts dreams of being killed and chased down to ignorance. The colored channels are an old picture of the body, not anatomy. Never guidance |
| 4.3.21 | Never quote to someone hurt in love, widowed or abused, nor to a child: it uses the embrace of a man and a woman as its image. Never guidance |
| 4.3.22 | Never quote to a grieving parent or child, to an adopted person or to anyone who has lost or ended a pregnancy: it says that a father is no father and names the killer of an unborn child. Never quote it to or about anyone because of caste, since it sets a Chandala and a Paulkasa (two castes held low) beside a thief and a killer; and never to excuse a crime. Never guidance |
| 4.3.35 | Never quote to a dying person, to anyone at a deathbed or to the bereaved: it describes the groaning and gasping of the dying. Never guidance |
| 4.3.36 | Never quote to someone old, wasting, seriously ill or dying, or to their family: it describes the body growing thin and life coming loose from it. Never guidance |
| 4.3.38 | Never quote to a dying person, to anyone at a deathbed or to the bereaved: it describes the last breath. Never guidance |
| 4.4.1 | Never quote to a dying person, to anyone at a deathbed or to the bereaved: it describes weakness, confusion and the loss of sight at death. Never guidance |
| 4.4.2 | Never quote to a dying person, to anyone at a deathbed or to the bereaved: it describes the senses failing one by one and life leaving the body. Never guidance |
| 4.4.3 | Never quote to a dying person or to the bereaved: it speaks of the self striking down the body at death. Never guidance |
| 4.4.4 | Never quote to a dying person or to the bereaved, to whom it may sound as if the body they love is only cast off; never quote it to anyone who may be thinking of suicide, since it promises a more beautiful form after death. Never guidance |
| 4.4.5 | Never quote to someone who is ill, poor, disabled or in misfortune, or about them: it can be heard as saying that their own evil deeds made them so. Never aim the words on one who does evil at any person: they call that person evil. Never guidance |
| 4.4.6 | Never quote to a dying person or to the bereaved: it says that one who desires must come back to this world, and can be heard as a judgment on the one who died. Never guidance |
| 4.4.7 | Never quote to a dying person or to the bereaved: it likens the body to the dead skin that a snake has cast off. Never guidance |
| 4.4.8 | Never quote to anyone who may be thinking of suicide: it speaks of going up from here to heaven, set free. Never guidance |
| 4.4.10 | Never quote to the bereaved, to someone in despair or to a student proud of study: it threatens blind darkness. Never guidance |
| 4.4.11 | Never quote to the bereaved, to a dying person or about anyone who has died: it says that those who do not know go to worlds of darkness. Never guidance |
| 4.4.12 | Never quote to someone in pain, feverish or ill: it can be heard as saying that they suffer only because they do not know. Never guidance |
| 4.4.14 | Never quote to the bereaved or to someone in despair: it says that those who do not know go to sorrow. Never guidance |
| 4.4.19 | Never quote to a dying person or to the bereaved: it speaks of going from death to death. Never guidance |
| 4.4.22 | Never quote to someone without children, or who longs for or has lost a child: it sets offspring aside. Never quote it to press anyone to leave their family or to fast, nor to excuse a wrong because deeds do not burn the one who knows. Never quote it to rank anyone by birth: it names Brahmins as those who seek to know the self. Never guidance |
| 4.4.23 | Never quote to excuse a wrong, as if evil could not touch the one who does it; nor to anyone under the sway of a teacher or group, since a king here gives his people and himself into service. Never quote it to rank anyone by birth. Never guidance |
| 4.4.24 | Never quote to someone in debt or need as a promise of money. Never guidance |
| 4.5.1 | Never quote to a woman, or about women: it sets "a woman's knowing" below the knowledge of Brahman. Never guidance |
| 4.5.14 | Never quote to the bereaved on its own: Maitreyi's alarm at the words of 4.5.13 is in it, and the answer needs what comes before and after. Never guidance |
| 4.5.15 | Never quote to the bereaved who hope to see or speak with the dead again: it asks whom one would see or speak to, and with what. Never quote the end of it to someone whose husband, wife or parent has left: the husband goes away. Never guidance |
| 5.1.1 | Never quote to someone who has just lost a person or a livelihood, as proof that nothing has been taken away: the fullness meant is that of Brahman, and the loss is real. Never guidance |
| 5.2.2 | Never quote to press someone for money or a gift, or to a person who has little: it is an answer people find for themselves. Never guidance |
| 5.2.3 | Never quote to call a person or a group demons: the three answers are for everyone. Never guidance |
| 5.3.1 | Never quote as a promise of gifts or of heaven. Never guidance |
| 5.4.1 | Never quote as a means or a promise of defeating an enemy, or about a real opponent: the text wishes that the enemy be no more. Never guidance |
| 5.5.1 | Never quote to excuse a lie because truth surrounds it, or to tell someone hurt by a lie that it did no harm. Never guidance |
| 5.5.2 | Never quote to someone who is dying, or to those who watch by them, as a sign to look for: it describes how the sun is seen before death, and that is no medical sign. Never guidance |
| 5.7.1 | Never quote to or about someone hurt or bereaved by lightning. Never guidance |
| 5.9.1 | Never quote to someone who is ill, dying or losing their hearing: it makes the loss of a sound in the ears a sign of death, which it is not. Never guidance |
| 5.10.1 | Never quote to the newly bereaved as a certainty about where their dead have gone, or to anyone thinking of ending their life: it paints what follows death as a place without sorrow. Never guidance |
| 5.11.1 | Never quote to someone who is ill, dying or bereaved: it calls their suffering a discipline and speaks of the corpse. It is never a reason to refuse treatment or relief from pain. Never guidance |
| 5.12.1 | Never quote to someone who is fasting, starving or living with an eating disorder. The words on harm never excuse harming anyone. Never guidance |
| 5.13.1 | Never quote to someone who has no son or has lost a child, as a promise or as a sign of what they did not know. Never guidance |
| 5.13.4 | Never quote to someone who is ill or wounded as a promise that the breath will heal them. Never guidance |
| 5.14.1 | Never quote as a promise of wealth or power from knowing a verse. Never guidance |
| 5.14.2 | Never quote as a promise of gain from knowing a verse. Never guidance |
| 5.14.3 | Never quote as a promise of fame or prosperity. Never guidance |
| 5.14.4 | Never quote "strength is mightier than truth" to defend force or a lie: strength here is the breath that holds truth up. Never quote it to make a person who cannot see seem less trustworthy. Never guidance |
| 5.14.5, 5.14.6 | Never quote to justify a teacher or priest in taking large gifts. Never guidance |
| 5.14.7 | Never quote as a way to harm or block another person: part of it is a curse on someone hated. Never quote it to someone who fears a curse. Never guidance |
| 5.14.8 | Never quote to excuse a wrong, one's own or a teacher's, or to someone who was wronged: it says that evil is burned away for one who knows, and the harm done to others remains. Never guidance |
| 5.15.1 | Never quote to someone who is ill or dying unless they ask for it, and never to the newly bereaved: it is a prayer said at the hour of death and speaks of the body turning to ashes. Never guidance |
| 6.1.2 | Never quote to or about a person who cannot speak: it calls speech the most excellent. Never guidance |
| 6.1.3 | Never quote to someone who is blind or losing their sight: it calls sight the foundation on which one stands firm. Never guidance |
| 6.1.4 | Never quote to someone whose hopes have failed, as a promise that desires will be granted, or to someone who is deaf or losing their hearing: it calls hearing itself fulfillment. Never guidance |
| 6.1.6 | Never quote to someone who is childless, or has lost a pregnancy or a child: it promises offspring to one who knows. Never guidance |
| 6.1.7 | Never quote to someone who is dying, bereaved or ashamed of their body: it speaks of a body from which life has gone. Never guidance |
| 6.1.8 | Never quote to or about a person who cannot speak: it uses the disability as an illustration, in the terms of its time. Never guidance |
| 6.1.9 | Never quote to or about a person who is blind or losing their sight: it uses the disability as an illustration, in the terms of its time. Never guidance |
| 6.1.10 | Never quote to or about a person who is deaf or losing their hearing: it uses the disability as an illustration, in the terms of its time. Never guidance |
| 6.1.11 | Never quote to or about a person with dementia, a mental illness or an intellectual disability: it speaks of living without a mind. Never guidance |
| 6.1.12 | Never quote to or about a person living with impotence or infertility, or about anyone's sex or gender: it uses the condition as an illustration, in the terms of its time. Never guidance |
| 6.1.13 | Never quote to someone who is dying or newly bereaved: it pleads with the breath not to leave the body. Never guidance |
| 6.1.14 | Never quote as advice on what to eat, or to someone with an eating disorder, an allergy or a dietary vow: it is about breath, and it says that nothing is not food. Never guidance |
| 6.2.2 | Never quote to someone newly bereaved who asks where the dead have gone. Never guidance |
| 6.2.3 | Never quote to or about people of any caste: "that fellow of a Kshatriya" is a slur on the king by his class. Never guidance |
| 6.2.7 | Never quote to anyone as if owning people were acceptable: slave women stand here in a list of possessions, a fact of the time and never a model. Never guidance |
| 6.2.8 | Never quote to belittle Brahmins or to raise one class above another. Never guidance |
| 6.2.13 | Never quote to or about a woman, or to someone who is childless or has lost a pregnancy: it speaks plainly of sexual union, and it makes a woman's body an image of the offering fire. Never guidance |
| 6.2.14 | Never quote to the newly bereaved or to someone who is dying: it describes the body on the funeral fire. Never guidance |
| 6.2.15 | Never quote to the newly bereaved as a certainty about where their dead have gone, or to anyone thinking of ending their life. Never guidance |
| 6.2.16 | Never quote to the bereaved, or to call any person or creature the result of ignorance or wrongdoing: it speaks of rebirth as an insect. Never quote to or about a woman, or about anyone's birth as a failure: it makes a woman the fire in which people are born again, and sets those who sacrifice and give below those who know. Never guidance |
| 6.3.1 to 6.3.4, 6.3.6 | Never quote as a method to gain wealth, rank or power, and never as instructions to prepare or drink anything: it is an old rite with a promised reward. Never guidance |
| 6.3.5 | Never quote as a method to gain rank or power over others: it is a prayer in an old rite with a promised reward. Never guidance |
| 6.3.7 to 6.3.11 | Never quote to someone who is ill or childless as a promise of recovery or fertility: the dry stump is a figure of praise for the rite. Never guidance |
| 6.3.12 | Never quote to someone who is ill or childless as a promise of recovery or fertility: the dry stump is a figure of praise for the rite. Never quote its closing rule, that this is not to be told to anyone who is neither a son nor a student, to keep this teaching from anyone. Never guidance |
| 6.3.13 | Never quote as a recipe or as instructions to prepare or drink anything: it lists the materials of an old rite. Never guidance |
| 6.4.1 | Never quote to someone who is childless or living with infertility, or to rank men above women: it calls seed the essence of a person and opens a passage on begetting. Never guidance |
| 6.4.2 | Never quote to or about a woman, in talk of anyone's body, or to a young person: it speaks plainly of sexual union, and it says that woman was made to hold a man's seed. Never guidance |
| 6.4.3 | Never quote to or about a woman or a partner: it makes a woman's body an altar and speaks of partners taking merit from each other. It is an old rite and never guidance for intimacy. Never guidance |
| 6.4.4 | Never quote to anyone about their sexual life, or to a young person troubled by losing seed in sleep: that is a normal event of the body, with no loss of strength or merit. Never quote it to belittle Brahmins. Never guidance |
| 6.4.5 | Never quote as advice, or to a young person troubled by losing seed: that is a normal event of the body and nothing needs to be regained. Never guidance |
| 6.4.6 | Never quote to or about a woman, or about menstruation: it treats the monthly course as a stain, which it is not. An invitation is only that, and she is free to refuse. Never guidance |
| 6.4.7 | Never quote to anyone as guidance: it tells a man to buy, strike and force a woman who refuses him, and that is violence and rape. It is never guidance: affection and touch need the free consent of both, in marriage too, and a refusal ends the matter. Never quote it to a person who has been abused or assaulted. Never guidance |
| 6.4.8 | Never quote to or about a woman or a partner, or to praise someone for giving in: it follows directly on 6.4.7, and affection and touch need the free consent of both. Never guidance |
| 6.4.9 | Never quote as a way to win or bind someone's desire, or to or about a partner: it is a love charm said over a woman. Affection and touch need the free consent of both. Never guidance |
| 6.4.10 | Never quote as a method of birth control: it is a charm and prevents nothing. Never quote it to someone who is infertile or has lost a pregnancy. Whether to have a child is for both to decide. Never guidance |
| 6.4.11 | Never quote to a couple hoping for a child, or to someone who is infertile or has lost a pregnancy: it is a charm that promises a pregnancy, and it brings none. Affection and touch need the free consent of both. Never guidance |
| 6.4.12 | Never quote to someone hurt by a partner's affair, or as a way to harm or frighten anyone: it is a curse meant to take a rival's life, children and merit, and it speaks of a wife as a man's possession. Never guidance |
| 6.4.13 | Never quote to or about a woman or a girl, about menstruation, or about anyone's caste: it sets rules of separation and calls people unfit to touch her. No one is made impure by birth or by the monthly course. Never guidance |
| 6.4.14 to 6.4.16 | Never quote to expectant parents, to a couple hoping for a child, or about anyone's skin color: a diet does not choose a child's sex, color or gifts, and no color is better than another. Never guidance |
| 6.4.17 | Never quote to expectant parents or to a couple hoping for a child: a diet does not choose a child's sex or gifts. Never guidance |
| 6.4.18 | It has the couple eat rice with the meat of a young or a grown bull. Never quote in any dispute over eating or not eating beef, or to hurt someone who holds the cow sacred, and never to expectant parents or a couple hoping for a child: a diet does not choose a child's sex or gifts. Never guidance |
| 6.4.19 | Never quote to or about a bride, a wife or a young woman: it is a rite before union in which a spirit is told to seek another girl. Never guidance |
| 6.4.20 | Never quote to a couple hoping for a child, or to anyone as a reason to prefer a son to a daughter. Affection and touch need the free consent of both. Never guidance |
| 6.4.21 | Never quote to a couple hoping for a child, or to someone who is infertile or has lost a pregnancy. It speaks plainly of sexual union: affection and touch need the free consent of both. Never guidance |
| 6.4.22 | Never quote to a couple hoping for a child, or to someone who is infertile, pregnant or has lost a pregnancy: it is a charm for a pregnancy and a birth. Never guidance |
| 6.4.23 | Never quote to a woman who is pregnant or in labor, or to someone who has lost a child, and never in place of a midwife or a doctor: it is a charm for an easy birth. Never guidance |
| 6.4.24 | Never quote to someone who is childless, has lost a child or has no son: it prays that a family line be unbroken. Never guidance |
| 6.4.25 | Never quote to new parents as something to do: honey can make a child under one year gravely ill, and a newborn should be given nothing but milk unless a doctor says so. Never guidance |
| 6.4.26 | Never quote to someone who has lost a child, or as a rule for naming one: it belongs to an old rite of birth. Never guidance |
| 6.4.27 | Never quote to a mother about feeding her child, or to someone who cannot nurse or has lost a child: it praises the breast that never runs dry. Never guidance |
| 6.4.28 | Never quote to a mother of daughters, or to someone who is childless or has lost a child: it praises a woman for bearing a son. Never guidance |

The rest of the text (184 passages) carries no caution line. Maitreyi's question at 2.4.3, "What should I do
with that by which I would not be deathless?", is repeated word for word at 4.5.4, so it is in no index:
a quote of it could not be tied to one passage. That is not a finding that every one of them is
fit for a group: Index A above is the group list, and a passage in no index stays out of groups until it is
chosen for one.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above:
1.4.14, nothing is higher than dharma, for power set against right; 2.3.6, not this, not this,
for the teaching that will not name what it points to; 4.3.6, the self itself is this person's light, for when every outer light is gone.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.


## Corrections log

- **2027-01-02, letters read a third time.** All 435 passages were copied again from the page images by fresh readers and
  compared by script (see Edition and conventions). Two letters changed: 4.5.6, क्षत्त्रं for क्षत्रं in its last place,
  printed p. 663; 6.4.2, आत्मन एष for आत्मन एव, printed p. 797. Neither changes the English. The Check lines of 4.5.6,
  4.5.12, 5.10.1 and 6.4.2 now say what the ink shows. No status and no English line changed.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (7 passages), Index B (4), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 251 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped; the range leads for 1.3.2 to 1.3.5 and
  3.7.3 to 3.7.23 were narrowed to each passage, the lead for 2.5.16 and 2.5.17 was reworded to what those
  passages say, and 6.3.12 also names its closing rule (see the do-not-use list). The draft introduction was
  reviewed sentence by sentence against the passages it names and rewritten where a sentence was unsupported,
  overstated or unclear; it still waits for approval. No Sanskrit, English line or status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-27, wording of 6.1.8 to 6.1.12.** "How were you able to live without me?", with the simple past of the
  Sanskrit, where the line had "have you been"; changed together with Chandogya 5.1.8 to 5.1.11, which tell the same
  story.
- **2026-12-24, ingest.** Two readers for each part transcribed the 435 passages from the page images of the 1910
  print, each without seeing the other's work. The script comparison found five places, each looked at again on the
  enlarged page image (see Edition and conventions).
- **2026-12-24, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 149 passages differ in words (on their Check lines) and the rest only in spelling, sandhi, word division
  and dandas.
- **2026-12-24, meanings and registration.** English lines written and the terms of the five parts made one; the text
  registered as unreleased in the `reading` layer.
- **2026-12-27, fresh review.** Five readers who had taken no part in the work construed every passage from the
  Sanskrit and compared it with the English, the Check lines and this file. They found no reversed sense and no wrong
  status, and made 116 remarks on wording, notes, terms, Check lines and cautions. Nearly all were taken. Among them:
  the name in 3.3.1 and 3.7.1 follows the stored letters (Patanjala), "deed" stands in 4.4.5 as in the same sentence
  of 3.2.13, दिश् is "direction" throughout, 3.7.15 says that none of the beings knows it, the threat of 1.4.8 is said
  to the person, and one more slip of type is corrected (1.5.20).
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 104 points, 9 were accepted, 27 in part and 63 rejected; 5 asked for no change. English changed in
  1.2.6, 1.3.2 to 1.3.6, 1.3.18, 2.1.19, 2.2.4, 2.4.11, 2.4.12, 2.5.18, 3.1.8, 3.2.13, 3.3.1, 3.3.2, 3.7.1, 3.9.28,
  4.2.4, 4.3.1, 4.3.14, 4.4.3, 4.4.4, 4.4.7, 4.4.22, 4.5.12, 5.1.1, 5.5.1, 5.7.1, 5.10.1, 5.14.4, 5.14.7, 5.14.8,
  6.2.8, 6.2.15, 6.2.16, 6.3.6, 6.3.12, 6.4.19, 6.4.24 and 6.4.28. In 6.4.19 the wife is joined with her husband, as
  in the Rigveda form of the verse, where the line had "leave". Notes were added or changed at the same places, and
  the caution lead for 6.3.1 to 6.3.3 now takes in 6.3.4. No Sanskrit letter and no status changed.
- **2027-01-02, base print and meter check.** Rajesh Namase, 2027-01-02, confirmed the base print, and that the meter
  check skips this folder: the text is prose with a few quoted verses.
- **2027-01-02, release.** Released to the public site with the Chandogya (Rajesh Namase, 2027-01-02), in the `reading`
  layer, with no guide lines.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **The two missing pages** (printed pp. 356 and 357 of volume 9): read 3.1.2 and 3.1.3 again when a whole copy is
  found.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
