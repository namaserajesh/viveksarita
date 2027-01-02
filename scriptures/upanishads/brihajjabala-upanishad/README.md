# Brihajjabala Upanishad: the whole text

The *Brihajjabala Upanishad*: 178 numbered passages in eight brahmanas, verse for the most part in the second to the
fifth, and prose with some verses in the others, one file per brahmana:

| Brahmana | File | Passages | Print-checked | Witness-checked |
|---|---|---|---|---|
| 1 | [`brihajjabala-1.md`](brihajjabala-1.md) | 15 | 11 | 4 |
| 2 | [`brihajjabala-2.md`](brihajjabala-2.md) | 19 | 12 | 7 |
| 3 | [`brihajjabala-3.md`](brihajjabala-3.md) | 38 | 25 | 13 |
| 4 | [`brihajjabala-4.md`](brihajjabala-4.md) | 41 | 27 | 14 |
| 5 | [`brihajjabala-5.md`](brihajjabala-5.md) | 20 | 15 | 5 |
| 6 | [`brihajjabala-6.md`](brihajjabala-6.md) | 18 | 10 | 8 |
| 7 | [`brihajjabala-7.md`](brihajjabala-7.md) | 17 | 9 | 8 |
| 8 | [`brihajjabala-8.md`](brihajjabala-8.md) | 10 | 8 | 2 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text बृहज्जाबालोपनिषत्, and that is the registry's Devanagari title, which the English
title follows. The 1925 Nirnaya Sagar print adds ॥ २७ ॥, its number in that book, and closes the text
इत्यथर्ववेदीयबृहज्जाबालोपनिषत्समाप्ता, which assigns it to the Atharvaveda. The base print has no closing line that
names the text, only that of the last brahmana, इत्यष्टमं ब्राह्मणम्. The closing line of its commentary counts the
text as the 26th (षड्विंशति) and names it बृहज्जाबालोपनिषद्. The text calls itself बृहज्जाबाल, "the great Jabala",
when it is asked for in 1.9, and again in 6.18 and in 8.1 to 8.8.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Brihajjabala Upanishad is a long text about ash: how worshipers of Shiva make it, what it stands for, and how
> they wear it. Bhusunda asks Kalagnirudra, whose name means Rudra as the fire of time, and Rudra is a name of Shiva,
> to tell the greatness of vibhuti, ash, and of the rudraksha, a seed worn as beads, and to teach him "the scripture
> of liberation called the Brihajjabala" (1.3 to 1.9). Ash has five names, and the text gives a reason for each:
> vibhuti, which also means splendor or power, because ash causes lordly power, bhasma because it eats up all evil,
> and raksha because it guards against the fear of spirits, ghosts, epilepsy and worldly existence (1.15). That is not
> true: ash guards against nothing, and epilepsy is an illness to be treated, not a spirit. The world, it says, has
> fire and soma as its nature, and soma here is made of the nectar of Shakti, the power of Shiva. Nothing is
> unpervaded by Shiva and Shakti, and the world, burned by fire again and again, has turned to ash, which is the
> strength of fire (2.3 to 2.13). Part 2 ends by asking how there could be death once the nectar of Shiva and Shakti
> is gained, and says that one who knows this is not born again, and that one who has burned the body with the fire of
> Shiva and floods it with nectar, by the path of yoga, becomes fit for deathlessness (2.17 to 2.19). This is a
> picture for meditation and never something to do to a body, and we promise nobody freedom from death or from birth.
> Part 3 tells how ash is made from cow dung kneaded with cow urine, with a fast, a fire and many mantras, sacred
> words. It first leaves aside cows it calls unfit, among them one with misshapen limbs, a sick one and one without a
> calf, and it ends by saying that such ash would cut away all sin and gives liberation (3.2 to 3.38). Part 4 gives
> the bath of ash, which means dusting the body with it, and says that the powder gives knowledge (4.1 to 4.12), and
> the tripundra, three lines drawn on the body, which is said to destroy all sin, even from another birth, and place
> by place the sin done by the arms, the mind, the penis and the anus, and "embracing another's wife" (4.13 to 4.41).
> It also speaks of "the sin made by diseases of the ear" (4.38): an illness is no sin, and ash does not heal it. The
> bath of ash and the three lines are a rite and no treatment: ash, dung and urine can carry infection and do not
> belong on a wound or on a newborn child.
>
> Much of the text is hard to read today. It gives the three upper castes ash from the Agnihotra, a fire offering.
> Shudras, the class placed fourth and last, get ash from the cooking fire in the house of one learned in the Veda,
> and those beyond caste and stage of life get ash from the cremation ground (5.3 to 5.6). It puts touching a woman,
> or a person who is neither man nor woman, in one list with touching a vulture, a cat, a heron or a mouse, as things
> that call for a bath (4.9), and forbids dusting at the sight of a person called lowest-born, as on impure ground
> (4.10). Those who give up wearing ash, it says, have no release from birth and death, even in crores, tens of
> millions, of births (5.10). Anger at the sight of ash is taken as a sign of mixed birth (5.12) and of great sins
> (5.15), and striking a wearer of ash as a sign of birth from a Chandala, a person placed lowest by birth (5.14). It
> cries shame on a forehead without ash, on a village without a temple of Shiva and on knowledge that is not of Shiva
> (5.17). These are insults of their time and we share none of them. In its stories ash brings back to life a husband
> who had been cursed to be a fly and killed in oil (6.2 to 6.5), quiets "the killing of a Brahmin and the rest", a
> Brahmin being a member of the priestly class (6.6), and turns the god Vishnu the color of a pearl when he eats it,
> after which he goes to Shiva for refuge (6.11 to 6.15). That is one side's story, and we rank no one's god below
> another's.
>
> In part 7 the sage Yajnavalkya tells King Janaka that wearing ash is enough for liberation (7.4), and rudraksha
> beads are praised with large figures (7.17). In part 8 daily study of the text is said to hold fire, air, the sun,
> water, the planets and poison still (8.3) and to carry one across death, sin, the killing of a Brahmin, of an unborn
> child and of a hero, and all killing (8.4). It also counts a hundred people without the sacred thread as equal to
> one who has it (8.7); no person is worth a hundredth of another. None of this is true as a promise: ash raises no
> one from the dead, undoes no wrong, saves no one from poison, treats no illness and gives no knowledge, and it is
> not to be eaten. We do not promise liberation by it. What stays for a reader without the rite is smaller: the word
> follows the mind and the deed follows the word (1.1), one does what place and time allow (4.31), and a verse is of
> little use to one who does not know what it rests on (6.17).

## Numbering

By brahmana and passage (`Brihajjabala 4.14`). The base print starts its numbers again in each of the eight brahmanas,
which have 15, 19, 38, 41, 20, 18, 17 and 10 passages, 178 in all, with no number missing or out of order. In 4.28 the
number stands without the double danda before it, and in 6.5 the double danda before the number is printed twice. The
first words of 6.10 (शिववक्षसि) stand on the same line as the end of 6.9, and between the two lines of 3.5 the print
sets commentary and a topic heading. A sentence often runs from one number into the next, as from 3.6 into 3.7, from
3.8 to 3.10, from 4.8 into 4.9 and from 4.17 to 4.19. The 1925 Nirnaya Sagar print has the same eight brahmanas but
numbers them in larger pieces: none in the first, which is one paragraph, and then 16, 34, 36, 19, 12, 8 and 6. In the
second brahmana its 1 holds our 2.1 to 2.4, and from there its number is three lower than ours. In the third its 1
holds our 3.1 to 3.3, from there its number is two lower, and its 34 holds our 3.36 to 3.38. In the fourth its 1 holds
our 4.1 to 4.4, its 4 to 10 begin or end inside our verses, its 11 to 27 are our 4.15 to 4.31, and its 30 to 36 are
our 4.35 to 4.41. In the fifth the two prints agree from 1 to 5, and its 8 to 19 are our 5.9 to 5.20. In the sixth its
1 holds our 6.1 and 6.2 and its 12 our 6.16 to 6.18; in the seventh its 8 holds our 7.15 to 7.17; and in the eighth
its 6 holds our 8.7 to 8.10.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 87 to 127. It is chosen as the base because it divides all eight brahmanas into numbered
  passages, 178 in all, so that a short place can be cited, while the 1925 Nirnaya Sagar print leaves the whole first
  brahmana without a number and has 131 numbers for the rest. The 1925 Nirnaya Sagar print is the better one in
  places: it has अग्निर्यथैको (2.2), तनूः in both lines (2.3), द्वात्रिंशत् (4.16), त्रिपुण्ड्रं in both lines (4.21)
  and वक्तुं (7.14, 7.17), where the base print has slips of type, and its words are easier to construe at the end of
  3.2 and in 3.27.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n104 to n142 (leaf = printed page plus 17 for pp. 87
  to 119 and plus 15 for pp. 122 to 127). Both readers opened the title page first. That scan lacks printed pp. 120
  and 121; 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8 and 7.9 were read in a second scan of the same print, archive.org
  `in.ernet.dli.2015.345350`, leaves n144 and n145 (leaf = printed page plus 24), and each Check line that rests on it
  says so.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 174 of the 178 passages. The other four: 1.1, the two reads differing in one dot
  (कर्मणा and कर्मंणा), settled as कर्मंणा, the dot standing in both scans of the print; 3.31, the two reads differing
  in one mark (विद्वान् and विद्वान), settled on the enlarged page image as विद्वान्, the foot of the virama being
  left; 4.38, the two reads differing in one dot (कर्णे and कर्णें), settled as कर्णे, the dot being absent in the
  second scan of the print, archive.org `in.ernet.dli.2015.345350`; 5.19, the two reads differing in one dot
  (विशुद्धात्मा and विशुंद्धात्मा), settled as विशुद्धात्मा, the dot being absent in the second scan of the print,
  archive.org `in.ernet.dli.2015.345350`.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 178 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. Where the
  reading differed from the stored text, or a letter was worn, another fresh reader looked at the page again without
  being told which reading is stored. No letter changed. In 4.26 the stroke over र in विष्णुरेव is heavy and could be
  taken for ै, and in 6.17 the top of the line is cut off in this scan, and the vowel stroke of तदेतदृचा with it; the
  Check lines say so. Of the eight slips named below,
  the third reader wrote 4.16 and 4.21 as printed and doubted 7.14 and 7.17; the fourth reader saw 1.1, 2.2, 2.3,
  4.15, 4.16 and 4.21 as printed. The third reader wrote ब्रह्मविष्णु in 4.41; the fourth saw ब.
  Two marks look like a dot and are taken as blots: over वारिणा in 4.11 and over शाखा
  in 8.6.
