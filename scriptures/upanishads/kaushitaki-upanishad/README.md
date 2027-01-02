# Kaushitaki Upanishad: the whole text

The *Kaushitaki Upanishad*: 51 numbered passages in four adhyayas, prose with a few verses set into it, one file per adhyaya:

| Adhyaya | File | Passages | Print-checked | Witness-checked |
|---|---|---|---|---|
| 1 | [`kaushitaki-1.md`](kaushitaki-1.md) | 7 | 0 | 7 |
| 2 | [`kaushitaki-2.md`](kaushitaki-2.md) | 15 | 0 | 15 |
| 3 | [`kaushitaki-3.md`](kaushitaki-3.md) | 9 | 1 | 8 |
| 4 | [`kaushitaki-4.md`](kaushitaki-4.md) | 20 | 6 | 14 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1925 Nirnaya Sagar print; that choice
is ours, made for this text on 2026-12-24 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings)
done 2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text कौषीतकिब्राह्मणोपनिषत्, the Upanishad of the Kaushitaki Brahmana, so that is the
registry's Devanagari title. The 1925 print adds ॥ २६ ॥, its number in that book, and closes the text इति
कौषीतकिब्राह्मणोपनिषत्समाप्ता. The 1921 Adyar print has no closing line that names the text, only the closing line of
the last adhyaya, इति चतुर्थोऽध्यायः. Its contents list counts the text number 25 of the 108, and the closing line of
its commentary uses a shorter name, कौषीतक्युपनिषद्, which is the one the library's English title follows. Kaushitaki
(कौषीतकि) is a teacher named in the text: his saying that breath is Brahman opens the second adhyaya (2.1), and three
meditations of his are given in 2.7 to 2.9.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Kaushitaki Upanishad is a teaching in four chapters on where the dead go, breath as Brahman (the highest reality), and the self that knows (1.2, 2.1, 3.2). Chitra Gargyayani, about to offer a sacrifice, questions Shvetaketu, who does not know and goes to his
> father Aruni; father and son come together, fuel in hand, as pupils (1.1). Those who depart from this world
> all go to the moon; it lets go the one who answers it, and people are born here again as worm, moth, bird, tiger, lion, fish or person, according to
> deeds and knowledge (1.2). The way of the gods leads the one who knows through the worlds of Agni, Vayu,
> Varuna, Aditya, Indra and Prajapati to the world of Brahman (1.3), where five hundred Apsarases (heavenly women) adorn that
> person, good and bad deeds are shaken off, and Brahma questions that person: Who are you, and by what are
> names, scents, forms, sounds, tastes, deeds, happiness and pain attained (1.4 to 1.7).
>
> Breath is taught as Brahman, whose messenger is mind and whose deities bring tribute without asking (2.1,
> 2.2), with rites for securing a treasure (2.3) and for becoming dear to another (2.4), the inner Agnihotra (fire offering)
> of speech and breath offered in each other (2.5), the uktha (hymn) as Brahman (2.6), worship of the sun at rising,
> middle and setting and of the moon (2.7 to 2.9), a husband's prayer over his wife for their children (2.10),
> a father's blessing on his son returned home (2.11), the dying that goes around among gods and in the body
> (2.12, 2.13), the winning of the highest good when the deities dispute and only breath makes the body rise
> (2.14), and a father's handing over of speech, breath, sight and the rest to his son (2.15).
>
> Indra, who has killed the three-headed son of Tvashtri and given the ascetics to the wild dogs, tells
> Pratardana to understand him alone as breath, the self of knowing, life and the deathless (3.1, 3.2). Indra also says that no deed harms the world of one who understands him, not the killing of a mother, a father or an unborn child (3.1); understanding excuses no killing and no theft, and that claim is not true. Breath
> and knowing are one, as dreamless sleep and dying show (3.3, 3.4), and speech, nose, sight, hearing, tongue,
> hands, body, organ of generation, feet and knowing itself are limbs of knowing, each with its measure of beings (3.5
> to 3.7), so one should know the speaker, not speech, and the knower (3.8, 3.9).
>
> Gargya Balaki, learned and well known, comes to Ajatashatru of Kashi to tell him of Brahman (4.1). Balaki
> names sixteen persons he meditates on, in the sun, moon, lightning, thunder, space, air, fire, waters,
> mirror, echo, the sound that follows a person, shadow, body, dream, right eye and left eye; Ajatashatru sets
> each aside with his own meditation and its fruit (4.2 to 4.17). Balaki is silent and comes as a student, and
> beside a sleeper Ajatashatru teaches the self that becomes one in breath in dreamless sleep and spreads out
> again on waking, as sparks from a blazing fire, entered into the body to the tips of the nails (4.18, 4.19),
> on which the selves depend as a chief's people on a chief (4.20). Its rites and meditations promise a treasure, another person's love, the removal of evil, children who do not die first, a son's hundred years, a full span of life, a place above all beings, offspring, victory, power over others, a child like oneself, a companion, and no unconsciousness or death before its time (2.3, 2.4, 2.7, 2.8, 2.10, 2.11, 3.2, 4.2, 4.6 to 4.8, 4.10 to 4.14); no rite or meditation gives those things, and those promises are not true. Its blessings name sons and no daughters (2.10, 2.11). A moon rite wishes that an enemy's life, children and animals waste away, and calls the Brahmin the mouth that eats kings and the king the mouth that eats the people (2.9); another passage says that the enemies of one who knows die around that person (2.13).

## Numbering

