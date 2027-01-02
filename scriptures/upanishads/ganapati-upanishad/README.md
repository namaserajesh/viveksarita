# Ganapati Upanishad: the whole text

The *Ganapati Upanishad*: 19 numbered passages, prose with a few verses set into it (7 and 10 to 14), in one file,
[`ganapati.md`](ganapati.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text गणपत्युपनिषत्, so that is the registry's Devanagari title. The 1925 Nirnaya Sagar
print adds ॥ ९२ ॥, its number in that book, and closes the text इति गणपत्युपनिषत्समाप्ता; the verse it sets over the
text says गणेशोपनिषद्. The base print has no closing line that names the text, which ends with the words
वेदेत्युपनिषत् in 19; the closing line of its commentary, गणपत्युपनिषद्विवरणं सम्पूर्णम्, counts the text as the 89th
of the 108. The text calls itself अथर्वशिरो in 16 and अथर्वशीर्षम् in 17, so the search names include Ganapati
Atharvashirsha. The Atharvashiras, on Rudra, is another Upanishad.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Ganapati Upanishad is a hymn to Ganapati, the god Ganesha, with his mantra (sacred words), a picture of him for
> meditation and a list of rewards (1 to 19). The speaker greets him (1) and calls him the sole maker, the sole upholder
> and the sole one who takes away, all this, which is Brahman, the highest reality, and the self (2). The speaker says
> that the words are right and true (3) and asks for protection on every side, for the one who speaks, the one who hears
> and the student (4). Ganapati is called made of speech, consciousness, bliss and Brahman (5). The world, it says, is
> born from him, stands through him and returns into him, and he is Brahma, Vishnu, Rudra and other gods (6). His seed
> syllable, a short sound that stands for him, is built up letter by letter (7, 8), its seer, its meter and its deity
> are named (9), and a verse asks him to urge us forward (10). For meditation he is pictured one-tusked and four-handed,
> with noose and goad, freedom from fear and the giving of boons, a mouse on his banner, clothed in red, compassionate
> to devotees (11 to 14).
>
> Homage to him as the destroyer of obstacles and the son of Shiva follows (15), and the rest is about rewards. Study is
> said to make one fit to be one with Brahman, to bring happiness on every side, to let no obstacle hold one back, to
> free one from the five great sins and the lesser ones, and to give dharma (right conduct), wealth, desire and
> liberation (16). The text is not to be given to one who is not a student, and whoever gives it away out of delusion
> becomes more sinful (17). A thousand repetitions are said to bring about whatever one desires. Worship with durva (a
> grass) is said to make one like Vaishravana, the god of riches, with parched grain to bring fame and wisdom, and with
> a thousand sweet balls the fruit wished for; murmuring it while fasting is said to bring knowledge, murmuring it at an
> eclipse of the sun, in a great river or near an image to make the mantra succeed, and having eight Brahmins learn it
> to bring the luster of the sun (18). One who knows this becomes a knower of all, it ends (19). None of this is true as
> a promise: no recitation, fast or offering brings wealth, success in studies or a cure, and none undoes a wrong. A
> fast can harm someone who is ill, looking at an eclipse can harm the eyes, and a great river is dangerous. That only a
> student may be given the text (17) and that Brahmins learn it (18) are rules of its age, and neither birth nor
> standing shuts anyone out of it here.

## Numbering

By passage number (`Ganapati 6`). The base print (Adyar, 1925) numbers its passages in one row from 1 to 19, and no
number is missing or doubled. Inside 4 and 7 it also sets a double danda without a number, which is kept. The 1925
Nirnaya Sagar print has only one number, ॥१॥, which stands inside our 7, after अर्धेन्दुलसितम्; after it the text is
cut by double dandas without numbers, which stand after our 10, 11, 12, 13 and 15 and at the end. It also divides 2
and 3 in another place, with नित्यं at the end of 2: "You are directly the self, always", and then "I speak what is
right". Passages 11 to 14 are one sentence.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 58 to 64. It is chosen as the base because it numbers every passage, 19 in all, while the
  1925 Nirnaya Sagar print has only one number in the text, and because its text is whole and the two reads of it
  agree on every letter. In 9 the Nirnaya Sagar print has the known name of the meter (निचृद्गायत्री) and adds the
  seed syllable गम् that 7 and 8 describe; the commentary printed with the base text counts the mantra as eight
  syllables, as the base has it.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n75 to n81 (leaf = printed page plus 17). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 19 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 19 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. Where the
  reading differed from the stored text, or a letter was worn, another fresh reader looked at the page again without
  being told which reading is stored. No letter changed. नृचद्गायत्री in 9 was seen again as
  printed. The round mark at पूर्वमुच्चार्य in 7, read by both as a vowel stroke, and the one over शिरो in 16 are a
  loose spot of the scan, which stands at the same place on many of its leaves.
- **Slips of type corrected,** each named, with its ground, on its Check line: 9 निचृद्गायत्री, printed नृचद्गायत्री.
  A letter is corrected only where the print's letters cannot be read as they stand. Everything else is the base
  print's, odd forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः, closed by इति शान्तिः), the editor's
  topic headings above the passages (the first is गणपतिस्तुतिः), the footnotes of variant readings, Upanishad
  Brahmayogin's commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on) and, from
  the 1925 Nirnaya Sagar print, the verse between its heading and its chant (यं नत्वा मुनयः सर्वे and so on), the
  words हरिः ॐ before the text, the peace chant before and after it (ॐ भद्रं कर्णेभिरिति शान्तिः), हरिः ॐ तत्सत् at
  the end and its closing line (इति गणपत्युपनिषत्समाप्ता).
- **What only one print has:** the seed syllable लं in 1 is only in the base print; गम् in 9 and the sentence
  महापापात्प्रमुच्यते ("one is freed from great sin") in 18 are only in the 1925 Nirnaya Sagar print. In 9 that print
  sets गणपतये नमः in round brackets after ॐ गम्, and a footnote of the base print gives ॐ गंग from two sources (अ १,
  क).
- **Order of words:** in 4 the sides are named in front, right, behind, left, above and below here, and behind, in
  front, left, right, above and below there. In 6 the three bodies come before the three times here and after them
  there, and in 16 the sentence on happiness comes before the one on obstacles here and after it there.
- **Readings that look odd, kept as printed:** गणादीन्, a plural, in 7, where it has गणादिं and a footnote of the base
  print has गणादं from one source (मु); दन्तिः in 10, where it has दन्ती, with दन्तिः in a footnote; प्रयुंजानो with a
  dot in 16, in both prints; and ब्रह्माद्याचरणं विद्यात् in 18, in both prints.
- **A half verse marked as unclear:** a footnote of the base print to अनुस्वारः in 7 says that this half verse is not
  very clear and that the commentary is given as in its source (एतच्छ्लोकार्धो नातिस्पष्टः). The Nirnaya Sagar print
  has तारेण रुद्धम् । एतत्तव मनुस्वरूपम् there, "enclosed by the taraka syllable; this is your mantra's own form", for
  तारेण युक्तमेतदेव मनुस्वरूपम्.
- **Other footnote readings of the base print:** in 6 three sources (अ १, अ २, उ १) have लयिष्यति for लयमेष्यति; in 13
  two (अ १, अ २) have उत्तमम्, "the highest", for अच्युतम्, "the unfailing one".
- **Slip in the Nirnaya Sagar print:** in 9 it has श्रीमहागणतिर्देवता, without the प of गणपतिर्; it is counted as a
  difference.
- **Worn type in the base print:** in नमस्ते (1) the thin stroke of the sign े is broken, and in लम्बोदरायैकदन्ताय
  (15) the letter ब is filled with ink; both readers read the words so.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 58 to 64, read from the page images of archive.org `dli.ernet.496565` (leaves n75 to n81) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 495 to 497 (leaves n507 to n509; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 8 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 11 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. The two transcriptions of the witness differed at one letter, in 6,
looked at again on the enlarged page image: भूमिरापो. The page or pages named for the witness are those of its own
passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 4, 6, 7, 8, 9, 10, 12, 15, 16, 18. Each reading is
on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: प्रत्यक्षम् is "seen face to face"; केवल is "sole"; कर्तृ, धर्तृ, हर्तृ is "maker,
upholder, one who takes away"; ऋत, सत्य is "what is right, what is true"; अव, पाहि is "protect, guard"; वाङ्मय, चिन्मय
is "made of speech, made of consciousness"; सच्चिदानन्द is "being, consciousness and bliss"; लय is "dissolution";
मूलाधार is "the muladhara"; अनुस्वार is "the nasal sound"; संधान, संधि is "what joins them, the join"; एकदन्त,
वक्रतुण्ड, दन्तिन् is "the one-tusked, the one with the curved trunk, the tusked one"; विघ्न is "obstacle";
अथर्वशिरस्, अथर्वशीर्ष is "Atharvashiras, Atharvashirsha"; अधीते is "studies"; धर्मार्थकाममोक्ष is "dharma, wealth,
desire and liberation"; यजति is "worships". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman",
पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** The words प्रत्यक्षं ब्रह्मासि in 5 stand in Taittiriya 1.1 and 1.12, with
त्वमेव, "you yourself", for त्वं before them and otherwise the same English ("You yourself are Brahman seen face to
face"). The promise to speak what is
right and what is true (3) and the prayer to protect the speaker (4) follow the same passage in other verb forms. The
words सर्वं खल्विदं ब्रह्म in 2 open Chandogya 3.14.1 and Niralamba 9 and stand in Niralamba 39. Here they are said to
Ganapati, with असि after them. 8 uses the terms of Taittiriya 1.3, पूर्वरूपम्, उत्तररूपम्, संधिः and संधानम्, with the
same English but for उत्तररूपम्, "the second form" there and "the form that follows" here, and for संहिता, "the
joining" there and "the joined recitation" here. 10 has the frame of the verse to the sun in Surya 6 (विद्महे, धीमहि,
तन्नो for तन्नः there, प्रचोदयात्), with the same English for these words. The closing words of 6, ब्रह्म भूर्भुवः
सुवरोम्, stand in Pranagnihotra 8 before नमः, with the same English. The words ब्रह्मभूयाय कल्पते in 16 close Bhagavad
Gita 14.26 and 18.53, with the same English, "fit to be one with Brahman". The two sentences on evening and morning in
16 also stand in Akshamalika 16, in the other order, with the same English, and nearly so in Rudrakshajabala 49. The
words न बिभेति कदाचनेति in 18 stand in Taittiriya 2.4 and Sharabha 20, with the same English ("fears nothing ever").
The words अष्टौ ब्राह्मणान् ... ग्राहयित्वा in 18 stand in Akshi 1.1 without सम्यक्, with the same English for these
words.

Notes on single lines:

- **1:** लं is a seed syllable, kept as a sound; the other print does not have it. गणपति is "lord of the hosts", the
  god Ganesha.
- **2:** तत्त्वमसि is read here as तत्त्वम् असि, "you are the real"; the same letters are the great saying "You are
  that" (तत् त्वम् असि), and the echo may be meant. प्रत्यक्षम् is "seen face to face", as in Taittiriya 1.1. The
  maker, the upholder and the one who takes away are the three works of making the world, keeping it and ending it.
  सर्वं खल्विदं ब्रह्म are the words of Chandogya 3.14.1. The commentary reads it as the great saying: "that you are".
- **3:** ऋत is "what is right" and सत्य "what is true", as in Taittiriya 1.1, which this passage and the next follow
  closely. The other print sets नित्यम्, "always", at the end of 2: "You are directly the self, always."
- **4:** अव is "protect" and पाहि "guard". त्वम्, "you", is carried by the command. The giver and the one who holds
  (धातृ) are taken as the one who passes the teaching on and the one who keeps it; "(it)" is supplied. धातृ also means
  "maker". The words for front, right, behind and left are also east, south, west and north.
- **5:** त्वं प्रत्यक्षं ब्रह्मासि carries the English it has in Taittiriya 1.1, without the "yourself" of एव there.
- **6:** चत्वारि वाक्परिमिता पदानि are words of the Rigveda, 1.164.45: speech is measured in four steps. पद is "step";
  it also means "word". The four levels of speech are named in Akshamalika 15. प्रत्येति is "returns"; it can also
  mean "is known". मूलाधार, "the root support", is the center at the base of the spine. The three powers are usually
  counted as will, action and knowledge; the text does not name them.
- **7:** The passage builds the seed syllable gam: g, a, the nasal dot, with Om (तार, "the taraka syllable", the one
  that carries across) before it. गणादीन् is plural in the print; the other print has the singular, "the beginning of
  gana", which is the letter g. वर्ण is "letter". अनुस्वार is "the nasal sound", and the half moon is the curved sign
  under its dot. मनु is "mantra".
- **8:** The words पूर्वरूप, संधि, संधान, "first form, join, what joins them", are those of Taittiriya 1.3. उत्तररूप
  is "the second form" there; here, after a middle and a last form, it is "the form that follows". संहिता is "the
  joined recitation", with the sounds run together ("the joining" in the Taittiriya).
- **9:** निचृद्गायत्री is the name of a Gayatri that is one syllable short; the print has नृचद्गायत्री, a slip of
  type. The other print has the seed syllable gam after Om, and then गणपतये नमः in round brackets. The commentary
  counts the mantra as one of eight syllables, om ganapataye namah, as our print has it.
- **10:** The verse follows the pattern of the Gayatri, like the verse to the sun in Surya 6, and has the same English
  for the same words. दन्तिः is so printed; the other print has दन्ती. Both are "the tusked one".
- **11:** Passages 11 to 13 are one sentence with 14: they describe the one meditated on. पाश is "noose" here, a thing
  held in the hand; elsewhere in these texts it is "bond". Freedom from fear and the giving of boons are shown by two
  gestures of the hands.
- **12:** रक्तलम्बोदर is one word in the print, "with a red, hanging belly"; the other print has "red, with a hanging
  belly".
- **13:** अच्युत is "the unfailing one", also a name of Vishnu. प्रकृति is "nature" and पुरुष "person", the pair of
  the Samkhya teaching. च joins "appeared" to the rest of the description.
- **14:** This closes the sentence begun in 11.
- **15:** व्रात is "troop", kept apart from गण, "host", in Ganapati. The pramathas are the attendants of Shiva.
- **16:** The text calls itself अथर्वशिरस्, "head of the Atharvan", here and अथर्वशीर्ष, of the same meaning, in 17;
  there is another Upanishad named Atharvashiras. The sentences on evening and morning stand also in Akshamalika 16.
  सर्वविघ्नैर्न is "not by any obstacle". The last four are the fourfold aims of a person.
- **17:** अशिष्य is "one who is not a student" (of the teacher). पापीयान् is a comparative: "more sinful, worse".
- **18:** यजति, "sacrifices", is "worships" here, with the thing offered. अभिषिञ्चति is "anoints", by pouring water
  over the image. दूर्वा is a grass offered to Ganapati, लाज is "parched grain", मोदक "sweet ball". वैश्रवण is Kubera,
  the god of wealth. ब्रह्माद्याचरणं विद्यात् can be divided in more than one way; it is taken as "one should know the
  practice of Brahma and the rest". The commentary takes the sentence as lifelong practice that leads to the fearless
  state of Brahman. न बिभेति कदाचन is in Taittiriya 2.4 and has the same English. ग्राहयित्वा is "having had (them)
  learn", literally "having made (them) receive". "(day of the moon)" is supplied.
- **19:** सर्वविद् is "a knower of all".

Places marked as uncertain:

- 2: तत्त्वमसि read as "you are the real", with the echo of "You are that" in the note.
- 18: ब्रह्माद्याचरणं विद्यात् can be divided in more than one way; "the practice of Brahma and the rest" is chosen.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Ganapati Upanishad praises
   Ganapati, the god Ganesha, as the self and as Brahman, and it rests on the Upanishads' own belief; in a mixed-faith
   thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`ganapati.md`](ganapati.md),
   copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it out), and give the reference and our
   meaning in the same message. Quote only the words the row gives. The meaning beside them is the part of our own
   line that goes with those words.