- **Slips of type corrected,** each named, with its ground, on its Check line: 1.1 कर्मणा, printed कर्मंणा; 2.2 यथैको,
  printed यथेको; 2.3 तनूः, printed तनृः; 4.15 मध्यमाङ्गुष्ठै, printed मध्यमाङ्गुष्टै; 4.16 द्वात्रिंशत्, printed
  द्वात्रिशत्; 4.21 त्रिपुण्ड्रं, printed त्रिपुड्रं; 7.14 वक्तुं, printed वंक्तुं; 7.17 वक्तुं, printed वंक्तुं. A
  letter is corrected only where the print's letters cannot be read as they stand. Everything else is the base
  print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only before the text (भद्रं कर्णेभिः), the headings over
  the eight brahmanas (प्रथमं ब्राह्मणम् and so on), their closing lines (इति प्रथमं ब्राह्मणम् to इत्यष्टमं
  ब्राह्मणम्), the editor's topic headings, his footnotes of variant readings, and the commentary with its closing
  line; and, from the 1925 Nirnaya Sagar print, the verse set between its heading and the chant (यज्ज्ञानाग्निः
  स्वातिरिक्तभ्रमं भस्म करोति तत् and so on), the ॐ before its first word, and its closing chant and closing line.
- **What only one print has:** the 1925 Nirnaya Sagar print lacks सर्व in सर्वपापं (3.38), तथा (4.22), तेनैव (6.6), वा
  युवा (6.18), मन्त्रेण, त्रिपुण्ड्रं and यजामह in 7.2, and the second द्वादश after श्रोत्रयोः in 7.17. It has in turn
  a few words that the base print lacks: मलिनाम्, "dirty", in the list of cows (3.2), कर्णे, "on the ear", in the list
  of places (4.22), इति after विधिम् (7.13), संहारकाले, "at the time of destruction" (7.16), and the small words च
  (3.2) and तु (4.3).
- **Places where the two prints say different things:** at the end of 3.2 the words here are संस्काररहितं धार्यम्,
  "without preparation", which the commentary reads as a second thing not to be worn, and there संस्कारसहितं धार्यम्,
  "with preparation it is to be worn"; in 3.10 the dung is taken until it falls to the ground (आभूमिपातं) here, and
  without its falling to the ground (अभूमिपातं) there; in 6.10 it is Hari who meditates here (हरिमुक्त्वाऽथ हरिः), and
  Hara there (हरिमुक्त्वा हरः); in 7.17 thirty-two beads go on the throat here (कण्ठे), and on the ear there (कर्णे);
  in 1.1 this was the waters (इदमासन्) here, and was non-being (इदमसत्) there; and in 8.5 the worlds janah and tapah
  stand in the opposite order. The stored text has the words of the base print.
- **Footnotes of the base print** give variant readings, each marked with a letter for its source. The five marked
  मु., in 1.4 (सुण्डं), 3.2 (लब्धं, भस्मनो and संस्कारसहि) and 3.27 (कुर्याद्व्याहृतिभिस्त्वेवं), are all readings of
  the 1925 Nirnaya Sagar print; so are वक्ष्य in 1.4 (printed बक्ष्य), मलिनामशि in 3.2 and दिशां in 3.20, given from
  other sources. Others, among them these, stand in neither print: पदात्मकः for पदास्पदः in 2.11, सूत्रस्य for
  सूक्तस्य in 3.14, शात्मकं for शार्चनं in 5.17, सार्वकालिकं for सार्वकामिकं in 6.18 and जयति for the first तरति in
  8.4.
- **Odd forms and marks, kept as printed:** पयोर्ध्वं (3.7); ब्रह्मतो, where the other print has बृहतो, "large"
  (3.31); तदोपरि (4.35); ब्रह्मबिष्णु with ब (4.41); दूर्वासा (6.7) and दूर्वास (7.6), beside दुर्वाससं in 6.6. Two
  odd places are the same in both prints: तस्या गोमयेन in 1.13, where the passages beside it have तद्गोमयेन, and
  चानलात्मिका in both lines of 2.5.
- **Worn type:** in many words of the first scan the stroke of the vowel signs े and ो is broken and only its head is
  left, like a dot; both readers read the vowel sign (in 3.37 वने could also be read वनं). In the second scan, used
  for 7.1 to 7.9, the ink is thick or worn: several स look like म, and in 7.6 ऋभु could be read ऋमु. No word in the
  text is divided at a line end without a hyphen.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 87 to 127, read from the page images of archive.org `dli.ernet.496565` (leaves n104 to n142 and, for printed pp. 120 and 121, `in.ernet.dli.2015.345350`, leaves n144 and n145) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 176 to 184 (leaves n188 to n196; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 117 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 61 (the witness differs in words, with the base kept and the reading on the Check line; or, in 2.2, 4.16, 4.38 and 5.19, the print has a slip of type or its two reads differed in a letter, settled on the page) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. The two transcriptions of the witness differed at one letter, in
4.32, looked at again on the enlarged page image: बाहुमघ्ये, with घ for ध, a slip of that print, recorded on the Check
line. The dot of स्त्रियं in 4.9 stands a little to the left of its letter there and is not counted. The page or pages
named for the witness are those of its own passage that holds the words, so two neighboring passages here can name the
same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.4, 1.10, 1.14, 2.3, 2.4, 2.6, 2.8, 2.14, 2.18,
3.2, 3.5, 3.6, 3.7, 3.10, 3.12, 3.19, 3.20, 3.27, 3.28, 3.31, 3.37, 3.38, 4.3, 4.7, 4.14, 4.15, 4.17, 4.21, 4.22,
4.23, 4.24, 4.31, 4.32, 4.35, 5.1, 5.8, 5.11, 5.17, 6.2, 6.4, 6.6, 6.7, 6.10, 6.14, 6.16, 6.18, 7.1, 7.2, 7.7, 7.12,
7.13, 7.14, 7.16, 7.17, 8.5, 8.8. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: तपस् is "discipline"; माहात्म्य is "greatness"; फलश्रुति is "declaration of its fruit";
श्रुति (मुक्तिश्रुति) is "scripture"; निवृत्ति, प्रतिष्ठा, विद्या, शान्ति, शान्त्यतीता is "Nivritti, Pratishtha,
Vidya, Shanti, Shantyatita"; नन्दा, भद्रा, सुरभि, सुशीला, सुमना is "Nanda, Bhadra, Surabhi, Sushila, Sumana"; कपिल,
कपिला is "tawny"; कला is "portion"; ऐश्वर्य is "lordly power"; अघ is "evil"; अग्नीषोमात्मक is "whose nature is fire
and soma; has fire and soma as its nature"; तेजस् is "fiery light" in brahmana 2, where it is one of the two powers,
and "radiance" in 6.7; रस is "sap"; वीर्य is "strength"; कालाग्नि is "the fire of time"; आधारशक्ति is "the supporting
power"; प्रकृति is "nature"; अधिकार is "authority"; संपुटित, पुट is "enclosed, enclosure"; प्लावन, प्लाव् is
"flooding, to flood"; विभूतियोग is "the yoga of vibhuti"; पिण्ड is "ball"; वटक is "cake"; पुलक, पौलक is "chaff, of the
chaff"; व्याहृति is "utterance"; आघार, आज्यभाग is "Aghara, share of ghee"; स्वाहा is "svaha"; स्विष्टकृत् is "the
Svishtakrit"; दक्षिणा is "the gift to the priest" (3.21), and "the teacher's fee" where it goes to a teacher (6.18, as
in Rudrakshajabala 49); उपचार is "service"; आचम्य is "having sipped water"; व्रतिन् is "the keeper of the vow"; कल्प
is "rule; the Kalpa for the book"; भस्मस्नानविधि, त्रिपुण्ड्रविधि is "the rule for the bath of ash, the rule for the
tripundra"; मलस्नान, विधिस्नान is "the bath for impurity, the bath by the rule"; दिग्बन्धन, अस्त्रमन्त्र is "the
binding of the directions, the weapon mantra"; मूलमन्त्र, मूल is "the root mantra"; गुह्य is "secret; the secret
part"; उत्तमाङ्ग, शीर्षक, शिरस्, मस्तक is "head"; कण्ठ is "neck" in 4.22 and 4.38, where गल "throat" stands near, and
"throat" in 6.18 and 7.17; अन्त्यज is "someone called lowest-born"; नपुंसक is "one who is neither man nor woman"; नमः
is "homage"; विद्येश is "Lord of knowledge"; -आत्मक is "whose nature is"; "self" in 2.5, beside सूर्यात्मा and
सोमात्मा, and in 4.14; मूर्धन् is "crown of the head"; ऊर्ध्वपुण्ड्र, मध्यपुण्ड्र is "the upper mark, the middle
mark"; मा नस्तोके, त्रियायुषम्, त्र्यम्बकं यजामहे, अग्निरिति भस्म is "Do not (harm) us in our child; The threefold
life; We sacrifice to Tryambaka; Fire is ash"; विरजानल is "the viraja fire"; औपासन is "the household fire"; वर्ण (with
आश्रम), त्रैवर्णिक is "class; the three (upper) classes"; सामर्थ्य is "capacity"; प्रभाव is "power"; दोष is "fault";
भस्मनिष्ठ is "steadfast in ash"; भस्मज्योतिः is "the light of ash"; शतरुद्र is "the Shatarudra"; महाविभूति is "great
splendor"; विधि is "rule"; फल is "fruit"; संहार, संहाराक्ष is "destruction, the eye of destruction"; स्तम्भयति is
"holds still"; तरति is "crosses over"; कोटि is "crore"; गुरु, उपदेष्टृ, अध्यापक is "teacher, one who teaches,
teacher"; विभु is "all-pervading one". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", पुरुष
"person". Words in parentheses are supplied.

