# Maha Upanishad: the whole text

The *Maha Upanishad*: 549 passages in six adhyayas, 538 of verse and eleven of prose, one file per adhyaya:

| Adhyaya | File | Passages | Print-checked | Witness-checked |
|---|---|---|---|---|
| 1 | [`maha-1.md`](maha-1.md) | 14 | 9 | 5 |
| 2 | [`maha-2.md`](maha-2.md) | 77 | 62 | 15 |
| 3 | [`maha-3.md`](maha-3.md) | 57 | 44 | 13 |
| 4 | [`maha-4.md`](maha-4.md) | 132 | 97 | 35 |
| 5 | [`maha-5.md`](maha-5.md) | 186 | 137 | 49 |
| 6 | [`maha-6.md`](maha-6.md) | 83 | 63 | 20 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-24 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text महोपनिषत्, "the great Upanishad", so the registry's Devanagari title is महोपनिषत्.
The 1925 print adds ॥ ६४ ॥, its number in that book, and closes the text इति महोपनिषत्समाप्ता. The Adyar print has no
separate closing line for the sixth adhyaya or for the text, which ends with the words गच्छतीति महोपनिषत् in 6.83; the
closing line of the commentary counts it number 61. The text names itself, as महोपनिषदं, in its first sentence (1.1)
and in its last passage (6.83), and the words इति महोपनिषत् also stand at the end of the first, second, third and
fifth adhyayas.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Maha Upanishad is a long teaching that begins with Narayana alone and then gives Janaka's teaching to Shuka and Ribhu's teaching to Nidagha on the marks of one liberated while living and the stilling of the mind (1.2, 2.36, 4.1). Narayana is alone at first (1.2), and from his meditation come fourteen persons, one girl and the elements (1.4 and
> 1.5), a three-eyed person with a trident in his hand (1.7), and four-faced Brahma in a golden egg (1.8).
> Shuka, who reached what is true as soon as he was born (2.1) but did not come to trust within himself (2.13),
> is sent by his father Vyasa to King Janaka (2.18 to 2.20), who tests him (2.22 to 2.27) and teaches the marks of one
> liberated while living (2.36 to 2.73); Shuka then grows still in samadhi (deep stillness of thought) (2.74 to 2.77). Nidagha comes home from bathing at the sacred fords and tells Ribhu
> the inquiry that has appeared in his mind (3.1 to 3.3): nothing in the world lasts, and he asks how this pain
> is stilled (3.4 to 3.57). Ribhu answers from the fourth adhyaya (chapter) on (4.1). He names four gatekeepers of liberation:
> stillness, inquiry, contentment and the company of good people (4.2). The universe is made of mind (4.50),
> thought alone is the round of birth and death (4.66), and the mind is stilled by giving up what one longs for
> and by having no intention (4.88 to 4.91). Seven steps of ignorance and seven stages of knowledge follow
> (5.1, 5.8 to 5.36), then the conquest and the washing of the mind (5.75 to 5.88), three egos (5.89 to 5.96)
> and how consciousness, slightly ruffled, becomes mind, living beings and Brahma, who fashions scriptures
> (5.118 to 5.163). The sixth adhyaya teaches evenness (6.1 to 6.4), four certainties (6.54 to 6.60) and life
> in the world without attachment (6.63 to 6.71); for those of noble conduct the earth itself is family
> (6.72). Nidagha's lament calls a woman a puppet of flesh, pictures her corpse eaten by dogs, and calls women flames of the fire of wrongdoing, fuel of the fires of hell, nets and bait for men (3.39 to 3.48), and it speaks of the body with disgust (3.27 to 3.32). No woman is any of these, no body is loathsome, and those claims are not true. Its close promises that daily study purifies a Brahmin by fire, air and sun (6.83); studying a text does not purify a person in that way, and that promise is not true. It praises bearing sword blows, burning and beheading as if they were pleasures (4.25.1), which is a picture and never something to do. It calls other schools error (4.74), likens those who follow another god to someone who throws away a gem (6.20), and names people called mlecchas (outsiders) together with animals (5.39); none of that is a judgment we make of anyone.

## Numbering

By adhyaya and passage (`Maha 4.69`). The Adyar print starts its numbers again in each of the six adhyayas: 14 short
passages, then 77, 57, 131 and 186 verses, and in the sixth 82 verses and the closing prose, 6.83. After 4.25 stands a
prose passage that the print numbers २५-१; here it is 4.25.1. The print sets no number after 2.77, which is numbered
by its place, and leaves out the double danda after the number of 4.121. The 1925 Nirnaya Sagar print has the same six
adhyayas, but it runs the whole of the first on as one paragraph without a number, puts 4.25.1 and 4.26 together under
26, sets no number on 6.83, and cuts the verses differently at 3.4 and 3.5, 3.26 and 3.27, 5.76 to 5.78, 5.97 and
5.98, 6.47 to 6.54 and 6.70 to 6.80. In the fourth adhyaya it splits 4.93 and 4.109 in two, so that 4.94 here is 4.95
there and 4.110 here is 4.112 there; it puts the first line of 4.122 at the end of the verse before; and 4.131 here is
4.133 there with a last half verse that has no number. Its numbers therefore cannot be used. Sentences often run on
from one passage into the next, most of all in the fifth and sixth adhyayas: 2.36 into 2.37, 3.41 into 3.42, 3.55 into
3.56, 4.40 into 4.41, 4.56 into 4.57, 4.70 into 4.71, 4.111 into 4.112, 4.120 into 4.121, 5.8 into 5.9, 5.10 into
5.11, 5.17 through to 5.19, 5.32 into 5.33, 5.39 into 5.40, 5.43 into 5.44, 5.59 through to 5.66, 5.108 through to
5.111, 5.115 through to 5.117, 5.118 through to 5.124, 5.133 through to 5.135, 5.136 through to 5.138, 5.142 through
to 5.150, 5.155 into 5.156, 5.157 through to 5.160, 5.183 into 5.184, 6.6 into 6.7, 6.15 into 6.16, 6.29 into 6.30,
6.31 into 6.32, 6.36 through to 6.38, 6.41 through to 6.43, 6.48 through to 6.50, 6.51 through to 6.54, 6.70 into
6.71, 6.72 into 6.73, 6.74 into 6.75, 6.76 into 6.77 and 6.80 into 6.81.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 234 to 241, 244 to 265, 267 to 341 and 343. It is chosen as the base because it heads each
  adhyaya and numbers every passage but 2.77, the prose of the first adhyaya, of 4.25.1 and of 6.83 included, while
  the 1925 Nirnaya Sagar print runs the first adhyaya on as one paragraph without a number, gives 4.25.1 and 6.83 no
  number of their own and has no heading over an adhyaya.
- **The scan.** Read from archive.org `wg1243`, leaves n267 to n274, n277 to n298, n300 to n374 and n376 (leaf =
  printed page plus 33). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 549 passages but three, looked at again on the enlarged page image: in 4.25 one
  reader keyed चिद्घने and the other चिद्धने, and चिद्धने is stored, the ligature being the one of विद्धि in the line
  above; the sense is that of घन, which the witness prints; in 5.147 one reader keyed तद्घनतां and the other तद्धनतां,
  and तद्घनतां is stored (see the next point); the witness has it too; in 5.148 one reader keyed दृढाभ्यामवशात् and the
  other दृढाभ्यासवशात्, and दृढाभ्यासवशात् is stored, where the letter स is worn to the shape of म, as in वासना of
  5.145 on the same page, and the witness has स.
- **A third reading, letters only** (2027-01-02). Four fresh readers, each with one part, copied all 549 passages
  again from the enlarged page images, told to write the misprints too, and a script compared every letter with the
  stored text. Every passage was read. Where the reading differed from the stored text, and at two worn letters,
  another fresh reader looked at the page again without being told which reading is stored. One letter changed: 5.147
  has तद्घनतां, not तद्धनतां; the sign has the closed second loop of the द्घ in 4.70 and 4.117. चिद्धने in 4.25 was
  read so again and stays. Worn type that was looked at and keeps its letter: भु in उपभुक्तो, 5.71, which looks like
  मु; ने in गगने, 5.54, and त् in तत्, 6.35. The small dot after प्राप in 2.20 is a speck. In many places a स without
  its tail looks like म, and a ष without its cross stroke like प.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु—इति शान्तिः), the headings of the six
  adhyayas and the closing lines of the first five (प्रथमोऽध्यायः, इति प्रथमोऽध्यायः and so on), the closing words
  that stand on a line of their own after 2.77, 3.57 and 5.186 (इति महोपनिषत्) and after 4.131 (इत्युपनिषत्), the
  editor's topic headings above the passages and, in ten verses, between their two lines, the letters set in square
  brackets, the footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing verses and
  line.
- **Square brackets:** the print sets याता[तः] in 3.19, विलोच[क]ने and समालोक[च]य in 3.40, पर[प्रथ]मा in 5.89,
  भावयन्ति[न्ती] in 5.180, सर्वा[र्वां]वासनपङ्क्तयः [ङ्क्तिकाम्] in 6.8 and स[पू]र्वाचारानुवृत्तिमान् in 6.70. The
  brackets are the print's own suggestions and are not stored; the stored text has the words without them. The 1925
  print reads याता, विलोचने, समालोकय, परमा, भावयन्ति, सर्ववासनपङ्क्तयः and सर्वाचारानुवृत्तिमान् in these places.
- **Readings that look odd, kept as printed:** बुद्ध्वा in 2.17 (the 1925 print has बुद्ध्या), परिजर्झर in 3.10,
  तटित्सु in 3.32, चिद्धने in 4.25 (चिद्घने), वलवत्सु in 4.34 (बलवत्सु, a matter of spelling), निर्मन्धर in 4.41
  (निर्मन्दर), एवामात्मा in 4.43 (एवमात्मा), त्रिणाचिका in 4.74, अराज्ञा in 4.104, सुखदुःस्वाभ्यामवशः in 4.129
  (सुखदुःखाभ्यामवशः), भवेत in 5.15 (भवेत्), पदर्थानामभावनात् in 5.32 (पदार्थानामभावनात्), केचिद्वित्रिभवान्तराः in
  5.138 (केचिद्द्वित्रिभवान्तराः), जाळ्याय in 5.179 (जाड्याय) and यत्नोपविहरार्थं in 6.75 (यत्संकल्पहरार्थं). In 1.5
  बुद्धि र्भूतानि is printed with a gap in which a footnote figure stands, and is stored so.
- **Long, short and divided verses:** 2.37, 2.75, 3.26, 5.91 and 5.103 have only one line, and 2.13, 2.47, 3.5, 3.38,
  4.1, 4.28, 4.39, 4.72, 4.73, 4.93, 4.109, 4.122, 4.126, 4.131, 5.51, 5.76 and 5.97 have three. 4.9 is set on three
  lines, and 5.52 and 5.53, in a longer meter, on four. Between the two lines of 4.47, 5.2, 5.42, 5.60, 5.118, 5.144,
  5.157, 6.15, 6.50 and 6.54 the print sets commentary and a topic heading, so that a new topic can begin in the
  middle of a verse; the two lines are stored together.
- **Worn type in the scan:** the inner stroke of ष is often lost, so that it looks like प, the sign े has often lost
  its thin arm, so that only its head shows, like a dot, and स has often lost its tail, so that it looks like म, most
  of all on printed p. 318 (5.145 to 5.149). The letters are told by the shape and place of what remains. Printed p.
  235 carries the page number १३५, a misprint.
- **Numbers written by us:** ॥ ७७ ॥ after 2.77 and the double danda that closes 4.121 are supplied, and 4.25.1 ends ॥
  १ ॥ where the print has २५-१. No mark inside a passage is supplied.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 234 to 241, 244 to 265, 267 to 341 and 343, read from the page images of archive.org `wg1243` (leaves n267 to n274, n277 to n298, n300 to n374 and n376) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 369 to 392 (leaves n381 to n404; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 412 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 137 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line; 5.147 and 5.148 are counted here because the two reads of the base differed there in a letter, settled on the page) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (one place in this text, in 2.54; see the Corrections log). The page or pages named for the
witness are those of its own passage that holds the words, so two neighboring passages here can name the same page
turn.

**Passages where the witness differs in words, the base kept:** 1.3, 1.5, 1.11, 1.13, 1.14, 2.2, 2.3, 2.6, 2.14, 2.15,
2.17, 2.29, 2.31, 2.35, 2.36, 2.39, 2.54, 2.66, 2.68, 2.72, 3.4, 3.5, 3.8, 3.9, 3.10, 3.11, 3.15, 3.19, 3.23, 3.37,
3.41, 3.42, 3.51, 4.9, 4.10, 4.15, 4.19, 4.20, 4.25, 4.25.1, 4.26, 4.28, 4.39, 4.41, 4.42, 4.43, 4.47, 4.49, 4.51,
4.64, 4.66, 4.68, 4.69, 4.78, 4.83, 4.85, 4.92, 4.94, 4.95, 4.98, 4.102, 4.104, 4.108, 4.111, 4.115, 4.121, 4.129,
4.130, 5.1, 5.3, 5.4, 5.7, 5.8, 5.11, 5.12, 5.14, 5.15, 5.17, 5.18, 5.32, 5.36, 5.46, 5.50, 5.51, 5.64, 5.65, 5.67,
5.69, 5.70, 5.74, 5.78, 5.81, 5.82, 5.89, 5.93, 5.96, 5.101, 5.103, 5.107, 5.108, 5.118, 5.119, 5.120, 5.121, 5.129,
5.135, 5.142, 5.144, 5.164, 5.168, 5.173, 5.174, 5.175, 5.179, 5.186, 6.8, 6.18, 6.27, 6.30, 6.34, 6.35, 6.41,
6.46, 6.48, 6.63, 6.70, 6.71, 6.72, 6.73, 6.74, 6.75, 6.76, 6.78, 6.82, 6.83. Each reading is on that passage's Check
line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-24.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: महोपनिषद् is "the Maha Upanishad"; ईशान is "Ishana; the Lord in 6.20 and 6.61"; यज्ञस्तोम
is "the praise of the sacrifice"; तेजस् is "light; radiance in महातेजाः"; प्रधान, प्रकृति is "primal matter (1.6),
primal nature"; व्याहृति; भूः, भुवः, स्वः, महः is "utterance; bhuh, bhuvah, svah, mahah"; प्रणव is "pranava; the
syllable Om in 6.83"; ब्रह्मचर्य is "chastity"; अणु, चिदणु is "atom, atom of consciousness"; ब्रह्माण्ड is
"Brahma-egg"; कोटि is "crore; ten million in 5.136"; परम, पर is "highest"; चैत्य, चेत्य is "object of consciousness";
चेतन is "conscious; as a noun, sentience"; चिद्घन is "solid consciousness; a solid mass of truth and consciousness for
सत्यचिद्घन in 4.70"; घन, घनता is "dense, density; solid in ब्रह्मघन"; चित्तत्त्व is "the truth of consciousness";
चित्तत्व is "the state of thought"; अचित्तत्व is "the state of no thought"; अमनस्क, विमनस्कता is "without mind, being
without mind"; सत्तामात्र is "nothing but being"; सत्तासामान्य is "being in general"; असत्ता is "non-being"; भाव, अभाव
(as a pair) is "existence, nonexistence"; वस्तु, अवस्तु is "reality, no reality"; प्रत्यय is "notion; cognition in
6.17"; निश्चय is "certainty"; वाक्य is "saying; words in 2.17 and 4.26"; विश्रान्ति, विश्रम is "rest"; प्रशम, शम्
(verb) is "is stilled, grow still"; शम, शान्त is "stillness, at peace"; संतोष, संतुष्ट is "contentment, content";
तृप्ति is "satisfaction"; निर्वृति is "fulfillment"; संसाराडम्बर is "the great show of the round of birth and death";
भव is "worldly existence"; भोग is "enjoyment"; भोगेच्छा is "the wish for enjoyment"; सुख, दुःख is "happiness, pain";
आनन्द is "bliss; joy in 3.7 and 3.27"; धर्म, अधर्म is "right, wrong; of a thing, property, and law in 3.31"; द्वेष is
"aversion"; स्नेह is "fondness; oil in 2.76"; स्पृहा is "longing"; एषणा is "longing (6.82)"; काङ्क्ष् is "crave";
वाञ्छ् is "desire"; काम is "lust; desire in 5.134, 5.163 and 6.73"; ईप्सित is "what is wanted; what one longs for in
4.37, 4.89 and 4.90"; ईहा, ईहित is "striving, what is striven for; for ईहित, striving in 2.52"; उद्वेग is "agitation";
शङ्का, संशय is "misgiving, doubt"; मार्जन is "wiping away"; महात्मन्, मुनिराज् is "great-souled, king among sages";
केवलता, केवलीभाव is "aloneness"; समाधान is "the gathering (of thought); concentration in 6.6"; अनुसंधान is "pursuing";
कर्तृत्व, अकर्तृत्व, अकर्तृ is "being a doer, being no doer, no doer"; वेदन, संवित् is "awareness; for वेदन,
perceiving in 4.42, experience in 4.89 and 5.2, knowing in 5.47"; संकल्पन, असंकल्प is "intending, having no
intention"; कल्पित is "supposed; कल्पयामास, fashioned, in 5.162"; विभ्रम, संभ्रम is "confusion"; विलास, लीला is
"play"; शोक is "grief"; खेद, विषाद is "dejection, despair"; ग्लानि, ग्लायति is "droop"; आपद् is "misfortune"; चिन्ता
is "worry"; दुराधि is "torment of the mind"; विषय is "object of sense"; आयुस्, जीवित is "the span of life, life";
स्थैर्य is "steadiness"; वैषम्य, विषम is "harshness, harsh; hard in 3.20"; श्री is "fortune in 3.8, splendor in 1.7,
3.22, 5.72, 5.174 and 6.1, splendid in 4.47 and 4.49"; तीर्थ is "sacred ford"; यति is "ascetic"; कल्प is "world-age";
इन्द्रजाल is "a conjurer's show"; गन्धर्वनगर is "city of the gandharvas"; स्मृति is "tradition"; प्रसृति is
"extension"; समुल्लास is "shining forth"; मल, मालिन्य is "stain"; साधु, सज्जन, सत् is "good people, the good";
दृश्यासंभव is "that the seen cannot be"; चञ्चल is "restless"; आस्था, अनास्था is "reliance, non-reliance"; मनोनाश is
"the perishing of the mind"; नाश, क्षय is "perishing, wearing away"; शाश्वत, सनातन is "everlasting"; शिव (adjective)
is "auspicious"; अधिष्ठान is "the ground (of all)"; सहजावस्था is "the natural state"; मनन is "thinking; reflection in
3.13"; अहंत्व is "sense of I"; अहंकृति is "ego"; ज्ञप्ति is "knowing"; अवबोध is "awakening"; भू, भूमि with सप्तपदा; पद
is "ground; step"; स्वरूपस्थिति is "abiding in one's own nature"; अवस्था, दशा, गति is "state; condition; way or
course"; स्थिति is "state; continuance, of the world and of a thing"; बीजजाग्रत्, जाग्रत्, महाजाग्रत्, जाग्रत्स्वप्न,
स्वप्न, स्वप्नजाग्रत्, सुषुप्ति is "seed waking, waking, great waking, waking dream, dream, dream waking, deep sleep";
शुभेच्छा, विचारणा, तनुमानसी, सत्त्वापत्ति, असंसक्ति, पदार्थभावना, तुर्यगा is "the wish for the good, inquiry, the
thinned mind, the reaching of sattva, non-attachment, the dwelling on things, the one that goes to the fourth";
असंसर्ग is "non-contact"; दृष्टि is "sight"; वपुस्, रूप is "form; for वपुस्, body in 5.145, 5.152, 5.154 and 5.158";
आकार is "shape"; देश, दिक् is "place, direction"; जड, जडता, अजाड्य is "dull, dullness, without dullness"; तन्मय is
"made of that"; अखण्ड, अखण्डित is "unbroken"; आकाश is "space"; ख, अम्बर, गगन is "sky"; सिद्धि is "success; attainment
in 4.97, 5.163 and 6.58"; लौकिक, अलौकिक is "worldly, not worldly"; जन्तु is "creature"; दोष, किल्बिष is "fault";
परमार्थतः is "in the highest reality"; आस्पद is "seat"; स्फुरति is "flashes"; चिच्छक्ति is "the power of
consciousness"; क्षेत्रज्ञ is "the knower of the field"; तन्मात्र is "subtle element"; पुर्यष्टक is "the city of
eight"; अनिल, वात is "air"; संवेग is "drive"; ज्वर, विज्वर is "fever, free of fever"; प्राज्ञ, पण्डित; ज्ञता is "the
wise person, the wise; wisdom"; विप्र, द्विज (addresses) is "Brahmin, twice-born one"; तात, महामते, मुनीश्वर
(addresses) is "dear son, you of great understanding, lord of sages"; हेय, उपादेय is "to be rejected, to be taken up;
for उपादेय, to be grasped in 6.28 and 6.30"; शलाका is "lancet; rods in 3.5, darts in 5.76"; तत, आतत is "spread out";
ध्येय, नेय (त्याग, वासनाक्षय) is "that is (to be) meditated on, to be carried out"; उदार is "noble; rich, of a scent";
पेशल is "kindly"; संरम्भ is "fervor"; स्वस्थ is "at ease in yourself; resting in itself in 2.74". The library's shared
choices hold for आत्मन् "self", प्राण "breath", पुरुष "person". Words in parentheses are supplied, or explain a name
or a play on words.