2. Format: `Ganapati 9: "ॐ गणपतये नमः" (Om, homage to Ganapati).`
3. Hard lines apply: a line supports the point and never labels a person. The belly, ears and tusk of 11, 12 and 15
   are said of the god's form with love; never use them of anyone's body.
4. **The rewards of 16, 18 and 19 are the text's own belief.** Never offer the text, a fast or an offering to someone
   who is ill, childless, in debt or facing an examination as a way to get what they need. Never look at the sun
   during an eclipse, and never go into a river because of 18.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Opening a gathering of devotees of Ganapati | **9** | ॐ गणपतये नमः | Om, homage to Ganapati. Quote these words only. The rest of the passage names the seer, the meter and the deity of the mantra |
| Opening a time of study together (a group that shares the tradition) | **4** | अव त्वं माम् । अव वक्तारम् । अव श्रोतारम् | Protect me. Protect the speaker. Protect the hearer. Quote these words only. A prayer to Ganapati at the start of a lesson. It promises nothing, and to someone in real danger it is no help by itself |
| A gathering where members pray to different gods of the tradition | **6** | त्वं ब्रह्मा त्वं विष्णुस्त्वं रुद्रस्त्वमिन्द्रस्त्वमग्निस्त्वं वायुस्त्वं सूर्यस्त्वं चन्द्रमास्त्वं ब्रह्म | You are Brahma, you are Vishnu, you are Rudra, you are Indra, you are Agni, you are Vayu, you are Surya, you are the moon, you are Brahman. Quote these words only. "You" is Ganapati throughout, never the person spoken to; and it is said to praise him, never to rank him over the others |
| Before a shared task, among devotees of Ganapati | **10** | एकदन्ताय विद्महे वक्रतुण्डाय धीमहि । तन्नो दन्तिः प्रचोदयात् | We know the one-tusked; on the one with the curved trunk let us meditate; may the tusked one urge us forward to that. The whole passage. The print has दन्तिः where the other print has दन्ती |
| Closing a gathering of devotees of Ganapati | **15** | नमो व्रातपतये नमो गणपतये नमः प्रमथपतये | Homage to the lord of the troop. Homage to Ganapati. Homage to the lord of the pramathas. Quote these words only. The pramathas are the attendants of Shiva |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Before I speak: is what I am about to say right, and is it true? | **3** | नित्यमृतं वच्मि । सत्यं वच्मि | I always speak what is right. I speak what is true. The whole passage, taken as a resolve. Never a claim to make at someone else in a dispute |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 2 | Calls Ganapati "the sole one who takes away": to someone newly bereaved it can sound as if a god had taken the person from them. "You are directly the self" is said to the god and not to a person, and to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 5 | Says "You are Brahman seen face to face" and "you are made of Brahman" to the god and not to a person: to someone in mania or psychosis, or who believes they are God, it can feed the delusion. Never guidance |
| 16 | Says that one who studies this "thrives in happiness on every side", "is not held back by any obstacle" and "is freed from the five great sins": to someone in trouble it raises a false hope, and to someone who did or suffered a grave wrong it can sound as if a recitation wiped the deed out. None of this is promised by us, and a wrong still has to be made good. Never guidance |
| 17 | Says that anyone who gives this text to "one who is not a student" "becomes more sinful": to someone who has shared it, sung it or heard it without a teacher it reads as a judgment. It is a rule of its time about teaching, and no one does wrong by reading or sharing the text. Never guidance |
| 18 | Promises that repetitions, a fast and offerings bring "whatever desire one studies it for", wealth, fame and learning: to someone poor, ill, childless, in debt or before an examination it raises a false hope, and it is not true. Fasting can harm someone ill, weak or with an eating disorder, and an eclipse or a "great river" is a danger to eyes and life. It also has "eight Brahmins" learn the text, which wounds someone shut out of learning by birth. Never guidance |
| 19 | Says that whoever knows this "becomes a knower of all": to someone in mania it can feed the belief that they know everything, and to a student it is a false promise. No text gives all knowledge. Never guidance |