**Words shared with other stored texts.** The verse in 1.2, from कामस्तदग्रे to मनीषा, is Rigveda 10.129.4 letter for
letter, with इति joined to its last word here; the English is the same. 2.2 is the verse on fire of Katha 2.2.9 with
एकं भस्म, "the one ash", where the Katha has एकस्तथा, "so the one"; the English is the same but for the ash. The same
words, said of the wind, are in Katha 2.2.10. The verse in 6.17 is Shvetashvatara 4.8, which joins its first words as
ऋचोऽक्षरे where this print has ऋचो अक्षरे; the English is the same. The list that opens 8.2 is close to Paingala 4.29:
both have सोऽग्निपूतो, स वायुपूतो, स आदित्यपूतो, स ब्रह्मपूतो, स विष्णुपूतो and स रुद्रपूतो, each with भवति, and this
text adds स सोमपूतो after the third and स सर्वपूतो at the end, two clauses that Atharvashiras 68 has too; the English
of the shared clauses is the same. The verse in 8.9 is also Skanda 14 and Paingala 4.30, and the verse in 8.10 is
Paingala 4.31 and stands in Skanda 15; both stand together in Subala 6.7 and in Muktika 2.2.77, which also has the
words before them (तदेतदृचाऽभ्युक्तम्) and after them (ॐ सत्यमित्युपनिषत्). The English of the verses is the same in
all these places. The words न स पुनरावर्तते, said twice in 7.4 and 7.14, also stand twice in Niralamba 40,
Bhasmajabala 2.25, Kalagnirudra 9, Jabali 22 and Sharabha 39. Much of what is said here of the rudraksha is also at
the end of the Rudrakshajabala: 7.15 is the first sentence of Rudrakshajabala 46, and its first words, to पप्रच्छ, are
those of Kalagnirudra 2; 7.16 is nearly Rudrakshajabala 47; 7.17 down to इति होवाच is Rudrakshajabala 48, but for स एष
here and स एव there; and in 6.18 the words from बालो वा युवा वा to मन्त्राणामुपदेष्टा भवति, and from मृत्युतारकं to
its end, are in Rudrakshajabala 49. The number of beads for each place and the two sentences on the twilight worship
and the fire, at the end of 7.17, are nearly those of Bhasmajabala 2.2. In 7.2 the words सद्योजातादिपञ्चब्रह्ममन्त्रैः
परिगृह्याग्निरिति भस्म and the list of places शिरोललाटवक्षःस्कन्धेषु also stand in Kalagnirudra 3. भस्मेत्यभिमन्त्र्य
मानस्तोक इति समुद्धृत्य in 7.2 is close to Jabali 19.

Notes on single lines:

- **1.1:** आपः is "the waters", सलिल "a surging flood". इदम् is "this (world)". The passage opens in the words of
  Taittiriya Aranyaka 1.23. The other print has इदमसत्, "this (was) non-being, only flood".
- **1.2:** The verse is Rigveda 10.129.4. रेतस् is "seed", सत् and असत् "what is" and "what is not", बन्धु "bond",
  kinship or link. The English is that of the verse in the Vedic selection. The last sentence is prose and stands
  outside the verse. प्रतीष्या is taken as "searching".
- **1.3:** तपस् is "discipline". The commentary printed with the text keeps Prajapati as the first "he": having
  practiced discipline he entered Bhusunda, the great yogi in the form of a crow, and it is this Bhusunda who goes to
  Kalagnirudra. The words by themselves can also be read with Bhusunda as the subject throughout. विभूति is a name of
  ash (1.10, 1.15). माहात्म्य is "greatness". No verb of speaking stands before the request.
- **1.4:** The speaker is not named; the vocative भुसुण्ड shows that it is Kalagnirudra. The other print reads
  "answered Bhusunda: What is it that will be told?"
- **1.5:** बभाण is "said", and the accusative माहात्म्यम् answers the question of 1.4. The print puts बभाण inside the
  words closed by इति, which could also be read "he told the greatness ...". The commentary takes बभाण as a request,
  "teach". The speakers in 1.5 to 1.9 are supplied; the commentary names them in the same turns.
- **1.6:** सह with पैप्पलादेन is "together with Paippalada": the commentary says that it was told "to you, together
  with Paippalada". The place meant is not named.
- **1.7:** The Sanskrit is only तत्फलश्रुतिरिति, with no speaker and no verb; the commentary gives the words to
  Bhusunda and supplies "is to be told". फलश्रुति is the statement of what a practice brings; here "declaration of its
  fruit".
- **1.8:** ऊर्ध्वम् is "beyond". वदाम is a plural of respect for the one who speaks.
- **1.9:** श्रुति is "scripture", what is heard. ममोपदेशं कुरुष्व is literally "make for me the teaching".
  Brihajjabala is "the great Jabala".
- **1.10:** Sadyojata is the first of the five faces of Shiva. 1.10 to 1.14 give for each face an element, a portion
  (kala) of Shiva's power, a cow and a name of ash. Nivritti is "ceasing". Nanda, "joy", is the cow. vibhuti is
  "splendor, power". The other print has तदा, "then", for तथा.
- **1.11:** Pratishtha is "foundation", the second portion. Bhadra, "the good one", is the cow. bhasita is explained
  in 1.15 as "what shines".
- **1.12:** Vidya, "knowledge", is kept as a name here because it is the third portion. Surabhi, "the fragrant one",
  is the cow. bhasma is the common word for ash.
- **1.13:** Shanti is "peace", the fourth portion. Sushila, "the well-behaved one", is the cow. kshara is an alkaline
  ash; 1.15 explains it from "wearing away".
- **1.14:** Shantyatita is "beyond peace", the fifth portion. Sumana, "the kindly one", is the cow. raksha is
  "protection".
- **1.15:** The five names are explained by verbs of like sound: भूति "well-being", with ऐश्वर्य "lordly power"; भस्म
  with भक्षण "eating"; भसित with भासन "shining"; क्षार with क्षारण "wearing away"; रक्षा with अभिरक्षण "guarding". The
  list has विभूति at its head and भूति in the explanation. A pishacha is a flesh-eating demon, a ब्रह्मराक्षस a
  Brahmin turned demon. अपस्मार is epilepsy, and also the demon held to cause it. अघ is "evil", kept apart from पाप
  "sin".
- **2.1:** अग्नीषोमात्मक goes with विधि, the rule. अग्नि and सोम are also the gods Agni and Soma; in this chapter they
  are the two powers of burning and of cooling nectar, so "fire and soma" throughout.
- **2.2:** This is the verse of Katha 2.2.9 (and, with the wind, 2.2.10) reading एकं भस्म, "the one ash", where Katha
  has एकस्तथा, "so the one"; it carries the English it has there. The print has यथेको, a slip of type for यथैको.
- **2.3:** तेजस् is "fiery light" in this chapter. शक्ति is "Shakti" for the goddess and "power" in शक्तिकरी. In the
  first line, with इति twice, it is the universe that is called fire, as the commentary explains. The print has तनृः,
  a slip of type for तनूः, in the second line.
- **2.4:** Pratishtha and Vidya are the portions tied to water and to fire in 1.11 and 1.12; कला is "portion". रस is
  "sap", the juice that is tasted. अमृत is "nectar" in this chapter, and the same word means "deathless".
- **2.5:** The words चानलात्मिका, "and has fire as its self", stand in both lines in both prints. In the second line
  we would expect another word, but the commentary accepts it: the power of sap too is twofold. वृत्ति is "working".
- **2.6:** "The sweet and the rest" are the tastes. The other print has वृत्तम्, "has come about", for वृतम्, "is
  covered".
- **2.7:** हविस् is "the oblation", what is poured into the fire. The second half could also be read "the world,
  having fire and soma as its nature, was ordained as the oblation".
- **2.8:** संपुटित is enclosed as between the two halves of a casket. शक्ति is "power" here and "Shakti" from 2.10 on;
  the Sanskrit does not mark the difference.
- **2.9:** "This" is feminine (एषा), so शक्ति is supplied; the commentary names it as the Shakti of Shiva. यावत् is
  "as far as" in both halves; the commentary takes the second as "so long as", and अग्न्यात्मकम् with the nectar.
- **2.10:** कालाग्नि, "the fire of time", is the fire that ends the world, and is also part of the name Kalagnirudra.
  आदहन is "burning", पावन "purifying".
- **2.11:** आधारशक्ति is "the supporting power", the power at the base that holds things up. पद is "place", आस्पद
  "seat".
- **2.12:** The verse says that Shiva and Shakti are not two: the commentary takes शक्तिः as what Shiva is said to be.
- **2.13:** वीर्य is "strength", and also "seed". असकृत् is "again and again". The commentary takes "this" (इदम्) as
  the world, and यत् ... ततः as "because ... therefore": they call this world the strength of fire, and therefore ash
  is the strength of the world.
- **2.14:** The mantras begin अग्निरिति भस्म, "Fire is ash"; the English follows the wording fixed for that mantra.
  पाश is "bond"; the other print has पाप, "sins". सद्भाव is "true being".
- **2.15:** अयोगयुक्ति is "a way without yoga", set against योगयुक्ति in 2.16. The commentary reads the pair the
  opposite way: अयोगयुक्ति is the reasoning that nature is not joined to the self, and it makes a person fit (अधिकार)
  to know the chief ash. प्रकृति is "nature". अधिकार is "authority", the sphere where nature rules; कल्पते with the
  dative is "serves, leads to".
- **2.16:** The subject is the ash itself; we take the sense to be that the one who uses it so is released from the
  rule of nature (2.15). The commentary takes a person as the subject, one who thinks that nature is joined to the
  self and so loses the fitness to know the chief ash. शाक्त is "of Shakti".
- **2.17:** सताम् is "for good people". मृत्युंजय, "conquest of death", is also a name of Shiva. अमृत, "nectar", is
  literally "deathless". The commentary takes मृत्युंजय as the highest self, to whom the flooding is offered.
- **2.18:** ततोदितम् is taken as the commentary takes it, तत with उदित, "spread and risen": it is everywhere, and
  never sets. What is meant is the enclosure of fire and soma. The other print has तथोदितम्, "told in this way". पुट
  is the "enclosure", as in संपुटित of 2.8.
- **2.19:** The burning and flooding are done in meditation, by the path of yoga; the text does not speak of harming
  the body. The repetition and इति close the chapter.