**Words shared with other stored texts.** 4.69 is word for word Katha 1.2.24, and 4.82 (भिद्यते हृदयग्रन्थिश्छिद्यन्ते
सर्वसंशयाः) is Mundaka 2.2.8 and Annapurna 4.31, all with the same English; the first three quarters of 4.82 also
stand in Uddhava Gita 11.20.30, with other English. Three verses stand word for word in the Muktika, with the same
English: 2.63 is Muktika 2.2.76 (and the last two lines of Paingala 3.11), 5.77 is 2.2.41 and 5.78 is 2.2.40; the
second and third lines of 5.97 are the second half of 2.2.38 and 2.2.39, also with the same English. 5.70 is Muktika
2.2.23 but for two places (मनः here, पुनः there; and अक्षिदृग्द्रव्येषु here as one compound, where that text has
अक्षि, "the eye", as a word of its own), and 5.75 is Muktika 2.2.42 but for अङ्गान्यङ्गैरिवाक्रम्य (there
अङ्गान्यङ्गैः समाक्रम्य); the English is nearly the same in 5.75, while in 5.70 the mind falls on things and in the
Muktika the eye. 4.72 is Paingala 4.25 with the first half of 4.26, and 4.85 is the second half of Atma 2.19 with the
first half of 2.20, both with the same English. Four verses are word for word in the Yoga Vasistha: 5.171 is 4.46.8
and 6.20 is 5.8.14, with the same English; 4.2 is 2.11.59 and 2.44 is 5.16.21, with the English of the stored lines
fitted to the terms of this text ("liberation" and "stillness" in 4.2, where the stored line has "freedom" and "calm";
"liberated" in 2.44, where it has "free"). The first line of 5.97 is the second half of 4.35.3, its English fitted in
the same way, and the second line of 5.88 is the first line of 4.32.49, fitted likewise. Other verses differ from the
Yoga Vasistha in a word or in the order of words: 4.29 (2.13.58) and 4.33 (2.13.75), 5.27 (3.118.8), 5.168 (4.46.4),
5.173 (4.46.16) and 6.30 (5.13.29); the English follows the stored lines, fitted to the terms of this text. The second
line of 1.14 is the first half of Kaivalya 8 but for ईशानः (there शिवः), and the English differs only in that name. In
6.83 the words इतिहासपुराणानां रुद्राणां शतसहस्राणि जप्तानि फलानि भवन्ति । प्रणवानामयुतं जप्तं भवति and the clauses on
being purified by fire and by air and on bathing in all the sacred fords also stand in Paingala 4.29, with nearly the
same English. With the Annapurna: 2.47 shares most of its words with Annapurna 2.27 and 2.28, 2.48 is 4.59 but for its
closing words, and the first half of 4.8 is that of 1.32; the first half of 4.10 is that of 1.47 but for one word
(चेत् here, यत् there); भोगेच्छां दूरतस्त्यक्त्वा in 4.126 also stands in 4.82; and the second sentence of 6.77 is
that of 2.18 but for its first compound. The English is the same where the words are. Some words return inside the
text, with the same English: 6.45 is 2.45; the second half of 6.2 is that of 4.16; the second half of 6.47 is the
first half of 2.43; the second half of 6.48 with the first half of 6.49 is 2.46 but for two words; the second half of
6.49 is the first half of 2.44; the opening of 6.50 is in 2.43 and 4.32; and the closing words of the first sentence
of 6.54 are those of 4.11.

Notes on single lines:

- **1.1:** महोपनिषद्, the text's own name, means "the great Upanishad". The opening formula is the one the
  Shukarahasya uses.
- **1.2:** ब्रह्मा is the god Brahma. ईशान, "the ruler", is a name of Shiva and is kept as a name. "Indeed" carries ह
  वै.
- **1.3:** रमेत is an optative ("would delight"); the commentary takes it as a plain present, "does not delight".
- **1.4:** The Sanskrit has only "of him, resting within meditation, the praise of the sacrifice is said". "(came
  forth)" is from the commentary (प्रादुर्भूतम्). स्तोम is a hymn of praise, and also a mass or a sum; the commentary
  takes यज्ञस्तोम as a name for the unmanifest, the means of the sacrifice that is creation.
- **1.5:** "In it" is in the praise of the sacrifice (1.4). The things numbered run to fifteen, and with the five
  subtle elements and the five great elements they make twenty-five; the intellect and the elements then stand outside
  the count. The 1925 print has पञ्चदशी बुद्धिः, which makes the intellect the fifteenth. The commentary keeps the
  fourteen persons and the girl apart from the list that follows: the fourteen are five forms of Brahma and nine lords
  of creatures, and the girl is root nature. It takes तेजस्, "light", as the principle of intellect, and भूतानि, "the
  elements", as three things of its own: desire, karma and darkness.
- **1.6:** The first clause has no main verb. "(sits apart)" and "(all things)" are from the commentary (उदास्ते,
  सर्वे), which takes the person who sets in place as the highest Lord, the person set in place as the one of 1.5, and
  the year as the Lord himself in the form of time. प्रधान is "primal matter".
- **1.7:** ध्यायत is read as a past tense without its augment. The utterances (व्याहृति) are the sacred words bhuh,
  bhuvah and the rest; प्रणव is the syllable Om. अङ्गे, "in the limb", is singular and is taken as "in his body". ईशान
  and महादेव, "the great god", are names of Shiva. जायते, "is born", is a present inside a past story.
- **1.8:** The opening words are those of 1.7. तेजस् is "light", as in 1.5; "fire" is also possible. अण्ड is the egg
  from which the universe comes.
- **1.9:** The Sanskrit has no verb for what appears in each direction. The commentary says that Brahma, facing the
  four ways, becomes these; the editor's heading speaks of their origin.
- **1.10:** The verse is all in the accusative and has no verb. "(Meditate on)" is from the commentary (ध्यायत). विश्व
  is "all" or "all this". हरि is a name of Vishnu.
- **1.11:** "(Meditate on)" is supplied as in 1.10. समुद्रेकं is taken with the commentary as सम् with उद्रेक, "rising
  wholly above". One of the editor's sources reads समुद्रे कविं, "the seer in the ocean", which changes the sense.
- **1.12:** सीत्कराभिः is not a usual word; "cool drops" and "(of life)" are from the commentary (शीतलोदककणैः,
  जीवनसन्तत्यै). Other sources read सत्कराभिः and सीत्काराभिः.
- **1.13:** वह्निशिखा is "a tongue of fire". अणीयोर्ध्वा is taken as अणीयसी and ऊर्ध्वा, as the commentary does.
- **1.14:** "He is Brahma ... the self-ruler" is, but for one name (ईशान here, शिव there), the first half of Kaivalya
  8 and carries the English it has there. The closing words end the first chapter, not the whole text.
- **2.1:** मुनिराज् is "king among sages".
- **2.2:** आप्नुयात् is an optative ("would come to") used for the past.
- **2.3:** 2.3 to 2.11 give the certainty that Shuka reached; "it" is the self. अणु, "the minute one", is "atom". The
  editor prints अयम्, "this", after the commentary; he notes that the source text has आत्मा, "the self", in its place.
- **2.4:** A crore (कोटि) is ten million. ब्रह्माण्ड, "Brahma-egg", is a whole universe. शक्तिपर्यय is the turning or
  the reversal of power. Two of the editor's sources read जायन्ते, "are born", for लीयन्ते, "dissolve".
- **2.5:** The second half is very terse. It is divided as the commentary divides it: यदनिर्देश्यं न किंचित्, then
  वस्तु सत्तेति किंचन.
- **2.6:** चेतन is "conscious". The commentary takes "like a stone" as "unshakable". उन्मेष is the opening of an eye
  or a flower.
- **2.7:** भा is "light" and भान "shining".
- **2.8:** सत् is "being" here.
- **2.9:** विज्ञान is "understanding". The first half is close to a sentence of Brihadaranyaka 3.9.28 (विज्ञानमानन्दं
  ब्रह्म रातिर्दातुः परायणम् in the 1925 print, p. 99). रातेर्दातुः is two genitives, taken apart with the commentary,
  which hears in them the host of those liberated while living and the teacher who gives the knowledge of Brahman;
  together they would be "of the giver of the gift". परिग्रह, "taking hold", is also taken with the commentary, as
  thought's own graspings, which are renounced, and "(is the way to reach it)" is from there (ब्रह्माप्तिहेतुः). With
  यत् as "of which" it could be "is the taking hold of it in thought".
- **2.10:** प्रत्यय is "notion"; the second time the commentary takes it as the means of reaching it. "(come about)"
  is from the commentary (भवन्ति).
- **2.11:** निष्ठा is "settled end", the point where the sayings come to stand. In सच्चित्परानन्द, सत् is "being".
  Shuka's certainty (2.2) ends here.
- **2.12:** "Though" is supplied from the sense, as in the editor's heading, "Shuka's unrest, even though he knew the
  truth". स्वयम् may be "by himself" or "of itself".
- **2.13:** विषयचापलम् is taken as describing thought (चेतः). भूरिभङ्ग is "breaking up many times", and of streams
  also "with many waves". The chataka is a bird said to live on raindrops alone. धारा can be a stream or a shower;
  "streams" fits a bird that turns away.
- **2.14:** Krishna Dvaipayana is Vyasa, Shuka's father. The question follows in 2.15.
- **2.15:** आडम्बर is a loud or showy display, "great show". कियत् कस्य कदा is only "how much, whose, when"; "(does it
  end)" is supplied from the question before it. प्रशमं याति is "is stilled".
- **2.16:** अखिलम् stands twice, "everything" and "all".
- **2.17:** The print reads स्वकया बुद्ध्वा. स्वकया, "by his own", has no noun beside it; "(intellect)" is supplied,
  as if the text had बुद्ध्या (compare 2.12). मन्यत is read as a past tense without its augment.
- **2.18:** अभिप्राय, what someone has in mind, is "mind" here. तत्त्वतः is "in truth".
- **2.20:** Sumeru is Meru (2.14). The city of Videha is Mithila (2.19).
- **2.21:** याष्टीक is a guard who carries a staff.
- **2.22:** जिज्ञासार्थम् is "in order to know", that is, to test him; the editor's heading calls it Janaka's testing
  of Shuka.
- **2.23:** उन्मनस् is a mind raised or carried away from what is around it; in other places it can mean "eager" or
  "troubled".
- **2.24:** अन्तःपुर, "the inner rooms", is the part of the palace where the women live.
- **2.25:** उन्मद is "intoxicated", with drink or with passion.
- **2.28:** मुदितात्मानम्, "glad in himself", describes Shuka, as मुदितमानसः does in 2.27.
- **2.29:** आह, "said", stands twice. The first line has no "you": it is taken as Janaka's words to Shuka, but it
  could also describe Janaka himself.
- **2.30:** The first line is that of 2.15, with "teacher" for "sage". The Sanskrit does not name the speaker.
- **2.32:** The Sanskrit does not name the speaker. विशेषतः is "in detail"; it can also be "especially".
- **2.33:** वाक्य is "saying", as in 2.11.
- **2.34:** दग्ध, literally "burnt", is used as a word of scorn, "wretched". संजातम् is neuter and does not agree with
  संसारः; it is taken with it for the sense.
- **2.35:** "The truth" is सत्यम् here. Three of the editor's sources read आप्नोमि, "I find", for आप्नोति: "from you I
  find rest, with a thought that wanders the world", which suits Shuka's question better.
- **2.36:** The Sanskrit does not name the speaker. अन्तरान्तरम् is literally "inner within the inner". The sentence
  runs on into 2.37.
- **2.37:** The words complete 2.36.
- **2.38:** मार्जन is "wiping away", as in Annapurna 2.25 and 4.56; the verb is मार्जयामि, "I wipe away", in 4.1.
  निर्वृति is "fulfillment", as in 3.12 and 4.7.
- **2.39:** वासना is singular in the Sanskrit. क्रम, a step or an order of steps, is "way".
- **2.40:** अनर्थ is "harm". The birth meant is being born again.
- **2.41:** Yoga Vasistha 2.2.5 says nearly the same, with the halves in the other order and वासना, "desire" in its
  stored line, for भावना in the half on bondage. This text keeps "latent impression" for वासना.
- **2.42:** The cause that is absent is discipline (तपस्) and the like: the lack of liking comes of itself.
- **2.43:** अनारतः usually means "without pause"; with the locative before it, it is taken as "not caught up in". The
  first half stands again in 6.47. The commentary has "without moving toward or away". The one न is taken with both
  verbs.
- **2.44:** The same verse as Yoga Vasistha 5.16.21, whose stored line reads: One whom joy, indignation, fear, anger,
  lust and a mean outlook do not touch within is called free while living. The words are kept; "liberated" is this
  text's word for मुक्त. The first half stands again in 6.49.
- **2.45:** The verse stands again as 6.45. ध्येय, "that is meditated on", names one of the two kinds of giving up
  told apart in 6.43 to 6.46.
- **2.46:** अन्तर्वर्तिदृष्टि is "views that dwell within"; it can also be "looks turned within". The first half
  stands again in 6.48, with वृत्तिषु, "movements", for दृष्टिषु.
- **2.47:** The verse has three lines. Most of its wording stands also in Annapurna 2.27 and 2.28 and carries the same
  English there. स्नेह is "fondness".
- **2.48:** The first half and यस्यासावजडा संवित् stand also in Annapurna 4.59, with the same English. अजडा, "not
  dull", is the opposite of inert.
- **2.49:** The pairs are taken as the objects of अनपेक्ष्य, "with no regard for"; they can also be taken as the
  objects of करोति, "does". The commentary explains: with no regard for the fruit of each. धर्म and अधर्म are "right
  and wrong".
- **2.50:** The commentary takes the silence as silence toward all objects of sense.
- **2.52:** ईहितम् is what one strives for, or the striving itself. धर्मम् and अधर्मम् are taken as neuter nominatives
  with परित्यक्तम्.
- **2.53:** कलना is "supposition".
- **2.54:** कटु is "pungent", as pepper is, and तिक्त is "bitter".
- **2.55:** भुङ्क्ते, "eats, enjoys, undergoes", is "takes" here.
- **2.57:** आनन्द is "bliss" as elsewhere; here it is a passing feeling, paired with agitation. उदेति, "rises up", is
  said of elation.
- **2.58:** शङ्का is "misgiving", kept apart from संशय, "doubt" (2.74). निश्चय is "certainty", as in 2.2; it can also
  be "resolve".
- **2.59:** The commentary takes these as the birth, continuance and perishing of oneself and of what is one's own.
- **2.60:** प्रकृत is what is at hand, what comes in its course.
- **2.61:** कला is a part, and also an art or skill; the verse plays on कलना, "supposition".
- **2.62:** अर्थ is "thing"; it is also wealth, and परार्थ can be "another's wealth".
- **2.63:** Word for word Muktika 2.2.76 and the second part of Paingala 3.11, with the English it has there.
  कालसात्कृत, "given over to time", means dead. "They" is the one liberated while living. पद, "place" elsewhere, is
  "state" here. अस्पन्दता, "stillness", is the wind's not stirring.
- **2.64:** सत् is "real" here. न च नेतरः has two negatives, which are taken as one, for emphasis; strictly it could
  be "and not non-other".
- **2.65:** सत् is "that is". तेजस् is "light", as in 1.5.
- **2.66:** भूतपदार्थौघसदनन्तता is a compound whose parts can be joined in more than one way. भूत is "element" and can
  be "being, creature"; सत् is "being".
- **2.67:** सत् is "real" here. भाव is taken with the commentary as a thing that comes to be, such as a pot. भावन is
  "dwelling on".
- **2.68:** चैत्य is "object of consciousness", that is, for the commentary, all this. आधि is distress of mind. Three
  of the editor's sources read यदनादि, "without beginning", for यदनाधि.
- **2.69:** The one न is taken with both halves, as the commentary takes it. The commentary explains this seeing as
  the knowledge that lights up all three.
- **2.70:** Yoga Vasistha 2.1.36, Janaka to Shuka, says nearly the same in its second half; its stored line has
  "willing" for संकल्प, which is "intention" in this text.
- **2.71:** The Sanskrit says "of which great-souled one"; it is Shuka who is meant.
- **2.72:** पतसि is literally "you fall". One of the editor's sources reads तपसि, "you shine".
- **2.73:** अन्तराभ्यन्तरम् is taken as "within and inmost", to match the two degrees of outside. The commentary takes
  the verse as "you see Brahman, and you do not see with the thought of anything other than yourself".
- **2.74:** स्वस्थ is "resting in itself".
- **2.75:** अखण्डितम्, "unbroken", is taken with the samadhi; by its form it could also describe the peak.
- **2.76:** स्नेह is oil, and also "fondness" (2.47).
- **2.77:** The print gives this verse no number.
- **3.1:** मुनिराट् is "king among sages". तीर्थ is "sacred ford", a place of pilgrimage by water. अनुज्ञातवान् is
  active in form ("having given leave"); with पित्रा, "by his father", it can only mean that he was given leave.
- **3.2:** सार्धत्रिकोटि is "three and a half crores", thirty-five million. Ribhu is his teacher, called गुरो in 3.28
  and 3.56; the text does not say whether he is also the father of 3.1. उदन्त is "news, story".
- **3.3:** Nidagha speaks from here to 3.57. पुण्य is "merit", विचार "inquiry".
- **3.4:** लोक is "world", here everyone in it. चराचर is "the moving and the unmoving".
- **3.5:** विभव is "wealth"; it can also be "power". भाव is "thing"; the commentary takes it here as the eye and the
  other organs, held together like a bundle of iron rods in a box. For श्लिष्यन्ते, "cling together", two sources read
  शिष्यन्ते, "are left over", and one शुष्यन्ते, "dry up".
- **3.6:** अरति is "lack of delight". दुःख is "pain". चेतस् is "thought". इति marks the question as what he is
  thinking.
- **3.7:** चक्र is "wheel"; it can also be "mass". आनन्द is "joy" here and in 3.27, where an everyday feeling is
  meant, and "bliss" in 4.38. संप्रसूतकलत्राणि can also be "full of children and wives".
- **3.8:** श्री is "fortune", wealth and its glory. स्थितोदारा is read as स्थिता and उदारा, "standing, lofty". The
  commentary calls it a splendor that lasts a moment. शर्मन् is "comfort, shelter".
- **3.9:** आयुस् is "the span of life", kept apart from जीवित, "life" (3.12). शरीरक is a diminutive: "the poor body".
  For भङ्गुरम्, "easily broken", two sources read संनिभम्, "like".
- **3.10:** विषय is "object of sense". The words विषय and विष, "venom, poison", are played on here and in 3.54 and
  3.55. The print has परिजर्झर, taken in the sense of परिजर्जर, "worn to shreds". आयास is "weariness, toil".
- **3.11:** युज्यते is "makes sense, is fitting". The three impossible things are called more reasonable than relying
  on a long life. आस्था is "reliance".
- **3.12:** निर्वृति is "fulfillment", as in 4.7, where the commentary explains it as तृप्ति, "satisfaction". स्थान is
  "seat"; the commentary takes "the seat of the highest fulfillment" as Brahman, the thing to be gained. जीवित is
  "life", life that deserves the name.
- **3.13:** "(truly)" is supplied, since the second "lives" is meant in a fuller sense than the first. मनन is
  "reflection"; the commentary takes it as the reflection: I am consciousness. It is "reflection" here, as in Paingala
  3.4, because the steady turning over of what was taught is meant; elsewhere मनन is "thinking".
- **3.14:** "(truly)" is supplied for the same reason as in 3.13. जरठगर्दभ is "old donkey", one that has carried loads
  all its life for nothing.
- **3.15:** The print has भारो विवेकिनः, "a burden to one who has discernment". The other three members name people
  who lack something, so अविवेकिनः, "to one without discernment", may be meant (भारोऽविवेकिनः, with the mark ऽ left
  out); the line follows the print. राग is "passion", शान्त "at peace".
- **3.16:** दुराधि is "torment of the mind"; so also in 4.29. ईहा is "striving". पर is "greater"; it can also be
  "other".
- **3.17:** वस्तु is "reality", अवस्तु "no reality". भुक्त is "enjoyed", undergone as pleasure or pain.
- **3.18:** कौलेयक is "dog" (the commentary: श्वा).
- **3.19:** चेतस् is "thought", तृष्णा "thirst". The image of the dog runs on from 3.18. ब्रह्मन्, "Brahmin", is
  Ribhu. The print has याता, a feminine form that fits no word in the verse, and suggests यातः in brackets, "(I)
  gone"; the English is the same for both. For वशः, "in its power", one source reads यशः, "fame".
- **3.20:** विषम is "hard, rough". Sumeru is Meru, the mountain at the center of the world. चित्त is "thought". महतः
  is taken with the ocean.
- **3.21:** अर्थ is "object". चिकित्स्य is a physician's word, "to be treated, to be cured": thought is spoken of as
  an illness.