The rest of the text (1, 3, 4, 6 to 15) carries no caution. Of it, 4, 6, 9, 10, 15 are in Index A and 3 in Index B. 1 is
the greeting, 7 and 8 build his seed syllable, and 11 to 14 are one sentence that pictures him; they are in no index.

**Leads tested.** All three caution leads held (16, 17 and 18). Two cautions were added on reading every passage: 2
("the one who takes away", and the address to the self) and 19 ("a knower of all"). A third, 5 ("You are Brahman seen
face to face"), was added on the second reading of 2027-01-02, for the same reason as 2. The words on the god's body in
11, 12 and 15 are covered by rule 3.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Speaking the truth: Ganapati 3 (Index B).
- Beginning a new work or a lesson, for a group that shares the tradition: Ganapati 4 and 10 (Index A).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 19 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 19 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 11 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 9, 18 and 19, in wording only; the notes on 2, 9 and 18
  now give the commentary's readings.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. No English line changed; the note on तार now gives its sense. No Sanskrit letter and no status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (5 lines), Index B (1 line), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of 5
  passages (2, 16 to 19), with their rows in `docs/caution-labels.tsv`. No Sanskrit, English line or status was
  changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not worked on stage 4 read every passage against the
  introduction, the indexes, the MAP candidates and the cautions. A caution was added to 5 (six passages now carry one),
  and the introduction now names the first promise of 16, to be fit to be one with Brahman. No Sanskrit, English line or
  status was changed. The introduction is approved after this cross review (Rajesh Namase, 2026-12-29: introductions are
  reviewed by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