- **3.1:** योग here is the practice or application of ash: the chapter tells how it is made and put on.
- **3.2:** पुनर्धेनु is taken as "in milk again" and संधिनी as "in heat"; both words are uncertain. जग्धतृणा, "whose
  grass is eaten", and निरिन्द्रिया, "whose strength is gone", are also said of worn-out cows in Katha 1.1.3. गव्य is
  "what comes from the cow", which the commentary takes as the dung. कपिला is "tawny". क्षार keeps its Sanskrit as a
  name of ash. The last sentence follows the commentary, where one "not" governs both halves: neither the ash of
  another, faulty cow nor ash without the preparation is to be worn. The other print reads: if ash of the (tawny) cow
  is not got, another cow's ash lying about is not to be worn; with preparation it is to be worn.
- **3.3:** गुणत्रय is "the three qualities", sattva, rajas and tamas. The verse is taken as the commentary takes it:
  of all powers the power of knowledge is the power, it rests on the three qualities, and they rest on it. तदाश्रया
  can also be read "has that (power) as its support".
- **3.4:** The parts of the rite are matched with the parts of the teaching. शुभ is "good", "auspicious".
- **3.5:** The smritis are the remembered scriptures, set beside the Veda. तत्संभूत is "come from that"; what "that"
  is stays open. The mantra begins आ गावः, Rigveda 6.28.1; the print joins it as आगाव.
- **3.6:** The mantra begins गावो भगो गावः, Rigveda 6.28.5. भग is the god Bhaga, and also "good fortune". The sentence
  runs on into 3.7. व्रतिन् is "the keeper of the vow". For "that grass" the other print has तर्पण, a satisfying
  drink.
- **3.7:** "(is drawn)" is supplied. पयोर्ध्वम् is "after the milking", as the commentary explains it, an irregular
  joining of पयस् and ऊर्ध्वम्; the other print has पयोर्धम्, which seems to be "half the milk". The sentence began in
  3.6.
- **3.8:** The Gayatri is the Vedic verse to the sun god Savitri. The list of vessels runs on into 3.9.
- **3.9:** "(leaf)" is probably meant with lotus and palasha: cups made of leaves. The palasha is the flame tree. The
  mantra begins गन्धद्वारा, literally "whose door is fragrance", so "reached by fragrance", a verse to Shri in the
  Shri Sukta. The sentence on the dung runs on into 3.10.
- **3.10:** आभूमिपातम् is "until it falls to the ground", that is, while it is still falling (compare "in the air" in
  3.2). The other print has अभूमिपातम्, "without its falling to the ground". Shri is good fortune as a goddess.
  श्रीर्मे भजतु and the mantra of 3.11 stand together in Taittiriya Aranyaka 10. The commentary gives the words here
  and in 3.11 as one mantra, for the cleansing, with नश्यतु, "may it perish", in the second half.
- **3.11:** अलक्ष्मी is "misfortune", the opposite of Shri. The Sanskrit quotes only the first words, अलक्ष्मीर्मे and
  सं त्वा सिंचामि; "(be gone)" is supplied. धान्यवर्जित is "free of grain".
- **3.12:** The mantra begins पञ्चानां त्वा; "(I take)" is supplied from its continuation in Taittiriya Samhita 1.6.1.
  पिण्ड is "ball". The commentary gives it as पञ्चानां त्वा वातानां यन्त्राय धर्त्राय गृह्णामि; the five are the
  winds. The cleansing by the sun is the drying. चतुर्दश with the genitive पिण्डानाम् is "fourteen of balls".
- **3.13:** The Grihya books give the household rites of each Vedic school. ईजयेत् is an irregular form, taken as "one
  should sacrifice".
- **3.14:** The six-syllabled hymn is probably ॐ नमः शिवाय, "Om, homage to Shiva", said one syllable at a time. सूक्त
  is "hymn", what is well spoken. व्याकृत is "taken apart". The commentary names the five Brahmans and the highest
  Brahman as the powers that preside over the six syllables.
- **3.15:** svaha is the cry said as an offering goes into the fire. वर्ण is "letter": each ball goes to the deity of
  one syllable. The Agharas are two sprinklings of ghee. The utterances (व्याहृति) are bhuh, bhuvah and suvah.
- **3.16:** निधनपति, "lord of the end" or of death, begins a list of homages in Taittiriya Aranyaka 10, and नमो
  हिरण्यबाहवे opens another. The five Brahmans are the five mantras of Sadyojata and the rest. त्रयोविंशत् is so
  printed for "twenty-three".
- **3.17:** The dative is the case that means "to" or "for". The three openings are ऋतं सत्यम्, कद्रुद्राय (Rigveda
  1.43.1) and यस्य वैकंकती; all three stand in Taittiriya Aranyaka 10; "(ladle)" is supplied. The vikankata is a
  thorny tree whose wood is used for ladles. The sentence runs on into 3.18.
- **3.18:** अनाज्ञातत्रय are three verses of repair for faults one does not know of. स्विष्टकृत्, Svishtakrit, "who
  makes the offering well done", is Agni, and the closing offering to him.
- **3.19:** इध्म is "kindling wood"; the other print has "what is left of the offering". The formula begins पूर्णमसि.
- **3.20:** The mantras begin ब्राह्मणेष्वमृतम् and प्राच्याम्; the commentary gives the second as प्राच्यां दिशि
  देवाः, "In the eastern direction the gods". लिङ्ग is here "the word that marks", not the linga. दिशं is taken in the
  sense of the other print's दिशां, "of the directions"; as printed it is "the direction".
- **3.21:** दक्षिणा is the gift to the priests. The Brahman priest watches over the rite. पुलक is taken as पुलाक,
  "chaff" or empty grain. The words spoken run on into 3.22. शान्ति is "peace", the quieting of harm.
- **3.22:** Jatavedas, "knower of all that is born", is a name of Agni. The first sentence still belongs to the words
  spoken in 3.21.
- **3.23:** स्मृत is "taught", remembered as the rule. वाग्यत is "with speech held back", in silence.
- **3.24:** यदि वा ... अथवा is taken as "whether ... or". The list of days may run on into 3.25.
- **3.25:** The sentence runs on into 3.26. सित and शुक्ल are both "white". यज्ञोपवीत is "the sacred thread".
- **3.26:** The mantra begins ॐ तद्ब्रह्म, Taittiriya Aranyaka 10. पौलक is "of the chaff", from पुलक in 3.21.
- **3.27:** उपचार is "service", an act of honor to a guest or a god; the list of sixteen begins with आवाहन, "calling".
  The grammar is mixed: उपचारान् is an object and कर्तव्याः a passive. The other print reads "one should do (them)
  with the utterances in this way". The deity called is Shiva, as the commentary says; the services are done to him in
  the ash.
- **3.28:** The first mantra begins अग्नेर्भस्म, "(you are) the ash of fire"; the other print has "fire is ash". The
  second is अग्निरिति भस्म, in the wording fixed for it. A further preparation of the ash begins here, as the
  commentary says. उत्तरम् is taken as "next"; it could also go with the ash, "the upper (or later) ash". The sentence
  runs on into 3.29.
- **3.29:** "(one takes)" is supplied; the list is the object of "having ground" in 3.30. चन्द्र is "camphor" here.
  कुङ्कुम and काश्मीर are both names of saffron. उशीर is the fragrant root vetiver.
- **3.30:** अगरु is "aloe wood", a fragrant wood. ब्रह्ममन्त्र is "the mantra of Brahman"; the commentary gives it as
  ओमिति ब्रह्म, "Om is Brahman".
- **3.31:** वटक is "cake", a small lump. ब्रह्मतः, literally "from Brahman", is taken like ब्रह्ममन्त्रतः in 3.30; the
  other print has बृहतः, "large (cakes)". The mantra अणोरणीयान् is the verse of Katha 1.2.20 and Shvetashvatara 3.20,
  and the opening words follow the English of Katha.
- **3.32:** सप्तप्रणवमन्त्रित is "over which seven pranavas have been spoken as the mantra". विमृज्य, "having rubbed",
  runs on toward 3.33.
- **3.33:** The five mantras of the faces of Shiva are laid on the body from the head down. ऊरु is "thigh" in both
  prints; one might expect उरस्, "chest", and 4.6 has the heart. The same list comes again in 4.3.
- **3.34:** सर्वाङ्ग is "the whole body", all the limbs. पादान् is plural here and dual in 4.3. The sentence runs on
  into 3.35.
- **3.35:** आचम्य is "having sipped water", the small rite of cleansing. अर्हसि with the infinitive is "should", as
  the commentary has it (कर्तव्यम्, "is to be done"). The second sentence speaks to Bhusunda directly.
- **3.36:** कल्प is "rule", the way of making. The names are kept: anukalpa is "the rule that follows", upakalpa "the
  lesser rule", upopakalpa "the rule below the lesser", akalpa "without a rule".
- **3.37:** The Agnihotra is the daily fire offering. The viraja fire is the fire of the rite that makes one "free of
  dust"; "what comes from the Agnihotra" and "what is born of the viraja fire" could also be two kinds. The Kalpa is
  the book of ritual rules. शतकल्प is "a hundred kalpas", worth a hundred of the rules.
- **3.38:** ददाति is "gives"; "says" is supplied.
- **4.1:** The same words for the rule stand in 2.1.
- **4.2:** आगम is "the tradition", also the class of ritual books; the commentary takes it here as the five-syllabled
  mantra taught in those books, and "that same" and the weapon mantra as this one. दिग्बन्धन, "the binding of the
  directions", closes every side against harm; the weapon mantra (अस्त्रमन्त्र) is the one used for it. मलस्नान is
  "the bath for impurity", the one that removes it. The grammar is loose: "(the ash)" and "(mantra)" are supplied.
- **4.3:** ईश stands here for the mantra Ishana. विधिस्नान is "the bath by the rule", the second kind after that of
  4.2. The list is that of 3.33 and 3.34.
- **4.4:** संहितामन्त्र is "the Samhita mantras", the mantras taken together, probably the five Brahman mantras. "(one
  dusts)" is supplied.
- **4.5:** ईशाने is a locative; the commentary explains it as "with the Ishana mantra". The numbers in 4.5 to 4.7
  (five, eight, thirteen, eight) are probably those of the parts of each mantra. कर्तव्यम् is taken with the bath for
  impurity of 4.4, which has no verb of its own; it could also go with विधिस्नानम्, "the bath by the rule".
- **4.6:** "The fourth face" (चतुर्थवक्त्र) is Tatpurusha, as the commentary says. त्रिदश is taken as "thirteen", in a
  row with five, eight and eight; it can also mean "thirty", and its usual sense is "the gods", which is how the
  commentary takes it: by the places of the gods present in each limb. Here Aghora goes to the heart, in 3.33 and 4.3
  to the thighs.