By adhyaya and passage (`Kaushitaki 3.8`). The 1925 print starts its numbers again in each of the four adhyayas, which
have 7, 15, 9 and 20 passages, and it numbers every passage, 51 in all. It has no heading over an adhyaya, only a
closing line after it. Inside 1.1, 1.7, 2.8, 2.9, 2.10 and 2.11 it also sets double dandas without a number, which are
kept. The 1921 Adyar print has the same four adhyayas but only 45 numbers, 6, 10, 9 and 20. Its 1.1 ends inside our
1.1, its 1.2 inside our 1.2 and its 1.5 inside our 1.6; its 2.1 holds our 2.1 and 2.2, its 2.4 our 2.5 and 2.6, its
2.5 our 2.7 and 2.8, its 2.6 our 2.9 and 2.10 and its 2.8 our 2.12 and 2.13, so that our 2.15 is 2.10 there; and its
3.1 and 3.2 end inside our 3.2 and 3.3. The two prints agree in their numbers only at 1.4 and from 3.4 on, so the
numbers of the 1921 print cannot be used. An answer can stand in the next passage: 1.5 ends with तं प्रतिब्रूयात्
("That person should answer him") and the answer opens 1.6, and 1.6 ends with तदेतच्छ्लोकेनाप्युक्तम् ("This is also
said in a verse") and the verse opens 1.7. The words अथाध्यात्मम् ("Now with regard to the self"), which end 2.12 and
4.9, head what comes after them, 2.13 and 4.10 to 4.17.

## Edition and conventions

- **Base:** the text as printed in the 1925 Nirnaya Sagar print (below), a plain text with no commentary, printed pp.
  165 to 175. It is chosen as the base because it has whole clauses that the 1921 Adyar print leaves out: the parts of
  the seat in 1.5 (from बृहद्रथन्तरे सामनी to तिरश्ची), the verse यजूदरः सामशिरा in 1.7 with the words that lead to it
  in 1.6, the clauses in 2.1 on one who knows the mind as the messenger, two of the father's three blessings in 2.11
  with the prayer after them (from अश्मा भव to धेहीति), the moon in 2.12 (यच्चन्द्रमा दृश्यते), hearing in 2.13, the
  handing over of breath in 2.15 (प्राणं मे त्वयि दधानीति) and the words from एवमेवैष प्राज्ञ आत्मैतैरात्मभिर्भुङ्क्ते
  to आत्मनोऽन्ववस्यन्ति in 4.20.
- **The scan.** Read from archive.org `Ishadi108Upanishads1925INirnaySagarPress`, leaves n177 to n187 (leaf = printed
  page plus 12). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 51 passages but one, looked at again on the enlarged page image: in 1.6 one
  reader keyed त्तद्यं and the other तद्यं, and तद्यं is stored, a smudge standing at the left of the letter.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 51 passages again from the enlarged page
  images, told to write the misprints too, and a script compared every letter with the stored text. Every passage was
  read. No letter changed. Two dots were written down by this reader and are taken as marks, as before: over
  बालाकिर्य in 4.16 and over प्रवव्राज in 4.18. Every slip of type named on a Check line was seen again as printed
  but one: this reader wrote एवाथैतच्छ्रोत्रं in 2.14, where the enlarged page has the घ् of the Check line. The same
  reader wrote द्वितीयाद्वितीयवान् in 4.11 and एतद्वालाके in 4.19; the enlarged page has द्द्वि and द्बा, as stored.
- **Slips of type corrected, most with the help of the witness,** each named, with its ground, on its Check line: 1.1
  पृच्छानीति, printed प्रच्छानीति; 1.1 प्रतिचक्राम, printed प्रतिचक्रम; 1.3 विभु प्रमितं, printed विभुं प्रमितं; 1.7
  प्रब्रूयात्तमाहापो, printed प्रब्रूयात्तमहापो; 2.4 जुहोम्यसौ, printed जुम्यसौ; 2.6 भूतानां, printed भूतनां; 2.8
  पशुभिराप्याययस्वेति, printed पशुभिराप्ययस्वेति; 2.12 दीप्यते, printed दिप्यते; 2.13 यन्न वदति, printed यन्न वलति;
  2.13 यच्छ्रोत्रेण, printed यच्छोत्रेण; 2.13 तुस्तूर्षमाणौ, printed तुस्तूर्षमाणो; 2.14 एवाथैतच्छ्रोत्रं, printed
  एवाथैतघ्छ्रोत्रं; 2.15 यद्युवै, printed ययुर्वै; 3.3 तदैनं वाक्सर्वैर्नामभिः, printed तदैनं वाव सर्वैर्नामभिः; 3.5
  वागेवास्या, printed वागेवास्मा; 3.6 जिह्वया, printed जिह्वाया; 3.7 हस्तौ, printed हतौ; 4.10 पुरुषस्तमेवाहमुपास,
  printed पुरुषस्तभेवाहमुपास; 4.10 होवाचाजातशत्रुर्मामैतस्मिन्, printed होवाचाजातुशत्रुर्मामैतस्मिन्; 4.11 बालाकिर्य,
  printed बालकिर्य; 4.11 प्रतिश्रुत्कायां, printed प्रतिश्रुत्काया; 4.16 आत्माग्नेरात्मा, printed आत्माग्निरात्मा;
  4.16 ज्योतिष, printed ज्योतिष्ट; 4.18 एतद्बालाके, printed एतद्वा लोके; 4.19 क्षुरधाने, printed क्षुरध्याने.
  Everything else is the base print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the verse printed between the heading and the chant (श्रीमत्कौषीतकीविद्यावेद्यप्रज्ञापराक्षरम् and
  so on), the peace chant, given by its first words only before and after the text (ॐ वाङ्मे मनसीति शान्तिः), the
  closing lines of the four adhyayas (प्रथमोऽध्यायः, इति द्वितीयोऽध्यायः and so on) and the closing line of the whole
  (इति कौषीतकिब्राह्मणोपनिषत्समाप्ता).
- **What only the 1921 print has:** the clauses it leaves out are named under Base. It has in turn a few words that
  the 1925 print lacks: near the end of 2.8 the sentence योऽस्मान् द्वेष्टि यं च वयं द्विष्मः तस्य प्राणेन प्रजया
  पशुभिराप्याययस्व (the 1925 print has one like it in 2.9), at the end of 2.4 the words भवति स्मरन्तीहैव स्यात्, in
  1.4 a second धूनुते, and single words named on the Check lines.
- **Places where the two prints say opposite things:** in 2.14 the one who knows न स्वरेति ("does not go to heaven")
  here, and स्वरेति in the 1921 print; in 2.15 the house is strewn with new grass here (नवैस्तृणैरगारं), and with
  grass that is not new there (न नवैस्तृणैरागारं); in 2.4 one stands talking here (संभाषमाणस्तिष्ठेत्), and without
  talking there (वाताद्वाऽसंभाषणस्तिष्ठेत्); in 1.3 the print has प्रापन्नवानयं before जिगीष्यतीति, taken as "has
  reached", and the other has प्रापं न वाऽयं, with "not"; and in 2.8 the words before the Rig verses are न
  जातपुत्रस्याथाजातपुत्रस्याह here and नजातपुत्रस्याथ जातपुत्रस्य ह there. The stored text has the words of the 1925
  print.
- **The footnotes of the 1921 print** say in several places that its text follows the commentary, and they give as the
  reading of the manuscripts what the 1925 print has: मासिषिक्तः in 1.2, स्मरन्ति हैव in 2.4, स्तृण्वीयातां in 2.13,
  यमन्वानुनेषति in 3.9; in one manuscript न स्वरेति in 2.14; and, in two manuscripts, अहमेतमुपासे in 4.2 (here
  अहमेतमुपास before इति). They add that स्तृण्वीयातां may well be the right reading, that परिमरः, which the 1925 print
  has in 2.12 where the 1921 print has परिसरः, seems to fit better, and that for the Rig verses in 2.8 the text of the
  printed book seems better than its own; the words quoted from that book are close to those of the 1925 print.
- **Odd forms and marks, kept as printed:** ध्यैत in 1.5 and अव्यः in 1.7, at places the 1921 print lacks; तद्यं
  तदेतया in 1.6 (there तद्यत्तदेतया); चक्षुर्गात्रं in 2.1, beside यश्चक्षुर्गोप्तृ; a space inside मेऽ मुष्मादिदम् in
  2.3; ऽमृताहुतीर्जाग्रच्च in 2.5 (there अमृताहुती जाग्रच्च); वृङ्धी in 2.7 (there वृङ्ग्धी); उवाचामृतं (there उवा
  अमृतं) and वदतीं (there वदन्तीं) in 3.2; न पश्यति वाचा in 3.3, with no न before वाचा; सामान्याप्नोति in 3.6 (there
  नामान्याप्नोति); स एवैष बालाकिर् in 4.3 (there स होवाच बालाकिर्); विजानीयां in 3.1, in both prints; and मोहं नैति in
  3.3, where the 1921 print has नेति with the suggestion न्ये in brackets. Words divided at a line end without a
  hyphen keep the space: तद्यथैतच्छा स्त्राणां in 2.6, पाणि नान्तर्धाय in 2.15 and समवादयिष्ठा स्तेजस्यात्मेति in 4.4.
  Both readers left out as specks a small dot in तत्तेज (2.6), a dot over बालाकिर्य (4.16) and a flat mark over
  प्रवव्राज (4.18). The sentences run on, joined by sandhi, with only seven single dandas in the whole text.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925 (edition `nirnaya-sagar-108-upanishads-1925`), this text on printed pp. 165 to 175, read from the page images of archive.org `Ishadi108Upanishads1925INirnaySagarPress` (leaves n177 to n187) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921, archive.org `wg1243`, this text on printed pp. 111, 113, 115, 118 to 129, 131 to 141, 143 to 153 and 155 to 166 (leaves n144, n146, n148, n151 to n162, n164 to n174, n176 to n186 and n188 to n199; leaf = printed page plus 33), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 7 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 44 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line; 4.10 and 4.16 are counted here because the base print has a slip of type there which the witness does not have) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 2.1, 2.2, 2.3, 2.4,