- **3.22:** गुण is "good quality" here. तन्त्री is the string of a lute. श्री is "splendor" here and "fortune" in 3.8.
- **3.23:** अलङ्घ्य is "not to be crossed or climbed". फल is both "fruit" and "result". तृष्णा is feminine, and the
  images in 3.22 to 3.24 are all female.
- **3.24:** पाताल is "the underworld", the region below the earth. षट्पदी is "the six-footed one", a bee.
- **3.25:** अन्तःपुर is the inner, guarded part of a palace, where a person should be safe.
- **3.26:** The words तृष्णाविषूचिकामन्त्रश्चिन्तात्यागो हि also stand in Yoga Vasistha 1.17.43, where the library's
  English is freer: "giving up worry is called the cure for the sickness of craving". Here तृष्णा keeps its fixed word
  "thirst". विषूचिका is a violent bowel sickness such as cholera. The commentary speaks of a mantra that drives out
  the demon thirst. The verse is one line only in the print.
- **3.27:** "It" is the body, named in the second half. खेद is "dejection", as in 4.36. शोच्य is "pitiable".
- **3.28:** The commentary: let the body stay or go. लुठतु is "let it roll about", as a fallen thing does.
- **3.29:** The words fill out the picture of the house in 3.28. चित्तभृत्यजन is taken as the servant folk that belong
  to thought, its many movements. इष्ट is "dear, wished for". The closing words return in 3.30.
- **3.30:** The body is the house of 3.28 and 3.29, and the mouth is its door.
- **3.31:** धर्म is "law" here, the property that belongs to a thing. For सबाह्याभ्यन्तरे, "inside and outside", one
  source has a reading with न, "not".
- **3.32:** A city of the gandharvas is a city seen in the sky that is not there. Autumn clouds are thin and soon
  gone. The sense is that no one can trust the body to last. तटित्सु is read as तडित्सु, "in lightning flashes".
- **3.33:** मन्दिर is "house". The verses 3.33 to 3.36 run through the ages of life (the commentary: childhood and the
  other states).
- **3.34:** The verse stands between childhood (3.33) and old age (3.35), so youth is meant, though the word is not
  there. काम is "lust", पिशाच a flesh-eating demon, विभ्रम "confusion".
- **3.35:** स्त्रियः is "women", here the wives. दास is "servant" or "slave". One source reads पुत्रास्य for पुत्राः.
- **3.36:** स्पृहा is "longing". सखी is a woman friend, since स्पृहा is feminine.
- **3.37:** सुखभावना is "dwelling on happiness". काल is "time", and also death. स्तम्ब is "a tuft of grass". For आखुः,
  "rat", two sources read आयुः, "the span of life".
- **3.38:** आत्मंभरिता is the greed of one who feeds only himself. मेरुसर्षपम् joins the largest mountain and the
  smallest seed. महेन्द्र is great Indra, the king of the gods; it is also the name of a mountain.
- **3.39:** पाञ्चालिका is "puppet, doll". ग्रन्थि is "joint, knot". The verses 3.39 to 3.48 are Nidagha's, talking
  himself out of desire; the commentary says as much of 3.40, which it takes as spoken to his own thought.
- **3.40:** विलोचने, "the two eyes", is what stands in the text; the print suggests विलोकने, "in looking", in
  brackets, and for समालोकय, "look", it suggests समालोचय, "consider". The commentary takes the verse as spoken to his
  own thought about a woman's looks.
- **3.41:** The sentence runs on into 3.42, which names the breast; the commentary supplies it here too
  (योषित्स्तनमण्डले).
- **3.42:** The sentence began in 3.41. दिगन्त is "the far end of a direction".
- **3.43:** कज्जल is lampblack, used as eye paint; a flame carries it too, which holds the image together. दुष्कृत is
  "wrongdoing"; the commentary makes it the man's own wrongdoing.
- **3.44:** सरस and नीरस are "with sap" and "without sap", and also "charming" and "without charm"; dry wood burns
  best.
- **3.45:** मुग्धचेतसः is taken with "women"; मुग्ध is "simple, artless" and also "bewildered". किरात is a hunter of
  the forest peoples.
- **3.46:** पुंसाम् is "of men", males. वासना is "latent impression". For पल्वल, "pond", one source reads पल्लव, "leaf
  shoot".
- **3.47:** The commentary explains the casket as a box where all kinds of faults are kept, and speaks of a bad woman
  (कुस्त्री); the text has only "woman".
- **3.48:** स्त्री is "woman" and also "wife". भोग is "enjoyment".
- **3.49:** देशोऽप्यन्योपदेशकृत् is hard. उपदेश is usually "teaching"; here it is taken as "pointing out, naming":
  what was one country comes to be pointed out as another. The commentary says only that the directions and all else
  break in a moment, and that one should hold to what is constant.
- **3.50:** ध्रुव, the pole star, means "the fixed one", and अध्रुव "not fixed". सिद्ध is "perfected one". The danavas
  are the demons born of Danu.
- **3.51:** परमेष्ठिन् is Brahma, हरि Vishnu, भव Shiva. The name भव means "being, coming to be", and अभाव is
  "non-being". निष्ठावान् is "standing firm".
- **3.52:** बाडब is the fire that is said to burn under the sea and drink up its water. नाशमेव is "toward perishing
  alone".
- **3.53:** The commentary takes "all" as everything, spoken of or not.
- **3.54:** विषय, "object of sense", plays on विष, "poison". वैषम्य is "harshness, unevenness". The commentary: the
  objects of sense are worse than poison.
- **3.55:** The sentence runs on into 3.56. जन्मान्तर is "another birth". For दाव, "forest", one source reads वार्ता,
  "talk".
- **3.56:** The first half completes 3.55. आशा is "hope". मृगतृष्णा is a mirage; its name, "the deer's thirst",
  carries the word तृष्णा of the verses above. वै is not carried.
- **3.57:** नो चेत् is "if not", if you do not teach me (the commentary: if you pass me over). The verse has no finite
  verb; "(I will)" is supplied. लिपिकर्म is drawing or painting: one who sits as still as a painted figure.
- **4.1:** The speaker is not named in the text; "(Ribhu said:)" follows the commentary. प्रज्ञा is "knowing", ज्ञान
  "knowledge", भ्रम "error". The commentary gives the error as: I have not reached the goal.
- **4.2:** The verse stands word for word in Yoga Vasistha 2.11.59 and carries the English it has there, fitted to the
  terms of this text: मोक्ष "liberation", शम "stillness". Inquiry is explained in 4.21 to 4.28, stillness in 4.29 to
  4.34, contentment in 4.35 to 4.38.
- **4.3:** Close to Yoga Vasistha 2.11.61, which has "even at the cost of your life" where this verse has
  सर्वमुत्सृज्य, "letting go of everything"; the shared words keep the English they have there, but for "under one's
  power", which says outright what comes under what. गताः repeats the sense of यान्ति, "come", and is not carried.
- **4.4:** प्रज्ञा is "knowing", तपस् "discipline", दम "self-restraint".
- **4.5:** एकवाक्यता is "speaking as one", agreement in what is said. The commentary: experience that scripture and
  teacher approve arises, and by it the self is seen. The second half returns in 4.26 with the same English. च is not
  carried.
- **4.6:** संकल्प is "intention"; the commentary explains it as: may this be mine, may that not be. आशा is "hope".
  अनुसंधान is "pursuing" here, to keep it apart from भावना, "dwelling on". अचित्तत्व is "the state of no thought".
- **4.7:** समाधान is "gathering", from the same root as समाधि, by which the commentary explains it. केवलीभाव is
  "aloneness", like केवलता in 4.54. निर्वृति is "fulfillment", after the commentary (तृप्ति, "satisfaction").
- **4.8:** The first half also stands in Annapurna 1.32, with the same English. The commentary: give up the thought of
  "I" and "mine" in the body and all other things.
- **4.9:** स्वदन is "savor, tasting"; the commentary takes it as knowledge, so that स्वदनमात्र is consciousness alone.
  चैत्य is "object of consciousness". मुधा, "in vain": the commentary says that no word really reaches here. The
  closing words तदोमितीदम् are very short: "that, Om, this". They are taken with the commentary, which counts the word
  Om among the words that serve only for awakening.
- **4.10:** निष्पन्द is taken as "stirring", which suits the commentary (a mere imagining of consciousness); by itself
  the word more often means "motionless", as in 5.7 and 6.17. The verse is Annapurna 1.47 but for चेत्, "if" (there
  यत्), and its last words, with the same sense there. For चेत् some sources read च, यत् or चित्.
- **4.11:** The closing words return in 6.54. जगत्क्रिया is everyday dealings with the world, after the commentary.
- **4.12:** Almost the same verse as Yoga Vasistha 5.62.8, whose English is used for the shared words; there the fire
  burns "every craving", here वासना, "latent impressions". अवबोध is "awakening", as elsewhere in this text; the stored
  line has "understanding". "(merely)" comes from that line. The commentary: a dull person also sits silent; this is
  something else.
- **4.13:** लोक is "the world", people. The commentary offers two readings of the jewel: a gem whose light shines out
  unasked, or the sun, the jewel of the day, at whose rising people go to their work. सत्ता is "being". For जगद्गणः,
  "host of worlds", two sources read जगद्गुणः, "quality of the world".
- **4.14:** कर्तृत्व is "being a doer", अकर्तृत्व "being no doer". The image of the jewel in 4.13 is applied to the
  self.
- **4.15:** विन्देते, "they find", is taken as "are found". चमत्कार is "wonder". The commentary takes तम्, "that", as
  the self, in which the wonder of being both is seen.
- **4.16:** इद्ध is "kindled", bright and strong. The second half returns in 6.2 with the same English. समता is
  "evenness".
- **4.17:** सत्त्व is the quality of clarity; the commentary takes "standing in sattva" as resting in samadhi free of
  imagining. One source reads तत्त्वस्थाः, "who stand in the truth". The verses 4.17 to 4.20 describe, by the editor's
  heading, the person liberated while living.
- **4.18:** An ordinary lotus closes at night; one made of gold does not. प्रकृत is "the matter in hand". शिष्ट is
  "well-taught", those whose conduct is a model.
- **4.19:** The commentary names the four qualities: friendliness, compassion, gladness and equanimity. वृत्ति is
  "movement" in गुणवृत्ति and "ways", conduct, in साधुवृत्ति. सम is "even", like समता, "evenness".
- **4.20:** आशय is "heart", the inner disposition. The second half is close to the end of Yoga Vasistha 4.46.28 and
  carries the English it has there; भास्कराः is plural, "suns".
- **4.21:** इति is carried by "in this way". मल is "stain". The commentary names the teacher as the one to inquire
  with.
- **4.22:** "(one's mind)" is supplied from the commentary. अकर्मन् is "wrong deed", what is not to be done. अनार्य is
  "ignoble", meant of conduct. The commentary takes Death as the witness who draws all things in, to be seen as one's
  own self (स्वात्मतया द्रष्टव्यः), and "disregard" as seeing it as something apart; "(as one's own self)" is from
  there.
- **4.23:** भूतमुक्तावली is the string of pearls that is all beings; one thread runs through them.
- **4.24:** "(consciousness alone)" is supplied from 4.23, as the commentary does, and तद्बाह्यम् is read as one word,
  "outside that". Read as two words it would be: know that (form of the mind) to be outer. For तद्बाह्यम् two sources
  read तद्बद्धम्, "that is bound".
- **4.25:** The print has चिद्धने, stored as printed; the sense is चिद्घने, "solid consciousness", which the 1925
  print has. The commentary takes it as the inward self. शोक is "grief".
- **4.25.1:** The passage is prose, numbered २५-१ in the print. निदाघ here is "summer heat", which is also the
  hearer's name. आननमुद्रा, "the sealing of the mouth", is the closed mouth of one who keeps silent by choice.
  महानुपचय is read as महान् उपचयः, "a great gain". इदं नावहेलनया भवितव्यम् is taken as "this is not to be met with
  disregard". The commentary: the way to awakening is to have no more hope in the body. For शिरश्छेद, "cutting off the
  head", one source reads शरीरच्छेद, "cutting the body".
- **4.26:** The second half is the same as in 4.5. च is not carried.
- **4.27:** यथापूर्वम्, "just as before", also has to supply the "as" that answers तथा, "so". The sense: when the
  error goes, the east is seen where it always was. विज्ञान is "understanding". The commentary calls the world the
  covering of one's own self.
- **4.28:** कायक्लेशवैधुर्य is taken as "the pain of mortifying the body"; it can also be "freedom from bodily
  hardship". The words न धनान्युपकुर्वन्ति न मित्राणि stand in Yoga Vasistha 6.2.39.33 too. पद is "place", मनोमात्र
  "the mind and nothing else".
- **4.29:** The verse stands in Yoga Vasistha 2.13.58, with two words in another order, and carries the English it has
  there, fitted to the terms of this text: दुःख "pain", तृष्णा "thirst", दुराधि "torment of the mind", चेतस्
  "thought", शान्त "at peace".
- **4.30:** शम is "stillness", as in 4.2. The commentary: as children good and bad go to their mother in trust, so all
  beings go to such a person.
- **4.31:** रसायन is a drink that gives long life. Lakshmi is the goddess of fortune. सुख is "happiness", शम
  "stillness", as in 4.2.
- **4.32:** शान्त is "at peace", as in 4.33. ग्लायति is "droops", like ग्लानि in 4.18. For it one source reads a form
  of श्लाघ्, "praises".
- **4.33:** The same verse as Yoga Vasistha 2.13.75 but for one word, and it carries the English it has there, with
  "at peace" for शान्त: अच्छम्, "clear as", stands here for आभम्, "like". तुषारकर, "the one with cool rays", is the
  moon.
- **4.34:** तपस् is "discipline", शम "stillness", as in 4.2. The print has वलवत्सु for बलवत्सु, "among the strong".
- **4.35:** The second half returns in 5.36 with the same English. संतोष is "contentment", तृप्ति "satisfaction", अमृत
  "nectar", since it is drunk here. शान्त is "at peace", as in the verses before.
- **4.36:** समता is "evenness". अदृष्टखेदाखेद is taken as "in whom dejection and non-dejection are not seen"; it can
  also be "who has felt neither". The commentary uses this verse to explain contentment in 4.2.
- **4.37:** Close to Yoga Vasistha 2.15.12, which has नाभिवाञ्छति, "does not pine for", for नाभिनन्दति, "does not
  rejoice over", and यथाक्रमम्, "in due course", for यथेप्सितम्, "in the way one longs for".
- **4.38:** "(When)" is supplied; the commentary joins the halves in the same way. धी is "intellect", a feminine word,
  hence the image. स्वरूप is "own nature".
- **4.39:** सत्सङ्ग is "the company of the good", the fourth gatekeeper of 4.2. क्रम is "course", one step after
  another.
- **4.40:** The sentence runs on into 4.41. तुर्य is "the fourth", beyond waking, dream and deep sleep. भव is "worldly
  existence", as in 4.66 and 5.76. For निवृत्तस्य, "turned back", one source reads निर्वृतस्य, "at rest".
- **4.41:** The first half completes 4.40. श्रुति is "revelation" and स्मृति "tradition"; the commentary explains the
  confusions as the places where they seem to disagree. The print has निर्मन्धर, taken as निर्मन्दर, "without
  Mandara", the mountain with which the gods churned the ocean: with it gone, the water is still.
- **4.42:** वेदन is "perceiving". तदात्मकम् is read as one word, "of that nature". प्रसृति is "extension, spreading
  out".
- **4.43:** The print has एवामात्मा, taken as एवमात्मा, "so the self". समुल्लास is "shining forth".
- **4.44:** कल्प is "world-age". The commentary adds that, seen from the highest reality, the end of the world-age is
  the moment of knowing Brahman alone.
- **4.45:** ऋत is "the right", the true order of things. कल्पित is "supposed", like कल्पना, "supposition". The
  relative यस्य is carried by "that". The commentary: Brahman is not really pierced by any of these words.
- **4.46:** परा is read as "other", with the न before it carried over, and "(than Brahman)" is supplied, both after
  the commentary. By itself परा can also be "highest": the meaning of the word world is the highest.
- **4.47:** तेन is taken with the commentary as "for that reason", because the world is taken to be apart from
  Brahman; it could also be "by that", the great self of 4.45. इन्द्रजाल is "a conjurer's show", as in the Maitrayani.
  The first half returns in 4.49 with "by the mind alone". The second half is close to a line of Yoga Vasistha 3.1.22,
  where the English is freer. सत्ता is "being".
- **4.48:** The first half is close to the second half of Yoga Vasistha 3.1.22, with वशात् here for बलात् there. सर्ग
  is "creation".
- **4.49:** संभवति is "arises"; it can also be "is possible". The commentary: as long as there is a thought of
  anything other than one's own self.
- **4.50:** Brahma is the creator, since he is called स्वयंभू, "self-born"; ब्रह्मणा could by its form also be "by
  Brahman". विश्व is "the universe".
- **4.51:** सत् is "real" in सद्रूप, "in a real form". अर्थ is "object". The commentary: what appears as if it were an
  object.
- **4.52:** "(in truth)" is from the commentary (वस्तुतः). तत् in संकल्पस्तन्न विद्यते has no clear place; it is taken
  as only pointing back to intention.
- **4.53:** संकल्प is "intention". केन चित् is "by anyone". जात is "whole mass, whole kind".
- **4.54:** The line follows the print, सत्ताम्, "to being"; the commentary explains it as the seen having reached the
  footing of nothing but being, and "(nothing but)" is supplied from there. The next verse has असत्ताम्, "to
  non-being", and दृश्येऽसत्ताम्, with the mark ऽ left out, may be meant here too. केवलता is "aloneness".
- **4.55:** The commentary takes the two times together, and names what remains as Brahman. "(and)" is supplied.
  सर्गादौ can also be taken with "the seen": creation and the rest. असत्ता is "non-being".
- **4.56:** भास्वत् is "the shining one, the sun". निरामय is "without affliction", like अनामय.
- **4.57:** The verse goes on describing the highest self of 4.56. "From which words turn back" is the wording of
  Taittiriya 2.4 and 2.9. स्वभाव is "nature".
- **4.58:** चित्त is "thought", चित् "consciousness". The third is the space of the elements (the commentary:
  भूताकाश).
- **4.59:** संविद् is "awareness". निमेषेण, "in the blink of an eye", is taken with the going. The commentary: when
  the mind leaves one object and goes to the next, the state in between is this middle. मुनिपुङ्गव, "bull among
  sages", is the best of sages.
- **4.60:** "It" is the space of consciousness (4.58, 4.59). पद is "place". शान्त is "at peace".
- **4.61:** औदार्य is "generosity", in the wide sense of a large and noble heart. The noun (state) is supplied from
  स्थिति in 4.60. The commentary (printed p. 277) takes this as samadhi with an object in view, and 4.62 as samadhi
  without one.
- **4.62:** दृश्यासंभव is "that the seen cannot be": that what is seen has no possibility of existing on its own.
- **4.63:** केवलीभाव is "aloneness", as in 4.7. A footnote variant has शिवात्मकम् for चिदात्मकम्, "made of Shiva" (or
  "of the auspicious").