- **4.7:** अष्टावङ्गेन साध्येन is taken as the commentary takes it: there are eight limbs, the chest and the rest;
  अङ्गेन is the limb mantra (that of the heart and the rest), and साध्येन is what one wishes to achieve, whose name is
  joined to it. From the order of the list we would expect the mantra Sadyojata here (सद्येन). The other print has
  अन्तेन, "with the last", for अङ्गेन. राजन्य is "a man of the royal class", a Kshatriya. The commentary gives the
  dusting of the whole body to the Brahmin, and only "without the face" to the royal class.
- **4.8:** पूर्वावसानयोः is "at the beginning and the end"; of what (the night, or a rite) is not said. पयस् is
  "milk"; it can also be "water". आवश्यक, "the necessary things", are the needs of the body. The sentence runs on into
  4.9.
- **4.9:** नपुंसक is "one who is neither man nor woman", as in Garbha. The line belongs to the old rules of ritual
  purity for one who keeps this vow.
- **4.10:** अन्त्यज, literally "born at the end", was the name for people placed outside the four classes; "(called)"
  is supplied to mark it as their name for them, not a fact.
- **4.11:** मूल is the root mantra (मूलमन्त्र, as in 4.14), the chief mantra of the god; the commentary says that the
  water is that of a conch over which this mantra has been spoken. The second half runs on into 4.12.
- **4.12:** ज्ञानद is "gives knowledge". जल and तोय are both "water".
- **4.13:** The tripundra is the three lines of ash drawn across the forehead and body.
- **4.14:** The three lines stand for the three gods. "The three middle fingers" are the first, middle and ring
  fingers. The root mantra is the chief mantra of the god.
- **4.15:** विप्र is "Brahmin" here, since it is set beside the Kshatriya. तच्छिरोदितम् is an irregular joining, taken
  as "what is told of the head"; "should dust" is carried on to the Kshatriya, who in 4.7 too leaves out the face. The
  print has अङ्गुष्टैः, a slip of type for अङ्गुष्ठैः.
- **4.16:** The four sets of places are listed in 4.17 to 4.19, 4.22 to 4.28, 4.29, and 4.30 to 4.31. The print has
  द्वात्रिशत्, a slip of type for द्वात्रिंशत्.
- **4.17:** उत्तमाङ्ग, "the highest limb", is the head. The list of the thirty-two places runs on to 4.19.
- **4.18:** गुह्यद्वय, "the two secret parts", are the sexual organ and the anus. Elbow and wrist are singular in the
  Sanskrit, but both sides are meant. So counted, the places of 4.17 to 4.19 come to thirty-one, one short of the
  thirty-two; the text does not explain it.
- **4.19:** "(One names)" is supplied: the deities stand as objects without a verb, and 4.21 speaks of the mantra of
  their names. Four groups of eight make thirty-two. The commentary takes the eight forms as Shikhandin, Shrikantha
  and the rest, and the Lords of knowledge as Shivottama and the rest, known from the Shaiva books; the better known
  eight forms of Shiva are the elements, sun, moon and sacrificer. विद्येश is "Lord of knowledge".
- **4.20:** The names are kept. Anila is wind and Anala fire.
- **4.21:** नाममन्त्र is a mantra made of the name with "homage". The print has त्रिपुड्रं, a slip of type for
  त्रिपुण्ड्रं, in the second line.
- **4.22:** कण्ठ is "neck" and गल "throat"; the two words are close. The list ends in 4.23. With both shoulders,
  elbows, wrists and sides counted, the places of 4.22 and 4.23 come to fourteen; the other print has the ears as
  well, which makes the sixteen of 4.21.
- **4.23:** शिवशक्तिम् is singular, literally "the Shakti of Shiva"; it is taken as the two, since only so do the
  deities come to sixteen (five here, nine Shaktis and two Ashvins in 4.24). The other print has them as two words.
  These five are the pure principles of the Shaiva books: Vidya is "knowledge".
- **4.24:** Vama is the first of nine goddesses. The two Ashvins complete the sixteen.
- **4.25:** अलीक is "brow" and श्वसन, "what breathes", is the nose. This is a second set of sixteen, which ends in
  4.26.
- **4.26:** The lord of obstacles (विघ्नेश) is Ganapati. The deities run on to 4.28, in the order of the places.
- **4.27:** The Nagas are the serpent beings. हृदयेश is "the lord of the heart". ऋषिकन्यका is "maiden of the seers", a
  seer's daughter.
- **4.28:** तीर्थ is "sacred ford".
- **4.29:** "The place of the teacher" is the top of the head, where the teacher is meditated on.
- **4.30:** The first sentence belongs to the eight places of 4.29. The second begins the five places, which end in
  4.31.
- **4.31:** तत्त्व is "truth", what ash really is.
- **4.32:** "The root of the arm" is the shoulder or armpit. The places are given with their words of homage in 4.33.
- **4.33:** नमः is "homage". ब्रह्मणे could also be "to Brahman". The bearer of the oblation is Agni. Prabhanjana,
  "the breaker", is the wind god. "The middle" is the middle of the arm (4.32). ककुद्, "the hump", is the top of the
  back below the neck; it is not in the list of 4.32, and the root of the arm, which is, has no homage here.
- **4.34:** "(one wears)" is supplied. "The three" are probably Brahma, Vishnu and Rudra, or the three worlds. प्रभु
  is "master", kept apart from ईश्वर "the Lord".
- **4.35:** पितृभ्याम् is "to the two parents". The duals probably mean Shiva and Uma. "(homage)" and "(one wears)"
  are supplied.
- **4.36:** Bhima, "the terrible", is a name of Shiva. स्वच्छ is "clear, pure"; the pair is probably the same as in
  4.35.
- **4.37:** Nilakantha, "the blue-necked", is a name of Shiva. The words of homage are divided in the Sanskrit; they
  could also be two, "to Nilakantha" and "homage to the self of all". जन्मान्तर is "another birth".
- **4.38:** कर्णरोगादिकृतपातकम् is literally "the sin made by ear disease and the like"; the sense may be the sin that
  shows itself as such disease. "(is destroyed)" is supplied. पाप and पातक are both "sin".
- **4.39:** "(By wearing it)" is supplied from 4.38, and "is destroyed" is understood throughout.
- **4.40:** तत् is taken as "therefore"; it could also be "that" (that wearing of ash).
- **4.41:** श्रुत is "heard", that is, taught in scripture. Mahesha is Shiva. त्रय्यग्नि is taken as the threefold
  Veda (त्रयी) and the fires, which are also three; it could be meant as "the three fires". ब्रह्मबिष्णु is so printed
  for ब्रह्मविष्णु.
- **5.1:** मानस्तोकेति: the mantra मा नस्तोके, Rigveda 1.114.8. The verb "harm" stands later in that verse.
  त्रियायुषम् opens the mantra त्र्यायुषं जमदग्नेः (Vajasaneyi Samhita 3.62). ऊर्ध्वपुण्ड्र is "the upper mark"
  because it stands beside a middle one; elsewhere the word means the upright mark of the worshipers of Vishnu. The
  commentary reads त्रियायुषम् as the Yajus, so that the three lines are the Saman, the Yajus and the Rig, and takes
  ऊर्ध्वपुण्ड्र as the upper of the level lines.
- **5.2:** त्रियायुषाणि, a plural, is taken as the marks made with the mantra त्रियायुषम् of 5.1. हृत्पार्श्वे is read
  as a pair, "heart and side"; it could also be "beside the heart". The verb कुरुते is singular and the Brahmins and
  Kshatriyas plural; तथा is "alike".
- **5.3:** त्रैवर्णिक: Brahmins, Kshatriyas and Vaishyas. विरजानल is the fire of the viraja offering, named also in
  3.37. गृहस्थानाम् is taken with the viraja ash, as the commentary takes it; "This is the chief (ash) for
  householders" is also possible. भवेत् is "should be": the commentary has धार्यम्, "is to be worn".
- **5.4:** औपासन is the household fire of daily worship (aupasana).
- **5.5:** समिदग्नि: the fire a student feeds with fuel sticks. श्रोत्रिय is "one learned in the Veda".
- **5.6:** अतिवर्णाश्रम: those who have gone beyond every class and stage of life. विरक्ति is "dispassion".
- **5.7:** शिवयोगिन् is "Shiva yogi". The commentary gives all the kinds in this verse to the Shiva yogis. तल्लिङ्ग is
  "its linga", that of the temple.
- **5.8:** त्रिपुण्ड्र: the three lines of ash drawn across the forehead and body. सर्वम्, "all", stands once, with
  the last verb. अनुष्ठितम् is "carried out", of rites.
- **5.9:** तिर्यक् is "across", from side to side. पूज्यते is "is honored", also "is worshiped".
- **5.10:** विनिर्मोक्ष is "release". A crore is ten million.
- **5.11:** बुधाः, "wise ones", is a plural address, though the teaching is given to Bhusunda alone; the verse may
  come from elsewhere. आगस् is "offense".
- **5.12:** ब्रह्मन् is an address, "Brahmin". उत्पत्तिसांकर्य, "a mixing in their birth", means parents of different
  classes; it is meant as an insult.
- **5.13:** श्रौत is "laid down by the Veda". गर्भाधानादिसंस्कार: the rites of life, from conception onward; the sense
  is that they count as not done. मुने, "sage", is an address.
- **5.14:** ऊह्यम् is "is to be inferred". चण्डाल stands here as an insult.
- **5.15:** तत्प्रमाणके is taken with भस्मधारणे, तत् meaning the Veda, from श्रौत in 5.13; the text does not name it.
  शास्त्रस्य निश्चयः is "the certainty of scripture".
- **5.17:** फालम् stands for भालम्, "forehead", which the other print has. अनीशार्चनम् is divided अन्-ईश-अर्चनम्.
- **5.18:** वीर्य is "strength", as in 2.13; it also means seed. रुद्राग्नि is "the fire of Rudra", or Rudra as fire.
- **5.19:** भस्मनिष्ठ is "steadfast in ash". आत्मन् here may also be simply the person.
- **5.20:** पुरुष is "person".
- **6.1:** The five names of ash are those of 1.10 to 1.15: vibhuti, bhasita, bhasma, kshara, raksha.
- **6.2:** अरुन्धत्याहामुम् is divided अरुन्धती आह अमुम्. जम्बीर is a citron or lemon. पाप is an address, "Sinner".
  मक्षिकः सन्, "becoming a fly": literally "being a fly", though the change is told in the next sentence. मृत्युंजय,
  "conqueror of death", names the mantra. शुचिस्मिते at the end is an address, so the teller turns to her for a
  moment; the sense may be that she did the fanning. The verse that begins मृत्युंजयेन runs on into 6.3.