2.5, 2.6, 2.7, 2.8, 2.9, 2.10, 2.11, 2.12, 2.13, 2.14, 2.15, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.9, 4.1, 4.2, 4.3,
4.7, 4.9, 4.11, 4.12, 4.15, 4.17, 4.18, 4.19, 4.20. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-24.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: प्रयन्ति, प्रैति, प्रेयात् (of a life) is "depart"; उत्क्रम् is "go out (of)"; देवयान is
"the way of the gods"; उपास्, उपासन is "meditate on, meditation"; उपतिष्ठेत is "should stand in worship before";
उपनिषद् (of a person's rule) is "hidden teaching"; बलिं हरन्ति is "bring tribute"; वाच् is "speech"; चक्षुस्, श्रोत्र,
घ्राण is "sight, hearing, the nose"; इन्द्रिय is "sense"; तेजस्, यशस्, श्री, कीर्ति is "brilliance, glory, prosperity,
fame"; ब्रह्मवर्चस, अन्नाद्य, अन्नाद is "the radiance of sacred learning, food to eat, an eater of food"; वायु is
"air; Vayu where his world is named"; आदित्य is "the sun; Aditya where his world or the group of gods is named";
ब्रह्मलोक is "the world of Brahman"; सुकृत, दुष्कृत is "good deeds, bad deeds"; पाप्मन्, पाप is "evil"; अघ is
"misfortune"; द्वन्द्व is "pair of opposites"; विचक्षण is "far-seeing; Vichakshana as a name"; मुहूर्त is "muhurta";
ऋतु, आर्तव is "season, of the seasons"; अतिसृजते is "lets go"; आप्यायते, आप्यायस्व is "swell"; आवृत् is "manner;
turn"; प्रजा is "offspring; creatures of Prajapati"; पशु is "animals"; धर्म is "dharma"; ऋच्, यजुस्, सामन् is "Rig
verse, Yajus formula, Saman"; उक्थ is "uktha"; त्रयी विद्या is "the threefold knowledge"; अग्निहोत्र is "Agnihotra";
श्रैष्ठ्य, स्वाराज्य, आधिपत्य is "being the best, self-rule, lordship"; जपित्वा, जपति is "recite softly"; हिंकार is
"hinkara"; परिमर is "the dying that goes around"; निःश्रेयस, निःश्रेयसादान is "the highest good, the winning of the
highest good"; प्रज्ञात्मन् is "the self of knowing"; स्वर्, स्वर्ग is "heaven"; सुखदुःख is "happiness and pain";
आनन्द, रति, प्रजाति is "bliss, delight and begetting"; इत्या is "going"; धियः (plural) is "the acts of the intellect";
चिति is "consciousness"; व्यष्टि (1.7) is "attainment"; स्मर, स्मरन्ति (2.4) is "longing, long for"; असौ, अमुष्मात्
(in a formula) is "so-and-so"; मुख (2.9) is "mouth"; अथातः is "now, then"; ज्योतिस् is "light"; प्राज्ञ आत्मा is "the
knowing self"; भूतमात्रा is "measure of beings"; प्रज्ञामात्रा is "measure of knowing"; अधिभूतम्, अधिप्रज्ञम्,
अध्यात्मम् is "with regard to beings, to knowing, to the self"; विज्ञा, विजिज्ञास is "understand, seek to understand";
विद् is "know"; प्रज्ञापय, प्रज्ञपय is "make known"; उपस्थ is "the organ of generation"; ध्यै, ध्यान, ध्यात is "think,
thinking, what is thought"; नामन्, गन्ध, रूप, शब्द, अन्नरस is "name, smell, form, sound, taste of food"; कर्मन् is
"deed"; आप् is "attain"; सत्यसंकल्प is "true resolve"; एकभूय is "oneness"; अप्येति is "go into"; आयतन, धामन् is
"dwelling, abode"; आयुस्, सर्वमायुः, असु is "life, the full span of life, life"; मोह, संमोह is "unconsciousness";
अन्तरिक्ष, दिव् is "the space between, the sky"; बृहत्पाण्डरवासस् is "in great pale robes"; अतिष्ठा is "who stands
above"; पुरा कालात् is "before the time"; संवद्, संवादय is "discuss"; नाडी, हिता, पुरीतत् is "channel; hita and
puritat kept"; विश्वंभर is "bearer of all"; अन्ववसो is "depend on"; भुज् is "have enjoyment"; असुर is "demon". The
library's shared choices hold for आत्मन् "self", प्राण "breath", पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** No passage stands whole in another stored text, but a few phrases do, the
longest of them in 4.19: पिङ्गलस्याणिम्ना तिष्ठन्ते शुक्लस्य कृष्णस्य पीतस्य लोहितस्येति is close to Chandogya 8.6.1,
पिङ्गलस्याणिम्नस्तिष्ठन्ति शुक्लस्य नीलस्य पीतस्य लोहितस्येति, and the English is the same but for "black" here and
"blue" there. The last words of 4.19, आ लोमभ्य आ नखेभ्यः, also stand in Chandogya 8.8.1, with the same English, "to
the very hairs, to the very nails". The words पूर्णमप्रवर्ति in 4.6 also stand in Chandogya 3.12.9, with the same
English, "full and unchanging". The words कीटो वा पतङ्गो वा ("a worm, or a moth") and सिंहो वा ("a lion") in the list
of births in 1.2 also stand in the list in Chandogya 6.9.3, in another order; पतङ्ग is "winged insect" there. The
words स होवाच नाहमेतद्वेद in 1.1 also stand in Chandogya 4.4.4, with the same English, "He said: I do not know this".
The words प्राणो ब्रह्मेति, which open 2.1 and 2.2 ("Breath is Brahman"), also open Taittiriya 3.3, where the English
is "He knew breath as Brahman".

Notes on single lines:

- **1.1:** Gautama is the family name of Aruni. The Sanskrit does not mark Chitra's words as questions; they are taken
  so because the text says he asked. अन्यमहो बद्ध्वा is hard: अहो is taken as "or", and अन्यम्, "another", as what is
  bound, since the clause has no "me"; तस्य, "of that one", points back to it. "Binding (me) as another" is also
  possible. स्वाध्याय is "our own portion (of the Veda)", as in Chandogya 8.15.1; सदसि, "in the assembly", is the
  gathering of students around the teacher in the commentary of the 1921 print. Fuel in hand is the sign of one who
  comes as a student.
- **1.2:** The first fortnight is that of the waxing moon, the second that of the waning moon. The print has the same
  verb, प्रत्याह, "answers", in both sentences on the door (यत्, "if", in the first, यः, "the one who", in the
  second); the second, on those who come back as rain, would be expected to say "does not answer". The 1921 print
  writes the same letters as one word, प्रत्याहतम्, "struck back", in both. परश्वा names an animal that is left as a
  name. The answer is an old verse to the seasons. विचक्षण, "the far-seeing one", is the moon in 2.9 (सोमो राजासि
  विचक्षणः); "fifteenfold" fits the days of its fortnight. मासिषिक्तः is taken as मा with a form of सिच्, "pour me".
  मर्त्यव is taken as the dative, "for the mortal". The commentary of the 1921 print has anyone at all ask "Who are
  you?".
- **1.3:** The way of the gods (देवयान) is the path of Chandogya 5.10.2. The things of the world of Brahman are left
  as names: Viraja is "free of dust", Sayujya "union", Aparajita "unconquered", Vibhupramita "measured out wide"
  ("hall" is supplied), Vichakshana "far-seeing", Amitaujas "of unmeasured might", Amba "mother". मुहूर्त is a
  thirtieth of a day and night. The print has विचक्षणासंधि, "the joining Vichakshana", here and the seat (आसन्दी)
  Vichakshana in 1.5. जगती is taken as "the two worlds". प्रापन्नवानयम् is divided प्रापन्नवान् अयम्, "this one has
  reached"; the 1921 print has न वाऽयम्, which gives "this one will not".
- **1.4:** कणा is taken as "grains"; the 1921 print has फण, which its commentary explains as ornaments. आञ्जन is
  ointment for the eyes. In संप्रतिविदः, "those who know what is present", "only" is supplied. In the sentence on the
  chariot the last part has no verb of its own and takes "looks down on"; the 1921 print adds धूनुते, "shakes off",
  there.
- **1.5:** ब्रह्म स प्रविशति is printed so in both prints, with a masculine pronoun beside a neuter noun. Brihat,
  Rathantara, Dhyaita (so printed; the known Saman of this place is the Shyaita, श्यैत), Naudhasa, Vairupa, Vairaja,
  Shakvara, Raivata, Bhadra and Yajnayajniya are Samans, chants of the Veda. Ira (इरा) is refreshment or food.
  प्राचीनातानम् is "stretched toward the east", the length of the couch. उपश्री is taken as "coverlet". The answer
  follows in 1.6.
- **1.6:** The first sentences complete 1.5. The genitives from संवत्सरस्य to आत्मभूतस्य are taken with "you are the
  self". The passage divides the word सत्यम्, "the truth", into सत्, "the real", and यम्, which has no sense of its
  own and is kept as a sound; the Sanskrit words in parentheses are given to show this. The question "Who am I?" is
  given to Brahma, by the pattern of 1.5; the commentary of the 1921 print gives it to the one who has come. The verse
  follows in 1.7.
- **1.7:** The verse is not in the 1921 print. Its word अव्यः gives no sense and is a syllable short for the meter; it
  is taken as अव्ययः, "undecaying". धियः, the plural of "intellect", is "the acts of the intellect", as in 3.5.
  "(world)" is supplied from लोकः at the end of that sentence. चिति is "consciousness", from the same root as चित्.
  व्यष्टि is "attainment", from the same root as व्यश्नुते, "attains".
- **2.1:** परिवेष्ट्री is the woman who serves a meal. गात्रम्, "limb", is what the print has where sight is first
  named; the next sentence has गोप्तृ, "guard", and that is surely what is meant. In "without asking" the print has
  अयाचमानाः, of the deities; in 2.2 and in the 1921 print the word goes with the breath. उपनिषद् is "hidden teaching",
  as in the Chandogya. बलिं हरन्ति is "bring tribute"; the same words in Chandogya 2.21.4 are "bring gifts".
  भिक्षित्वा लब्ध्वा is divided भिक्षित्वा अलब्ध्वा, "having gotten nothing", which the letters allow; as the print
  spaces it, it would be "having gotten". धर्मो याचतः is read धर्मोऽयाचतः, "the dharma of one who does not ask": the
  print leaves out the avagraha in 1.6 (सोहम्) and 2.9 (विशोत्सि) too, the teaching just given is न याचेत्, "one
  should not ask", and the commentary of the 1921 print has the offer made to one who has not asked. Read as printed,
  the words would be "of one who asks". अनन्तरः, "the next one", is singular beside a plural verb. "At all" carries
  एव.
- **2.2:** आरुन्धे is "encloses": each power stands behind the one before it, and the breath behind them all. The rest
  repeats 2.1, but here "without asking" goes with the breath (अयाचमानाय), and एव is missing in the sentence on all
  beings.
- **2.3:** एकधन is "a single treasure", one thing of value that a person longs for. अवरोधन, "securing", and अवरोधिनी,
  "one that secures", are from the same root as the verb. पूर्वदक्षिणम् is taken with the knee, "the right one
  foremost"; it could also be "toward the southeast". "So-and-so" (अमुष्मात्) stands where the owner's name is spoken.
  स्वाहा is the call made with an offering. "(the one who has it)" is supplied. प्रजिघाय, which is "sent" in 1.1, is
  taken here and in 2.4 as "having breathed in", since a form of घ्रा is needed with the scent of the smoke.
- **2.4:** स्मर is "longing" and also "memory", and स्मरन्ति at the end is from the same root. यस्यै is feminine, so
  the line says "a man or a woman". बुभूषे is taken as "would be dear", as the end of the passage shows. "In this same
  manner" points back to 2.3. असौ, "so-and-so", stands where the person's name is spoken. वातात्, "by way of the
  wind", means in the commentary of the 1921 print that one stands where the wind passes from oneself to the other;
  that print has "without talking".
- **2.5:** The Agnihotra is the daily offering in the fire. Both prints have सायमन्नम्, "the evening food", and भासते,
  "shines"; "(in speech)" is supplied from the sentence after it, where this print has भाषितुम्, "to speak". एते
  अनन्ते, "these two are endless", is taken as a sentence of its own, and अमृताहुतीः, "deathless offerings", as the
  object of "offers"; the 1921 print has the dual, अमृताहुती, "these two are endless, deathless offerings".
- **2.6:** The uktha is the hymn recited by the Hotri. Shushkabhringara is a teacher's name ("dry jar"); the 1921
  print has the word as a jar and lacks the sentence on the uktha. The three sentences on honor, joining and bowing
  play on ऋच्, यजुस् and सामन् with verbs of like sound. "(on)" is supplied: the print has the accusative where a
  locative would be expected. The "self made of bricks" is the fire altar. The words after उत एवास्य in the last
  sentence are damaged.
- **2.7:** The three names वर्ग, उद्वर्ग, संवर्ग are from the same root as their verbs; संवर्ग is "gatherer", as in
  Chandogya 4.3. "At the middle" is midday.
- **2.8:** वाक् प्रत्यस्यति is translated as printed, "speech casts toward"; it may have been said of throwing the
  grass. ईशानम् is accusative without a verb, so "(I turn to)" is supplied. "Depart" is to die. न जातपुत्रस्य repeats
  the "not" of the sentence before. The three verses are addressed to Soma, the moon, and only their openings are
  given. After "our animals" the 1921 print goes on: the one who hates us and whom we hate, swell with that one's
  breath, offspring and animals. आवृत् is both "manner" and "turn".
- **2.9:** मुख is "mouth" and also "face". "An eater of food" is one who has food and can enjoy it, as in the
  Chandogya. स्थितिः, "the standing", closes the prayer. The 1921 print has other words in the request (अन्ववादम् for
  अन्नादम्).
- **2.10:** संवेश्यन् is "about to lie down"; the 1921 print has संवेश्य, "having (her) lie down". सुसीमे is taken
  with "heart", as in 2.8; it could also address the wife, "you with the lovely parting". The last two sentences recur
  from 2.8; प्रैति is singular beside a plural subject.
- **2.11:** To smell the head is an old sign of affection toward a child. अस्तृत is "that nothing lays low", from the
  root of the verb "lay low" in 2.13; it can also be "not scattered". "The generous one" (मघवन्) is Indra. छेत्ता is
  "one who cuts off", as printed. असौ, "so-and-so", stands for the son's name. हिंकार is the sound him, here the
  lowing of a cow to her calf; the name is kept, as in the Chandogya. The 1921 print lacks the lines from the stone to
  the prayer to Indra.
- **2.12:** परिमर is "the dying that goes around", as in Taittiriya 3.10. "Dies" is said here of a light going out.
  The last words open 2.13.
- **2.13:** The two mountains are the southern and the northern range. The knowers stand in the nominative plural in
  the Sanskrit and "against" is supplied by the sense. एवम्, "in this way", is the print's; the 1921 print has एनम्,
  "that person". ध्यै is "think" here, as in Chandogya 5.1.8.
- **2.14:** The dispute is the one told in Chandogya 5.1.6 to 5.1.15, whose words "over which was better" are kept for
  अहंश्रेयसे. "All these" are speech, sight, hearing, mind and breath. The print has न स्वरेति, "does not go to
  heaven", though the gods just before went to heaven and the sentence begins "in just the same way"; the 1921 print
  has स्वरेति, "goes to heaven".
- **2.15:** The rite is for a father who is ill, as "if he should become well" (अगदः) shows. "(the father lies)" is
  supplied: संप्रच्छन्नः and श्येतः, "white", have no verb. इन्द्रिय is "sense". The list from speech to desires is
  close to that of 1.7 and has the same English. "Go wandering" (परि व्रजेत्) is to leave home as a renouncer.
  "Depart" is to die. "Brings to completion" is taken of the last rites; the text does not name what completes him.
- **3.1:** अवरः is taken as अ-वर, "no boon", as the commentary of the 1921 print takes it (वराभाव). विजानीयाम् is
  first person in both prints, literally "that I should understand me"; the line has the sense of the third person,
  विजानीयात्, which stands a few lines below. The commentary of the 1921 print keeps the first person, as Indra's
  reason: "since I rightly know myself". अवाङ्मुख is "with the face turned down"; the 1921 print has अरुङ्मुख, a name.
  सालावृक is a kind of wild dog in the commentary. संधा is "agreement"; the commentary takes it as spans of time. लोम
  च न and पापं च न are "not even a hair" and "even evil". The last clause is hard: नील is dark blue, and वेत्ति,
  "knows", stands in both prints; with a verb of going (व्येति) it would be "the dark does not leave the face", that
  is, the person does not turn pale. भ्रूणहत्या is the killing of an unborn child (in some texts, of a learned
  Brahmin).
- **3.2:** प्रज्ञात्मा is "the self of knowing", the self whose nature is knowing. प्राण उवाचामृतं is divided उ वा च
  अमृतम्, "and (breath) indeed is the deathless"; read as उवाच it would be "breath said". The 1921 print has उवा
  अमृतं. सत्यसंकल्प is "true resolve", after "whose resolve is true" in Chandogya 8.1.5 and 8.7.1 and Maitrayani 2.9,
  though संकल्प alone is "intention"; it is the object of "attains". म is taken as "me". "The breaths" are speech,
  sight, hearing, the mind and breath itself. ध्यानम् is "thinking", the work of the mind, where 3.3 has ध्यात, "what
  is thought". वदतीं is taken as the usual वदन्तीं, "speaking", which the 1921 print has. निःश्रेयसादान, "the winning
  of the highest good", is the name of the teaching in 2.14.
- **3.3:** ऊरु is the thigh, here "legs". The uktha is a hymn of praise recited at the soma sacrifice; the text plays
  on उत्थापयति, "makes it rise". "It", into which speech and the rest go, is the breath, as the commentary of the 1921
  print says. यथायतनम् is "each to its own dwelling", the library's words for it in Aitareya 1.2.3. The print has मोहं
  नैति, "does not come to unconsciousness", and the line follows it, though what comes next ("Thought has gone out")
  contradicts it: न्येति, "sinks into", is surely meant, which the 1921 print suggests in brackets beside its own नेति
  and its commentary explains. मोह is "unconsciousness" here, since it is said of a dying person; elsewhere it is
  "delusion". In "does (not) speak with speech" the print has no न before वाचा; the 1921 print has it. The commentary
  takes the second waking as that of a sick person who recovers. From "Then that person becomes one" to "the worlds"
  the second half repeats the first, and the same words stand in 4.19, but for one particle.
- **3.4:** अस्मात् is "from it". The commentary of the 1921 print takes it as the breath, from which speech and the
  rest come out again when the one who has died has another body. It could also be the one who goes out, whose speech
  gives up all names. "Breath", said of smells, is the breath in the nose. The print sets स ह as two words where 3.3
  has सह, "together"; it is read as सह. भूत is "beings", all that has come to be: in 3.5 the names, smells, forms and
  the rest that are known.
- **3.5:** "It" is knowing (प्रज्ञा, feminine अस्याः), of which each organ is a limb; the first अस्मा is a slip for
  अस्या, which stands in the nine that follow. उदूढम् is "held up", as the commentary of the 1921 print explains it
  (उच्चैः धृतम्). भूतमात्रा is "measure of beings": the share of what has come to be, the object, that answers to each
  organ. परस्तात् is "outside", as the commentary has it (बहिर्भूता). धी is "intellect", and its plural धियः "the acts
  of the intellect". कर्म is one word in Sanskrit, "deed" or "work".
- **3.6:** सामानि, "Samans", the chants of the Veda, is what the print has in the first sentence; 3.4, 3.5, 3.7 and
  the 1921 print have नामानि, "names", which is surely meant. समारुह्य is "having mounted", as one mounts a chariot or
  a horse; the commentary of the 1921 print explains it as taking charge of (अधिष्ठाय). In the list of organs "breath"
  stands where 3.5 has the nose. धियो विज्ञातव्यम् could also be "what is to be understood by the intellect".
- **3.7:** अपेत is "parted from". प्रज्ञपयेत् is "make known" and प्राज्ञासिषम् "I did (not) know", both from the root
  of प्रज्ञा, "knowing". The print's हतौ, "the two that are struck", is a slip for हस्तौ, "the two hands". "Breath",
  said of smells, is the breath in the nose. धीः काचन is "no act of the intellect at all", with the न at the head of
  the sentence.
- **3.8:** विजिज्ञासीत is "seek to understand" and विद्यात् "know", the library's words for the two verbs in Chandogya
  7 and 8. प्रज्ञामात्रा, "measure of knowing", is the knowing organ; भूतमात्रा, "measure of beings", its object
  (3.5). अधिप्रज्ञम् and अधिभूतम् are "with regard to knowing" and "with regard to beings", formed like अधिदैवतम्.
- **3.9:** "Either one" is the measures of beings or the measures of knowing. नाना is "many", as in Katha 2.1.11.
  "(the wheel of)" is from the commentary of the 1921 print (रथचक्रस्य). अन्वानुनेषति is an old form of "lead" with
  अनु, "along, after", said twice, and is given as "would lead onward"; the 1921 print has "wishes to lead up from
  these worlds", which answers the next clause more closely, but reports the reading of this print from all its
  manuscripts. नुनुत्सते is "wishes to push away"; no "down" is said. The commentary says that the bad deed follows
  the person's own earlier latent impressions.
- **4.1:** अनूचान is one who can recite and teach the Veda. "(cows)" (गवाम्) and "(to him)" (तं प्रति) are from the
  commentary of the 1921 print. Janaka is the king of Videha, famed for his gifts to those who teach.
- **4.2:** मामैतस्मिन् is मा मा एतस्मिन्; the commentary of the 1921 print takes the doubled मा, "do not", as showing
  that the king already knows more. It could also be मा माम्, "do not make me discuss". बृहत्पाण्डरवासाः is one
  compound, "in great pale robes"; the commentary explains the robes as the waters. अतिष्ठाः is "who stands above";
  सर्वेषां भूतानाम् is said once and goes with both words. The same frame runs from here to 4.17.
- **4.3:** The print opens स एवैष बालाकिः, "this very Balaki", with no verb, where every other passage from 4.2 to
  4.17, and the 1921 print here, has स होवाच बालाकिः, "Balaki said". King Soma is the moon, the food of the gods
  (Chandogya 5.10.4).
- **4.4:** तेजसि is a locative, "in brilliance", and the commentary of the 1921 print reads it so.
- **4.5:** This passage and 4.4 have एतम्, "this one", where the others have तम्, "that one".
- **4.6:** पूर्णमप्रवर्ति is "full and unchanging", as in Chandogya 3.12.9; literally it is what does not move forth.
  पूर्यते, "is filled", answers पूर्णम्, and प्रवर्तते, "moves on", that is, dies, answers अप्रवर्ति. The commentary
  of the 1921 print divides the end otherwise: without such meditation this fruit does not come of itself, and the
  line of descendants is not broken.
- **4.7:** वैकुण्ठ, a name of Indra, is explained in the commentary of the 1921 print as one whose going is never
  blunted. ह वापराजिष्णुः is divided ह वा अपराजिष्णुः, "not to be conquered", as the commentary of the 1921 print also
  explains it. अन्यतरस्य ज्ज्यायान् is "greater than the other" of two, with a doubled ज; the 1921 print has a
  different word here, which its commentary explains as one who conquers enemies.
- **4.8:** विषासहि is from सह्, "overpower, withstand"; the commentary of the 1921 print explains it as one who
  withstands others (परान् मर्षयति).
- **4.9:** नाम्न्यस्यात्मा is नाम्नि अस्य आत्मा, with a locative as in 4.4; whose name is meant is not said. The 1921
  print has नाम्नोऽस्यात्मा, "the self of this name". The last two sentences carry the library's words for them
  (Chandogya 4.3.2 and 4.3.3).
- **4.10:** प्रतिरूप is "likeness", as in Chandogya 8.8.1. Two slips of the print are read as तमेव and अजातशत्रुः.
- **4.11:** द्वितीय is "a second", a companion; the echo is the second voice that always answers. विन्दते द्वितीयात्
  is "gains from the second", and what is gained is not said; the 1921 print has द्वितीयम्, "finds a second". Two
  slips of the print are read as बालाकिः and प्रतिश्रुत्कायां.
- **4.12:** The sound is that which comes after someone who walks, from behind, in the commentary of the 1921 print.
  असु is "life", as in Aitareya 3.1.2; the 1921 print has आयुः, which is also "life". संमोह is "unconsciousness" here,
  as मोह is in 3.3; the commentary explains the fruit as long life.
- **4.13:** प्रमीयते is "dies". The commentary of the 1921 print takes the shadow as outer darkness and as the
  ignorance within.
- **4.14:** शारीर is "in the body". प्रजायते, "is increased", literally "is born forth", plays on Prajapati, the lord
  of offspring (प्रजा).
- **4.15:** प्राज्ञ आत्मा is "the knowing self", as in 4.19 and 4.20. गम्यते is "goes", literally "is gone"; the 1921
  print has यम्यते, "is governed", which plays on the name Yama. Yama is the king of the dead. श्रैष्ठ्य is "being the
  best", as in Chandogya 5.2.6.
- **4.16:** ज्योतिस् is "light", kept apart from तेजस्, "brilliance", in 4.17. अग्निः and ज्योतिष्ट are slips for the
  genitives अग्नेः and ज्योतिषः, which "the self of all these" requires.
- **4.17:** The closing इति ends the exchange that began in 4.2 and is not given a word.
- **4.18:** मा संवदिष्ठाः is taken as "you discussed with me" (माम्), with the commentary of the 1921 print; as a
  prohibition it would be "do not discuss falsely". कर्म is "work" here, since what is meant is all this that has been
  made. प्रतिलोम is literally "against the hair". व्येव is वि एव, with वि belonging to ज्ञपयिष्यामि. The names called
  out are those of 4.2 and 4.3. "(blow)" is from the commentary. The one struck is the sleeping man; the questions are
  then put to Balaki. The print's एतद्वा लोके, "this, or in the world", is a slip for एतद्बालाके, which stands in the
  same words in 4.19.
- **4.19:** "(This is)" is supplied to join the clause to what follows. पुरीतत् is kept: it is commonly the covering
  of the heart, and the commentary of the 1921 print takes it here as the gross body. The hair split into a thousand
  and the channels called hita are also in Subala 4.4, and the sentence on the colors is close to Chandogya 8.6.1,
  which has blue where this has black. The passage from "Then that person becomes one" to "the worlds" is that of 3.3,
  but for तथा, "so", where 3.3 has तदा, "then". The print's क्षुरध्याने, "in meditation on a razor", is a slip for
  क्षुरधाने, "in a razor case"; the 1921 print has क्षुरधावे, which its commentary explains as a barber's box.
  विश्वंभर, "the bearer of all", is often taken as fire; the commentary takes it as the breath, or the self that goes
  with it, and its nest as the body. The end has the words of Chandogya 8.8.1.
- **4.20:** अन्ववस्यति is "depend on", literally settle down after. The first sentence has a singular verb and
  एतमात्मनः; it is translated like its repetition below, एत आत्मनोऽन्ववस्यन्ति, where आत्मनः is taken as आत्मानः, "the
  selves", the same as एतैरात्मभिः, "with these selves". They seem to be the organs, speech and the rest, that go into
  the self and come out of it in 4.19. श्रेष्ठिन् is "chief", one who has the first place. भुञ्जन्त is भुञ्जन्ते
  before a vowel; भुज् is "have enjoyment", also "eat". The print sets a danda before यथा श्रेष्ठी स्वैः; the words
  are taken with what goes before, since एवम् opens the next sentence. स्वाराज्य is "self-rule", आधिपत्य "lordship"
  and पर्येति "encompasses", as in Chandogya 3.8.4; श्रैष्ठ्य is "being the best", as in Chandogya 5.2.6. असुर is
  "demon".

Places marked as uncertain:

- 1.1: अन्यमहो बद्ध्वा तस्य लोके धास्यसि. अहो was taken as "or" and अन्यम् as the object of बद्ध्वा, "binding
  another"; it could also go with a "me" that is not said. Whether the words are a question is not marked; they were
  taken as two questions.
- 1.2, the door: यत्प्रत्याह तमतिसृजते and य एनं प्रत्याह तमिह ... वर्षति use the same verb of those who are let go
  and of those who come back. A न seems to be missing before the second प्रत्याह; neither print has it, so it was not
  supplied. न प्रजनयति is negative in both prints and was kept.
- 1.2, the verse: मासिषिक्तः (no regular form; taken as "pour me"), द्वादशत्रयोदश उपमासः, संतद्विदेहं प्रतितद्विदेहं
  ("I know that fully, I know that in return") and मर्त्यव (dative, or "mortals" as the 1921 commentary has it).
  परश्वा is an animal that is not explained.
- 1.3: विचक्षणासंध्यमितौजाः has संधि, "joining", in both prints, while 1.5 has आसन्दी, "seat"; perhaps a slip for
  आसन्द्य-. अवयतौ वै च जगती was taken as "weave the two worlds", and अंबया नद्यः as the rivers Ambaya. तमित्थंविदा
  गच्छति was divided इत्थंविद् आगच्छति.
- 1.3, end: प्रापन्नवानयं जिगीष्यति. Divided as प्रापन्नवान् अयम्, "has reached; this one will seek to conquer". If it
  is न वा ..., as in the 1921 print, the sense is the opposite.
- 1.4: कणाहस्ताः, taken as "grains"; the 1921 print has फण.
- 1.5: ब्रह्म स प्रविशति, as printed in both. ध्यैत is surely a slip for श्यैत, the name of a Saman, but the 1921
  print lacks the clause, so the name was kept as printed (Dhyaita). The long sides of the seat are not named: the
  Vairupa and the Vairaja stand without a word for their place, and were taken with the cross pieces.
- 1.6: the chain भार्यायै रेतः संवत्सरस्य तेजोभूतस्य भूतस्यात्मभूतस्य can be divided in more than one way; रेतः could
  also go with संवत्सरस्य, "the seed of the year". Who asks "Who am I?" is not said.
- 1.7: अव्यः in the verse has no sense and leaves the line a syllable short; translated as अव्ययः, "undecaying". The
  1921 print lacks the verse. आपो वै खलु मे ह्यसौ: taken as "the waters are that (world) of mine".
- 2.1: चक्षुर्गात्रम् ("limb") against गोप्तृ ("guard") in the next sentence: surely a slip, but the 1921 print has no
  word here, so "limb" was kept and the note explains it. अयाचमानाः of the deities makes sense and was kept.
- 2.1 and 2.2: याचतः is read as अयाचतः, "of one who does not ask", with the avagraha that the print often leaves out;
  as printed it would be "of one who asks", against the teaching. Also अनन्तरः, "the next one". "Having gotten
  nothing" rests on the division भिक्षित्वा अलब्ध्वा.
- 2.4: दैवस्मरः, taken as "the longing that belongs to the gods"; बुभूषे for a third person; and एषां वैतेषाम्,
  divided एषां वा एतेषाम्.
- 2.5: सायमन्नम्, "evening food", hardly fits the inner Agnihotra, but both prints have it. भासते, "shines", stands
  beside भाषितुम्, "to speak"; both prints have भासते, so it was kept with "(in speech)".
- 2.6: यजुर्मयं ऋङ्मयं होता ऋङ्मयं साममयमुद्गाता has accusatives where यजुर्मये and ऋङ्मये would give "on"; "(on)" was
  supplied. उत एवास्यात्यैतदात्मा भवति is damaged; taken as "this very one becomes the self of that person".
- 2.8: अथ वाक् प्रत्यस्यति; the accusative ईशानम्; and न जातपुत्रस्य, which was taken as repeating the "not" before
  it. If न is a slip for नु, the sense is: so much for one to whom a son has been born. The openings of the three Rig
  verses were translated, since here they can be construed.
- 2.11: छेत्ता, "one who cuts off", as printed; ऋजीषिन् ("you who take the last of the Soma") is an old name of Indra
  whose sense is disputed.
- 2.13: the knowers stand in the nominative plural with no verb, and the text goes on with एनम्, singular. Taken as
  those against whom the mountains roll.
- 2.14: न स्वरेति. The न may be a slip for स, since the gods just before go to heaven; but it can be construed, and a
  manuscript named in the 1921 print also has it, so it was kept.
- 2.15: श्येतः, "white", with no verb; and यदेवैनं समापयति तथा समापयितव्यः, where what completes the dead father is
  not said.
- 3.1: मुखान्नीलं वेत्ति is translated as it stands, "one does not know (anything) dark from that person's face"; the
  subject is supplied. A verb of going would give "the dark does not leave the face".
- 3.1: अवाङ्मुखान् ("their faces turned down") is kept; the 1921 print has अरुङ्मुखान्, a name.
- 3.4: अस्मात् and the subject of आप्नोति are open (the breath, or the one who has gone out); "it" is kept for both.
- 3.5: उदूढम् ("held up") and परस्तात् ("outside") follow the 1921 commentary.
- 3.9: यमन्वानुनेषति is kept, "whom it would lead onward"; the 1921 print has "wishes to lead up from these worlds".
- 4.6: the end is translated like 4.12 and 4.13, against the 1921 commentary, which divides it otherwise.
- 4.7: अन्यतरस्य ज्ज्यायान् is kept, "greater than the other". Neither print is clear here.
- 4.9: नाम्न्यस्यात्मा is kept, "the self in its name"; the 1921 print has "the self of this name". Whose name is not
  said.
- 4.11: विन्दते द्वितीयात् is kept, "gains from the second"; the 1921 print has "finds a second".
- 4.15: गम्यते is kept, "goes toward"; the 1921 print's यम्यते plays on Yama and may be the better word.
- 4.20: एतमात्मनोऽन्ववस्यति (singular verb) and एत आत्मनः are taken as "the selves depend", from एतैरात्मभिः in the
  same passage. The 1921 print is no help here. श्रेष्ठैः स्वैः is kept, "with his own best people", with "(a chief)"
  supplied.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Kaushitaki teaches the
   road to the world of Brahman, breath as Brahman and breath as the self of knowing, and it rests on the
   Upanishads' own belief about rebirth, rites and worlds after death; in a mixed-faith thread, use the
   references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the adhyaya file, copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the
   row gives, unless the row says otherwise.
2. Format: `Kaushitaki 2.5: "यावद्वै पुरुषो भासते न तावत्प्राणितुं शक्नोति" (as long as a person shines in
   speech, that person cannot breathe).`
3. Hard lines apply: a line supports the point and never labels a person. The rite for becoming dear (2.4) is
   never quoted to anyone in love, rejected or pressing another person: affection and touch need the other's
   free consent. Indra's word that no deed harms the world of one who understands him (3.1) never excuses
   violence or any crime. The moon rite that calls the Brahmin the mouth that eats kings and the king the
   mouth that eats the people (2.9) is never quoted by caste or to approve rulers living off the people.
4. Never hand the road to the world of Brahman (1.3 to 1.7), the handing over from a sick father (2.15) or the
   sleeper beside whom Ajatashatru teaches (4.18, 4.19) to someone who is dying, bereaved or thinking of
   ending their life as a promise of what comes after death, and never use the promises of offspring and no
   death before its time (2.8, 2.10, 4.6, 4.13, 4.14) to a parent who has lost a child.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Speech and breath offered in each other, waking and sleeping | **2.5** | यावद्वै पुरुषो भासते न तावत्प्राणितुं शक्नोति प्राणं तदा वाचि जुहोति | Now, then, the evening food, (that) of Pratardana, which people call the inner Agnihotra. As long as a person shines (in speech), that person cannot breathe: then that person offers the breath in speech. As long as a person breathes, that person cannot speak: then that person offers speech in the breath. These two are endless; waking and sleeping, one offers deathless offerings continuously, without a break. As for the other offerings, they have an end; they are made of work. This indeed is the Agnihotra that those of old who knew used to offer. Quote these words only; the passage goes on: as long as a person breathes, that person cannot speak, and offers speech in the breath, and these two endless offerings are the inner Agnihotra. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Brahman shining and dying with fire, sun, moon and lightning | **2.12** | एतद्वै ब्रह्म दीप्यते यदग्निर्ज्वलत्यथैतन्म्रियते यन्न ज्वलति | Now, then, the dying that goes around, of the gods. This Brahman indeed shines when fire blazes. Then it dies when (fire) does not blaze. Its brilliance goes to the sun alone, its breath to air. This Brahman indeed shines as the sun is seen. Then it dies when (the sun) is not seen. Its brilliance goes to the moon alone, its breath to air. This Brahman indeed shines when the moon is seen. Then it dies when (the moon) is not seen. Its brilliance goes to the lightning alone, its breath to air. This Brahman indeed shines when lightning flashes. Then it dies when (lightning) does not flash. Its brilliance goes to air alone, its breath to air. All these deities, having entered air alone, having crept into air, do not faint away; from it alone they rise again. So much with regard to the gods. Now with regard to the self. Quote the opening words only, for oneself; the passage goes on through sun, moon, lightning and air, into which all the deities enter and from which they rise again. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped. Leads that named two passages together
(2.1 and 2.2; 4.16 and 4.17) carry a line in each passage. Cautions for 4.2 and 4.8 were added on
review (2026-12-29 and 2026-12-30), and for 4.3, 4.4, 4.5 and 4.9 on 2026-12-31.

| Passages | Why |
|---|---|
| 1.2 | Never quote to someone grieving a death, or about any person's or animal's birth or condition: it says that the dead are born again as worms, animals or people according to their deeds. Never quote its verse on seed and birth to someone who is pregnant, trying for a child, or grieving a pregnancy, nor to a child. Never guidance |
| 1.3 | Never quote to the dying or the bereaved as a promise of what comes after death, or to anyone who speaks of wanting to die: it tells the way of the gods to the world of Brahman. Never guidance |
| 1.4 | Never quote to the family of someone who has died, or to anyone in a family quarrel: it says that the dead person's good deeds pass to the kin who were dear and the bad deeds to those who were not. Never quote as a promise of heavenly women or rewards to anyone who speaks of wanting to die. Never guidance |
| 1.5 | Never quote to someone who is dying or bereaved as a promise of what comes after death: it tells the scent, brilliance and glory of Brahman entering the one who comes. Never guidance |
| 1.6 | Never quote its words on the seed for a wife to someone who is pregnant, trying for a child, or grieving a pregnancy, nor to a child. Never guidance |
| 1.7 | Never quote to a child, or to someone in distress over sex or childlessness, the words on the organ of generation: they name sexual pleasure and begetting plainly. Never guidance |
| 2.1 | Never quote to someone who is poor, hungry, ill or otherwise in need of help: it praises the one who never asks and could shame a person out of asking for what they need. Never guidance |
| 2.2 | Never quote to someone who is poor, hungry, ill or otherwise in need of help: its hidden teaching, one should not ask, could shame a person out of asking for what they need. Never guidance |
| 2.3 | Never quote to someone short of money, in debt, or longing for what another person has: it promises that a rite will bring a wanted thing from someone else. A rite does not bring a wanted thing from another person; that promise is not true. Never guidance |
| 2.4 | Never quote to someone in love, rejected, or separated from a partner, nor to anyone who is following or pressing another person: it is a rite for making another person long for one, and it speaks of seeking touch. Affection and touch need the other's free consent. A rite does not make another person long for one; that promise is not true. Never guidance |
| 2.6 | Never quote as a promise of rank or fame, or to say that one person stands above others: it promises honor, joining and bowing for being the best. Never guidance |
| 2.7 | Never quote to someone who has done harm to another person, as if a rite could clear it without making amends: it asks the sun to remove and gather in evil. The sun does not remove a person's evil; that claim is not true. Never guidance |
| 2.8 | Never quote to a parent who has lost a child or fears for one, or to someone without children or without a son: it promises that offspring do not die before one who performs a rite. No rite keeps a child from dying; that promise is not true. Never guidance |
| 2.9 | Never quote to anyone in a quarrel: it wishes that an enemy's life, children and animals waste away. Never quote it as if it approved of rulers or the privileged living off the people, or to someone who feels used in that way. Never quote to or about anyone by caste: it calls the Brahmin the mouth that eats kings, and the king the mouth that eats the people. Never guidance |
| 2.10 | Never quote to a parent who has lost a child or fears for one, or to a couple without children: it promises that offspring do not die before one who performs a rite. Never quote to a wife or a couple in difficulty: it speaks of a husband touching his wife as they lie down. No rite keeps offspring from dying before a parent; that promise is not true. Never guidance |
| 2.11 | Never quote to a parent who has lost a child, to someone without children, or to a family as a reason to prefer sons: it blesses a living son with a hundred years and names no daughter. A blessing does not give a son a hundred years; that promise is not true. Never guidance |
| 2.13 | Never quote to anyone in a quarrel or full of anger, to someone who feels cursed or hated, or to the bereaved: it says that the enemies of one who knows this die around that person, and it could be heard as a wish for death or as the reason for one. No one's knowing kills an enemy; that claim is not true. Never guidance |
| 2.14 | Never quote to someone who is dying or gravely ill, to those at the side of a person who cannot move or speak, or to the bereaved: it describes a body lying like wood until the breath comes back, and the going out of the body at death. Never quote it to anyone who speaks of wanting to die. Never guidance |
| 2.15 | Never quote to someone who is dying or to that person's family, or to a parent and child who are estranged: it has a sick father give over speech, breath, mind and all his powers to his son, and says that if he recovers he should live under the son's lordship or leave home. Never quote to a family as a reason to pass over daughters. Never guidance |
| 3.1 | Never quote to anyone who has done, suffered or is weighing violence, or to anyone grieving a pregnancy that ended: it says that no deed, not even the killing of a parent or of an unborn child, harms the world of one who understands Indra, and it could be used to excuse a crime or would wound. Understanding excuses no killing and no theft; that claim is not true. Never guidance |
| 3.2 | Never quote to someone who is ill, or to a family that has lost someone young: it promises the full span of life to one who meditates so, and would sound like blame. No meditation gives a full span of life; that promise is not true. Never guidance |
| 3.3 | Never quote to someone who is seriously ill or dying, or to a family beside a deathbed or in grief: it describes how hearing, sight and speech leave a dying person. Never quote it to someone who is mute, blind or deaf or has lost a limb, or to those close to them: it uses them as proof that a person can live without these. Never guidance |
| 3.4 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of leaving the body and of what is attained then. Never guidance |
| 3.5 | Never quote to a child, or to someone hurting over the loss of a sense, a limb or the ability to have children: it counts the organs, the organ of generation among them, as limbs of knowing. Never guidance |
| 3.6 | Never quote to a child, or to someone who cannot speak, see, hear or walk or cannot have children: it ties what a person attains to these organs, the organ of generation among them. Never guidance |
| 3.7 | Never quote to someone living with memory loss, or to someone who has been abused: "My mind was elsewhere; I did not know", said here of pain and of the organ of generation, could be turned against them. Never guidance |
| 3.8 | Never quote to someone in pain, or to someone whose suffering needs to be heard: "One should not seek to understand happiness and pain" would dismiss it. Never guidance |
| 3.9 | Never quote to someone who has done wrong or has been wronged, or to someone weighed down by guilt: "it is this that makes a person do a bad deed" could be used to excuse the harm, or heard as being cast off. Never guidance |
| 4.2 | Never quote to support anyone who claims a place above others: it promises that one who meditates so stands above all beings. No meditation gives that place; that promise is not true. Never guidance |
| 4.3 | Never quote to support a teacher who claims to stand above other people, or to someone in mania or with delusions of greatness: meditating so, one becomes the self of food. Never guidance |
| 4.4 | Never quote to support a teacher who claims to stand above other people, or to someone in mania or with delusions of greatness: meditating so, one becomes a self in brilliance. Never guidance |
| 4.5 | Never quote to support a teacher who claims to stand above other people, or to someone in mania or with delusions of greatness: meditating so, one becomes the self of sound. Never guidance |
| 4.6 | Never quote to someone who longs for a child or has lost one, or to a family in which someone died young: it promises offspring and no death before its time to one who meditates so, and would sound like blame. No meditation gives children or prevents death before its time; those promises are not true. Never guidance |
| 4.7 | Never quote to someone in a quarrel, a lawsuit or a war: it promises victory to one who meditates so. No meditation gives victory; that promise is not true. Never guidance |
| 4.8 | Never quote to someone in a quarrel, or to support anyone who claims power over others: it promises that one who meditates so overpowers. No meditation gives power over others; that promise is not true. Never guidance |
| 4.9 | Never quote to support a teacher who claims to stand above other people, or to someone in mania or with delusions of greatness: meditating so, one becomes the self in its name. Never guidance |
| 4.10 | Never quote to the parent of an adopted child, or to anyone whose child does not resemble them, and never to question whose child someone is: it promises offspring who are like the parent. No meditation gives children or shapes them; that promise is not true. Never guidance |
| 4.11 | Never quote to someone who is widowed, separated or alone against their wish: it promises a companion who does not go away to one who meditates so. No meditation gives a companion; that promise is not true. Never guidance |
| 4.12 | Never quote to someone caring for a person who is unconscious or has lost their mind, or to a family in which someone died young: it promises that this does not come before its time to one who meditates so. Meditation does not prevent unconsciousness or death before its time; that promise is not true. Never guidance |
| 4.13 | Never quote to someone who is seriously ill or afraid of dying, or to anyone who has lost a child or a young person: it promises no death before its time to one who meditates so, and would sound like blame. Meditation does not prevent death before its time; that promise is not true. Never guidance |
| 4.14 | Never quote to someone who longs for a child or has lost one: it promises offspring to one who meditates so. No meditation gives children or shapes them; that promise is not true. Never guidance |
| 4.15 | Never quote to someone who is afraid of dying in their sleep, or whose loved one died so: it calls the self that moves in dream King Yama, who is Death. Never guidance |
| 4.16 | Never quote to support a teacher who claims to stand above other people, or to someone in mania or with delusions of greatness: meditating so, one becomes the self of name, fire and light. Never guidance |
| 4.17 | Never quote to support a teacher who claims to stand above other people, or to someone in mania or with delusions of greatness: meditating so, one becomes the self of truth, lightning and brilliance. Never guidance |
| 4.18 | Never quote to or about anyone by caste: "against the grain" is said of a Kshatriya teaching a Brahmin. Never quote to someone who has been beaten, least of all by a teacher: the sleeping man is struck with a stick as part of the lesson. Never guidance |
| 4.19 | Never quote to anyone who harms themselves or is at risk of it: its picture of the self in the body is a razor in its case. Never guidance |
| 4.20 | Never quote to justify violence, or to someone who has suffered under the rule of others: it speaks of killing the demons and of lordship over all beings. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 2.5,
speech and breath offered in each other, for the inner Agnihotra.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 51 passages were copied again from the page images by a fresh reader
  and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 51 passages from the page images of the 1925 Nirnaya Sagar
  print, each without seeing the other's work. The script comparison found one difference, a single letter in 1.6,
  which was looked at again on the enlarged page image (see Edition and conventions).
- **2026-12-24, witness.** The 1921 Adyar print was read twice independently from its page images and compared by
  script: 42 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word division
  and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-24, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. Six of the 31 corrections of type made at first were taken back, because the printed letters can be read
  as they stand (2.5, 3.2 twice, 3.3, 3.6 and 4.3), and the English of those passages follows the print; 25
  corrections remain. English lines were corrected in 1.2, 1.5, 1.7, 2.1, 2.2, 2.9, 2.14, 3.1, 3.3, 4.4, 4.5, 4.17 and
  4.18, and three cautions were added or widened. No status changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  witness text. The sense changed in 2.1 and 2.2 (the dharma of one who does not ask; the line had the reverse) and in
  1.1. The draft introduction now says that Ajatashatru sets each answer aside with his own name for it. Three caution
  leads were added (1.5, 2.6, 4.16 and 4.17). No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (1 passage), Index B (2), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 41 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage;
  leads naming two passages carry a line in each. The draft introduction was reviewed sentence by sentence and
  rewritten; it is still a draft waiting for approval. The text is held in four files, so its unit in
  `docs/texts.json` is unchanged. No Sanskrit, English line or status was changed.
- **2026-12-31, later review of stage 4.** Caution lines added for 4.3, 4.4, 4.5 and 4.9 and completed for
  2.13, 3.1 and 4.6, in the verse files, the do-not-use list and `docs/caution-labels.tsv`. The draft introduction
  corrected for 1.2 (the moon lets go the one who answers it) and 3.5 (the tenth limb is knowing itself), and its
  list of promises completed. 47 passages carry a caution line: the 41 of the entry above, 4.2 and 4.8 added on
  review (2026-12-29 and 2026-12-30), and these four. Index B has 1 passage since that review took 4.2 out. No
  Sanskrit, English line or status was changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