- **4.64:** The first of two verses of impossible pictures; the sentence they serve is in 4.65. (Indra's elephant)
  explains the name Airavata.
- **4.65:** पद्माक्ष is the seed of the lotus.
- **4.66:** The opening words are close to Maitrayani 4.3.3. भव is "worldly existence".
- **4.67:** देहक is taken as the body ("this mere body"). It can also mean the embodied one, and then both halves have
  one subject: the embodied one, dwelt on by the mind as a body, becomes a body, and when freed from that impression
  is not stained.
- **4.68:** (The mind) is supplied from मनोविलासः in the second half. मति is "understanding".
- **4.69:** The verse is Katha 1.2.24 word for word and carries the library's line of it. So शान्त is "calm", समाहित
  "collected" and प्रज्ञान "insight" here, where the rest of this text has "at peace", "gathered" and "knowing".
- **4.70:** न बिभेति कदाचन carries the words of Taittiriya 2.4. A footnote variant has कुतश्चन, "from anything", as in
  Taittiriya 2.9.
- **4.71:** The words are all objects of "having known" (विदित्वा) in 4.70. The commentary (printed p. 279) supplies
  at the end: by knowing I am this Brahman, one becomes that.
- **4.72:** The verse is Paingala 4.25 with the first half of 4.26, and carries the library's lines of them. The
  Sanskrit names the pairs crosswise: Mine goes with bondage, Not mine with liberation, as the last sentence says.
- **4.73:** ईक्षण, "the looking", and प्रवेश, "the entering", point to Aitareya 1.1.1 (stored there as "It thought:
  Let me create worlds") and 1.3.12, both quoted by the commentary (printed p. 280). कल्पित is "fashioned" here, where
  4.126 has "a thing supposed", because an agent stands beside it. The commentary adds that the only one who really
  draws this division is the living being.
- **4.74:** The print has त्रिणाचिका; the commentary explains it by त्रिणाचिकेत, those who have built the Nachiketa
  fire three times (Katha 1.1.17). Lokayata is the materialist school. Three sources read जीवविश्रान्ति, "rest in the
  living being", for जीवविभ्रान्ति.
- **4.75:** निश्चलेन has no noun; (mind) is supplied.
- **4.76:** चिदन्वयात् is "because consciousness runs through it", as the commentary explains (printed p. 281). विधि,
  "the ordainer", is a name of Brahma, the creator.
- **4.77:** सहजावस्था is "the natural state", the state one is born with.
- **4.78:** The commentary (printed p. 281) takes शक्ति, "the power", as the kundalini that has entered the central
  channel. The text says only "the power".
- **4.79:** The words follow Taittiriya 2.7 ("But when one makes even a small gap in it, then fear comes").
- **4.80:** ज्ञानचक्षुः is "one whose eye is knowledge", as in Vajrasuchika 1.
- **4.82:** The verse is Mundaka 2.2.8 word for word and carries the library's line of it.
- **4.83:** संविन्मात्र is "awareness alone", beside चिन्मात्र, "consciousness alone", in 4.84.
- **4.84:** स्वविचारतः can also mean "through inquiry into oneself".
- **4.85:** The verse joins the second half of Atma 2.19 with the first half of 2.20 and carries the library's words
  for them. The commentary (printed p. 282) explains लक्ष्य as what is conveyed by indication and अलक्ष्य as what is
  stated outright.
- **4.86:** The second half is close to Mundaka 1.1.6 and carries its words, except that अव्यय is "undecaying", the
  word fixed for this text, where the Mundaka line has "unchanging".
- **4.87:** The commentary (printed p. 282) takes मनो जगत् as the mind and its product, the world. The two pairs are
  left in the order of the Sanskrit: the plain sense is that restraint leads to peace and the lack of it to the round
  of birth and death. A footnote variant has अनन्तस्य, "of the endless one", for महेशस्य.
- **4.89:** वेदन is "experience" here. स्वायत्त, "in one's own power", the commentary explains as needing no other
  means (printed p. 284).
- **4.90:** गति is "way", as in 4.85: the course one goes, or where it leads.
- **4.91:** असंकल्पन (here and in 4.97) and असंकल्प (4.97, 4.114) are both "having no intention", the opposite of
  संकल्प, "intention".
- **4.92:** ग्रस्तचित्त is "that has swallowed up thought", as the commentary explains (printed pp. 284 and 285): the
  self by which thought has been swallowed.
- **4.93:** चिच्चक्रधारा is "the edge of the discus of consciousness": the mind is the enemy, consciousness the
  weapon. (Then) is supplied.
- **4.94:** अयं सोऽहमिदं तन्मे is the plain claim of I and mine; the same words return in 5.13.
- **4.95:** अकल्पक, "which supposes nothing", stands beside "wind" in the Sanskrit; the commentary (printed p. 285)
  applies it to the inward wind that scatters the cloud of the mind. व्योमन् is "sky" here, where the text elsewhere
  has "space", because clouds stand in it.
- **4.96:** द्वादशादित्याः are the twelve suns said to burn together at the end of a world-age.
- **4.97:** तत्पद is "that place"; the commentary (printed p. 285) reads it as what the word That points to.
- **4.99:** The print has चित्तत्व, which by itself is "the state of thought", as in 5.179. It is read as चित्तत्त्व,
  "the truth of consciousness", as in 4.116, because the commentary (printed p. 285) writes the word so and explains:
  imagined in consciousness. The print spells चित्तत्त्व with one त् in its own heading over 4.116 too.
- **4.102:** पौरुषेण प्रयत्नेन is "by human effort", as in Muktika 2.2.6, and निर्विकल्पो भवानघ is "be free of
  imagining, sinless one", as in Adhyatma 2.16.
- **4.103:** चित्त and चेतस् are both "thought". The commentary (printed p. 285) explains that thought of the kind of
  sattva masters thought of the kind of tamas and rajas.
- **4.104:** Close to Yoga Vasistha 3.112.19, whose stored English opens the line. The print has अराज्ञा, "by one not
  a king", where the grammar asks for अराजा, "one not a king", as the Yoga Vasistha has; the sense is the same.
- **4.106:** आत्मानम् is "the self", and can also mean simply "yourself".
- **4.107:** वासितान्तरा plays on वासना: the impression steeps the inside as a scent does.
- **4.108:** भावाभावौ is "existence and nonexistence", as in Atma 2.2; the commentary (printed p. 286) refers it to
  the latent impressions: they are, they are not. A footnote variant has स्थिरः, "steady", for सुखी.
- **4.109:** आस्था is "reliance", अनास्था "non-reliance".
- **4.110:** The commentary (printed p. 286) says that ignorance has the standing of the real for one who does not
  know the self, and of the unreal for one who does.
- **4.111:** The sentence runs on into 4.112, whose first word, अविद्या, is the subject here. स्वात्मना सह is taken as
  "together with itself". One source has शाखिषु, "with branches of (thorns)", for शालिषु.
- **4.112:** The end of the sentence begun in 4.111. अस्याः, "of this", is ignorance. The commentary (printed p. 287)
  says that what arises is the knowledge of Brahman. One source reads यावदस्यास्ति, "as long as this one has", for
  यावदस्यास्तु (अस्याः with तु).
- **4.113:** "This" is feminine and has no noun; "(knowledge)" is from the commentary (printed p. 287), which takes it
  as the knowledge that has arisen, which also dissolves when its fruit is seen. It could also be ignorance, or the
  wish to look on the self (4.112).
- **4.115:** कालिका, "blackness", the commentary (printed p. 287) explains as the darkness of not knowing oneself.
  व्योमन् is "sky" here, because a night and a sun stand in it.
- **4.116:** चैत्य is "object of consciousness", what consciousness (चित्) turns to. सामान्येन is "common to all", in
  common. चित्तत्त्व is read as चित् and तत्त्व, "the truth of consciousness", as the commentary does (printed p.
  288).
- **4.117:** The opening is the great saying सर्वं खल्विदं ब्रह्म, with the wording of Niralamba 9. A footnote variant
  has अक्षरम्, "imperishable", for अक्षतम्.
- **4.118:** भावविकार are the changes that things undergo, such as birth, growth, decay and death.
- **4.119:** चैत्यानुपातरहित is worded as in 4.116.
- **4.120:** The sentence runs on into 4.121. आभोग is "expanse"; it can also be "enjoyment".
- **4.121:** चिच्चैत्यम् is read as two words, चित्, "consciousness", the subject of यैषा, and चैत्यम्, its object.
  The commentary (printed p. 288) reads one word, "the object imagined in consciousness". The two Sanskrit words in
  parentheses show the play of मनन and मनस्.
- **4.122:** इयम्, "this", is feminine and has no noun; "(maya)" is from the commentary (printed p. 289), and
  ignorance (4.114, 4.126) fits as well.
- **4.123:** भाव is "feeling" here and in 4.124: how one takes oneself to be.
- **4.124:** अस्य is "of this one". A footnote variant has को वाऽऽत्मनि, "what bondage, then, rests in the self".
- **4.126:** भोगेच्छां दूरतस्त्यक्त्वा carries the words of Muktika 2.2.15. The last words are those of 4.108.
- **4.127:** इन्द्रजाल is "a conjurer's show".
- **4.129:** The print has दुःस्वाभ्याम्, which gives no sense; the line follows दुःखाभ्याम्, "by pain", the pair that
  सुख asks for.
- **4.130:** The second half is close to Yoga Vasistha 3.114.76 and carries its stored English, with "passion" for
  राग, the word fixed for this text. The commentary takes नृणाम् with that half: "you who stand among people".
- **4.131:** अविद्यमाना याऽविद्या plays on the word: ignorance (अविद्या) is what does not exist (अविद्यमाना). खिलीकृत
  is "laid waste"; the commentary (printed p. 290) explains it as "brought into manifoldness". वज्रता is the state of
  a diamond, or of a thunderbolt.
- **5.1:** The speaker is Ribhu, teaching Nidagha; तात, "dear son", is a fond address and does not settle whether he
  is his father (see 3.2); three sources print his name (ऋभुः) before the verse. भू, भूमि is "ground" here and in
  5.21, where it is the whole that has seven steps (पद); elsewhere भूमि, भूमिका is "stage". ज्ञभूः is by its letters
  "the ground of the knower"; the commentary writes ज्ञानभूः, "the ground of knowledge", as 5.21 has it.
- **5.2:** अहंत्ववेदन is "the experience of a sense of I". The commentary (printed p. 291) adds that this falling away
  is bondage.
- **5.3:** सत् in सन्मात्र is "being". The line follows the commentary (printed p. 291): if such states do arise in
  these people, through carelessness, they are not born of ignorance, but have some other source. The words can also
  be read "there are none of the states that are born of ignorance".
- **5.4:** चैत्यार्थ is "a thing that is its object", the चैत्य of 4.116.
- **5.5:** Close to Yoga Vasistha 3.117.8. The text has the locative चित्ते याति, "when thought goes". स्वरूपस्थिति is
  "abiding in one's own nature" here and in 5.6, as स्वरूपावस्थिति is in 5.2.
- **5.7:** प्रचकति is "shines forth", as the commentary explains it (चकास्ति, printed p. 292). The variants are
  प्रकचति, with the same sense, and प्रचरति, "goes forth".
- **5.8:** The list is taken up by 5.9. Each name is explained in 5.10 to 5.19.
- **5.9:** अनेकाग्र्यं, "having many points", is neuter beside the masculine मोहः; it is taken as saying what delusion
  becomes.
- **5.10:** चेतन is "sentience", to keep it apart from चित्, "consciousness", which stands beside it. चितः is taken as
  "from consciousness", as in the commentary (printed p. 293). The sentence runs on into 5.11.
- **5.11:** ज्ञप्ति is "knowing", here and in 5.40.
- **5.12:** परात् is taken with the commentary (printed p. 294) as the state that follows, the effect that comes after
  the seed of 5.10 and 5.11; "before" is then in the seed state. It could also be "from the highest".
- **5.13:** अयं सोऽहमिदं तन्मे is worded as in 4.94.
- **5.14:** मनोराज्य, "kingdom of the mind", is the Sanskrit word for a daydream. तन्मय, "made of that", is taken of
  the mind.
- **5.15:** अभ्यास is "repetition" here, where the text elsewhere has "practice", because no one sets out to do it.
  The print has भवेत for भवेत्, which the 1925 print has and the commentary (printed p. 294) writes in full.
- **5.16:** नोदेति, "does not arise", is said of the reflection, close to the commentary (printed p. 294): dream is
  that in which, without such reflection, the measure of time does not appear. एतन्नोदेति can also be part of what the
  woken person thinks: "I saw this for a short time, it does not arise (any more)".
- **5.17:** अप्रफुल्लं बृहद्वचः, "the great speech has not opened out", is obscure as printed. (Of waking) follows the
  commentary (printed p. 294): the large speech that belongs to outward knowing is not in flower, since there is no
  long beholding as there is in waking. The sentence runs on into 5.18.
- **5.18:** The first half ends the sentence of 5.17; the second half begins the one that 5.19 completes. The six
  states are the first six of 5.8. One source has हठात्, "by force", for जडा, "dull".
- **5.19:** बोध is "awakening": the pain to come is already held there.
- **5.20:** विभव is "unfolding", the spreading out of its power. One source has दश, "ten", for शत, "a hundred".
- **5.21:** सप्तपदा and भूमि are worded as in 5.1.
- **5.23:** अवबोध is "awakening", as बोध is.
- **5.24:** शुभेच्छा is "the wish for the good", as in the library's line of Yoga Vasistha 3.118.8.
- **5.25:** The print has पदार्थभावना, "the dwelling on things", here and in 5.33. But 5.32 says that this stage comes
  from not dwelling on things, so the name meant may be पदार्थाभावना, "the not dwelling on things". "The fourth" at
  the end is तुर्य, the fourth state beyond waking, dream and deep sleep, a different thing from the fourth stage.
- **5.26:** The print has अन्तः, "within"; 5.23 places liberation beyond the seven.
- **5.27:** The verse is Yoga Vasistha 3.118.8, with प्रेक्षे for its प्रेक्ष्ये, and carries most of its stored
  English, with "scriptures" for शास्त्र and "dispassion" for वैराग्य, the words fixed for this text. The commentary
  (printed p. 296) takes प्रेक्षे as "I wait", to be taught by scripture and teachers.
- **5.28:** वैराग्याभ्यास is "the practice of dispassion", as in the same compound in Annapurna 5.81; it can also mean
  "dispassion and practice".
- **5.29:** रक्तता is "passion", as राग is.
- **5.30:** शुद्धे is taken with सत्त्वात्मनि, "in the pure self that is sattva"; the commentary (printed pp. 296 and
  297) explains it as the Lord, whose adjunct is pure sattva. It can also go with चित्ते, "when thought stands pure".
- **5.31:** असंसर्ग is "non-contact", as in Akshi 2.15, and असंसक्ति "non-attachment". कला is "share". The four
  conditions (दशा) are the first four stages.
- **5.32:** The print has पदर्थानाम्, read as पदार्थानाम्, "of things", as पदार्थ is spelled in 5.33. The sentence
  runs on into 5.33.
- **5.33:** परप्रयुक्त is "set going by another". The commentary (printed p. 297) takes पर as the witness, beyond
  things inner and outer, and the stage as the knowledge: I am Brahman. On the name, पदार्थभावना, see 5.25.
- **5.34:** तुर्यगा is "that goes to the fourth", as in 5.25.
- **5.36:** The second half is worded as in 4.35. Two sources have गताः, "have reached", for आश्रिताः.
- **5.37:** Close to Yoga Vasistha 3.118.18, which has सज्जन्ति, "get stuck", for मज्जन्ति, "sink", and रसस्थितौ, "in
  the state of the taste", for रसस्थिते, which has no noun here. The noun in parentheses is from the commentary
  (printed p. 298): the ocean of the round of birth and death, which stands as that taste.
- **5.38:** The commentary (printed p. 298) places this at the time of coming out of samadhi.
- **5.39:** म्लेच्छ, kept as "mleccha", is an old word for foreigners and people outside Vedic custom. The point of
  the verse is that they too are liberated; the sentence runs on into 5.40.
- **5.40:** ज्ञप्ति is "knowing", as in 5.11. The commentary (printed p. 298) takes the knot as the knot of the heart
  (4.82).
- **5.41:** असौ points back to ग्रन्थिविच्छेदः, the cutting of the knot, in 5.40, which is supplied in parentheses.
  बुद्धि is "idea" here, since what comes to peace is the mistaken notion of water, and "intellect" elsewhere.
- **5.42:** "They" are those who have crossed over, in 5.41. A topic heading of the editor stands between the two
  lines, and the second line opens a new sentence. प्रशमन is "stilling", like उपशम.
- **5.43:** "It" is the yoga of 5.42. The sentence runs on into 5.44. तु is carried by "and".
- **5.44:** The line finishes 5.43. त्वत्ता, अहन्ता, आत्मता and परता are "sense of you, sense of I, selfhood,
  otherness". भाव is "existence", kept apart from सत्ता, "being", in 5.47; it could also be "a thing". Three
  manuscripts have गोचरं for गोचरा, which would make the words describe the place itself.
- **5.45:** The words describe the place called Brahman of 5.43. सर्वं शान्तम् could also be "wholly at peace"; it is
  taken as two words because 5.46 speaks of सर्वम्, "all", again. शाश्वत is "everlasting", शिव "auspicious".
- **5.46:** सत् is "the real" here, beside असत्, "the unreal". पूर्णात् पूर्णं सुखात् सुखम् is literally "full from
  the full, happiness from happiness"; the ablative is taken as one of comparison.
- **5.47:** असंवेदन and संवेदन are "without awareness" and "awareness": the first denies awareness of an object, so
  "(of anything)" is supplied. आत्मवेदन is "the self's own knowing"; it can also be "the knowing of the self".
- **5.48:** वपुस् is "form"; the word also means a body. दृष्टि is "sight", दर्शन "seeing". "This place" is the place
  called Brahman of 5.43. One manuscript has दृष्टे for दृष्टिः, "in the midst of what is seen".
- **5.49:** देश is "place" in the plain sense and is a different word from पद in "the highest place". मनन is
  "thinking". तन्मयो भव सर्वदा, "be made of that, always", recurs in 5.50 and 5.51. 5.5 speaks in much the same way of
  the gap between two objects.
- **5.50:** अचेतनम् is "without sentience", as चेतन is "sentience" in 5.10, and अजडत्वम्, "without dullness", is set
  beside it: it is not the state of a dull thing. Two manuscripts have जडं त्वं, which would turn it into "dull".
  सनातन is "everlasting".
- **5.51:** The rock stands for stillness and its dullness is left out; 5.6 has the same comparison. हृदय is "heart".
  योऽसि सोऽसि is literally "who you are, that you are". The last words recur in 6.5, and the first of them in 6.1.
- **5.52:** "It" is the mind. शून्येन is taken with तेन (mind) and शून्यम् with जगत् (the world): both are empty, like
  the sky and its blue. विप्र as an address is "Brahmin", like ब्रह्मन्. One manuscript has परमार्थ for परमात्म, "from
  the truth of the highest reality".
- **5.53:** शरद्, autumn, is the season after the rains, when the sky is clear. ख is "sky". The compound संसारमोह
  could also be "the delusion about the round of birth and death".
- **5.54:** "(This world is)" is supplied from 5.52 and 5.55. रङ्ग is "color", the paint of the picture; the word can
  also be a stage. A footnote gives अरागं, with much the same sense, from two manuscripts.
- **5.55:** निरिच्छम् is an adverb, "without any wish"; "(on its part)" is supplied, since the mirror is the self.
- **5.56:** चिदाकाश is "the space of consciousness", the space that is consciousness. अखण्डित is "unbroken", as अखण्ड
  is in 5.118.
- **5.57:** रेखोपरेखा is "lines and lesser lines", the veins of the stone: they are nothing apart from it.
- **5.58:** द्वितीयकारणाभावात् could also be "since there is no second thing to be its cause".
- **5.59:** The Sanskrit does not name the speaker of the first sentence; the commentary (printed p. 303) has Ribhu
  tell his own experience here and say: as I have experienced it, so see it too. The object of पश्य, "see", is
  supplied from परं पदम् in 5.60, where the sentence ends; the words could also describe the speaker, "see (me), my
  doubt at rest". चिन्मात्रात् is an ablative, "other than consciousness alone".
- **5.60:** The first line finishes 5.59; the editor puts a topic heading after it. The second line runs on into 5.61,
  which says who "they" are. भूमता is "the state of the vast", after भूमन्, "the vast". किल्बिष is "fault", as in the
  Gita.
- **5.61:** The first line finishes 5.60. The second opens a sentence that ends in the first line of 5.62. जन्तु is
  "creature", any living person. विचार is "inquiry".
- **5.62:** The first line finishes 5.61. From the second line a long sentence runs to 5.66, where its main words
  stand: the nature of such a person becomes clear. "(For one)" is supplied for the string of genitives. परिणत is
  "ripened"; it can also be "changed".
- **5.63:** The sentence runs from 5.62 to 5.66. जागरूक is "wakeful", set against सुप्त, "asleep", in 5.64.
- **5.64:** The sentence runs from 5.62 to 5.66. The verse plays on रस, "savor", and अरस, "without savor". "For whom"
  is supplied to join the locatives अरसेषु रसेषु to the person.
- **5.65:** The sentence runs from 5.62 to 5.66. रंहस् is "rush", speed or force.
- **5.66:** The end of the sentence begun in 5.62. The nut of the kataka tree is rubbed inside a water pot to make the
  mud settle. स्वभाव is "nature". Three manuscripts have कातरं for कातकं, which gives no fitting sense.
- **5.67:** उपासङ्ग is "attachment", like सङ्ग. The pairs of opposites are heat and cold, pleasure and pain, and the
  like.
- **5.68:** दौरात्म्य is "wickedness", from the same word as "evil in nature" in 5.93. विभ्रम is "confusion"; it can
  also be "error". Two manuscripts have जायते, "becomes", for राजते, "shines".
- **5.69:** यः पश्यति स पश्यति is also the close of Bhagavad Gita 5.5 and 13.27, where the stored English has "sees
  truly" and "truly sees"; the Sanskrit has only "sees", and that is kept here. इह is "here". निरामय is "without
  affliction".
- **5.70:** The verse is Muktika 2.2.23 but for two places: मनः, "mind", where that text has पुनः, and
  अक्षिदृग्द्रव्येषु as one compound, where that text has अक्षि, "the eye", as a separate word and the subject. The
  English follows the line stored there, changed for those words. "(turn)" is supplied, as it is there.
- **5.71:** सेवित is "whose company is kept"; it can also be "served". हि is "for".
- **5.72:** ग्रामयात्रा is "village procession", a local festival on the move. The travelers watch it and go on their
  way.
- **5.73:** "(The mind)" is supplied as the subject of बहु मन्यते. क्लिष्टत्व is "hardship", literally "the state of
  being troubled", and is taken of the mind that has been held in check, as 5.74 explains by the king freed from
  captivity; it could also be the trouble that enjoyment brings.
- **5.74:** This explains 5.73: a mind once held in check is pleased with little. महीपाल is literally "protector of
  the earth". Three manuscripts have बद्धमुक्तो, "bound and then freed".
- **5.75:** The verse is Muktika 2.2.42 but for इव आक्रम्य here where that text has समाक्रम्य. The English is the line
  stored there with "as it were" added for इव; the footnote gives the other reading from three manuscripts. A picture
  of the utmost effort.
- **5.76:** भव is "worldly existence", as in the Muktika, apart from संसार, "the round of birth and death". मत्त is
  said of an elephant in rut. आशा is "hope", the hope for things. One manuscript has शलाकाः स्युः, "would be the
  darts", for शलाकाढ्या.
- **5.77:** Word for word Muktika 2.2.41, with the same English.
- **5.78:** Word for word Muktika 2.2.40, with the same English. A vetala is a spirit that haunts burning grounds and
  enters dead bodies.
- **5.79:** सामन्त is "vassal prince", a neighboring chief who fights for his overlord. इन्द्रियाक्रान्ति is taken as
  the mind overrunning the senses, as in 5.74.
- **5.80:** ललना is "woman", with a play on लालन, "cherishing". उत्तमविन्यास is "setting out in the best way"; the
  phrase is short, and what is set out is not said.
- **5.81:** त्यक्त्वाऽऽत्मानम् is "giving himself up": the mind that helps ends by letting itself go. स्वालोकितः is
  taken as सु-आलोकित, "well looked at"; it could also be "looked at by oneself". स्वानुभावित is "made one's own
  experience". Two manuscripts have स्वनुभावितः, "well experienced".
- **5.82:** सुदुष्ट, "much spoiled", does not fit the praise around it. The commentary (printed p. 308) reads it too,
  and takes the first two words of the mind as the cause of bondage (spoiled by running after what is outside, firm
  through error) and the others of the mind as the cause of liberation; 5.83 then washes the jewel. सुक्रान्त is "well
  mastered", literally "well gone over". The verse plays on हृदि, "in the heart", and हृद्य, "dear to the heart".
- **5.83:** ब्रह्मन् as an address is "Brahmin". सिद्धि is "success", as in 5.81 and 5.88. Two manuscripts have
  बहुदोष, "many faults", for बहुपङ्क, "much mud".
- **5.84:** सत्यम् is "what is true" here, as in 2.1, to keep it apart from तत्त्व. The enemies and the ocean are
  those of 5.76.
- **5.85:** आस्था is "reliance", the setting of one's heart on things, as in 4.109; "(on things)" is supplied.
  सुखानाम् is a plural, "of kinds of happiness".
- **5.86:** प्रसिद्धा is "well established", set against उच्छेदमागता, "come to be cut off"; its commoner sense, "well
  known", would give "it is well known to lead to extreme pain". लोक is "world", here the people in it.
- **5.87:** तृष्णा is "thirst". कुलज is "of good family", literally "born in a (good) family". धीर is "wise".
- **5.88:** The second line is word for word the first line of Yoga Vasistha 4.32.49; the English stored there ("by
  sound teaching, without fretting") is fitted to the terms of this text. सिद्धिभाक् is "one who has a share in
  success".
- **5.89:** अहंकृति, like अहंकार, is "ego"; the text tells three kinds apart, and this is the first. The print has
  परमा, "highest", and suggests प्रथमा, "first", in a bracket. संविद्या is taken as संविद् या, "the awareness which".
  अच्युत is "unfailing", one who does not fall; it is also a name of Vishnu.
- **5.90:** संविदः is taken as a genitive, "of awareness", with या, the ego "which" is of this kind; "(a form)" is
  supplied. शुभ is "good".
- **5.91:** A half verse in the print, with its own number. "This" (एषा) is singular and follows on the second ego of
  5.90; 5.95 speaks of the first two together.
- **5.92:** तुच्छ is "worthless", and एव is carried by "quite". The three kinds of ego are finished here.
- **5.93:** "It" is the third ego. कन्द is a bulb, from which the tree grows. दुस्तरोः is taken as the genitive of
  दुस्तरु, "bad tree". अधोऽधः is "lower and lower down".
- **5.94:** "This bad ego" is the third; शिष्ट, "that remains", is then the first two, as 5.95 says. शिष्ट can also
  mean "well taught". भावात् is "from within", from one's inner disposition; the word is "existence" in 5.44.
- **5.95:** लौकिक is "worldly", अलौकिक "not worldly". तु has no separate word in the line.
- **5.96:** "Those two" are the first two egos. One manuscript has पदम्, "place", for परम्, "the highest"; एव is
  "itself".
- **5.97:** The three lines carry the English stored for the same words: the first in Yoga Vasistha 4.35.3, the second
  in Muktika 2.2.38, the third in Muktika 2.2.39. In the first, इच्छा is "wish" and मोक्ष "liberation", by the terms
  of this text, where the stored line has "craving" and "freedom". "(One's)" is supplied, as it is there.
- **5.98:** ज्ञानिन् is "the knower". सत् and असत् are "the real" and "the unreal", as in 5.46. स्थिरम्, "steady",
  stands without a "not" of its own in the print, and the commentary (printed p. 311) affirms it: steady in the form
  of Brahman. It could also be denied together with "unmoving". The commentary takes "what lies between these" as what
  that mind is, Brahman, the ground of all; the line keeps the "not" that stands before च.
- **5.99:** चिदाभास्य is "lit up by consciousness". चिद्भाव is "the existence of consciousness"; it could also be "the
  state of being consciousness". सौक्ष्म्य is "fineness".
- **5.100:** संज्ञा is "designation". अविनाशात्मा is "imperishable in its self", that is, by nature. चित् is
  "consciousness", feminine in the Sanskrit, and "it" in these lines.
- **5.101:** The words describe the consciousness of 5.100. निष्कल, "without parts", is set against सकला, "with
  parts", as the print's ऽ divides the word; undivided, सकल would be "whole", "the whole stainless round". The rest
  follows the commentary (printed p. 311): with parts in the eyes of one who does not know; in the eyes of one who
  knows, the stainless round is its own nature and it brings to light the self of those liberated while living.
  °दर्शिनी could also be "sees".
- **5.102:** न च नेह is literally "nor not here". The four pairs deny each thing together with its opposite.
- **5.103:** A half verse in the print, with its own number. आकार is "shape", रूप "form". आस्पद is "seat", a place to
  rest on.
- **5.104:** शम is "stillness", of the mind; दम is "restraint", of the senses. बोधयेत् is "should awaken", should make
  known.
- **5.105:** सः and तेन leave it open who falls into hell. The line follows the commentary (printed p. 312): the
  listener, "by that" teacher, because the mind is not yet pure and the listener, with only a semblance of knowledge,
  loses the will to purify it. It could also be the speaker, "by that" saying. वदेत् is an optative, "should say".
- **5.106:** भोगेच्छा is "the wish for enjoyment", as in 5.97. निराशिस् is "without expectation". One manuscript has
  मलातीतः, "(the student is) beyond the stain".
- **5.107:** The Sanskrit uses सति, "being there", each time: the second thing is there only because the first is.
- **5.108:** एव is "only". परमार्थतः is "in the highest reality", as परमार्थेन in 5.112. The second line runs on into
  5.109.
- **5.109:** The first line finishes 5.108; the second runs on into 5.110. The highest ignorance is the teaching
  itself, which still uses words and differences and ends by removing itself. बलाबल is "strength and weakness". Two
  manuscripts have दृष्टि, "sight", for वृष्टि, "rain".
- **5.110:** The first line finishes 5.109; the comparisons run on into 5.111. दोष is "fault", मल "stain": the washing
  earth or ash is itself a kind of dirt.
- **5.111:** The comparisons begin in 5.110. भूतमाया is "maya of beings"; it could also be "maya of the elements". नाश
  is "perishing", as in 5.97.
- **5.112:** "It" is the maya of 5.111. भावनयेद्धया is divided भावनया इद्धया, "by a kindled dwelling on", and is taken
  with "perishes"; it could also lead into 5.113. Two manuscripts have वीक्ष्यमाणे विनश्यति, "perishes when looked
  at".
- **5.113:** भावना is "dwelling on". भेददृष्टि is "the sight of difference", the seeing of things as separate. हि is
  carried by "very".
- **5.114:** "That" is the place named in the same sentence. "(Through this ignorance)" is supplied from 5.113; the
  Sanskrit does not say by what it is not reached. विचारणा is "inquiry"; the inquiry to make is in 5.115. द्विज is
  "twice-born one".
- **5.115:** "This" and "it" are ignorance. The sentence runs on into 5.116.
- **5.116:** The first line finishes 5.115: the healed person also knows where ignorance came from. अखण्डितम् is
  "without a break" here, of knowing it from end to end, and "unbroken" in 5.56. रोगशाला is "house of sickness", and
  is here ignorance itself.
- **5.117:** The first line finishes 5.116. नियोक्ष्यति is "will bind (you) to", as to a task. स्फुरति is "flashes";
  it can also be "quivers". परिस्पन्द is "stirring".
- **5.118:** The first line belongs to the teaching before it; the editor puts a topic heading between the two lines.
  The second line runs on into 5.119. चिच्छक्ति is "the power of consciousness", feminine.
- **5.119:** The first line finishes 5.118; the second runs on into 5.120. "That" is the great ocean of consciousness.
  व्योमन् is "space". Four manuscripts have तन्मयेव, "as if made of that".
- **5.120:** The first line finishes 5.119; the second runs on into 5.121. "That goddess" is the power of
  consciousness of 5.118. लोलता is "wavering".
- **5.121:** The first line finishes 5.120; the second runs on into 5.122. देश in "place, time and action" is place in
  the plain sense; पद in "the place without end" is a different word. संप्रकर्षति is taken as "pulls", with यस्याः,
  "on whom".
- **5.122:** The first line finishes 5.121; the second runs on into 5.123. भावयति is "dwells on", and so brings about.
  अविभाविता is "not discerned". परिमितेन is taken as an adverb, "in a limited way".
- **5.123:** The first line finishes 5.122; the second runs on into 5.124. दृशः is "ways of seeing". विकल्प is
  "imagining", कलित "made by supposition".
- **5.124:** The first line finishes 5.123. क्षेत्रज्ञ, "the knower of the field", is the one who knows the body, as
  in Bhagavad Gita 13. कल्पयन् is "supposing", framing for itself.
- **5.125:** विनिर्णेतृ is "one that decides". "The seat of thinking" is the mind, which 5.126 names.
- **5.126:** The second line has two accusatives, the body and the senses; it could also be "know the senses to be the
  body". Two manuscripts have the plural गच्छन्ति.
- **5.127:** The order was: the knower of the field, ego, intellect, mind, senses, body (5.124 to 5.126). The compound
  can also be "the ropes of intention and latent impression". नीचता is "lowness".
- **5.128:** शक्तिमय is "made of power", the power of consciousness of 5.118. कोशकारक्रिमि is the silkworm, literally
  "the worm that makes a cocoon".
- **5.129:** "It" is the thought of 5.128. तन्मात्र is "subtle element", as in the Paingala; it could also be "that
  alone", "the net of that alone which its own intention has framed".
- **5.130:** "This" is the thought of 5.128. The list of names runs to 5.132. क्वचित् is "sometimes"; it can also be
  "in some places", that is, in some teachings. स्मृत is "held to be".
- **5.131:** प्रकृति is "primal nature", मल "stain". कर्मन् is "karma" here, since it stands among the names of what
  binds.
- **5.132:** पुर्यष्टक, "the city of eight", is a name of the subtle body, which is counted as made of eight parts.
  इच्छा is "wish".
- **5.133:** The words describe the mind, which is named in 5.135, where the sentence ends. अन्तः is read as "within
  it", apart from फलैर्हीनम्, "without fruits". "(Holds)" is supplied. आशा is "hope", the hope for things.
- **5.134:** The words describe the mind of 5.135. काम is "desire", the library's usual word for it; in the list of
  2.44 and 6.49 it is "lust". The self is called the grandfather as the source from which ego and then mind come. For
  चर्वित, "chewed", manuscripts have गर्वित, "made proud", and निर्मित, "made".
- **5.135:** The first line finishes 5.133 and 5.134. भाव is "state" here, a way for consciousness to exist, and भव is
  "worldly existence". The second line can also be read on into 5.136.
- **5.136:** ब्रह्मणा can be "by Brahman" or "by Brahma", the creator. "Brahman" is chosen, since the lotus-born
  Brahma stands in 5.139 as one of the beings. कल्पित is "supposed", framed. The sentence runs on into 5.137.
- **5.137:** The first line finishes 5.136; the second runs on into 5.138. ओघ is "flood".
- **5.138:** भव is "life" here, one existence among many. भवान्तर is taken as "lives between"; it could also be "other
  lives". Kinnaras and gandharvas are heavenly singers, vidyadharas are beings with magic knowledge.
- **5.139:** The Three-eyed one is Shiva, Adhokshaja is Vishnu and the lotus-born is Brahma: even the gods are counted
  among the living beings. भूपाल, "king", stands for the Kshatriyas.
- **5.140:** पतङ्गक is "winged insect", a moth or the like. कदम्ब, साल and तमाल keep their Indian names; जम्बीर is the
  citron or lemon, ताल the palmyra palm.
- **5.141:** The first line names mountains. The second names the seas that ring the world in the old picture of the
  earth; इक्षु is the sugarcane, and stands for its juice.
- **5.142:** ककुभ् is a quarter of the sky, a direction. The second line runs on into 5.143, which has the comparison
  with balls. विहरन्ति is "play about"; it can also be "roam".
- **5.143:** The first line finishes 5.142; the second runs on into 5.144, where some of the unwise fall. भुक्त्वा is
  "having gone through", literally "having enjoyed or undergone". संकट is "straits", a narrow and dangerous place.
- **5.144:** The words in parentheses come from 5.143. The second sentence is new and runs on into 5.145 and 5.146.
  दिक्काल is "direction and time", as in 4.42.
- **5.145:** Runs on from 5.144. लीलयैव is "merely in play"; in the fixed line of 6.45 the same words are "as if in
  play". जीवपर्यायवासना is taken as the latent impressions that go by the name of living being. परम् goes with "that
  very (truth)", as in the commentary (printed p. 319), which has the highest truth, that of the Lord; it could also
  be "then". यदादत्ते is read as यदा आदत्ते, "when it takes on"; यत् आदत्ते, "which takes on", is also possible.
- **5.146:** कलना is "supposition". The second sentence runs on into 5.147.
- **5.147:** तद्घनतां is "its becoming dense", the sense the commentary gives. भावनाम् is the object of भावयति in
  5.146, a verb and noun of one root: "dwells with a dwelling". रस is "essence" here and "taste" in 5.150.
- **5.148:** दृढाभ्यासवशात् is "by force of firm practice". अनिल and वात are both "air", the second element, as वायु
  is in the library's other lists of the elements.
- **5.149:** The first sentence ends the one begun in 5.148. The second describes the mind of 5.150 (the words are
  neuter, like मनस्). "Those three" are space, air and fire. तन्मात्र is "subtle element", as in Paingala 1.6.
- **5.150:** वेदन and संवित् are both "awareness"; जलसंवित्ततो is divided जलसंवित् ततः, and so is भूमिसंवित्ततो in
  5.151. चेतति is "is conscious of".
- **5.152:** The mind is still the subject. The commentary says that the body it sees is its own.
- **5.153:** पुर्यष्टक is "the city of eight", a name of the subtle body. The commentary counts its eight as the five
  elements, ignorance, desire and karma. षट्पद, "six-footed", is the bee.
- **5.154:** तस्मिन् is taken with the city of eight of 5.153, as in the commentary. बिल्व is the bael fruit, which
  grows and hardens as it ripens.
- **5.155:** संनिवेश is "an ordered shape". The shape is described in 5.156.
- **5.156:** Describes the shape named in 5.155.
- **5.157:** The second sentence runs on into 5.158; its masculine ending (संस्थितः) goes with Brahma there. सत्त्व
  stands here in a list of powers and is "courage"; elsewhere it is the quality sattva.
- **5.158:** The first sentence ends the one begun in 5.157. The second runs on into 5.159.
- **5.159:** The three times are past, present and future. Brahma's question runs on into 5.160.
- **5.160:** सद्योजातामलात्मदृक् describes Brahma: one whose stainless sight of the self was born at once. The
  commentary (printed p. 321) explains it as a sight always turned to the self within.
- **5.161:** The change from "saw" to "remembers" is in the Sanskrit. धर्म is "law" here, the order each creation had,
  and "duty" in 5.163.
- **5.162:** कल्पयामास is "fashioned"; the word is of the same root as "supposed" (कल्पित) in 5.164. A city of the
  gandharvas is a city seen in the clouds, as in Mandukya Karika 2.31.
- **5.163:** "Their" is the creatures of 5.162. अपवर्ग is "final release". The aims stand in the order of the
  Sanskrit.
- **5.164:** विरिञ्च is a name of Brahma. स्थिति is "continuance" here. कल्पित is "supposed", as कल्पना is
  "supposition".
- **5.165:** परमार्थेन is "in the highest reality". विप्रेन्द्र is "best of Brahmins"; विप्र and ब्रह्मन् as forms of
  address are both "Brahmin".
- **5.166:** मातृभावम् is taken from मातृ in the sense "the one who measures, the knower". Two of the editor's sources
  read मात्र and मात्रा, which can be divided मा अत्र भावं निवेशय, "do not set your feeling here", and that fits the
  first half well.
- **5.167:** कः क्रमः is literally "what course". For the city of the gandharvas see 5.162.
- **5.168:** The same verse as Yoga Vasistha 4.46.4, but for one ending, with the English it has there; only दुःख is
  "pain" and मोहमाया "the maya of delusion", by the terms of this text, where that line has "sorrow" and "the illusion
  of confusion". दार, "family", is literally "wife".
- **5.169:** भोग is "enjoyment".
- **5.170:** The second half says in the imperative what Yoga Vasistha 6.1.39.44 says, and carries the English it has
  there.
- **5.171:** The same verse as Yoga Vasistha 4.46.8, with the English it has there, fitted to the terms of this text.
- **5.172:** सत् and असत् are "the real" and "the unreal". बुद्ध्वा is "having awakened to".
- **5.173:** The same verse as Yoga Vasistha 4.46.16, but for one word, with the English it has there fitted to the
  terms of this text: इच्छा "wish", प्रज्ञा "knowing".
- **5.174:** भव is "worldly existence", as in 5.76. स्वदन्ते, "are sweet", is plural beside the singular श्रीः. The
  commentary takes it instead with हृदि, "in a heart restrained of itself", and supplies "does not arise".
- **5.175:** उदार is "rich" of a scent here, and "noble" in the sixth chapter.
- **5.176:** परे is taken with पण्डिताः, "the highest"; it could also mean "the others".
- **5.177:** सर्वमेव is "everything".
- **5.178:** सत्तासामान्य is "being in general", the being that all things share. चेत्य (चैत्य in 5.180 and the sixth
  chapter) is "object of consciousness", what consciousness is turned to.
- **5.179:** The print has जाळ्यायमेघवत् as one word, and the commentary explains it as a cloud that is a store of
  water (जाळ्य, "what is of water"). The 1925 print and one of the editor's sources have जाड्याय, "for dullness": the
  sprout would then thicken into dullness, like a cloud.
- **5.180:** The print has the plural verb भावयन्ति, which does not agree with the singular चितिः, and suggests in
  brackets the participle भावयन्ती, "dwelling on". The line can be construed only that way.
- **5.181:** संकल्पन is "the act of intending", beside संकल्प, "intention".
- **5.182:** स्थितौ, literally "in (its) continuance", is taken as "as lasting". अननुगच्छति is an odd form, a verb
  with a second negative; it is taken as अनुगच्छति, "follows after", with the one न. The commentary says only: if
  intention does arise through carelessness, be wakeful in rooting it out.
- **5.183:** The second sentence runs on into 5.184, which has the verb.
- **5.184:** "Them" is the intention and mind of 5.183. शून्य is "empty".
- **5.185:** क्रिया is "action": husking and scouring in the two examples.
- **5.186:** अलम् is "fully". उद्योगवान् भव is "exert yourself".
- **6.1:** आस्था is "reliance", the setting of one's heart on things, as in 5.85; so also in 6.34, 6.53 and 6.54. The
  commentary explains it as the thought: Let the fruit of this deed be mine, or let it not.
- **6.2:** The second half is also in Maha 4.16, with the same English. अमृत is "nectar" here, by the fixed wording.
- **6.3:** स्वात्मकर्तृतयैकया is "through one's own self being the one doer", the counterpart of 6.2; 6.5 then gives
  up both.
- **6.4:** सत्यपरा is "given over to truth". स्थिति is "state" here and in 6.73.
- **6.5:** The two ways of 6.2 and 6.3 are both given up here. "You are what you are" is as in 6.1.
- **6.6:** The first words are also in Muktika 2.2.71, with the English they have there. The second sentence runs on
  into 6.7, which has its verb. चिन्मनः is taken, with the commentary, as the mind that is a power of consciousness,
  and "in the form of supposition" as describing it.
- **6.7:** Runs on from 6.6. वासितृ is "the one who forms" latent impressions; the commentary says it is the
  reflection of consciousness. The verb "be" is supplied.
- **6.8:** सर्वा वासनपङ्क्तयः stands in the nominative where the sentence needs an object; the print suggests in
  brackets सर्वां वासनपङ्क्तिकाम्, "the whole row of latent impressions". The sense is the same. "With all distraction
  gone" is as in Muktika 2.2.18.
- **6.9:** The print clearly has चरतोऽज्ञस्य, "for one without knowledge". Without the elision mark it would be
  ज्ञस्य, "for the wise person", which suits the passage better: the editor's heading and the commentary speak of the
  liberated person's dealings. A cow's hoofprint, full of water, is a small thing to cross.
- **6.10:** इतः and ततः are "here" and "there".
- **6.11:** सत् is "being" in सच्चिन्मय.
- **6.12:** The opening says with समस्तम् what Chandogya 3.14.1 says with सर्वम्.
- **6.13:** ब्रह्मघन is "solid Brahman", as चिद्घन is "solid consciousness" in Adhyatma 2.61. कल्पित is "supposed", as
  in 5.164.
- **6.14:** ज्वर, "fever", is the heat of worry and wanting; so also in 6.15, 6.47, 6.66 and 6.67.
- **6.15:** The second sentence runs on into 6.16. पाश्चात्य is "last", as the commentary explains it. महामते is "you
  of great understanding".
- **6.16:** विद्याः is plural in the Sanskrit; the commentary glosses it as the one knowledge that has Brahman alone
  for its object, and "knowledge" covers both. Pearls were said to form inside bamboo. The genitive विरक्तमनसाम् is
  "of"; it could also be "by", which would make 6.17 to 6.20 the words of such people. The commentary takes 6.17 as
  words of Ribhu, the teacher.
- **6.17:** प्रत्यय is "cognition" here, the act of knowing in which seer and seen meet; in 2.10, 5.12 and 5.13 it is
  "notion". समुपास्महे is "we meditate on", here and in 6.18 and 6.19.
- **6.18:** दर्शनप्रथमाभासम् is "the first shining forth of seeing", the light that is there before anything is seen.
- **6.19:** प्रकाशनं प्रकाशानाम् is "the lighting of the lights", what makes the lights shine.
- **6.20:** The same verse as Yoga Vasistha 5.8.14, with the English it has there. The Sanskrit has no word for
  "like": it says that they want a jewel, having thrown away the Kaustubha in their hand. The Kaustubha is the gem
  Vishnu wears.
- **6.21:** उत्थितानुत्थितान् is "risen and not risen"; the commentary speaks of what has arisen and what is arising.
  It can also be divided उत्थितान् उत्थितान्, "each time they rise". हरि is Indra here, who cut the mountains with his
  thunderbolt.
- **6.22:** विभ्रम is "confusion", beside भ्रम, "error".
- **6.23:** शेषे is "in what remains" of life. The verse speaks as a man, and of men.
- **6.24:** सत् is "being" and असत्ता "non-being" here.
- **6.25:** यान्ति, "go", is "pass away".
- **6.27:** एनम् is "it", the mind, spoken of as a thief. निहन्मि and हतः are "strike down", as हन् is in 6.21; both
  can also mean "kill". The commentary has "root out".
- **6.28:** हेय and उपादेय (आदेय) are "to be rejected" and "to be grasped", to match "grasping and rejecting" in 6.30.
- **6.29:** The list runs on into 6.30. ज्ञता is "wisdom", the state of the wise person (ज्ञ) named there.
- **6.30:** The same verse as Yoga Vasistha 5.13.29, but for one word, with the English it has there. मनस्तुष्टि is
  "contentment of mind", where that verse has two things, मति and तुष्टि; अपवासनम् is given by this text's term,
  "latent impression", where that line has "craving".
- **6.31:** Runs on into 6.32. शबरी is a woman of the Shabara people of the forest; the commentary says she kills the
  creatures of land and water, and that thirst is this huntress and has taken up the net. आततम् stands twice,
  "stretched out" and "strung".
- **6.32:** शलाका is "lancet", here and in 6.40. तात is "dear son": Ribhu speaks to Nidagha.
- **6.34:** The print has the participle परित्यज्य, "having given up", and the sentence has no main verb; "stay so" is
  supplied. परित्यज, "give up", would be the easier form.
- **6.35:** सचित्त and अचित्त are "with thought" and "without thought".
- **6.36:** अचलाचलः is "unmoving as a mountain": अचल is both "unmoving" and "mountain". The sentence runs on into
  6.37.
- **6.37:** The first words end the sentence of 6.36. The second sentence runs on into 6.38.
- **6.38:** स्वदन is "tasting"; the commentary calls it the knowing that lights up both the tasted and the taster.
  मध्येमध्ये is "in the middle, time after time".
- **6.40:** "This" is the thirst of 6.39. भव्यभवान्तभूमि is "the good stage that is the end of worldly existence".
  भूतभीति is "fear of beings"; it could also be the fear that beings have.
- **6.41:** The first clause has only a genitive; it could also be read with जीवितम्, "I am the life of these things".
  This is the certainty that 6.42 tells one to give up.
- **6.42:** "This" points back to the thought of 6.41. The sentence runs on into 6.43.
- **6.43:** ध्येय, "to be meditated on", names the first of two kinds of giving up; the second, in 6.44 and 6.46, is
  नेय, "to be carried out".
- **6.44:** नेय is "to be carried out", the second kind, set against ध्येय, "to be meditated on" (6.43). The
  commentary takes it as what is to be brought about as the inner means to Brahman. It takes "the body" to stand for
  ignorance and its products.
- **6.45:** The same verse as Maha 2.45, with the same English. ध्येय names the first of the two kinds of giving up
  (6.43), as in 6.66. ध्येयसंत्यागी is by its form "one who gives up entirely", and is taken as one whose giving up is
  of that kind, the counterpart of 6.46. The commentary has: one who gives up everything that is to be meditated on as
  other than oneself.
- **6.46:** नेयत्यागम् could also describe the person, "whose giving up is the one to be carried out", as the
  commentary takes it. "The best of Brahmins" is said of the liberated person here, and is not a form of address.
- **6.47:** "These two" are the ones who practice the two kinds of giving up; 6.48 names them. अनारतौ usually means
  "unceasing"; it is taken here as "not caught up in (them)", as in 2.43, since the commentary explains it as free of
  joy and despair.
- **6.48:** The second sentence runs on into 6.49. वृत्ति is "movement". The second half, with the first half of 6.49,
  is nearly 2.46.
- **6.49:** The first sentence ends the one begun in 6.48; the second runs on into 6.50. The second half is also the
  first half of Yoga Vasistha 5.16.21 and stands in Maha 2.44, with the same English.
- **6.50:** The first sentence ends the one begun in 6.49; न goes with both verbs. परामर्श is "touch", as the verb of
  the same root in Yoga Vasistha 5.16.21.
- **6.51:** The second sentence runs on into 6.52. इत्यन्तम् is taken as "that goes as far as (saying)". The
  commentary says that wish, reliance and the like are other words for thirst.
- **6.52:** The second sentence runs on into 6.53.
- **6.53:** The first sentence ends the one begun in 6.52; the second runs on into 6.54. आस्था is "reliance", as in
  6.1. उदार is "noble".
- **6.54:** The four kinds follow in 6.55 to 6.58. The closing words of the first sentence are those of 4.11.
- **6.55:** बन्धायासविलोकनात् is read as one compound, बन्ध, आयास and विलोकन, as in the commentary. The certainties of
  6.56 to 6.58 are each said to be for liberation; one could suspect that बन्धाय, "for bondage", was meant here.
- **6.56:** The same thought, with the same words for the tip of a hair, stands in 5.90.
- **6.57:** अक्षय is "without wearing away", as क्षय is "wearing away".
- **6.58:** शून्य is "the void", as in 6.61. व्योम समम् is read as two words, as printed.
- **6.59:** "The three" are the certainties of 6.56 to 6.58, spoken of as the people who hold them.
- **6.60:** विषाद is "despair". मति is "understanding", and महामते "you of great understanding".
- **6.61:** The commentary says that these are the names given by different schools to what the knowers of Brahman
  call Brahman. प्रकृति is "primal nature", as in Niralamba 6, to keep it apart from स्वभाव, "nature". ईशान is "the
  Lord". विज्ञान is "understanding". नित्यम् could also be "always".
- **6.62:** समुद्भूतैः has no noun; "the forms" is supplied from the commentary.
- **6.63:** The last words are also in Yoga Vasistha 5.18.7, where संसार is "the world"; here it is "the round of
  birth and death", by the terms of this text. एकचिन्मय is "made of consciousness alone".
- **6.64:** The last words are those of Bhagavad Gita 12.17, with the English they have there.
- **6.65:** चोदित, "urged", is "when asked"; the commentary supplies the request: Tell me the means to my good. आशय is
  "what lies in the heart". The last words are those of 6.63.
- **6.66:** For "the giving up that is meditated on" see 6.43 and 6.45. लोके विहर is "move through the world", as in
  Yoga Vasistha 5.18.21; it recurs in 6.67 to 6.69.
- **6.68:** संरम्भ is "fervor". The commentary compares the figure on a temple gateway that seems to bear its weight.
- **6.70:** The print has सर्वाचार, "all conduct", and suggests in brackets पूर्वाचार, "the conduct of those before",
  which the commentary follows: "(of those before)" is from there. सर्वसमाचार in 6.67 is the same outward conduct. The
  sentence runs on into 6.71.
- **6.71:** The first half is close to Yoga Vasistha 5.18.21, whose English it follows, with आशा as "hope". "Move
  through the world" is supplied from 6.69. For कलना, "supposition", four of the editor's sources read गणना,
  "counting".
- **6.72:** The first half is the well-known saying; it belongs with the second half of 6.71. The second sentence runs
  on into 6.73. For its opening four of the editor's sources read भावाभावविनिर्मुक्तम्, "freed from existence and
  nonexistence".
- **6.73:** The words before "take refuge" describe the place. "This is the state of Brahman" is as in Bhagavad Gita
  2.72.
- **6.74:** "It" is the state of 6.73. The print has नैवम्, "not thus". वैराग्येण and शस्त्रेण are taken together, as
  in the commentary. The second sentence runs on into 6.75.
- **6.75:** यत्नोपविहरार्थम् is an odd form; it is taken as यत्न, उपविहर and अर्थ, and "there" is the state of
  Brahman, as in the commentary. The second half is close to Yoga Vasistha 5.21.15, which has मनो नाशावशानुगम्, "the
  mind, (when) not following the sway of hope"; the print here has मनोनाशवशानुगम्, and that is translated.
- **6.76:** "It" is the mind of 6.75. The first half is close to Yoga Vasistha 5.21.15, where autumn empties the lake.
  The commentary takes the half as telling how the mind perishes: with its movements it grows thin, and only that
  (Brahman) is left. आशया would then be "of hope": "it comes to be empty of hope". The second sentence runs on into
  6.77.
- **6.77:** The first sentence ends the one begun in 6.76. चैत्य is "object of consciousness", as in 5.178. The second
  sentence is Annapurna 2.18 but for its first compound.
- **6.78:** सिद्धान्त is "settled conclusion". इच्छया is "as you wish".
- **6.79:** आशाः is "the directions" here; the same word is "hope" elsewhere.
- **6.80:** निराभास is "without appearance", free of any mere semblance. The sentence runs on into 6.81.
- **6.81:** संवेद्य is "what one is aware of", संविन्मात्र "awareness alone". The commentary notes that the one self
  is spoken of in the feminine (6.79), the masculine (6.80) and the neuter (6.81).
- **6.82:** एषणा is "longing". स्वस्थ is "at ease in yourself", as in 6.66.
- **6.83:** The sentences on fire, air, the sacred fords, the histories and the syllable Om are also in Paingala 4.29,
  with the English they have there; the sun is सूर्य here and आदित्य there. सोम is Soma, the moon or the sacred drink.
  The commentary says that "not initiated" (अनुपनीत) means ignorance here, since one not initiated could not take up
  the study. पङ्क्ति is the row in which people sit down to eat together, which a pure person is held to purify. The
  histories, the Puranas and the Rudra hymns are taken as a list of three, as in Paingala 4.29. अमृतत्व is "the
  deathless". The last words name the text, महोपनिषत्.

Places marked as uncertain:

- 1.4: the sentence has no verb of arising; "(came forth)" is from the commentary. यज्ञस्तोम may be the praise or the
  whole mass of sacrifice; praise was chosen.
- 1.5: the lists are set side by side. With the five subtle and the five great elements the numbered fifteen make
  twenty-five; where the intellect and the elements belong is not said. How the commentary counts is in the note.
- 1.6: an absolutive (निवेश्य) without a main verb, and a last verb without a subject. "(sits apart)" and "(all
  things)" are from the commentary.
- 1.11: समुद्रेकं is taken as "rising wholly above" with the commentary; the variant समुद्रे कविं is "the seer in the
  ocean".
- 1.12: सीत्कराभिः has no sure meaning outside the commentary, which gives "cool drops of water".
- 2.5: the second half is terse; it was divided as the commentary divides it.
- 2.9: रातेर्दातुः, two genitives, and परिग्रह are both taken with the commentary; the other readings are in the note.
- 2.13: विषयचापलम् was taken as an adjective of thought, and धारा as streams (the bird turns away from them), where
  showers is also possible.
- 2.17: the print has स्वकया बुद्ध्वा, which cannot be construed without a noun; "(intellect)" was supplied.
- 2.29: the nominatives of the first line may describe Shuka, in Janaka's words, or Janaka; the first was chosen.
- 2.34: संजातम् (neuter) does not agree with संसारः (masculine); it was joined to it for the sense.
- 2.35: the text ("the world finds rest") was translated; the variant आप्नोमि ("I find rest") suits the question
  better.
- 2.43: अनारतः was taken as "not caught up in", close to the commentary; its usual sense is "without pause".
- 2.49: the pairs may be the objects of "with no regard for" (chosen) or of "does".
- 2.64: the double negative in न च नेतरः was taken as one.
- 2.66: the long compound was taken as "the endlessness of being of the mass of elements and things"; other divisions
  are possible.
- 3.5: भावाः, "things", is explained by the commentary as the eye and the other organs; the line keeps "things" in
  both places, as in 3.6.
- 3.15: the print has भारो विवेकिनः, "to one who has discernment"; the other three members suggest अविवेकिनः, "without
  discernment". Translated as printed, with the other reading in the note.
- 3.19: याता (feminine) fits no word; the bracket suggests यातः. The English "gone to dullness" serves both, with "I"
  from भुक्तोऽस्मि.
- 3.32 and 3.10: small oddities of form (तटित्सु, परिजर्झर) taken in the sense of तडित्सु and परिजर्जर.
- 3.40: विलोचने is taken as the dual object, "the two eyes"; रम्यं चेत् is taken as "whether (anything) is lovely".
- 3.45: मुग्धचेतसः is taken with the women (nominative plural); it could only with difficulty be taken as "of one
  bewildered in thought".
- 3.49: देशोऽप्यन्योपदेशकृत् is uncertain; उपदेश is taken as "pointing out, naming", and the line reads "Even a place
  comes to be told of as another".
- 4.9: the end, मुधैव तदोमितीदम्, is very short and could be divided otherwise, as "quite in vain: this is that, Om";
  taken with the commentary, which has Om as one of the words that serve only for awakening.
- 4.10: निष्पन्द is taken as "stirring", with the commentary's sense, here and in Annapurna 1.47; by itself it more
  often means "motionless".
- 4.15: विन्देते is active in form ("they find") and is taken as "are found", as the commentary seems to do.
- 4.24: तद्बाह्यम् is taken as one word, "outside that", with "(consciousness alone)" supplied from 4.23, after the
  commentary; as two words it is "know that to be outer".
- 4.27: यथापूर्वम् must also supply the "as" that answers तथा.
- 4.28: कायक्लेशवैधुर्य can be "the pain of mortifying the body" (chosen) or "freedom from bodily hardship".
- 4.41: निर्मन्धर is taken as निर्मन्दर, "without Mandara"; the form as printed has no known sense.
- 4.46: परा is taken as "other" with न carried over, after the commentary; it could be "highest".
- 4.47: तेन is taken as "for that reason", with the commentary; it could be "by that (self)".
- 4.52: तत् in संकल्पस्तन्न विद्यते has no clear place; "(in truth)" is from the commentary.
- 4.54: सत्तामुपागते is translated as printed, "has come to (nothing but) being", which the commentary explains;
  असत्ताम्, "non-being", as in 4.55, may be meant.
- 4.55: सर्गादौ is taken as "at the beginning of creation", with the commentary; it could be "creation and the rest",
  describing the seen.
- 4.67: देहक can be the body or the embodied one. Chosen: the body in the first half, a person in the second.
- 4.71: a string of accusatives with no verb. Chosen: they depend on विदित्वा in 4.70, with (One has known) supplied.
- 4.73: चेतनाचेतनात्मकम् is neuter with no noun; (All this is) is supplied. कल्पित is "fashioned" here and "a thing
  supposed" in 4.126.
- 4.87: which of restraint and lack of restraint leads to the round of birth and death, and which to peace, is not
  stated. The order of the Sanskrit is kept; the commentary seems to pair them in that order, while the plain sense
  pairs them crosswise.
- 4.95: अकल्पक stands with "wind", which belongs to the simile. Chosen: it is the inward wind that scatters the mind,
  as in the commentary.
- 4.99: चित्तत्व with one त् (the state of thought) or चित्तत्त्व as the commentary writes it (the truth of
  consciousness). The commentary is followed.
- 4.104: अराज्ञा (instrumental) does not fit कः समर्थः; अराजा is expected. Translated by the plain sense, which is the
  same.
- 4.111 and 4.112: one sentence whose subject, अविद्या, stands only at the head of 4.112; it is supplied in 4.111.
  यावदस्यास्तु is read as यावत्, अस्याः, तु.
- 4.113: "this" (feminine) may be knowledge (chosen, with the commentary), ignorance, or the wish to look on the self.
- 4.121: चिच्चैत्यम् is read as two words (consciousness; its object), against the commentary's one word. अम्लानम् is
  neuter and is rendered as "itself unfading".
- 4.122: इयम् has no noun; "(maya)" is from the commentary, and ignorance fits as well.
- 4.129: दुःस्वाभ्याम् as printed gives no sense; translated as दुःखाभ्याम्, "by pain".
- 4.131: खिलीकृतम् is "laid waste" by the dictionary; the commentary has "brought into manifoldness".
- 5.3: नाज्ञत्वसंभवाः can deny that these states are born of ignorance (chosen, with the commentary) or that they
  exist in such people.
- 5.7: प्रचकति is a rare form; taken as "shines forth" with the commentary and one variant.
- 5.9: अनेकाग्र्यम् is neuter beside a masculine subject; taken as what delusion becomes.
- 5.12: परात् is taken as the state after the seed, with the commentary; it may be "from the highest".
- 5.16: whether नोदेति denies the reflection (chosen, close to the commentary) or belongs inside the woken person's
  reflection.
- 5.17: अप्रफुल्लं बृहद्वचः can hardly be construed as printed; translated word for word, with (of waking) from the
  commentary.
- 5.25 and 5.33: पदार्थभावना, "the dwelling on things", goes against 5.32, which has not dwelling on things;
  पदार्थाभावना may be meant. The printed name is translated.
- 5.26: अन्तः स्थिता, "within", sits uneasily with 5.23, "beyond the seven stages". Translated as printed.
- 5.30: शुद्धे may go with the self that is sattva (chosen) or with thought.
- 5.32: पदर्थानाम् as printed is read as पदार्थानाम्.
- 5.44: भाव taken as "existence"; न भावाभावगोचरा (feminine) follows भावकलना, while the footnote's गोचरं would describe
  the place.
- 5.47: आत्मवेदन is "the self's own knowing" or "the knowing of the self"; the first is chosen.
- 5.52: शून्येन शून्यमपि has no noun of its own; taken as the empty world spread out by the empty mind, like blue by
  the sky.
- 5.59: पश्य has no stated object; the highest place is supplied from 5.60, though the words could describe the
  speaker.
- 5.61 to 5.66: one long string of genitives; divided so that "the mind is somewhat ripened" (5.62) closes the first
  part and "the nature becomes clear" (5.66) the second.
- 5.73: क्लिष्टत्वात् taken as the hardship of the mind that was held in check, because of the king in 5.74; it could
  be the trouble in enjoyment.
- 5.80: उत्तमविन्यास, "setting out in the best way", is a thin reason for calling the mind a friend; translated as it
  stands.
- 5.82: सुदुष्टः, "much spoiled", does not fit a list of praises; the commentary has the same word and explains it, so
  it stands. The page image (leaf n340, printed p. 307) was looked at and prints सुदुष्टः clearly, against the ृ of
  सुदृढः beside it.
- 5.86: प्रसिद्धा taken as "well established" against "cut off"; the commoner sense is "well known".
- 5.90: या संविदः is short of a noun; taken as the ego "of awareness", with "(a form)" supplied.
- 5.94: शिष्ट taken as "that remains", the first two egos; it could be "well taught". भावात् taken as "from within".
- 5.101: सकला taken as "with parts", as the print's ऽ divides it, against निष्कल; undivided it would be "the whole
  stainless round".
- 5.105: सः and तेन do not settle whether the speaker or the listener falls into the nets of hell; the line has the
  listener, with the commentary, and the note gives the other.
- 5.112: भावनया इद्धया has no clear verb; taken with "perishes".
- 5.114: by what the place is not reached is not said; ignorance is supplied from 5.113.
- 5.121 to 5.122: संप्रकर्षति with the genitive यस्याः, and the adverb परिमितेन, are both loose; taken as "has no pull
  on" and "in a limited way".
- 5.126: which accusative is the predicate, the body or the senses, is open.
- 5.136: ब्रह्मणा can be "by Brahman" or "by Brahma"; Brahman is chosen because Brahma is one of the beings in 5.139.
- 5.145: परम् is taken as "highest", going with तदेव, with the commentary; it could be "then".
- 5.166: मातृभावम् is translated as printed, "being the one who knows". The variant readings मात्र, मात्रा point to मा
  अत्र भावं निवेशय, "do not set your feeling here", which suits the first half better.
- 5.174: स्वदन्ते is taken as the verb, though plural beside श्रीः; the commentary reads it as describing the heart.
- 5.176: परे is taken with पण्डिताः, "the highest of the wise"; "the others" is possible.
- 5.179: जाळ्यायमेघवत् is translated as one word, "like a cloud laden with water", on the commentary's explanation;
  the reading जाड्याय, "for dullness", is in the note.
- 5.180: भावयन्ति cannot be construed with the singular चितिः; the line follows the print's bracketed भावयन्ती, and
  the note says so.
- 5.182: न भूयोऽननुगच्छति has a double negative on a finite verb; translated "does not follow after it again". The
  commentary does not explain the form.
- 6.6: चिन्मनःकलनाऽऽकारम् is printed as one compound; the line follows the commentary, which takes चिन्मनः by itself.
- 6.8: the nominative सर्वा वासनपङ्क्तयः stands where an object is needed; translated as the object, with the print's
  bracketed form in the note.
- 6.9: चरतोऽज्ञस्य is translated as printed, "for one without knowledge"; ज्ञस्य, "for the wise person", suits the
  passage better. Checked on the page image: the elision mark is clear.
- 6.16: the genitive विरक्तमनसाम् is "of"; "by" is possible, and would make 6.17 to 6.20 their words.
- 6.21: उत्थितानुत्थितान् is "risen and not (yet) risen"; "each time they rise" is possible.
- 6.34: the sentence has only the participle परित्यज्य and no main verb; "stay so" is supplied.
- 6.41: the first clause has only a genitive; "I (belong to) these things" is chosen over "I am the life of these
  things".
- 6.47: अनारतौ usually means "unceasing"; "not caught up in them" follows the commentary's gloss.
- 6.55: बन्धायासविलोकनात् is read as one compound, as in the commentary; बन्धाय, "for bondage", may once have stood
  here.
- 6.74: नैवम् is translated "not thus"; the line reads a little stiffly for that reason.
- 6.75: यत्नोपविहरार्थम् is an odd form, explained from the commentary; मनोनाशवशानुगम् is translated as printed,
  against the different sense of Yoga Vasistha 5.21.15.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Maha is a teaching on the
   self and liberation, and it rests on the Upanishads' own belief about rebirth and worlds after death; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the adhyaya file, copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the
   row gives, unless the row says otherwise.
2. Format: `Maha 6.72: "उदारचरितानां तु वसुधैव कुटुम्बकम्" (for those of noble conduct the earth itself is family).`
3. Hard lines apply: a line supports the point and never labels a person. Much of this text is in the
   do-not-use list below, among it Nidagha's lament on the body, old age and women (3.27 to 3.48), the passages
   that call other schools error (4.74) or scorn another god (6.20), and the many lines on cutting or slaying
   the mind (4.91, 4.93, 4.94, 6.27, 6.33), which are never about harming oneself or another. The verses on women
   in 3.39 to 3.48 and 6.23 speak in the terms of their age and are never guidance about any woman.
4. Never hand a passage on death, grief or liberation without the body to someone who is grieving, ill or in
   crisis as if their pain did not matter, and never use "I am Brahman" (2.11, 4.72) or "I alone am
   everything" (6.60) to rank one person's knowing or worship over another's.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The best giving up is the giving up of latent impressions without remainder | **2.39** | अशेषेण परित्यागो वासनाया य उत्तमः । मोक्ष इत्युच्यते सद्भिः स एव विमलक्रमः | The best giving up, the giving up of latent impressions without remainder, is called liberation by the good. That alone is the stainless way. Quote the whole verse. Janaka says it to Shuka, and it is never a reason to drop a duty to others. |
| They shine through friendliness and the other good qualities, even and gentle | **4.19** | आकृत्यैव विराजन्ते मैत्र्यादिगुणवृत्तिभिः । समाः समरसाः सौम्याः सततं साधुवृत्तयः | They shine by their very form, through the movements of friendliness and the other good qualities: even, of one taste, gentle, always good in their ways. Quote the whole verse. |
| Like the ocean they keep their bounds, and their hearts are clear | **4.20** | अब्धिवद्धृतमर्यादा भवन्ति विशदाशयाः | Like the ocean they keep their bounds, and their hearts are clear. The great, like the sun, never leave their set course. Quote the first line only; the second says that the great, like the sun, never leave their set course. |
| As the moment, the scripture, the place and ease allow, inquire until there is rest in the self | **4.39** | यथाक्षणं यथाशास्त्रं यथादेशं यथासुखम् । यथासंभवसत्सङ्गमिमं मोक्षपथक्रमम् । तावद्विचारयेत् प्राज्ञो यावद्विश्रान्तमात्मनि | As the moment, the scripture, the place and ease allow, with the company of the good as far as it can be had, the wise person should inquire into this course of the path to liberation until there is rest in the self. Quote the whole verse. |
| Thought alone is the round of birth and death; freed of afflictions, it is called the end of worldly existence | **4.66** | चित्तमेव हि संसारो रागादिक्लेशदूषितम् । तदेव तैर्विनिर्मुक्तं भवान्त इति कथ्यते | For thought alone is the round of birth and death, spoiled by passion and the other afflictions. That same (thought), freed of them, is called the end of worldly existence. Quote the whole verse. Never quote it to someone ill or suffering as if their suffering were only their thinking. |
| Steadiness, friendliness, contentment, gentleness and kind speech stay with the wise | **6.30** | धृतिर्मैत्री मनस्तुष्टिर्मृदुता मृदुभाषता । हेयोपादेयनिर्मुक्ते ज्ञे तिष्ठन्त्यपवासनम् | steadiness, friendliness, contentment of mind, gentleness and kind speech stay with the wise person who is free of grasping and rejecting and of latent impression. Quote the whole verse. |
| For those of noble conduct the earth itself is family | **6.72** | उदारचरितानां तु वसुधैव कुटुम्बकम् | But for those of noble conduct the earth itself is family. Freed from dwelling on worldly existence, without old age and death, Quote the first line only; the second speaks of one freed from dwelling on worldly existence, without old age and death, and that stays out of the quote. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Alone, he would find no delight | **1.3** | स एकाकी न रमेत | Alone, he would find no delight. Quote the whole short passage, for oneself; it is said of Narayana, alone at first in 1.2. |
| How did this great show arise, and how is it stilled? | **2.15** | संसाराडम्बरमिदं कथमभ्युत्थितं मुने । कथं च प्रशमं याति कियत् कस्य कदा वद | Sage, how did this great show of the round of birth and death arise? And how is it stilled? How large is it, whose is it, and when (does it end)? Tell me. Quote the whole verse, for oneself; Shuka asks it of his father Vyasa. |
| Restlessness is the mind's property, as heat is fire's property | **4.98** | चञ्चलत्वं मनोधर्मो वह्नेर्धर्मो यथोष्णता | For nowhere is a mind seen without restlessness. Restlessness is the mind's property, as heat is fire's property. Quote the second line only, for oneself; the first says that nowhere is a mind seen without restlessness. Never quote it to someone with anxiety as a reproach. |
| Only the mind is able to hold the mind firmly in check | **4.104** | मन एव समर्थं हि मनसो दृढनिग्रहे | For only the mind is able to hold the mind firmly in check. Who that is not a king would be able for the work of holding a king in check? Quote the first line only, for oneself; the second asks who that is not a king would be able for the work of holding a king in check. Never quote it to press anyone to master distressing thoughts by force. |
| At work with neither wish nor unwillingness, knowing stays unstained, like a lotus leaf | **5.173** | यस्य नेच्छा तथाऽनिच्छा ज्ञस्य कर्मणि तिष्ठतः । न तस्य लिप्यते प्रज्ञा पद्मपत्रमिवाम्बुभिः | The wise person who stays at work with neither wish nor unwillingness keeps a knowing that nothing stains, as water leaves a lotus leaf untouched. Quote the whole verse, for oneself. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage. No lead was dropped. Three leads were reworded to what their
passage says: 2.11 no longer adds "after long inquiry", which that verse does not say; 3.7 now names houses
with wives who have borne children, as the verse does; and 4.41 no longer adds "rest in the fourth", which
that verse does not say.

| Passages | Why |
|---|---|
| 1.12 | Never quote as an account of the real heart: the lotus and the flame are an old picture for meditation. That picture is not true of the real heart. Never guidance |
| 1.13 | Never quote as an account of the real heart: the lotus and the flame are an old picture for meditation. That picture is not true of the real heart. Never guidance |
| 2.11 | Never quote to someone in mania or psychosis, or who believes they are God: "I am Brahman alone" is Shuka's settled certainty, beyond the reach of words. Never guidance |
| 2.17 | Never quote to a young person at odds with a parent or a teacher: it could be used to excuse contempt for them. Never guidance |
| 2.22 | Never quote to excuse a teacher, a parent or an employer who humbles or ignores someone to test them: the disregard here is one king's trial of one sage. Never guidance |
| 2.25 | Never quote to a woman, or to anyone who has been treated as an object, as a picture of what women are: women are listed here with foods and enjoyments as part of a king's test. Never guidance |
| 2.38 | Never quote to someone to whom the world already feels unreal: it says that the seen is not. Never guidance |
| 2.40 | Never quote to someone who is expecting a child, has just had one or has lost one: it calls birth a harm, and means only being born again. Never guidance |
| 2.42 | Never quote to someone whom depression has left without pleasure in anything: it speaks of freedom, and their loss of pleasure is an illness that needs care. Never guidance |
| 2.43 | Never quote to someone in fresh grief or pain: it would sound like a reproach for feeling it. Never guidance |
| 2.46 | Never quote to someone living with depression, numbness or exhaustion, or to the family of someone who has lost awareness: "as if in deep sleep" is an image of a liberated person's evenness. Never guidance |
| 2.47 | Never quote to someone hurt by the coldness of a parent, a partner or a child: "fondness gone" would seem to praise it. Never guidance |
| 2.49 | Never quote to someone looking for an excuse to do harm, or to someone who has been wronged: it could be used to say that right and wrong do not matter. Never guidance |
| 2.51 | Never quote to someone hurt by the coldness of a parent, a partner or a child: "fondness is gone" would seem to praise it. Never guidance |
| 2.52 | Never quote to someone looking for an excuse to do harm: the giving up of right and wrong is within, and only in one who is liberated. Never guidance |
| 2.54 | Never quote to someone who goes hungry, is given bad food or suffers from an eating disorder: it would make light of what they bear. Never guidance |
| 2.55 | Never quote to someone who is old and failing, dying, bereaved, poor or struck by misfortune: it calls these pleasing, and only for one who is liberated. Never guidance |
| 2.56 | Never quote to someone bereaved or thinking of ending their life, or to someone looking for an excuse to do harm: it speaks of giving up death and birth, right and wrong, in thought alone. Never guidance |
| 2.57 | Never quote to someone in grief: it would sound like a reproach for grieving. Never guidance |
| 2.59 | Never quote to someone bereaved or to new parents: it asks for the same mind at a birth and at a death. Never guidance |
| 2.63 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of leaving the body as entry into liberation, and only for one already liberated while living. Never guidance |
| 2.64 | Never quote to someone who feels that they do not exist, or who is dying, bereaved or thinking of ending their life: "not I, and not another" is said of one liberated without the body. Never guidance |
| 2.70 | Never quote to someone held captive, abused or ill: "By force of one's own intention one is bound" would put the blame on them. Never guidance |
| 2.71 | Never quote to someone whom depression has left without delight in anything: it praises the lack of delight in all that is seen, and theirs may be an illness that needs care. Never guidance |
| 2.76 | Never quote to someone thinking of ending their life, or to someone bereaved: the lamp that goes out without oil is an image of a sage's stilling, and could be heard as praise of dying. No one stays in samadhi for thousands of years; that claim is not true. Never guidance |
| 2.77 | Never quote to someone thinking of ending their life, or to someone bereaved: the drop lost in the ocean is an image of a sage's oneness, and could be heard as praise of dying. Never guidance |
| 3.4 | Never quote to anyone who is bereaved, dying, or expecting or mourning a child: it says that all are born only to die. Never guidance |
| 3.6 | Never quote to anyone who is depressed: the loss of delight in everything is told here as the start of a search, and it may be an illness that needs care. Never guidance |
| 3.7 | Never quote to a mother, a new parent, a wife, or anyone hoping for a child: it likens houses with wives who have borne children to houses of fierce misfortunes. Never guidance |
| 3.9 | Never quote to anyone who is dying or seriously ill, or to someone newly bereaved: it says that life leaves without warning. Never guidance |
| 3.10 | Never quote to someone tired of life or thinking of ending it: it calls the span of life a cause of weariness. Never guidance |
| 3.11 | Never quote to anyone who is seriously ill or newly bereaved: it says that no trust can be placed in living on. Never guidance |
| 3.12 | Never quote to anyone who feels their life is worthless, or about someone ill or disabled: it gives the name of life only to a life that reaches the goal. Never guidance |
| 3.13 | Never quote to or about anyone with dementia, a brain injury or an intellectual disability, or to their family: it measures life by the power to reflect. Never guidance |
| 3.14 | Never quote to an old person, or to anyone as a verdict on their life: it calls everyone who is not freed from rebirth an old donkey. Never guidance |
| 3.15 | Never quote to anyone in despair or in constant pain: it calls the mind and the body a burden. Never guidance |
| 3.16 | Never quote to anyone suffering from anxiety or depression: it lays every torment of the mind to ego, and it could be heard as blame. Never guidance |
| 3.19 | Never quote to or about a wife or any woman: thirst is called a wife only as an image, and it is an insulting one. Never guidance |
| 3.21 | Never quote to anyone living with a mental illness: the cure meant here is a spiritual practice, and it takes the place of no treatment. Never guidance |
| 3.26 | Never quote to anyone who is ill or has an anxiety disorder: the sickness and the mantra are figures of speech, and it cures no illness. Never guidance |
| 3.27 | Never quote to anyone who is ashamed of their body, or who is ill, disabled or struggling with eating: it calls the body low and pitiable. Never guidance |
| 3.28 | Never quote to anyone who is ill, who neglects or harms their body, or who has thoughts of suicide: it says it does not matter what becomes of the body. Never guidance |
| 3.29 | Never quote to anyone who is ashamed of or hates their body, or who has thoughts of suicide: it says the body is not dear. Never guidance |
| 3.30 | Never quote to anyone who is ashamed of their looks or hates their body: it describes the face as frightful. Never guidance |
| 3.31 | Never quote to anyone who is ill, disfigured, grieving a death or ashamed of their body: it denies the body all loveliness. Never guidance |
| 3.32 | Never quote to anyone who is seriously ill or newly bereaved: it says that the body cannot be trusted to last. Never guidance |
| 3.33 | Never quote to a child, or to anyone who was beaten or abused in childhood: it speaks of fear of parents and teachers as simply how childhood is. Never guidance |
| 3.34 | Never quote to anyone who has suffered sexual violence, and never as an excuse for it: it speaks of being overpowered by force, and it says that lust leaves one helpless. Never guidance |
| 3.35 | Never quote to an old person, or to anyone with a tremor, dementia or a mental illness, or to their family: it describes them being laughed at at home. Never guidance |
| 3.36 | Never quote to an old person: it describes old age as wretched and full of fault. Never guidance |
| 3.37 | Never quote to anyone who is newly bereaved, or at a happy event: it says that time destroys every happiness. Never guidance |
| 3.38 | Never quote to anyone who is newly bereaved: it pictures death as a greed that swallows everything. Never guidance |
| 3.39 | Never quote to or about any woman or girl, or to anyone ashamed of their body: it speaks of a woman as a puppet of flesh with nothing beautiful in her. Never guidance |
| 3.40 | Never quote to or about any woman or girl, or to anyone with an eye injury or ashamed of their looks: it takes a face apart to deny its beauty. Never guidance |
| 3.41 | Never quote to or about any woman or girl: it runs on into 3.42, which speaks of a woman's dead body. Never guidance |
| 3.42 | Never quote to or about any woman or girl, or to anyone bereaved or with an illness of the breast: it describes a woman's corpse eaten by dogs. Never guidance |
| 3.43 | Never quote to or about any woman or girl, least of all to one who has been harmed by a man: it lays a man's ruin on women. Never guidance |
| 3.44 | Never quote to or about any woman or girl: it calls women fuel for the fires of hell. Never guidance |
| 3.45 | Never quote to or about any woman or girl: it calls women nets set to trap men. The word for the hunter, किरात, is also the name of a forest people, so never use it to slight them. Never guidance |
| 3.46 | Never quote to or about any woman or girl: it calls a woman bait on a hook. Never guidance |
| 3.47 | Never quote to or about any woman or girl, or in a quarrel or a separation: it calls a woman a casket of faults and a chain. Never guidance |
| 3.48 | Never quote to a married person, to a wife whose husband has left or may leave, or to any woman: it praises giving up a wife as the way to happiness. Never guidance |
| 3.50 | Never quote to anyone who is newly bereaved: it says that everything, however lasting it seems, perishes. Never guidance |
| 3.51 | Never quote to a devotee of Vishnu, Shiva or Brahma as a slight on their god: it is a seeker's lament that every form passes. Never guidance |
| 3.52 | Never quote to a devotee as a slight on their god, or to anyone newly bereaved: it says that gods and creatures alike run to destruction. Never guidance |
| 3.53 | Never quote to anyone who has lost a child or is newly bereaved: it speaks of birth and death as a moment. Never guidance |
| 3.54 | Never quote to anyone with thoughts of suicide or self-harm, or to their family: it makes light of poison. Never guidance |
| 3.55 | Never quote to anyone with thoughts of suicide or self-harm, or to their family: it speaks of poison as the smaller harm because it takes only one life. Never guidance |
| 3.57 | Never quote to someone who has withdrawn from speech or company in depression: it pictures sitting silent and still as a painted figure. Never guidance |
| 4.8 | Never quote to anyone who is deaf, blind or unable to speak: it uses them as an image of withdrawal from the world. Never guidance |
| 4.18 | Never quote to anyone in grief or depression as a reproach: it praises those who do not droop in misfortune. Never guidance |
| 4.22 | Never quote to shut anyone out because of birth, caste or people: अनार्य here means ignoble conduct. Never quote it to anyone frightened of dying. Never guidance |
| 4.23 | Never quote to anyone who is ashamed of or hates their body: it says the body is not beautiful. Never guidance |
| 4.25 | Never quote to someone in mania or psychosis, or who believes they are God: "I am Brahman" is the knowledge of a sage reached by teacher, scripture and experience. Never guidance |
| 4.25.1 | Never quote to anyone with thoughts of suicide or self-harm, to anyone who has suffered torture, burns or violence, to anyone in pain, or to anyone who is deaf or unable to speak: it speaks of wounds, burning and beheading as things to be borne like pleasures. It is a picture of dispassion, and no one is told to do these things. Never guidance |
| 4.27 | Never quote to anyone who feels that the world or they themselves are not real: it could deepen the distress of that state. Never guidance |
| 4.28 | Never quote to anyone who is lonely or in need of help as a reason to do without friends and family: it speaks only of reaching the highest place. Never guidance |
| 4.29 | Never quote to anyone in grief or depression as a reproach: it could be heard as saying that thoughts at peace would not suffer. Never guidance |
| 4.30 | Never quote to anyone whose mother harmed or left them: it takes trust in a mother for granted. Never guidance |
| 4.32 | Never quote to anyone in grief or depression as a reproach: it could be heard as saying that one should feel nothing. Never guidance |
| 4.33 | Never quote to anyone who is newly bereaved, or to a soldier or anyone shaken by war: it could be heard as saying that one should stay unmoved by death and battle. Never guidance |
| 4.38 | Never quote to a woman to tell her to stay at home or to be content with her lot: the wife in the inner rooms is only an image for the intellect. Never guidance |
| 4.41 | Never quote to anyone as a reason to neglect duties or to excuse a wrong done: it speaks only of a person who stays just as they are, like the ocean without Mandara. Never guidance |
| 4.44 | Never quote to anyone frightened by thoughts of the end of the world, or newly bereaved: it says that all that is seen perishes. Never guidance |
| 4.65 | Never quote to someone who feels that the world is unreal: it says that the world is made of error. Never guidance |
| 4.67 | Never quote to someone who is ill, in pain or disabled, or who has an eating disorder: it says that the body is a body because the mind dwells on it. Never guidance |
| 4.72 | Never quote to someone in mania or psychosis, or who believes they are God: it opens with "I am Brahman". Never guidance |
| 4.74 | Never quote to a follower of ritual, yoga, Samkhya or another school as a verdict on their path, because it calls all of them error. Never guidance |
| 4.76 | Never quote to someone in mania or psychosis, or who believes they are God: it says that the one who understands is Shiva, Hari and Brahma. Never guidance |
| 4.77 | Never quote to someone being pressed to submit to a teacher or guru, because it can be turned into a claim that nothing is possible without that teacher's favor. Never guidance |
| 4.78 | Never quote as a reason to drop one's duties, or to someone trying to force the raising of "the power": it describes a yogi in whom this has already come about. Never guidance |
| 4.79 | Never quote to someone living with anxiety: it could be heard as saying that their fear is their own fault. Never guidance |
| 4.80 | Never quote to a person who is blind or losing their sight, because it uses blindness as its picture of ignorance. Never guidance |
| 4.81 | Never quote to someone who is dying, gravely ill or bereaved as a promise that death will not come: "deathless" is said of one who knows Brahman. Never guidance |
| 4.82 | Never quote to someone who has harmed another, or to the person harmed: "one's deeds wear away" would sound like release from answering for it. Never guidance |
| 4.85 | Never quote to someone in mania or psychosis, or who believes they are God: it says that the knower of Brahman is Shiva himself. Never guidance |
| 4.88 | Never quote to someone living with a mental illness, or in place of medical care, because it speaks of a disease of the mind and offers giving things up as the cure. Never guidance |
| 4.89 | Never quote to someone struggling with addiction, loss or low self-worth, because it heaps shame on a person who finds giving up hard. Never guidance |
| 4.91 | Never quote to someone who may harm themselves or who lives with a mental illness: it speaks of cutting the mind. Never guidance |
| 4.93 | Never quote to someone who is thinking of harming themselves or is in mental distress, because it tells the hearer to slay the mind. Never guidance |
| 4.94 | Never quote to someone who may harm themselves or who lives with a mental illness: it speaks of cutting the mind. Never guidance |
| 4.96 | Never quote to someone who has lived through a storm, a flood or a fire, or who lives with dementia: it says that for one "without mind" there is no harm in them. Never guidance |
| 4.106 | Never quote to someone who needs help, with an illness, an addiction or thoughts of suicide: "It is not brought across by anyone else" could be heard as saying that no one can help them. Never guidance |
| 4.108 | Never quote to someone thinking of ending their life: "having given up existence" is said of latent impressions, never of living. Never guidance |
| 4.109 | Never quote to someone living with a mental illness or dementia, to their family, or to someone thinking of ending their life: "the perishing of the mind" is the letting go of reliance. Never guidance |
| 4.110 | Never quote to or about someone with dementia, a brain injury or an intellectual disability: it speaks of "those whose knowing is lost". Never guidance |
| 4.118 | Never quote to someone who is grieving or dying, or who has lost a child, because it says that nothing is born and nothing dies. Never guidance |
| 4.123 | Never quote to someone who is ill, in pain or disabled, or who has an eating disorder, because it can sound as if their suffering were only a way of thinking. Never guidance |
| 4.124 | Never quote to someone who is ill or in pain, or who feels cut off from their own body, because it denies the pain and the body. Never guidance |
| 4.125 | Never quote to someone who is ill, dying or in distress about their body, because it sets the body aside as not oneself. Never guidance |
| 4.127 | Never quote to a parent who has lost a child or fears for one, because it calls the words my son a conjurer's show. Never guidance |
| 4.128 | Never quote to someone who is weeping or grieving, because it rebukes the tears as ignorance. Never guidance |
| 4.129 | Never quote to someone who is ill, disabled, ashamed of their body or living with an eating disorder, because it calls the body dull and unclean. Never guidance |
| 5.3 | Never quote to excuse the anger or desire of a teacher or holy person, or to someone harmed by one: it speaks of those who never move from their own nature, and gives no one leave to do harm. Never guidance |
| 5.6 | Never quote to someone who cannot sleep, or to the family of someone unconscious: the state meant is one without dullness (5.7). Never guidance |
| 5.35 | Never quote to someone who is thinking of ending their life, because it speaks of a liberation without the body as something higher. Never guidance |
| 5.37 | Never quote to someone in fresh grief or pain: it describes those liberated while living, and would sound like a reproach. Never guidance |
| 5.39 | Never quote to anyone because of their birth, caste, community or country, because it names people called mlecchas together with animals. Never quote to or about someone with an intellectual disability, or to their family: it keeps the stages for those who have intellect. Never guidance |
| 5.40 | Never quote to someone who is dying or thinking of ending their life, because it treats having a body or none as the same. Never guidance |
| 5.44 | Never quote to someone who feels unreal or cut off from themselves or from others: it speaks of a place reached through stages of practice. Never guidance |
| 5.50 | Never quote to someone who cannot sleep, or to the family of someone unconscious: the state meant is one without dullness. Never guidance |
| 5.51 | Never quote to someone living with depression, numbness or dementia, or to their family: the state without mind is a wakeful stillness, and the verse itself shuts out dullness. Never guidance |
| 5.52 | Never quote to someone who feels that the world is unreal, or that life is empty: "empty" is said of what the mind adds, and the next verse turns to what shines when it is gone. Never guidance |
| 5.53 | Never quote to someone living with dementia, or to their family: what melts away is intention and delusion, and what is left shines. Never guidance |
| 5.54 | Never quote to someone who feels that the world or their own life is unreal, or who sees or hears what others do not. Never guidance |
| 5.58 | Never quote to someone who feels that the world is unreal: "has not arisen" is said of the world as a thing apart from Brahman. Never guidance |
| 5.60 | Never quote to someone living with depression, dementia or another illness of the mind, or to their family: the state of no thought is a clearness reached by inquiry, never a loss. Never guidance |
| 5.61 | Never quote to someone living with dementia or another illness of the mind, or to their family: "without mind" names a peace reached by inquiry. Never guidance |
| 5.64 | Never quote to someone who has lost the taste for life, for food or for company: the loss of savor here is a ripe freedom, never low spirits. Never guidance |
| 5.69 | Never quote to someone in mania or psychosis, who believes they are God, or who feels that they do not exist: it is the insight of one long practiced in inquiry. Never guidance |
| 5.71 | Never quote to someone who has been robbed, cheated or abused, or who is being pressed to stay close to a person who harms them: the thief is only a comparison for enjoyment. Never guidance |
| 5.74 | Never quote to someone who has been held captive or in prison, or who goes hungry: the king is only a comparison for the mind. Never guidance |
| 5.75 | Never quote to someone who hurts themselves, has an eating disorder or is tormented by their own thoughts: it is a picture of effort, never an instruction to strain or punish the body. Never guidance |
| 5.76 | Never quote to someone who lives in fear of hell, or who is struggling with an addiction or with shame about the body: the hell and the elephants are pictures of a mind that is not mastered. Never guidance |
| 5.78 | Never quote to someone frightened of spirits, or living with hallucinations or intrusive thoughts: the vetalas are only a comparison. Never guidance |
| 5.80 | Never quote to a woman, or about one, as a picture of her role: the fond woman, the father and the friend are comparisons for the mind. Never guidance |
| 5.81 | Never quote to someone thinking of ending their life, or to someone who has lost a parent: what gives itself up is the mind at the end of its work, never a person. Never guidance |
| 5.83 | Never quote to someone who feels dirty or spoiled, who washes compulsively, or who has been called impure for their birth: the mud is on the mind, and the verse says it washes off. Never guidance |
| 5.84 | Never quote to someone who hurts themselves or is at war with their body: what is cut down is the pull of the senses, never the body. Never guidance |
| 5.85 | Never quote to someone who is grieving or caring for another person, or as a reason to stop caring for people: the reliance meant is the grasping at things. Never guidance |
| 5.88 | Never quote to someone who has failed or fallen ill in spite of real effort: it encourages a seeker and does not say that those who fail did not try. Never guidance |
| 5.89 | Never quote to someone in mania or psychosis, or who believes they are God: it is one of the two egos that 5.95 accepts on the way and 5.96 then gives up. Never guidance |
| 5.90 | Never quote to someone who feels cut off from the world or from other people: "apart from everything" is said of the self that is free of the body. Never guidance |
| 5.92 | Never quote to someone ashamed of their body, disabled or ill: what is called worthless is the view that one is only the body, never the body or the person. Never guidance |
| 5.93 | Never quote to someone who feels worthless, or about a person's rank or fall in life: what is called evil is the view of 5.92, never a person. Never guidance |
| 5.97 | Never quote to someone thinking of ending their life, or living with depression, dementia or another illness of the mind, or to their family: the perishing of the mind is a stillness reached by practice, never an ending of oneself. Never guidance |
| 5.105 | Never quote to someone who fears hell, who has been taught such a saying, or who has taught or repeated it in good faith: it is a warning to teachers to wait until a student is ready. Never use it to brand a person, for their birth, gender or schooling, as unfit to be taught. Never guidance |
| 5.108 | Never quote to someone who feels that the world is unreal, or to brush aside a real loss or injury: it speaks from the side of the highest reality. Never guidance |
| 5.110 | Never quote to someone who has been attacked or is angry, as a reason to answer violence with violence: the weapon is a comparison for a teaching that removes ignorance. Never guidance |
| 5.111 | Never quote to someone thinking of ending their life, of taking poison or of revenge, and never as advice about poison: these are comparisons for ignorance removed by teaching. Never guidance |
| 5.115 | Never quote to someone who may harm themselves or another person: "How do I kill this?" is said of ignorance alone. Never guidance |
| 5.116 | Never quote to someone who is ill, or to their family, as if their illness came from ignorance or could be thought away: the sickness here is ignorance itself. Never guidance |
| 5.117 | Never quote to someone who is pregnant, has just given birth or has lost a child: the pains of birth are those of being born again and again. Never guidance |
| 5.127 | Never quote to someone in despair, or about a person's caste, rank or fall in life: the lowness is that of consciousness bound to a body, and it is said of every living being. Never guidance |
| 5.128 | Never quote to someone who is abused, held captive or struggling with an addiction, as if they had chosen it: "by its own wish" is said of thought, never of a person's suffering. Never guidance |
| 5.133 | Never quote to someone who needs hope, in illness, danger or grief: the hope meant is the craving for things. Never guidance |
| 5.134 | Never quote to someone living with anxiety, or to someone in grief, as a reproach: it describes any mind that needs lifting, and the next words lift it. Never guidance |
| 5.139 | Never quote to anyone, or about anyone, to suggest that birth or caste ranks people: the list sets gods, people, plants and mountains side by side as states of consciousness. Never guidance |
| 5.140 | Never quote to someone who is grieving, as a guess at what a dead person has become. Never guidance |
| 5.143 | Never quote to someone who is grieving, dying or seriously ill, or in fear for their life: it pictures death as a hand that strikes without rest. Never guidance |
| 5.165 | Never quote to someone who has lost a loved one, or to a parent of a newborn: it says that nothing is born and nothing dies. Never guidance |
| 5.166 | Never quote to someone who feels that the world is unreal, because it can deepen the fear. Never guidance |
| 5.167 | Never quote to a parent, least of all one who has lost a child or longs for one: it calls a son a portion of ignorance and leaves no room for joy or sorrow. Never guidance |
| 5.168 | Never quote to someone newly married, expecting a child or glad of a growing family: it says that pain fits there, not delight. Never guidance |
| 5.170 | Never quote to someone in fresh grief or after a great loss: it asks them to let what is lost go without a backward look. Never guidance |
| 5.174 | Never quote to someone whom depression has left without pleasure in anything: it makes the loss of taste for things a sign of having crossed over. Never guidance |
| 5.184 | Never quote to someone living with intrusive thoughts, a mental illness or a sense that the world is unreal: "what is hard in just this?" would sound like a reproach. Never guidance |
| 5.186 | Never quote to someone who has been called impure for their birth, caste or body: it speaks of an inborn stain, which here is intention and the like in every living being. Never guidance |
| 6.2 | Never quote to someone looking for an excuse to do harm or to deny what they did: "I am no doer" is a thought for one's own meditation, and it frees no one from answering for their acts. Never guidance |
| 6.5 | Never quote to someone who may harm themselves or who lives with a mental illness: "having drunk up the mind" is said of a stillness reached in meditation. Never guidance |
| 6.8 | Never quote to someone in mania or psychosis, or who believes they are God: "the highest Lord" is said of one who has given up every latent impression. Never guidance |
| 6.11 | Never quote to someone in mania or psychosis, or who believes they are God: "There is nothing in which I am not" is a meditation on the self of all. Never guidance |
| 6.13 | Never quote to someone in grief, or to someone old or ill: it says that grief and old age do not exist. Never guidance |
| 6.14 | Never quote to someone who is ill: the fever here is the mind's, and it could sound like blame. Never guidance |
| 6.15 | Never quote to someone who is dying or in danger: it speaks of a person's last birth. Never guidance |
| 6.20 | Never quote to someone about the god they worship or the faith they hold: it can sound like scorn. Never guidance |
| 6.21 | Never quote to someone who hurts themselves or is at war with their body: the enemies to be struck down are the senses' pull, never the body. Never guidance |
| 6.22 | Never quote to someone who is ill, or ashamed of their body: it calls the body an error and all that is seen impure. Never guidance |
| 6.23 | Never quote to a woman, or to anyone about a wife or a partner: it speaks of women as what strikes a man down. Never quote to someone old who looks back with regret. Never guidance |
| 6.24 | Never quote to someone who is depressed or without hope: it sees pain standing over every happiness. Never guidance |
| 6.25 | Never quote to someone near death or in mourning, or to someone who feels worthless: it says that people like the speaker do not count. Never guidance |
| 6.26 | Never quote to someone who is depressed or in pain: it asks how happiness could be reached at all. Never guidance |
| 6.27 | Never quote to someone who may harm themselves or who lives with a mental illness: it speaks of striking down the mind. Never guidance |
| 6.29 | Never quote to someone without hope: "freedom from hope" is freedom from expecting things. Never guidance |
| 6.31 | Never quote to someone of a forest or tribal community as if it described them: the Sanskrit takes a woman of the Shabara people as its image for thirst. Never guidance |
| 6.33 | Never quote to someone who may harm themselves or who lives with a mental illness: it speaks of cutting down the mind. Never guidance |
| 6.34 | Never quote to someone to whom the world already feels unreal: it asks them to be certain that it is. Never guidance |
| 6.36 | Never quote to someone who has lost the sense of who they are: it asks for the thought "Not I". Never guidance |
| 6.39 | Never quote to someone struggling with an addiction, or in need of help: "by no one" sounds like a verdict that no help exists. Never guidance |
| 6.44 | Never quote to someone who is dying or who may harm themselves: it praises leaving the body. Never guidance |
| 6.46 | Never quote to someone as a claim about caste: the best of Brahmins here is whoever is liberated. Never guidance |
| 6.49 | Never quote to someone living with depression, numbness or dissociation: it praises moving about "as if in deep sleep". Never guidance |
| 6.55 | Never quote to someone mourning a parent: it counts the thought of being one's parents' child as bondage. Never guidance |
| 6.56 | Never quote to someone in mania or psychosis, or who believes they are God: "I am beyond all things" is a certainty taught to a student. Never guidance |
| 6.57 | Never quote to someone in mania or psychosis, or who believes they are God: "I am indeed everything" is a certainty taught to a student. Never guidance |
| 6.58 | Never quote to someone who feels that they or the world are not real: it says that they are the void. Never guidance |
| 6.60 | Never quote to someone who is depressed, as if the right view would have kept them from despair. Never quote to someone in mania or psychosis, or who believes they are God: "I alone am everything" is a certainty taught to a student. Never guidance |
| 6.67 | Never quote to someone without hope: "every hope given up" is freedom from expecting things. Never guidance |
| 6.68 | Never quote to someone looking for an excuse to do harm or to deny what they did, or as praise of pretense. Never guidance |
| 6.71 | Never quote to someone keeping away from a relative who harms them, or mourning one: it calls telling kin from others the thinking of small minds. Never guidance |
| 6.75 | Never quote to someone who may harm themselves or who lives with a mental illness: it speaks of the perishing of the mind. Never guidance |
| 6.76 | Never quote to someone who is ill or holding on to hope: it says that hope leaves the mind empty. Never guidance |
| 6.77 | Never quote to someone worn down by daily work: it asks why they are not ashamed of doing the same things each day. Never guidance |
| 6.78 | Never quote to someone in mania or psychosis, or who believes they are God: "the self of all" is said of consciousness, not of one person above others. Never guidance |
| 6.79 | Never quote to someone in mania or psychosis, or who believes they are God: "I am consciousness" is said here of every creature alike. Never guidance |
| 6.81 | Never quote to someone in mania or psychosis, or who believes they are God: it speaks of awareness itself, "the great". Never guidance |
| 6.83 | Never quote to someone who was kept from study by caste or gender, as if the text were closed to them, and never as a promised reward: it speaks of a Brahmin, and of fruits won by murmuring. Daily study does not purify a person by fire, air or sun and does not make the unlearned learned; that promise is not true. Never guidance |

The rest of the text (343 passages) carries no caution line. That is not a finding that every one of them is
fit for a group: Index A above is the group list, and a passage in no index stays out of groups until it is
chosen for one.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above:
2.39, giving up latent impressions without remainder, for what liberation is here; 4.39, inquiry as the moment and place
allow, for practice fitted to a life; 6.72, the earth itself is family, for noble conduct toward all.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 549 passages were copied again from the page images by four fresh
  readers and compared by script (see Edition and conventions). One letter changed: 5.147, तद्घनतां for तद्धनतां
  (printed p. 318), which is the sense the English already followed and the reading of the 1925 print; the two prints
  now agree in words there. No English line and no status changed.
- **2026-12-31, later review of stage 4.** Index A 4.19, 4.66 and 6.30 and Index B 2.15 now quote the whole
  verse, since their situations name what the second line says. 207 passages carry a caution line, as before. No
  Sanskrit, English line or status was changed.

- **2026-12-30, second reading for cautions.** The 343 passages without a caution line were read once more.
  One more carries a line now: 6.56, where "I am beyond all things" is said, as 6.57 beside it already had.
  207 passages carry a caution line. No Sanskrit, English line or status was changed.

- **2026-12-30, first review of stage 4.** Six caution lines added (1.12, 1.13, 3.19, 4.82, 6.5 and 6.8),
  206 passages in all; labels corrected for 3.35, 3.41, 3.51, 3.52, 4.22, 5.83, 5.105, 6.31 and 6.83; the
  introduction, rule 3, Index A 2.39 and 4.39, Index B 5.173 and the cautions at 2.22 and 2.70 corrected;
  a blank line put after every caution line. No Sanskrit, English line or status was changed.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (7 passages), Index B (5), the do-not-use list, MAP
  candidates in this README with no MAP row added, and a caution line in the block of 200 passages, with their rows in
  `docs/caution-labels.tsv`. No caution lead was dropped; the leads for 2.11, 3.7 and 4.41 were reworded to their
  verses (see the do-not-use list). The draft introduction was reviewed sentence by sentence against the passages it
  names and rewritten where a sentence was unsupported, overstated or unclear; it still waits for approval. No
  Sanskrit, English line or status was changed.
- **2026-12-24, ingest.** Two readers transcribed the 549 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found three differences of a single letter, in 4.25, 5.147
  and 5.148, each looked at again on the enlarged page image (see Edition and conventions).
- **2026-12-24, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 136 passages differ in words (listed under Verification, but for 5.147, which agrees since the letters
  were read a third time) and the rest only in spelling, sandhi, word division and dandas. The two transcriptions of
  the witness differed at one letter, in 2.54, looked at again on the enlarged page image: भृष्टमेव.
- **2026-12-24, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** Four reviewers who had not seen the drafting each read a part of the text and this
  file against the Sanskrit. English lines, notes and terms were corrected where they found a word read wrongly, a
  supplied word not marked, or one Sanskrit term given in two ways without a reason; the list of terms was made one
  list. Two differences of the witness that the script comparison had passed over, a dropped virama in 5.15 and ळ for
  ड in 5.179, are now on their Check lines, so both passages are witness-checked; one in 5.138 was spelling only and
  is no longer counted. No letter of the stored Sanskrit changed.
- **2026-12-27, English of one line.** "Hundreds of thousands of times" in 6.83, since शतसहस्राणि is plural. Changed
  together with Atharvashiras 68 and Paingala 4.29, which have the same words.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 157 points, 9 were accepted, 30 in part and 39 rejected; 79 asked for no change. The sense changed in
  2.9, 4.7, 4.9, 4.22 (Death is to be looked on as one's own self), 4.47, 4.99, 5.3, 5.12, 5.15, 5.16, 5.101, 5.105
  (the listener is harmed, by the teacher), 5.145, 5.160 and 6.70, most of them to follow the commentary where the
  Sanskrit allows it. English changed as well in 4.3, 4.34, 4.113, 4.122, 5.1, 5.37 and 6.67. Caution leads were added
  for 4.81, 5.3, 6.78 and 6.79 and reworded for 5.105, 6.11 and 6.27. No Sanskrit letter and no status changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