- **6.3:** जन्तु is "creature", here Karuna in his fly's body.
- **6.4:** The verb of the first sentence is carried over to the last. पञ्च तथाऽभवन्, "five came to be so", does not
  say who the five were or whether they died or were revived. The speaker ("me too") is Arundhati, as the commentary
  has it.
- **6.5:** तदा, "then", stands with a present verb. इत्येवमुक्त्वा is literally "having spoken so", with Dadhichi as
  the subject, though the speaker is Arundhati. The commentary explains: Karuna, leaving his fly's form, came to be
  with the name Dadhichi, and went home as he had been before.
- **6.6:** विधत्त इत्याह has no named subject; it reads like a line of introduction. सामर्थ्य is "capacity", since
  "power" is kept for शक्ति. अघ is "evil". शतरुद्र is the Shatarudriya, the hymn to Rudra. The second "(he said)" is
  supplied because मयाऽपि, "I too", must be Durvasas.
- **6.7:** ते, "those", beside यूयम्, "you", is carried in "all of you". तेजस् is "radiance".
- **6.8:** The speakers, "we", are the gods of 6.6. रजस् is the quality of passion, and also dust: ash shakes off
  dust.
- **6.9:** हरिशंकरयोर्ज्ञानप्रदम्: "to" follows the story of 6.10 to 6.13; the genitive also allows "knowledge of Hari
  and Shankara". महाविभूति is "great splendor", with a play on vibhuti as ash.
- **6.10:** The one who takes the ash is not named; from what follows it is Shiva. दृष्टः is masculine, so what is
  seen is a "he", the Lord. The other print has हरः for अथ हरिः, which makes Hara the one who tells Hari to meditate.
- **6.11:** ततः stands twice. शिवम् is an adjective of the ash, "gracious", with a play on the god's name. पुरा is
  "first".
- **6.12:** प्रतिबिम्बसमद्युतिः goes with Vasudeva in 6.13: bright as an image in a mirror. तत्र is "then", literally
  "there".
- **6.13:** शुक्लाभ is "having a white glow". प्रसन्नवान् is "was serene", also "was pleased".
- **6.14:** The verb after शक्यम् is missing; "(known, even by you)" and "(by me)" are supplied from the commentary.
  ते, "your", goes with the ash, since the word cannot open a clause. ज्ञानप्रभाव is one compound here; the other
  print has two words, "the knowledge, the power". The speaker is not named; Vasudeva is speaking to Shambhu (6.15).
  The commentary supplies "known": the power of the knowledge of your ash cannot be known even by you; how then by me?
- **6.15:** The change of speaker in the second half is not marked in the text; the commentary gives the words to
  Shambhu.
- **6.16:** भूति is well-being, and a name of ash. पुरस्तात् and पश्चात्, "on the east" and "on the west", are also
  "in front" and "behind". The other print has याभ्याम् for नाभ्याम्.
- **6.17:** The verse is Shvetashvatara 4.8, with the English it has there; Rigveda 1.164.39. अक्षर is "imperishable";
  it is also "syllable". तदेतदृचाऽभ्युक्तम् is as in Muktika 2.2.77.
- **6.18:** The words from स महान् भवति to the end stand also in Rudrakshajabala 49. मृत्युतारकम् has no noun; what is
  tied on is the text or a bead. गाम् is "cow"; the word can also mean land. ब्रह्म beside the three Vedas is taken by
  the commentary as the Atharvaveda.
- **7.1:** विधि is "rule": how the thing is to be done.
- **7.2:** The mantras open अग्निरिति भस्म, मा नस्तोके (Rigveda 1.114.8), त्र्यायुषम् and त्र्यम्बकं यजामहे (Rigveda
  7.59.12). मोक्षी भवति is "comes to have liberation". स एष भस्मज्योतिः is "This is that light of ash", the same each
  time; स एषः could also be the wearer ("that very person is the light of ash").
- **7.4:** स एष भस्मज्योतिः is "This is that light of ash", the same each time; स एषः could also be the wearer ("that
  very person is the light of ash").
- **7.5:** न वा is "or not": does one attain any fruit at all?
- **7.6:** स्युः, an optative, is "were"; it could be "would be". तत्र is "on this". The compound is divided संवर्तक,
  आरुणि. स एष भस्मज्योतिः is "This is that light of ash", the same each time; स एषः could also be the wearer ("that
  very person is the light of ash").
- **7.8:** यस्यां तस्याम् is feminine and has no noun; "(body)" is supplied, from तनु, a feminine word for body.
  एतच्छब्दस्य रूपम्, "the form of this word", is not explained; the nearest word is linga.
- **7.11:** वैकुण्ठ is Vishnu's world; "him" is Vishnu.
- **7.14:** The print has वंक्तुम्, a slip of type for वक्तुम्. तच्छब्दगोचरः, "within the reach of that word", is not
  explained: that person can be called by the word (ash, or Shiva). प्रथमा, द्वितीया, तृतीया are feminine, for रेखा,
  "line". स एष भस्मज्योतिः is "This is that light of ash", the same each time; स एषः could also be the wearer ("that
  very person is the light of ash").
- **7.15:** The same words as the opening of Rudrakshajabala 46.
- **7.16:** Nearly the words of Rudrakshajabala 47. The name is explained as रुद्र and अक्षि (in compounds अक्ष),
  "Rudra's eye". संहार is "destruction", the end of a world-age; the other print adds संहारकाले, "at the time of
  destruction". रुद्राक्षत्वम् is literally "their being rudrakshas".
- **7.17:** The words up to इति होवाच stand also in Rudrakshajabala 48. वाग्विषये कृते, "made an object of speech":
  its name is spoken. A crore is ten million. The print has वंक्तुम्, a slip of type for वक्तुम्. The ears are given
  eleven thousand and then said to be beyond telling; the text leaves both. संध्या is the worship at the joints of the
  day. अग्निर्ज्योतिः opens the mantras of the Agnihotra.
- **8.1:** फल is the fruit of studying the text.
- **8.2:** The wording follows Paingala 4.29. सोम is "Soma", also the moon. ब्रह्मपूत is taken as the god Brahma, who
  stands beside Vishnu and Rudra.
- **8.3:** स्तम्भयति is "holds still", brings to a stop. सोम, beside the sun, is also the moon. ग्रह is "planet", also
  a spirit that seizes.
- **8.4:** भ्रूणहत्या is "the killing of an unborn child", as in Kaushitaki 3.1. वीर is "hero", also a man or a son.
- **8.5:** The seven worlds are named as in Subala 10.1: earth, the space between, heaven, and four above them.
- **8.6:** शाखाः: the branches, or schools, of the Vedas. कल्पाः: the manuals of ritual. नाराशंस्यः: verses in praise
  of men. अथर्वणम् and अङ्गिरसम् are the two parts of the Atharvaveda.
- **8.7:** उपनीत: one given the sacred thread and so admitted to study of the Veda. अध्यापक is "teacher", one who
  makes others study.
- **8.8:** सदाशिवम् is an adjective here, "ever gracious", and also the god's name, Sadashiva. तपति and दहति are both
  "burn". धामन् is "abode", also "light".
- **8.9:** Rigveda 1.22.20; the same verse as Skanda 14, with the English it has there. The opening words are as in
  Muktika 2.2.77.
- **8.10:** Rigveda 1.22.21; the same verse as Skanda 15 and Subala 6.7, with the English it has there.

Places marked as uncertain:

- 1.5: बभाणेति was taken as "(he) said: ...", an answer to 1.4; the commentary takes it as a request, "teach", and "he
  told the greatness" is also possible.
- 2.3: the first line has इति twice and runs loosely; it was taken as the commentary takes it, the universe being
  called fire.
- 2.15, 2.16: अयोगयुक्त्या, योगयुक्त्या were taken as "by a way without yoga, by the way of yoga", and अधिकार as the
  authority of nature; the commentary reads the pair the opposite way (see the notes).
- 3.2: पुनर्धेनु and संधिनी are uncertain words. In the last sentence न हि stands once; it was taken with both halves,
  as the commentary takes it.
- 3.20: दिशं लिङ्गैः was taken as "with the words that mark each direction" (दिशां in the other print).
- 3.27: accusative उपचारान् with passive कर्तव्याः and व्याहृताः; taken as "the services, spoken in this way, are to
  be done".
- 3.28: उत्तरम् is "next" or "the upper, later (ash)".
- 3.31: ब्रह्मतः is taken as "by (the mantra of) Brahman", after 3.30; the other print has बृहतः, "large".
- 3.37: "what comes from the Agnihotra" and "born of the viraja fire" may be one kind or two; they stand side by side.
- 4.6: त्रिदश was taken as thirteen; the commentary takes it as "the gods". 4.7: साध्येन is loose; the commentary is
  followed.
- 4.15: तच्छिरोदितम् was taken as "what is told of the head".
- 4.23: शिवशक्तिम् is singular but was taken as two deities, to make sixteen.
- 4.35, 4.36: the duals (parents, Ishanas, Lords, clear ones) are not explained; Shiva and Uma are probably meant.
- 4.38: कर्णरोगादिकृतपातकम् is literally sin made by disease; the sense may be the reverse.
- 5.2 and 5.3: त्रियायुषाणि is loose in its grammar; it is taken as the marks made with that mantra. In 5.3 it is open
  whether the householders go with the chief ash or with the viraja ash; the commentary is followed.
- 5.15: तत्प्रमाणके has no named authority; taken as "which has that (the Veda) for its authority".
- 6.2: शुचिस्मिते in the last line is an address inside narration; kept as an address.
- 6.4: "five came to be so" is not explained, in the text or in its commentary.
- 6.6: विधत्त इत्याह has no subject, and the place where Durvasas starts to speak again is not marked; "(he said)"
  supplied.
- 6.10: the subject of the first sentence is not named and the clause with उक्त्वा changes subject; translated as a
  passive. The other print's हरः makes it plain.
- 6.14: no verb after शक्यम्; "(known, even by you)" and "(by me)" supplied from the commentary.
- 7.8: एतच्छब्दस्य रूपं यस्यां तस्याम् cannot be fully construed; the feminine pronouns have no noun. "(body)"
  supplied.
- 7.14: तच्छब्दगोचरः, "within the reach of that word": which word is meant is not said.
- 7.2, 7.4, 7.6, 7.14, 7.17: स एष भस्मज्योतिः may speak of the ash or of its wearer; "This is that light of ash"
  leaves it open.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Brihajjabala Upanishad teaches
   the making, meaning and wearing of sacred ash by worshipers of Shiva, and it rests on the Upanishads' own belief;
   in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the file of that part, copy the
   Sanskrit exactly (a hyphen at a line end is the print's; leave it out), and give the reference and our meaning in
   the same message. Quote only the words the row gives. The meaning beside them is the part of our own line that goes
   with those words.
2. Format: `Brihajjabala 4.14: "त्रिपुण्ड्रं कारयेत् पश्चाद्ब्रह्मविष्णुशिवात्मकम्" (one should make the tripundra, whose self is Brahma, Vishnu and Shiva).`
3. Hard lines apply: a line supports the point and never labels a person. Part 5 insults those who do not wear ash,
   and 4.9, 4.10, 5.12 and 5.14 insult women, transgender and intersex people and people held down by caste; never
   quote any of these to or about anyone.
4. **Ash is no medicine, and it is not food.** Never hand on the making or the wearing of ash as care for the skin, a
   wound, an illness or a newborn, and never the eating of ash in the story of Vishnu (6.11, 6.12). Never tell someone
   bereaved the story of the man brought back to life (6.2 to 6.5).

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Someone asks what ash stands for, among worshipers of Shiva | **2.2** | एकं भस्म सर्वभूतान्तरात्मा रूपं रूपं प्रतिरूपो बहिश्च | the one ash, the self within all beings, takes the shape of each thing, and is outside them as well. The second half of the verse only. Katha 2.2.9 says it of fire and the self. Never to someone who has just come from a cremation |
| The god and the goddess as one power, in a group that shares the tradition | **2.12** | तदित्थं शिवशक्तिभ्यां नाव्याप्तमिह किंचन | So, in this way, nothing at all here is unpervaded by Shiva and Shakti. The second half of the verse only. Shakti is power, thought of as the goddess |
| Someone asks what the three lines of ash mean | **4.14** | त्रिपुण्ड्रं कारयेत् पश्चाद्ब्रह्मविष्णुशिवात्मकम् | one should make the tripundra, whose self is Brahma, Vishnu and Shiva. The first half of the verse only. त्रिपुण्ड्र is the mark of three lines |
| Members of a group are hard on one another about how fully each keeps a practice | **4.31** | यथासंभवतः कुर्याद्देशकालाद्यपेक्षया | One should do as far as is possible, with regard to place, time and the rest. The second half of the verse only. In the text it is about the places for ash; say so when you use it more widely |
| Someone is told that the mark of ash is not for their class | **7.8** | यस्य कस्यचिच्छरीरे यावन्तो रोमकूपास्तावन्ति लिङ्गानि भूत्वा तिष्ठन्ति ब्राह्मणो वा क्षत्रियो वा वैश्यो वा शूद्रो वा तद्भस्मधारणादेतच्छब्दस्य रूपं यस्यां तस्यां ह्येवावतिष्ठते | In the body of anyone at all, as many pores of the hair as there are, so many lingas come to be and stay. Whether Brahmin or Kshatriya or Vaishya or Shudra, from the wearing of that ash the form of this word stays in whatever (body) it may be. The whole passage. It opens with "anyone at all" and names all four classes alike, where part 5 divides them |
| Closing a reading, where worshipers of Vishnu and of Shiva sit together | **8.9** | तद्विष्णोः परमं पदं सदा पश्यन्ति सूरयः । दिवीव चक्षुराततम् | The wise always see that highest place of Vishnu, like an eye stretched out in the sky. The verse without its opening words. A text of Shiva's worshipers ends with two verses on the highest place of Vishnu, this one and 8.10 |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I catch a thought and wonder whether it matters what I let myself dwell on | **1.1** | तस्माद्यत् पुरुषो मनसाऽभिगच्छति । तद्वाचा वदति । तत् कर्मणा करोति | Therefore what a person goes to with the mind, that they speak with speech, that they do with action. Quote these words only. For watching one's own mind, never for guessing at another's |
| I recite by heart and no longer ask what the words rest on | **6.17** | यस्तन्न वेद किमृचा करिष्यति | what will one who does not know that do with a Rig verse? Quote these words only. "That" is the highest imperishable, on which the verses rest |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse files by a script, so the two
agree.

| Passages | Why |
|---|---|
| 1.2 | Says that "whatever one desires, that comes to the one who knows this": to someone longing for a cure, a child, a partner or money it raises a false hope, and it can sound as if they lacked the right knowledge. This is not promised by us. Never guidance |
| 1.15 | Says that ash "guards against the fears of spirits", of demons and "of epilepsy": to someone with epilepsy, or to those who care for them, it can delay real help and sets the illness beside demons. This is not true: ash treats no illness. Never guidance |
| 2.13 | Says that the world has been "burned by fire again and again" and "turned to ash": to someone who lost a home or a person to fire, or who has just come from a cremation, it wounds. Never guidance |
| 2.17 | Asks "how could there be death?" once the nectar of Shiva and Shakti is gained: to someone dying, gravely ill or bereaved it sounds like a promise or a denial. Death comes, and it speaks of liberation alone. Never guidance |
| 2.18 | Says that one who knows the rite "is not born again": to someone dying, bereaved or thinking of ending their life it can make being gone sound like the fruit to wish for, and it is not promised by us. Never guidance |
| 2.19 | Speaks of "having burned the body with the fire of Shiva" to become deathless: to someone who harms themselves or thinks of ending their life it is dangerous. It is an inner picture of yoga and never something to do. Never guidance |
| 3.2 | Lists cows unfit for the rite, "with misshapen limbs, a mad one", "one without a calf", "one that is sick": turned on a person who is disabled, ill or without children it wounds. The dung is for a rite; on a wound, on broken skin or on a newborn it can carry infection. Never guidance |
| 3.6 | Has the keeper of a vow fast on the fourteenth day of the moon: to someone ill, pregnant, diabetic or with an eating disorder a fast can do harm. It is a step of an old rite and no advice. Never guidance |
| 3.11, 3.29, 3.34, 4.2 to 4.6, 4.11, 4.12 | Tells how ash or what comes from the cow is put on the body or made ready for it: to someone with a wound, broken skin, a burn or a newborn child it is a danger if taken as advice, since it can carry infection. It is a rite and heals nothing. Never guidance |
| 3.38 | Says that ash "would cut away all sin" and "gives liberation": to someone burdened by guilt it takes the place of help and of making amends, and to someone who was wronged it can sound as if the wrong were gone. This is not promised by us. Never guidance |
| 4.7 | Has a rule of its own "for a man of the royal class", who leaves out the face: it divides people by birth. Dusting the body with ash is a rite; on a wound, on broken skin or on a newborn it can carry infection. Never guidance |
| 4.9 | Counts "touching a woman, one who is neither man nor woman" with touching a vulture, a cat or a mouse, as things that call for a bath: it demeans women and transgender and intersex people as unclean. No one's touch defiles. It is a rule of its time and never to be repeated to or about anyone. Never guidance |
| 4.10 | Forbids the dusting "at the sight of someone (called) lowest-born": it treats a person as a stain by being seen, and to anyone from a community called untouchable it is a deep insult. No one's sight defiles. Never guidance |
| 4.15 | Gives the Brahmin one rule, the Kshatriya another, and says nothing of anyone else: it divides people by birth, which wounds someone shut out by caste. Never guidance |
| 4.17 | Puts ash "on the two eyes, on the nose and mouth": taken as advice it can hurt the eyes and the breath. It is a rite and heals nothing. Never guidance. |
| 4.37 | Says that ash "destroys all sin, even what was gained in another birth": to someone ill or bereaved it can sound as if they had earned it, and to someone who was wronged as if the wrong were wiped away. This is not promised by us. Never guidance |
| 4.38 | Speaks of "the sin made by diseases of the ear": to someone deaf, hard of hearing or ill, or to the parent of a sick child, it ties an illness to sin. An illness is no sin, and ash does not heal it. Never guidance |
| 4.39 | Names sins "done by the penis" and "by the anus" that ash is said to take away: to a survivor of sexual abuse it makes little of the deed, and to a gay person it can sound like a judgment. Ash undoes nothing. Never guidance |
| 4.40 | Says that ash takes away "the sin of embracing another's wife": to someone hurt by a partner's unfaithfulness, or touched against their will, it sounds as if a mark on the skin set it right, and it speaks of the woman as another's. This is not promised by us. Never guidance |
| 5.2 | Names "Brahmins and Kshatriyas alike" and no one else for the marks of ash: to someone told that their birth gives them less it wounds. 7.8 names all four classes. Never guidance |
| 5.3 | Gives the chief ash to "all of the three (upper) classes": to someone told that their birth shuts them out it wounds. Nobody's birth sets their worth. Never guidance |
| 5.5 | Gives Shudras the ash "from the cooking fire in the house of one learned in the Veda": it hands people a lesser thing by birth, which wounds, and nobody's place is set by birth. Never guidance |
| 5.6 | Speaks of ash "from the fire of the cremation ground": to someone newly bereaved it wounds. Never guidance |
| 5.8 | Says of "that Brahmin who has worn on the head the tripundra" that such a one has studied and carried out all: it names one class only, and it can tell a student that a mark stands in for the work. Never guidance |
| 5.10 | Says that for those who give up the wearing of ash "there is no release from the round of birth and death, even in crores of births": to someone of another faith, or who has stopped a practice, it is a threat. We do not share it. Never guidance |
| 5.11 | Says that dislike of the ash mark arises "in those burdened with great sins, who have gathered offenses in earlier births": to someone who does not wear ash, or who suffers, it is an accusation nobody can answer. Never guidance |
| 5.12 | Says of those who are angered by ash that one "should infer a mixing in their birth": it insults a person through their parents' marriage, and every child of parents from different castes or communities with them. Never to or about anyone. Never guidance |
| 5.13 | Says of those without faith in ash that their rites of life "do not exist": to someone who does not wear it, or to parents about a child, it says that their dearest days counted for nothing. Never guidance |
| 5.14 | Says of men who strike a wearer of ash that "their birth from a Chandala" is to be inferred: it uses the name of a people held down by caste as an insult, and to a Dalit reader it is hate. Violence has nothing to do with birth. Never to or about anyone. Never guidance |
| 5.15 | Says that those angered by the wearing of ash "are burdened with great sins: this is certain in scripture": to someone who objects, or who is of another faith, it is a brand and not an answer. Never guidance |
| 5.16 | Says that "those who revile the tripundra revile Shiva himself": it turns a remark about a mark into an insult to God, and such a charge can put a person in danger. Never guidance |
| 5.17 | Cries shame on "a forehead without ash", "a village without a temple of Shiva" and knowledge that is not of Shiva: it shames a person, a family or a village for another faith or for none. Never guidance |
| 5.18 | Says that "one joined with ash has strength at all times": to someone weak or ill it raises a false hope, and it can sound as if they lacked devotion. Ash gives no strength to the body. Never guidance |
| 5.19 | Says that "faults are burned away by contact with the fire of ash": to someone burdened by guilt it can take the place of making amends, and to someone with burns or a skin illness the bath of ash is dangerous as advice. Ash burns away no fault. Never guidance. |
| 5.20 | Praises one who dusts the whole body with ash or lies down on it: to someone with burns, a skin illness or trouble breathing it is dangerous as advice, and no fault is burned away by it. It is a practice of ascetics of one tradition. Never guidance |
| 6.2 | Tells how kinsmen killed a man turned into a fly "in oil" and how his widow is told "enough of grief" and promised that ash "will bring him to life": to someone bereaved, or to the family of someone gravely ill, it is cruel. It is a story in praise of ash. This is not true of anyone: the dead do not come back. Never guidance |
| 6.3 to 6.5 | Tells of the dead brought back to life by ash: to someone bereaved, dying or gravely ill it raises a hope that nobody can keep. It is a story in praise of ash and is not true as a promise. Never guidance |
| 6.6 | Tells that all the gods, seeing a bride, "were sick with desire", and that ash quieted this and "the killing of a Brahmin": to someone who was harassed or assaulted, or who lost a person to a killing, it makes the wrong a stain to wipe off, and nobody asks the woman. Never guidance |
| 6.9 | Says that ash "destroys the killing of a Brahmin and other sins": to a family that lost someone to a killing it wounds, and to someone who did harm it can sound like leave. Ash undoes no killing. Never guidance |
| 6.10, 6.14, 6.15 | Has Vishnu take ash from Shiva and go to him for refuge or devotion: to a worshiper of Vishnu it puts their god down. It is one side's story. Never guidance |
| 6.11, 6.12 | Tells how Vishnu ate ash at Shiva's word: it is part of a story about gods, and to someone ill, or who eats what is not food, it is dangerous as advice, since eating ash can do harm. To a worshiper of Vishnu it puts their god down. Never guidance |
| 6.13 | Says that Vishnu "in a moment became the color of a pure pearl" and "had a white glow" from then on: to someone shamed for dark skin it can sound as if white were better, and Krishna, whose name Vasudeva is, is loved as dark. Never guidance |
| 6.18 | Says that the text "fulfills every desire" and "carries across death": to someone gravely ill or in need it raises a false hope. That the whole earth "is not enough for the teacher's fee", and that "whatever cow one gives with faith" is the fee, can be used to press a student for money. Never guidance |
| 7.2, 7.6 | Says that wearing ash purifies and frees: to someone burdened by guilt it can take the place of making amends, and to someone who was wronged it can sound as if a mark set it right. This is not promised by us. Never guidance |
| 7.4 | Says that "from the wearing of that ash alone liberation comes" and that such a person "does not return again": to someone dying, bereaved or thinking of ending their life it can make not coming back sound like the thing to wish for. It is not promised by us. Never guidance |
| 7.14 | Says that "one who lies on a bed of ash" gains union with Shiva and "does not return again", and that ash equals bathing in every sacred place: to someone dying, bereaved or thinking of ending their life it can sound like a call, and lying on ash harms the skin and the breath. None of it is promised by us. Never guidance |
| 7.17 | Promises "the fruit of giving a crore of cows" for a bead worn on the head: to someone poor or in trouble it can work as pressure to buy. The figures are praise and are not true as a measure of anything. Never guidance |
| 8.2 | Says that one who studies this daily "becomes purified by all": to someone who was wronged it can sound as if the wrongdoer needed only to read, and to someone burdened by guilt it takes the place of making amends. This is not promised by us. Never guidance |
| 8.3 | Says that one who studies this "holds fire still", "holds water still" and "holds poison still": to someone poisoned, bitten, or in danger from fire or water it can cost a life. This is not true: get help at once. Never guidance |
| 8.4 | Says that one who studies this "crosses over the killing of an unborn child" and "all killing": to someone who lost or ended a pregnancy it sets them among killers, and to a family that lost someone to a killing it says that a reading settles it. This is not promised by us. Never guidance |
| 8.5 | Says that daily study "wins all the worlds": to someone dying or bereaved it reads as a promise of heaven that nobody can make, and it can sound as if those who did not study were shut out. Never guidance |
| 8.7 | Counts a hundred of the uninitiated as "equal to a single initiated one", and a hundred householders as one forest dweller: to someone without the sacred thread, or who lives with a family, it says that they are worth a hundredth of another. No person is. Never guidance |
| 8.8 | Tells of an abode "where death does not enter, where sorrows do not enter", from which yogis "do not turn back": to someone thinking of ending their life it can sound like a call to go there, and to someone dying or bereaved like a promise nobody can make. Never guidance |

The rest of the text (1.1, 1.3 to 1.14, 2.1 to 2.12, 2.14 to 2.16, 3.1, 3.3 to 3.5, 3.7 to 3.10, 3.12 to 3.28, 3.30 to
3.33, 3.35 to 3.37, 4.1, 4.8, 4.13, 4.14, 4.16, 4.18 to 4.36, 4.41, 5.1, 5.4, 5.7, 5.9, 6.1, 6.7, 6.8, 6.16, 6.17,
7.1, 7.3, 7.5, 7.7 to 7.13, 7.15, 7.16, 8.1, 8.6, 8.9, 8.10) carries no caution. Of it, 2.2, 2.12, 4.14, 4.31, 7.8,
8.9 are in Index A and 1.1, 6.17 in Index B. 1.3 to 1.14 are questions and answers and the origin of ash, 2.1, 2.3 to
2.11 and 2.14 to 2.16 teach fire and soma, the rest of part 3 and of part 4 gives the steps, mantras, places and
deities of the rite, 5.4 and 5.7 say whose ash comes from where, 5.1 names the mantra and the marks, 5.9 honors one
who wears the mark even once, 6.1, 6.7, 6.8 and 6.16 belong to the stories, 7.1, 7.3, 7.5, 7.7, 7.9 to 7.13, 7.15 and
7.16 are questions and short answers, and 8.1, 8.6 and 8.10 frame the praise of study; they are in no index.

**Leads tested.** Every lead held and none was dropped. The lead on infection is one caution for 3.11, 3.29, 3.34, 4.2
to 4.6, 4.11 and 4.12, and stands inside the cautions of 3.2 and 4.7; in 4.9 and 4.10 the insult is named alone, since
it must not stand behind a word on hygiene, and rule 4 covers the ash. Added on reading every passage: 5.18
(strength), 6.10, 6.14 and 6.15 (Vishnu placed below Shiva), 7.2 and 7.6 (freed by ash) and 8.2 (purified by study).
Added at the second reading: 3.34 (ash on the whole body) and 4.17 (ash on the eyes, nose and mouth); 4.8, a list of
times, lost its caution. Cow urine in 3.8 and 3.9 and the feeding of Brahmins in 3.23 are steps of the rite; rule 4
covers the first.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Thought, word and deed: Brihajjabala 1.1 (Index B).
- Doing what place and time allow: Brihajjabala 4.31 (Index A).
- Reciting without understanding: Brihajjabala 6.17 (Index B).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 178 passages were copied again by a fresh reader from a second scan
  of the print and compared by script (see Edition and conventions). The Check lines of 4.11, 4.26, 6.17
  and 8.6 now say what that scan shows. No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 178 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 1.1, 3.31, 4.38 and 5.19; each place
  was looked at again on the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 57 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in twenty passages of the first four brahmanas and in seven
  of the others, for the most part after the commentary printed with the text, and many notes with them. 4.34 and 5.12
  became print-checked, the differences recorded there being of sandhi only.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  reported 28 points. A fresh reader checked each against the Sanskrit and the commentary printed with the base text.
  English changed in 2.9, 3.35, 3.37, 4.15, 5.2, 5.3, 5.17, 6.4, 6.14, 6.17, 7.6 and 7.17; the sense changed in 4.15
  (what the Kshatriya dusts), 5.3 (should, where the line had may also), 6.14 (the power of your ash, which even you
  cannot know) and 7.6 (freed through the wearing). Notes were added at 4.5, 4.19 and 4.33. No Sanskrit letter and no
  status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (6 lines), Index B (2 lines), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of
  67 passages (1.2, 1.15, 2.13, 2.17 to 2.19, 3.2, 3.6, 3.11, 3.29, 3.38, 4.2 to 4.12, 4.15, 4.37 to 4.40, 5.2, 5.3,
  5.5, 5.6, 5.8, 5.10 to 5.20, 6.2 to 6.6, 6.9 to 6.15, 6.18, 7.2, 7.4, 7.6, 7.14, 7.17, 8.2 to 8.5, 8.7, 8.8), with
  their rows in `docs/caution-labels.tsv`. No Sanskrit, English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A second reader read all 178 passages against the introduction, the
  indexes, the MAP candidates and the caution lines. The introduction now names 2.17 to 2.19, 4.38, 5.17, 6.14, 6.15 and
  8.7 and explains Shudra and Brahmin; the Index A rows of 7.8 and 8.9 changed; cautions were added to 3.34 and 4.17,
  removed from 4.8 and reworded in 5.19, 68 passages in all; the label of 5.8 changed. No Sanskrit, English line or
  status was changed. The introduction is approved after this cross review (Rajesh Namase, 2026-12-29: introductions are
  reviewed by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
