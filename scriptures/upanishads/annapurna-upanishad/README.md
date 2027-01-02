# Annapurna Upanishad: the whole text

The *Annapurna Upanishad*: 337 verses and one prose passage in five adhyayas, one file per adhyaya:

| Adhyaya | File | Passages | Print-checked | Witness-checked |
|---|---|---|---|---|
| 1 | [`annapurna-1.md`](annapurna-1.md) | 58 | 51 | 7 |
| 2 | [`annapurna-2.md`](annapurna-2.md) | 44 | 32 | 12 |
| 3 | [`annapurna-3.md`](annapurna-3.md) | 24 | 16 | 8 |
| 4 | [`annapurna-4.md`](annapurna-4.md) | 92 | 75 | 17 |
| 5 | [`annapurna-5.md`](annapurna-5.md) | 120 | 100 | 20 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-24 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text अन्नपूर्णोपनिषत्, so the registry's Devanagari title is अन्नपूर्णोपनिषत्. The 1925
print adds ॥ ७३ ॥, its number in that book, and closes the text इत्यन्नपूर्णोपनिषत्समाप्ता. The Adyar print ends it
with the word इत्युपनिषत् and the closing line of the last adhyaya, इति पञ्चमोऽध्यायः, with no line that names the
text; its contents list counts it number 70 of the 108. The text names itself once, as अन्नपूर्णोपनिषदं, in its last
verse (5.120). Annapurna (अन्नपूर्णा) is the goddess whose mantra stands in 1.8 and who appears to Ribhu in 1.9.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Annapurna Upanishad is a dialogue in which Ribhu teaches Nidagha the truth of the self, after telling how the goddess Annapurna granted his wish (1.1 to 1.3, 1.9 to 1.12). Nidagha asks Ribhu for the truth of the self, and by what worship Ribhu came to his state (1.1 to 1.3). Ribhu
> tells how his father taught him the mantra (sacred words) of Annapurna (1.8), how the goddess appeared and granted his wish
> that the truth of the self appear in his mind (1.9 to 1.12), and how five errors then ceased (1.13 to 1.16).
> Then he teaches dwelling on Brahman (1.18 to 1.22), samadhi (deep stillness of thought) and coolness within (1.28 to 1.37), the inquiry
> into the self (1.40 to 1.43) and what the word samadhi means (1.48 to 1.50). Attachment and its end (2.1 to
> 2.12), the fourth (the state beyond waking, dream and deep sleep) and what is beyond it (2.13 to 2.22), the person liberated while living (2.27 to 2.32) and
> what remains when breath and imagining are stilled (2.33 and 2.34) follow. Mandavya draws in his senses and
> comes to the one spotless place (3.2 to 3.24). Wonders are no mark of the liberated (4.1 to 4.10); thought
> perishes with form and without form (4.14 to 4.24); and knowledge of the truth, the perishing of the mind and
> the wearing away of latent impression (the traces past experience leaves in the mind) are practiced together (4.81 to 4.84). The last adhyaya (chapter) points to the
> self at the turn of the two breaths (5.25 to 5.32), lets Ribhu tell how he lives (5.57 to 5.61), lists the
> seven stages (5.81 to 5.89), describes the fourth (5.107 to 5.111) and says who may be taught (5.119). Its mantra asks Annapurna for food (1.8); repeating words does not bring food, and that promise is not true. It says the knower digests poisoned and rotten food as choice food (5.3); no one does, and that claim is not true. It also lets the liberated person give up the body at a sacred ford or in the house of a dog-cooker, an insulting caste name (5.101). It grants that substances, mantras and rites give powers such as roaming the sky, though it sets no value on them (4.2, 4.6); they do not, and that claim is not true.

## Numbering

By adhyaya and passage (`Annapurna 2.25`). The Adyar print starts its numbers again in each of the five adhyayas,
which have 57, 44, 24, 92 and 120 verses. After 1.15 stands a prose passage that the print numbers १५-१; here it is
1.15.1. The mantra printed between 1.7 and 1.8 ends with a double danda and has no number of its own; it is stored at
the head of 1.8. The print sets no number after 1.54 and 4.91, which are numbered by their place, and it numbers both
5.58 and 5.59 as ५९; the first of the two is 5.58 by its place. The 1925 Nirnaya Sagar print has the same five
adhyayas, but it puts the prose of 1.15.1 and verse 1.16 together under 16, sets the first line of 1.27 under 26,
lacks verse 2.25, so that its 2.25 to 2.36 are 2.26 to 2.37 here, cuts 2.38 to 2.42 differently and sets no number
after 2.44, so its numbers cannot be used. A sentence can run on from one passage into the next: 1.1 into 1.2, 1.6
into 1.7, 1.52 into 1.53, 2.8 into 2.9, 2.18 into 2.19, 3.4 into 3.5, 3.10 into 3.11, 3.13 through to 3.15, 3.19
through to 3.23, 4.20 through to 4.22, 4.26 into 4.27, 4.60 into 4.61, 4.74 into 4.75, 5.58 into 5.59, 5.64 into 5.65,
5.72 into 5.73 and 5.113 into 5.114.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 26 to 31, 33 to 36, 38 to 46, 48 to 51, 53 to 65 and 67 to 89. It is chosen as the base
  because it has verse 2.25, which the 1925 Nirnaya Sagar print lacks, gives the prose of 1.15.1 a number of its own
  and heads each of the five adhyayas, while the 1925 print runs that prose on into the verse after it and has no
  heading over an adhyaya.
- **The scan.** Read from archive.org `wg1243`, leaves n59 to n64, n66 to n69, n71 to n79, n81 to n84, n86 to n98 and
  n100 to n122 (leaf = printed page plus 33). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 338 passages.
- **A third reading, letters only** (2027-01-02). Two fresh readers, one for chapters 1 to 4 and one for chapter 5,
  copied all 338 passages again from the enlarged page images, told to write the misprints too, and a script compared
  every letter with the stored text. Every passage was read. Where the reading differed from the stored text, another
  fresh reader looked at the page again without being told which reading is stored. One letter changed: 2.11 has
  चिद्धनः in the print, which the first two readers had written as चिद्घनः, the word that is meant and that the 1925
  print has; it is now stored as printed. Seen again and left as it was: a speck beside the र् of स्थैर्यमासाद्य in
  3.18, and the print's second form of त्र, which looks like त्न in the scan, in मन्त्रेण 5.14 and जगत्त्रयम् 5.33.
  The द्व्य of चिद्व्योमेव in 5.36 is a single sign that looks like द्द्य, this type's own form.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः—इति शान्तिः), the headings and
  closing lines of the five adhyayas (प्रथमोऽध्यायः, इति प्रथमोऽध्यायः and so on), the word इत्युपनिषत् on a line of
  its own after the last verse, the editor's topic headings above the verses and, in 1.3 and 4.78, between the two
  lines of a verse, the footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing verses
  and line.
- **Verse 2.25:** a footnote of the print says that this verse is found only in two of its manuscripts (उ and उ १).
  The 1925 print does not have it either. The same two lines stand again as 4.56, where both prints have them.
- **Readings that look odd, kept as printed:** अचिच्चताम् in 4.86 (the 1925 print has अचित्तताम्), प्राणपवनस्पस्दः in
  4.89 (there प्राणपवनस्पन्दः), न पुण्येन च पापेन in 5.97 (there न पुण्येन न पापेन), and याऽऽवस्था in 5.86, with two
  avagrahas. Both readers saw the same letters in all of them. See also the notes to 5.36, 5.53, 5.62, 5.69 and 5.82.
- **Long and short verses:** 1.7, 1.36, 4.28, 4.57, 4.82 and 5.71 have only one line, and 1.15, 1.18, 1.27, 2.38,
  2.42, 3.23, 4.22, 4.33, 4.80 and 5.68 have three. In 1.27 the print sets a double danda after the second line and
  the number only after the third. 2.1 opens with the name of the speaker, निदाघः—, and 2.44 and 3.24 close with the
  word इति before the number; these words are stored with the verse.
- **Worn type in the scan:** on printed pp. 60 to 64 (by one reader's account from p. 57) the sign े has lost its thin
  arm and looks like a dot, and some स look like म; the letters are told by the shape and place of what remains. The
  two readers describe three small things differently: before the number of 5.44 one saw a single danda and the other
  a double one with a worn second stroke; over स्थैर्यमासाद्य in 3.18 one noted a small dot, left out as a speck; and
  in the second footnote to 4.70 both saw मं on the page, which one keeps and the other takes for a worn सं.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 26 to 31, 33 to 36, 38 to 46, 48 to 51, 53 to 65 and 67 to 89, read from the page images of archive.org `wg1243` (leaves n59 to n64, n66 to n69, n71 to n79, n81 to n84, n86 to n98 and n100 to n122) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 427 to 441 (leaves n439 to n453; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 273 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 65 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (five places in this text; see the Corrections log). The page or pages named for the witness
are those of its own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.3, 1.4, 1.8, 1.29, 1.30, 1.38, 1.56, 2.1, 2.5, 2.7,
2.11, 2.21, 2.24, 2.25, 2.27, 2.30, 2.35, 2.36, 2.37, 2.44, 3.1, 3.8, 3.11, 3.15, 3.16, 3.19, 3.23, 3.24, 4.1, 4.2, 4.5,
4.7, 4.8, 4.11, 4.22, 4.30, 4.32, 4.39, 4.41, 4.67, 4.80, 4.86, 4.87, 4.89, 4.91, 5.2, 5.13, 5.15, 5.17, 5.24, 5.27,
5.28, 5.40, 5.46, 5.48, 5.58, 5.65, 5.74, 5.82, 5.94, 5.97, 5.99, 5.109, 5.113, 5.119. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-24.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: चैत्य is "object of consciousness"; सत्तासामान्य, चित्सामान्य is "being in general,
consciousness in general"; सत्तामात्र, सन्मात्र is "being alone"; चित्तत्त्व is "the truth of consciousness";
महासत्ता, महाचित् is "the great being, the great consciousness"; चिदाकाश, चिद्व्योमन् is "the space of consciousness";
चिद्घन is "solid consciousness"; भाव is "thing; presence, where अभाव, absence, stands beside it"; अर्थ, पदार्थ is
"thing"; तन्मय is "made of that"; दृष्टि is "vision; view in 4.64, sight in 4.71, attention in 5.58"; स्थिति is
"state; standing in 3.13, 5.105 and 5.109; abiding in 3.24, 4.75 and 4.76"; अवस्था is "state; condition in 2.14"; दशा
is "state; condition in 2.12"; अनुसंधान is "holding the attention on"; अभिमान is "conceit"; अनानन्द is "no bliss";
कृतार्थ is "one who has reached the goal"; वास्तव, वस्तुतः is "real, in reality"; सत्यत्व is "being true"; संसक्ति,
असंसक्त is "clinging, unattached"; नैष्कर्म्य is "being without works"; गति is "course (of the mind), goal"; मनन is
"thinking"; जड, जाड्य is "dull, dullness; inert in 2.17 and 2.20, where it is set against what is conscious"; असंवेदन,
असंवित् is "non-awareness, without awareness"; सम्यज्ज्ञान is "right knowledge"; व्यवहार is "everyday dealings"; स्फार
is "broad"; निर्वृति is "fulfillment"; चिकित्स् is "treat"; उपासना is "worship"; अधिष्ठान is "ground"; प्रतिष्ठा, आधार
is "support"; साक्षिन् is "witness"; नाश is "perishing"; क्षय, परिक्षय, क्षीण is "wearing away, full wearing away,
worn away"; अक्षय is "undiminishing; that does not wear away in 4.75"; लय, विलय, विलीन is "dissolution, dissolving,
dissolved"; गलित is "melted away"; अचित्तत्व, अमनस्ता, अचित्तक is "state of no thought, state of no mind, without
thought"; मनस्ता is "state of being mind"; मूढ, मूढता is "deluded, deluded state"; सिद्धि is "attainment"; जाल is
"web; net in 3.15"; युक्ति is "method"; प्रयोग is "use; practice in 4.44"; प्राणायाम is "breath control"; रोध, निरोध
is "stopping"; संरोध is "full stopping"; पूरक is "the filling"; कोश is "sheath in 4.24, storehouse in 4.40"; व्रतति is
"creeper"; नभस्, अम्बर, ख is "sky"; गोचर is "range"; विषय is "object of sense; concern in 4.3, domain in 4.20, reach
in 5.86 and 5.96"; लिप्, लेप, अलेपक is "stain, unstained"; अमल, विमल is "spotless"; निष्कलङ्क, निरञ्जन is "stainless";
अच्छ, स्वच्छ is "clear"; प्रशान्त, संशान्त is "fully at peace"; उपशान्त, उपशान्ति is "stilled, stilling"; परित्याग,
परित्यज् is "full giving up, give up fully"; सार is "essence"; श्री is "fortune"; धीर is "wise; steady in 2.31, 2.32
and 4.12"; प्राज्ञ, बुध is "wise, the wise"; ज्ञ, तज्ज्ञ, अभिज्ञ is "one who knows"; ज्ञानिन् is "the knower"; निश्चय,
निश्चित्य is "certainty, being certain"; मत्वा is "thinking so; knowing this, before न शोचति"; भव is "worldly
existence"; प्रमाण, मान is "authority in 4.34, measure in 3.23"; तादात्म्य is "identity"; समरस is "of one even taste";
अनामय, निरामय is "without affliction"; समाश्रय, उपाश्रय is "take refuge in"; आभास is "appearance"; विभ्रम is "error";
कैवल्य, केवल is "aloneness, alone"; आस्था is "reliance"; आशय is "bent of heart; heart in 2.32"; वाञ्छा is "desire";
वैवश्य is "helplessness"; दीनता, दैन्य is "wretchedness"; विषाद is "dejection"; दुःख, सुख is "pain, happiness"; खेद is
"distress"; आह्लाद is "delight"; उन्मेष, निमेष is "opening, closing"; अकृत्रिम is "uncontrived"; कला is "part";
मौनिन्, महामौनिन् is "silent, one of great silence"; अन्तःकरण is "the inner instrument"; अहंमति is "the notion of I";
अनहंभाव is "the absence of the sense of I"; ग्राह्य, ग्राहक is "what is grasped, the grasper"; कूटस्थ is "immovable";
अन्तर्मुख is "turned inward"; कल्पान्त is "the end of a world-age"; सुव्रत, द्विज (addresses) is "you of good vows,
twice-born one"; श्वपच is "dog-cooker". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", पुरुष
"person". Words in parentheses are supplied.

**Words shared with other stored texts.** Five verses stand word for word in the Muktika, with the same English: 4.14
is Muktika 2.2.32, 4.41 is 2.2.48, 4.46 is 2.2.57, 4.48 is 2.2.29 and 4.83 is 2.2.10. Half verses are shared with the
Muktika too, with the same English: the second half of 4.17 is the second half of Muktika 2.2.34, the first half of
4.18 is the first half of 2.2.35, and 4.88 with the first half of 4.86 makes up 2.2.28, but for one word in each
(निःसङ्ग and असङ्ग, अचिच्चताम् and अचित्तताम्). The first half of 4.90 is the second half of Muktika 2.2.43, with the
same English but for "the one", which comes there from the line before. The first half of 4.82 has the words of the
second half of 2.2.15; 4.84 is 2.2.13 but for three words; and the first half of 4.43 is that of 2.2.49 but for its
verb. The English is the same where the words are. 4.31 (भिद्यते हृदयग्रन्थिश्छिद्यन्ते सर्वसंशयाः) is word for word
Mundaka 2.2.8 and Maha 4.82, with the same English in all three; its first three quarters also stand in Uddhava Gita
11.20.30, with other English. 5.119 is Shvetashvatara 6.22 but for पुराकल्पप्रचोदितम् (there पुराकल्पे प्रचोदितम्) and
one वै (there वा), with the same English. From the Yoga Vasistha, the second half of 5.57 and the first half of 5.58
are 6.1.26.8 but for भविष्यच्च (there भविष्यं च), and the first half of 2.24 is the first half of 5.74.9, with the
same English; 2.29 (5.77.7), 2.31 (5.77.14), 4.92 (5.93.1) and 5.100 (6.1.122.8) differ from it in a word or a letter,
and there the English is nearly the same. The third sentence of 1.18 has the words of 6.1.115.9. 4.59 is Maha 2.48 but
for the closing words, जीवन्मुक्तः स कथ्यते here and स जीवन्मुक्त उच्यते there, with the same English; 2.27 and the
second half of 2.28 are together Maha 2.47 but for रतिराशान्तः (there रतिरासीनः), and the English is nearly the same;
the first half of 1.32 is the first half of Maha 4.8, with the same English; the first half of 1.47 is that of Maha
4.10 but for one word (यत् here, चेत् there); and the closing words of the first half of 2.18, तन्मुक्तौ
मुक्तिरुच्यते, stand in Maha 6.77, with the same English. The first half of 1.4 is the end of Akshi 2.1 but for its
first word, यस्या here and येन there, with the same English. The opening words of 2.34, यतो वाचो निवर्तन्ते, also open
a verse in Taittiriya 2.4 and 2.9 and stand at the head of Maha 4.57; the English of the words is "from which words
turn back" in all of them.

Notes on single lines:

- **1.1:** दण्डवत् is "like a stick", the full-length bow. The sentence runs on into 1.2. ब्रह्मविदां वरम् carries the
  English of Mundaka 3.1.4 (there ब्रह्मविदां वरिष्ठः).
- **1.2:** उपासना is "worship", since what follows is the worship of a goddess through her mantra; elsewhere in the
  library the verb is often "meditate on". "(a state)" is supplied for ईदृशम्.
- **1.3:** The first sentence is still Nidagha's; Ribhu answers from the second line on, where the print sets a new
  section heading. कृतार्थ is "one who has reached the goal", as in Mundaka 1.2.9.
- **1.4:** The first sentence is the last one of Akshi 2.1, word for word but for its first word, and carries the
  English it has there. From here to 1.7 "she" is the knowledge (विद्या, a feminine word), which is at once the
  goddess and her mantra. The commentary reads the epithets of 1.4 and 1.5 as a code for the mantra printed before
  1.8: this half verse stands for the syllable aim. शृङ्गाट is a triangle, first of all the three-cornered water
  chestnut; the commentary explains मूलशृङ्गाट as the syllable Om. बिन्दु, नाद and कला ("the point, the sound and the
  part") are the parts of the nasal ending of such a syllable.
- **1.5:** The commentary hears the next syllables of the mantra in these words: "ever blissful, without support" is
  hrim; "with shining hair" is sauh, whose power is "the queen of the world"; Mahalakshmi is shrim; Kama, the god of
  desire, is klim. तार, "that which carries across", is a name of Om, and नति, "bow", is the word namah. विष्टप is
  "world".
- **1.6:** The first sentence quotes the words of the mantra one after another. भगवति is the feminine of भगवन्,
  "Blessed one". Annapurna is "she who is full of food". मन्त्रसारा, "the Essence of Mantras", is given as her name.
  Svaha is the call that goes with an offering.
- **1.7:** वर्ण is "syllable": the mantra printed before 1.8 has twenty-seven. The yoginis are the attendant powers of
  the goddess. The number stands after a half verse in the print.
- **1.8:** The mantra stands without a number between the verses numbered 7 and 8. Its first six sounds are seed
  syllables and have no meaning in words. आश्रम is a stage of life.
- **1.9:** विशालाक्षी, "the large-eyed one", is also a name of the goddess.
- **1.10:** "(She said:)" is supplied. कृतार्थ as in 1.3.
- **1.11:** "Best of sages" is Ribhu's address to Nidagha, to whom he is telling this. Parvati is the goddess
  Annapurna.
- **1.12:** मति is "understanding". What was understood is told in 1.13 to 1.15.
- **1.13:** भ्रम is "error".
- **1.14:** वास्तव is "real". वा, "or", adds nothing here and is not carried. The three bodies are the gross, the
  subtle and the causal. सङ्गिन्, "attached", means touched by what it is joined to.
- **1.15:** सत्यत्व is "being true", in the sense of truly existing. चेतस् is "thought". The verse has three lines in
  the print.
- **1.15.1:** A prose passage, numbered १५-१ in the print. Each sentence gives the example that ended one of the five
  errors of 1.13 to 1.15; the last two come in the opposite order. The red in a crystal is the color of a flower set
  beside it. मठ is "hut". रुचक is a gold ornament; three manuscripts read रुचिर, "bright". The second error is
  described here as पारमार्थिक, "of the highest reality", where 1.14 has वास्तव, "real". "(the living being)" comes
  from 1.14.
- **1.16:** चित्त is "thought". The second sentence is a command in the Sanskrit (अवाप्नुहि).
- **1.18:** The third sentence has the words of Yoga Vasistha 6.1.115.9 and carries the English stored there (there
  "enjoyer" comes before "doer"); त्यागिन्, "renouncer" here, is "one who gives up" in 2.5 and 2.6. अनुसंधान is
  "holding the attention on", because "dwelling on" stands for भावना in this text.
- **1.19:** कलाकलन is "the supposing of a part". वृत्ति is "movement", and "(of thought)" is supplied. For शान्त, "at
  peace", one manuscript reads शान्ति, "peace".
- **1.20:** A city of the gandharvas, the singers of heaven, is a city seen in the clouds. The water in a desert is a
  mirage.
- **1.21:** यन्नु is taken as the pronoun with the particle नु. तन्मय is "made of that", as in Maitrayani 4.3.3. For
  वै one manuscript reads सर्वदा, "always".
- **1.22:** चिदाकाश is "the space of consciousness". भूरिवाशेषम् is divided भूः इव अशेषम्, "whole like the earth".
- **1.23:** अभाव is "absence", that is, that the things seen are not there. सामान्य is what is common to all, set
  against anything particular: चित्सामान्य is "consciousness in general" and सत्तासामान्य "being in general". The
  words return in 1.24 and in the third, fourth and fifth parts.
- **1.24:** चैत्य is "an object of consciousness", what consciousness is turned toward. "Utterly clear" is taken with
  "being in general", as the commentary takes it; by the grammar it could also go with consciousness.
- **1.25:** दृष्टि is "vision". The two are the one liberated while living and the one liberated without the body.
- **1.26:** केवलम् is taken with ज्ञस्य, "only to one who knows"; the commentary joins it to अज्ञस्य, "for one who
  merely does not know". व्युत्थित is one who has come out of samadhi.
- **1.27:** The first two lines describe a man and have no verb; "(The sage's)" is supplied from the commentary.
  अनानन्दसमानन्द is taken as "whose bliss is the same as no bliss", in keeping with the place of no bliss in 2.14. The
  commentary explains it otherwise: a bliss equal to that of Brahma, who is called अन, the breath. पुण्य is "holy"
  here, though as a noun it is "merit".
- **1.28:** शीतलया is an adjective without its noun; "(knowing)" is supplied from the commentary (प्रज्ञया). One
  manuscript reads अन्तःशीतलता या सा, "that coolness within which (arises) is called samadhi".
- **1.29:** मनोध्यानम् is printed as one word, "the mind's meditation". Divided मनो ध्यानम्, the line would say: the
  mind without latent impressions is called steady, and that itself is meditation. केवलीभाव is "aloneness".
- **1.30:** अकर्तृपदम् is printed as one word, "the place of the non-doer". Divided अकर्तृ पदम्, the line would say:
  the mind without latent impressions is no doer, and from that the place is reached.
- **1.31:** घन, "dense", is set against तनु, "thin", in 1.30. मनस् (1.30) is "mind" and चेतस् "thought". The print
  joins चेतःकर्तृत्वभावनम्, so "(mind)" is supplied from 1.30; divided as चेतः कर्तृत्वभावनम् it would be "this
  thought ... dwells on being a doer", with the same sense.
- **1.32:** The first half verse is also that of Maha 4.8 and has the same English there. आकाशता is "being space":
  open and without anything to hold.
- **1.33:** लोक is "people" here. असत्सम is "the same as unreal". The commentary explains that this is how the market
  crowd looks to a traveler who has no dealings with it.
- **1.34:** अरण्य is "wilderness", to keep it apart from विपिन, "forest", in 1.33. पठन् is "reciting", and also
  "reading".
- **1.35:** तृष्णा is "thirst", craving. दावदाहमय is "made of the burning of a forest fire".
- **1.36:** The number stands after this half verse in the print. It gives the reason for 1.35.
- **1.37:** The opening words are close to Bhagavad Gita 3.17 ("the person who delights in the self alone"). समाहित is
  "in samadhi".
- **1.38:** The two quarters of the first line are also in Chanakya Niti 12.14, in the other order (there लोष्ठवत्,
  the spelling of the 1925 print here). The last words, यः पश्यति स पश्यति, literally "whoever sees, that one sees",
  are those of Bhagavad Gita 13.27 and carry the English they have there.
- **1.39:** कल्पान्त is the end of a world-age and निचय "heap". "That person" is the one of 1.37 and 1.38.
- **1.40:** कथमिदम् is literally "how (is) this", with "this" meaning the world. वेत्थम् is divided वा इत्थम्, "or in
  this way".
- **1.41:** स्वभाव is "nature", the reader's; स्वरूप is "own nature", the mind's. The commentary explains the mind's
  own nature as intention and the like.
- **1.42:** गोष्पद is the print of a cow's hoof and the little water that stands in it. तत्, "that", goes with
  "thought". ब्रह्मन् is an address to Nidagha.
- **1.43:** कृपण is "wretched"; the commentary explains it as unable to inquire. कार्ये, "in a task", is taken with
  the first गोष्पदे.
- **1.44:** परालोक is divided पर आलोक, "the supreme light", as the commentary takes it.
- **1.45:** वस्तु is "thing" here.
- **1.46:** तन्मय as in 1.21. The same closing words stand in 5.104. For "to behold the self" two manuscripts read "to
  awaken to the self" (अवबोधनार्थम्).
- **1.47:** निष्पन्द is taken as "stirring", as in Maha 4.10, which shares this half verse but for चेत् (here यत्),
  and as अनिष्पन्द, "without stirring", in 3.22 requires; by itself the word more often means "motionless". शाश्वत is
  "everlasting".
- **1.48:** समाहिता is "gathered" here, since samadhi itself is being defined. प्रज्ञा is "knowing". Literally "is
  spoken of by the wise with the word samadhi".
- **1.49:** The pairs of opposites are pleasure and pain and the rest. स्थिति is "state". Meru is the mountain at the
  center of the world.
- **1.50:** निश्चिता is "settled, certain". हेय and उपादेय are what is to be shunned and what is to be taken up.
  मनोगति is "the course of the mind". The verb is supplied from 1.49.
- **1.51:** कल्पित is "formed"; the noun कल्पना is "supposition" in this text. The fourth is the state beyond waking,
  dream and deep sleep.
- **1.52:** अदूरगतसादृश्या is "whose likeness is not far off". The commentary takes it otherwise, of the nearness of
  Brahman as the self of all. The sentence runs on into 1.53.
- **1.53:** पारमेश्वरी तनुः is "the body of the supreme Lord". गति is "goal" here and "course" in 1.50.
- **1.54:** The print gives no number after this verse; the next is numbered 55. समता is "evenness".
- **1.55:** "Changed" takes up the change into one's own nature in 1.54. स्वयम् is "of himself", without anything else
  to show him; the masculine follows देवदेवः, "the god of gods". Both locatives, "firmly changed" and "stilled toward
  the outside", are taken with चेतसि, "thought"; the commentary speaks of the latent impressions within and without
  wearing away together.
- **1.56:** संसार्यविस्फुटम् is divided संसारि अविस्फुटम्: such thought seems to be in the round, though not plainly
  so. युक्त is "yoked" in both lines, first in yoga, then to discipline (तपस्). For "motionless" two manuscripts read
  निर्मलम्, "spotless".
- **1.57:** संसक्ति is "clinging". वृत्ति, "movement" of thought elsewhere, is "ways" here, a person's conduct. The
  commentary takes "the sweet" as Brahman.
- **2.1:** The print sets "Nidagha" as a speaker's name. चिकित्स्यते is "is treated", a physician's word; it returns
  in 2.7.
- **2.2:** "(Ribhu said:)" is supplied; the commentary marks the answer here. एक strengthens "gives up" and is carried
  by "wholly". For कथ्यते, "is said", two manuscripts read कल्पते, "serves for".
- **2.3:** असङ्ग is "unattached". तनु is "body".
- **2.4:** न च नेतरः has two negatives and is given as it stands, "nor is there no other"; it could also be an
  emphatic "nor any other". "(holds)" is supplied. For "there is not this one" two manuscripts read न चाहम्, "nor I".
- **2.5:** नैष्कर्म्य is "being without works", as in Muktika 2.2.20. असंसक्त is "unattached", like असङ्ग. For "gives
  up fully" three manuscripts read फलत्यागी, "gives up the fruit".
- **2.6:** कर्मन् is "work" in "the fruits of all works" and "deed" where it is set against the mind.
- **2.7:** संकल्प is "intention". चिकित्सित is "treated", as in 2.1. श्रेयस् is "the good", as in Katha 1.2.2. For
  "the intentions" four manuscripts read सकलाः, "all": all the many activities.
- **2.8:** The subject, the mind, comes at the end of 2.9. चिन्ता is "care" here and "thought" in 2.24. कलना is
  "supposition".
- **2.9:** रस, "taste", stands twice: नीरस, "without taste for", and आत्मरस, "whose taste is the self". चैत्य is "an
  object of consciousness", as in 1.24. सर्वत्र ... इह is "for anything here", literally "everywhere here".
- **2.10:** व्यवहार is "everyday dealings". स्वात्मरतिक्रिय is "whose action is delight in its own self". The verb
  करोतु has no subject of its own: "it" is taken as the mind of 2.9, and it could also be the living being of the
  second half.
- **2.11:** The print has चिद्धनः, stored as printed; the sense is चिद्घनः, "solid consciousness", as in Adhyatma 2.61.
  Maha 4.25 has the same slip. "That part" is the hold on an object of
  consciousness allowed in 2.9.
- **2.12:** चित्त and चेतस् are both "thought". The condition of having an object is चैत्यदशा. एव is "even": deep
  sleep in the very midst of waking.
- **2.13:** अभ्यासयोग is "the yoga of practice", as in Bhagavad Gita 12.9. The deep sleep meant is that of 2.12, not
  ordinary sleep.
- **2.14:** अवस्था is "condition" here, because स्थिति, "state", stands beside it; elsewhere अवस्था is "state".
  अनानन्द is "no bliss", where even bliss is no longer felt as something; the commentary explains the word as the
  bliss of Brahma, who is called अन, the breath.
- **2.15:** For काल, "time", one manuscript reads कला, "part". The commentary takes काल as a name for consciousness in
  general (1.23).
- **2.16:** The verse has no verb; "(comes to)" is taken up from 2.15 and from the commentary. तमस् is "darkness",
  also the name of the third quality. अभिमान is "conceit", the taking of things as oneself. सत्ता is "being". रस is
  "savor" here and "taste" in 2.9.
- **2.17:** दृश् is "seeing"; the commentary takes the two as two seers, the inward consciousness that lights up inert
  things and the highest one that sees what is not inert, and the middle as their oneness. जड is "inert" here and in
  2.20, since it is said of things as against consciousness.
- **2.18:** दृश्यसंवलित is "entangled with the seen". द्रव्य is "thing" here; 2.22 has the same phrase with दृश्य,
  "the seen". The sentence runs on into 2.19. The words तन्मुक्तौ मुक्तिरुच्यते are also in Maha 6.77.
- **2.19:** The verb भजते has no subject; "(Your mind then)" is supplied from the commentary. The deep sleep is that
  of 2.12.
- **2.20:** अणु is "minute". सत् is "the real" here, set against असत्, "unreal". The commentary says that "conscious"
  is denied as a word for particular conscious beings.
- **2.21:** The second half leads into 2.22. आस्पद is "field", literally "seat". एव strengthens "not one".
- **2.22:** The first line is also that of 5.44. न किंचिदिव is "as if nothing": the place cannot be pointed to as
  something.
- **2.23:** पाताल is "the netherworld". आशा is "hope", the reaching out for things. चेतस् is "thought".
- **2.24:** The first line is also Yoga Vasistha 5.74.9 and carries the English stored there, "again" included.
  उत्थित, "risen up", is "has stirred" in that line, though "stirring" is otherwise kept for स्पन्द in this text.
  चिन्ता is "thought" here. The second line differs from the Yoga Vasistha.
- **2.25:** "It" is thinking, or the rising of the mind, in 2.24. The verse is also 4.56 and has the same English
  there. The print says that it stands in only two of the manuscripts.
- **2.26:** निर्मूल is "without root". मनन is "thinking", as in 1.27 and 2.24.
- **2.27:** The wording is shared with Maha 2.47. आशान्त is "wholly at peace"; the commentary divides it आशा अन्त, one
  who has reached the end of hope. "(such a person)" is supplied.
- **2.28:** सन्मात्र is "being alone", that is, being and nothing else. The second line is shared with Maha 2.47.
- **2.29:** The verse is also Yoga Vasistha 5.77.7 but for one letter, and carries the English stored there, with
  "that person" for "he". संस्मरति, "remembers", is "dwell on" in that line, though "dwelling on" is otherwise kept
  for भावना in this text.
- **2.30:** अनुबन्ध is "tie"; the commentary names wife, children and the like. The commentary adds that such a person
  only seems so to others.
- **2.31:** The verse is also Yoga Vasistha 5.77.14 but for the last words, and carries the English stored there, with
  "(that person)" for "he". The end differs: सुदुःखधीः is "whose intellect (धी) is in deep pain".
- **2.32:** The list goes on describing the person of 2.27 to 2.31 and has no verb; "(That person is)" is supplied.
  पेशल is "pleasant", as in Akshi 2.7. पुण्यकीर्तन is "one whom it is a merit to praise"; it can also mean "one who
  speaks of what is holy". आशय is "heart".
- **2.33:** परिस्पन्द is "stirring". प्राण is "breath", in the plural. प्रशम is "stillness". The commentary says that
  the mind stirs only as the breath stirs.
- **2.34:** "From which words turn back" is from Taittiriya 2.4 and 2.9 and carries the English it has there. विकल्प
  is "imagining", कलना "supposition", पद "place". अन्विताः, "together with", goes with the words: the suppositions
  turn back along with them.
- **2.35:** अवभास is "shining". स्फार is "broad", as in 2.43. सम्यज्ज्ञान is "right knowledge"; the last words stand
  also in 5.33.
- **2.36:** भुवनत्रय is "the three worlds", जगत् "the world". "(that comes)" is supplied.
- **2.37:** भाव and अभाव are "presence" and "absence"; अभाव is "absence" in 1.23 too. For "gone" four manuscripts read
  स्थितौ, "standing": where do they stand?
- **2.38:** बृंहित, "grown great", and बृहत्, "vast", play on the word Brahman, from the same root. अस्तमित is "set",
  as the sun sets; दूरात्, "from afar", is "long since". For the second "vast" two manuscripts read बृहदिव, "as if
  vast".
- **2.39:** संकल्पन is "forming intentions". The question means: what is left to form an intention about?
- **2.40:** तन्मय as in 1.21. वस्तु is "thing". "(nature)" is supplied for एतत्.
- **2.41:** विभ्रम is "error", like भ्रम. आत्मभिः, "with its selves", and चित्तैः, "with thoughts", stand side by
  side. अब्धीव is taken as अब्धिरिव, "as the sea".
- **2.42:** The karanja is a hardy tree; disaster is the tree and the self the axe that fells it. निर्वृति is
  "fulfillment". क आत्मेह भोगः is given as it stands; the manuscripts differ here (कमात्मेह, आत्मेहम्, आत्मेहा).
- **2.43:** मनोभोगादयः can also be divided "the mind, enjoyments and the rest". स्फार is "broad", as in 2.35.
- **2.44:** वस्तुतः is "in reality". सम्यगर्थ is "the right meaning", or "things as they rightly are". The closing इति
  marks the end of the chapter, as the commentary says, and is not carried in the line.
- **3.1:** The speaker is not named in the verse. The commentary takes it as the pupil's question, and the teacher,
  Ribhu, answers from 3.2; the pupil is addressed as Nidagha in 4.18.
- **3.2:** वसुधापीठ is "seat of earth", the ground on or at the mountain Sumeru. The verb भवति is present; the story
  goes on in the past from 3.3.
- **3.3:** दशा is "state".
- **3.4:** The verse has no finite verb and runs on into 3.5. स्पर्श, "contact", is explained in the commentary as the
  objects of sense.
- **3.5:** The first half has an object, स्थैर्यम्, "steadiness", and no verb. "(he set about)" follows the commentary
  (स्थैर्यं कर्तुं व्यवस्थितः). His own words begin at अहो and run to 3.10, and "(He thought:)" is supplied.
- **3.6:** "It" is the mind of 3.5. उत्कटम् is taken with the cart, "huge"; it could also be an adverb, "wildly". One
  source reads कटम्, "a mat", for शकटम्, "a cart".
- **3.7:** बुद्धीन्द्रिय is "organ of knowledge", the usual sense of the word: the five senses that bring knowledge.
  मनसा, "with the mind", could also go with the doors: doors (used) by the mind.
- **3.8:** त्यजथ is a present form, "you give up", and is taken as a command, as the commentary has it (he restrains
  the senses as if they could hear). Two sources read हते, "struck down", for हन्त, "come".
- **3.9:** परिनिर्वामि is the verb from which निर्वाण comes: "I go out fully", as a fire does. "Fever" (ज्वर) is inner
  distress.
- **3.10:** His own words end with the first half; the second half tells what happened to him, and its simile follows
  in 3.11.
- **3.11:** The first half completes 3.10. A fire that has burnt up its fuel is also the image of Shvetashvatara 6.19.
  The second half has no subject; the commentary takes it of the sage, who has a body and senses and yet does not act
  as people do. ज्वालाजाल is "web of flames"; जाल is "web" throughout, but "net" in 3.15. The second half can also be
  read with 3.12, as his own words.
- **3.12:** सम is "even". समरस is "of one even taste", as in Atmabodha; आभास is "appearing". He speaks again in the
  first person here and in 3.13.
- **3.13:** The second half begins a sentence that runs through 3.14 to 3.15.
- **3.14:** The verse carries on from 3.13 and is completed by 3.15. The pranava is the syllable Om. The commentary
  takes the sound as the means: with the drawn-out sound of Om he leaves the senses.
- **3.15:** खग, "going through the sky", is taken with अनिल, "wind", which a net cannot hold. खग is also the common
  word for a bird: "as a bird (leaves) a net, (as) the wind". "(he left)" in the second half follows the commentary
  (देहसंविदमपि त्यक्त्वा). Four sources read तन्मात्र, "subtle element", before जालम्: "the net of the subtle
  elements". प्राप्तवान्, "reached", in 3.16 could govern the second half too: "then he reached the awareness of the
  body, clear".
- **3.16:** The commentary explains that a newborn's knowledge is free of imagining (निर्विकल्पक). चैत्य is "object of
  consciousness", as in 1.24.
- **3.17:** चित्सामान्य is "consciousness in general", and सत्तामात्र "being alone". The commentary makes them two
  steps: first the witness, then being itself.
- **3.18:** सत् and असत् are "the real" and "the unreal"; "being and non-being" is also possible.
- **3.19:** गोचर is "range". The list of names given by different schools runs on through 3.21.
- **3.20:** विज्ञानमात्र is "understanding alone", the teaching the commentary gives to the Vijnanavadins, a Buddhist
  school. पुरुष is "person".
- **3.21:** आगम is "tradition", a body of handed-down teaching. The verse has no finite verb of its own.
- **3.22:** तदसौ स्थितः, "as that he stood", comes three times in 3.22 and 3.23. तत्त्व is "truth", वस्तु "reality".
  For यत्तत्त्वम् two sources read यत्सत्यम्, which is also "truth". The second half runs on into 3.23. अनिष्पन्द is
  "without stirring".
- **3.23:** मान, "measure", is a means of proof: only one's own experience can show it.
- **3.24:** नभस् is "sky"; आकाश is "space". The closing इति marks the end of the chapter and is not translated.
- **4.1:** The pupil asks. किम् could also open a single question: "Is going through space and the like the mark?"
  तत्र, "there", is in those who are liberated while living (commentary). "Tiger among sages" is a form of praise.
- **4.2:** The teacher answers. क्रिया is "rite" here and in 4.6, and "action" in 4.91. द्विज is "twice-born one", as
  elsewhere in the library.
- **4.3:** विषय is "concern", the field in which someone moves; "domain" in 4.20 and "object" in 4.27.
- **4.4:** भाव is "thing" here. विदुः, "they know", has no stated subject; "(the wise)" is supplied, here and wherever
  it recurs without a subject.
- **4.5:** सिद्धि is "attainment", a wonder-working power such as those of 4.1. वाञ्छति is "desires", as in 2.27.
- **4.6:** युक्ति is "method", as in Muktika 2.2.43. साधु in साधुसिद्धिदाः could also be "duly": "duly give
  attainments".
- **4.7:** अहो is "ah". क्वचित् is taken with न as "ever"; it can also be "anywhere".
- **4.8:** कथम्, "how", stands twice in the print; one source has स्वयम्, "of oneself", for the second. अचित्तक is
  "without thought", the one in whom thought has perished (4.12 to 4.18).
- **4.9:** "(burns)" is supplied; सुतीक्ष्ण is "very sharp", here of heat.
- **4.10:** अधिष्ठान is "ground", that on which an error rests, as the rope is for the snake. कल्पिताः has no noun;
  "(things)" is taken from 4.4.
- **4.11:** विज्ञातविज्ञेय, "who have known what is to be known", has the words it has in Yoga Vasistha 1.14.3. The
  knots are those of the heart (4.31, 4.84). Four sources read तनौ for स्तनौ, which only leaves out the visarga before
  it.
- **4.12:** The verb प्रोद्धरन्ति, "pull out", has no stated subject; the states of happiness and pain are supplied
  from the first word. निश्वासाः is "breaths", here of wind. "Dead" is said of thought (चित्त) alone, and 4.14 to 4.18
  explain it.
- **4.13:** कार्पण्य is "wretchedness", the state of the poor or pitiable. वैरूप्य is "a changed form"; it can also be
  "disfigurement". मद is "intoxication", with drink, pride or joy.
- **4.14:** Word for word Muktika 2.2.32, with the English it has there. The commentary explains "with form" as
  thought that dissolves and leaves its seed, "without form" as thought that dissolves without seed.
- **4.15:** "(leads)" is supplied for the bare datives. सत्ता is "being", क्षय "wearing away", नाश "perishing".
- **4.16:** मनस्ताम् is taken as one word, "the state of being mind", beside अमनस्ता in 4.48. It could also be two
  words, मनस् and ताम्: "Know the mind to be that deluded state." The closing words तत्स्वरूपमितीरितम् are also in
  Maha 5.7.
- **4.17:** The first three words and the whole second half are those of Muktika 2.2.34 and carry the English they
  have there; the words between them, भवत्युत्तमवासनम्, are this text's own.
- **4.18:** The first half is that of Muktika 2.2.35, with the English it has there. अदेहमुक्तिक is taken as the
  person who has that liberation. Nidagha is the pupil.
- **4.19:** विदेहमुक्त before एव is taken as a nominative, with the commentary, which hears the verse as telling what
  the one liberated without the body is like. It could also be a locative, विदेहमुक्ते, beside 4.18: "This
  (perishing), whose self is without parts, is found only in one liberated without the body". सत्त्व is the clear
  quality of the mind, which stays in the liberation of 4.17.
- **4.20:** A chain of locatives that runs on into 4.21. विषय is "domain" here.
- **4.21:** The verse completes 4.20. विरूप, "formless", is the अरूप of 4.14. श्री is "fortune", worldly wealth in the
  commentary, which explains लोकता, "being a world", as worldly dealings.
- **4.22:** The pair हर्ष and अमर्ष is "joy" and "indignation". तमस् is "darkness" here, set against light, and keeps
  its name as a quality in 4.24. "(between them)" follows the commentary (तयोः मध्यम्). The verse completes 4.21.
- **4.23:** आडम्बर is "show", noise and display. स्फार is "broad". अम्बर is "sky".
- **4.24:** "(There is a place)" is supplied so that the relative clause can stand by itself. The line follows the
  commentary, which reads two steps: those "whose body is the sheath of space" are liberated while living, and there,
  with the traces of thought melted away, they become "without a body" (अतनवः). एकसुप्त is taken as "a single sleep",
  unbroken. गलित is "melted away", as in 4.57.
- **4.25:** समाधाय, "having gathered", is from the same root as समाधि. बलात् is "by force", as in 4.74; Muktika 2.2.46
  warns against forcing thought (हठात्) without method. Four sources read समादाय, "having taken hold of".
- **4.26:** भान is "light", a shining. The pronoun changes from neuter to masculine at स एव, looking to साक्षी, "the
  witness".
- **4.27:** The first half continues 4.26. प्रज्ञानघन is "a solid mass of knowing", as elsewhere in the library.
  तद्विद्याविषयम् could also be one compound: "the object of that knowledge".
- **4.28:** The print sets this half verse as a passage of its own. "(Knowing:)" is supplied for इति, which marks the
  words as thought or said. कृतकृत्य has the words it has in Adhyatma 2.10.
- **4.29:** अद्वन्द्व is "free of pairs", of opposites such as pleasure and pain.
- **4.30:** The opening recalls Mundaka 2.2.10. The deities have no verb of their own, and "(shine)" is supplied from
  the first. कृतभावभूत is obscure, and the commentary passes over it: "who has become the state that is brought about"
  gives its parts one by one.
- **4.31:** Word for word Mundaka 2.2.8, with the English it has there; the commentary names that Upanishad.
- **4.32:** The two birds are those of Mundaka 3.1.1; सुपर्ण is literally "of fair wing". कर्मन् is "karma", since its
  fruit is meant.
- **4.33:** The two are the living being and the Lord of 4.32. "(in itself)" and the sense of the last words follow
  the commentary: if consciousness differed in its own nature, it would no longer be consciousness. The print has विना
  भोगो, where one source has the regular विना भोगम्. The second half can also be divided "Consciousness is not
  different from what has the shape of consciousness; if it were different, its being consciousness would be lost",
  which suits 4.34.
- **4.34:** प्रमाण is "authority", as in Muktika 2.2.30; the commentary means great sayings such as "You are that".
  The end recalls Isha 7.
- **4.35:** निश्चित्य is "being certain". घन is "a solid mass" here, because two words share it, and "solid" in 2.11.
- **4.36:** Close in thought to Mundaka 3.1.5, which has the same क्षीणदोषाः.
- **4.37:** The same verse as Brihadaranyaka 4.4.21, which is not stored in the library. विज्ञाय is "having
  understood", प्रज्ञा "knowing". धीर is "wise" here, as in the Katha; in 4.12 it is "steady". अनुध्यायात् is "dwell
  on" in the sense of thinking over.
- **4.38:** The thought is that of Brihadaranyaka 3.5.1. बाल्य is "childlikeness", as in Subala 13.1; the commentary
  explains it as dispassion. निर्विद्य is "having fully gained", which the commentary gives as "having duly carried
  out"; the word can also mean "having had enough of".
- **4.39:** व्रतति is "creeper", as in 4.41. The first half is one compound, which the commentary explains as
  intentions, good and bad, lying hidden inside like sprouts.
- **4.40:** भाव and अभाव as a pair are "presence and absence", what one has and what one lacks. कोश is "storehouse"
  here, beside the casket, and "sheath" in 4.24. "The jewels of pain" is said with irony. Two sources read दुःख for
  चित्त before आशा: pain that follows the power of hope.
- **4.41:** Word for word Muktika 2.2.48, with the English it has there.
- **4.42:** नाडी is "channel", as in Paingala 2.12. संवेदन is "awareness".
- **4.43:** The first half is that of Muktika 2.2.49, but for बोध्यते, "is awakened", where the Muktika has चाल्यते,
  "is set moving". In the second half two sources read प्राणाद्यस्पन्दनम्, "the not stirring of breath and the rest",
  which turns the sense about and suits 4.44; the print's own words are translated. The commentary has the same turn:
  when the stirring of breath is stopped thought is stopped, and when thought is stopped breath is.
- **4.44:** प्राणायाम is "breath control" and प्राणरोधन "the stopping of breath". प्रयोग is "practice" here, a thing
  carried out, and "use" in 4.73.
- **4.45:** "(it)" is the stopping of breath, named in the second half. स्वास्थ्य is "being at rest in itself"; it is
  also the common word for good health. उपशान्ति is "stilling", like उपशम.
- **4.46:** Word for word Muktika 2.2.57, with the English it has there.
- **4.47:** हेय and उपादेय are "what is to be shunned" and "what is to be taken up".
- **4.48:** Word for word Muktika 2.2.29, with the English that verse now has in the library. उपशम is "stillness" in
  that line and "stilling" elsewhere in this text.
- **4.49:** भाव is "presence", set against अभाव, "absence", in 4.50: one does not take the thing to be there. हृदम्बर
  is "the sky of the heart"; हृदाकाश in 4.59 is "the space of the heart".
- **4.50:** Three clauses with यत् describe the one state. भावन is "dwelling on", अभावन "not dwelling on". One source
  reads यदा, "when", for the second यत्.
- **4.51:** आशय is "bent of heart", as in Muktika 2.2.19 and in 5.101; in 2.32, said of a pleasant person, it is
  "heart". असत् is "unreal". The commentary takes "cool" as Brahman, which puts an end to all heat.
- **4.52:** The print has भ्रष्ट, which by itself is "fallen"; beside बीज, "seed", it is taken as भृष्ट, "roasted",
  the usual image and the one in Muktika 2.2.63: a roasted seed does not sprout. रसना is "relish", taste. स्मृताः is
  "held to be".
- **4.53:** सत्त्व is the clear quality of the mind, as in 4.19. व्योमन् is "space". देहान्त, "the end of the body",
  is death; the commentary takes it as the end of all claim to the body.
- **4.54:** संवेद्य is "what one is aware of". The two that perish are the two seeds of 4.41.
- **4.55:** The genitives अस्याः and संविदः, "of this awareness", go together across the half verse and are given as
  "to this awareness".
- **4.56:** The same verse as 2.25, with the same English. "It" is what appears to awareness in 4.55.
- **4.57:** The print sets this half verse as a passage of its own; the same words describe the happy one in 4.63.
  गलितानन्द is "with bliss melted away", as गलित is used in 4.24. It could also be "melting with bliss", and the
  commentary speaks here of awakening to the bliss of Brahman.
- **4.58:** आलम्ब is "leaning on", a support: awareness (संविद्) here is awareness of some thing. "It" (सा) is that
  awareness.
- **4.59:** The wording is shared with Maha 2.48. कथ्यते is "is called" here.
- **4.60:** The sentence is completed by 4.61. मूक is "one who cannot speak". The likeness is to an understanding that
  has no words.
- **4.61:** The verse completes 4.60. असंवेदन is "non-awareness", the absence of awareness of things. आतत is "wide",
  spread out. प्राज्ञ is "wise". यस्मात् is taken with the second clause: "because of which".
- **4.62:** "Even that" is taken as the non-awareness of 4.61; the commentary takes it as the last movement of
  thought, which has Brahman alone for its object. Two sources read अनाद्यन्तम्, which makes "without beginning or
  end" describe what dissolves.
- **4.63:** "Not dull ... awareness given up" repeats the words of 4.57. लेप is "stain", from the same root as लिप्यते
  in 4.59 and 4.61.
- **4.64:** The verse plays on पार, "far shore", and अपार, "without a shore, boundless". The "sea of boundless
  qualities" is the one who crosses; one source reads सागरम्, which makes it the far shore that is reached.
- **4.65:** सन्मात्र is "being alone", as सत्तामात्र is in 3.17. विशेष is "distinction". अलेपक is "unstained".
- **4.66:** इयम् and इति mark the words as thought or said, and "(Saying:)" is supplied. कला is "part". "Only" carries
  एक in सन्मात्रैकपर.
- **4.67:** सत्तासामान्य is "being in general", the bare being that every thing shares. केवलम् is an adverb, "simply",
  as in 4.33. दिग्भर is "the expanse of the directions".
- **4.68:** पर्यन्त is "limit"; the commentary takes "at the limit of" as "in the own nature of". The seeds of other
  things were traced back in 4.39 to 4.41.
- **4.69:** The commentary takes संवित् here as the movement of thought. पद is "place" both in 4.68 and here.
- **4.70:** तस्मात् is "than it, beyond it". सार is "essence", as in 2.17.
- **4.71:** दृष्टि is "sight" here and "view" in 4.64.
- **4.72:** "(all else)" follows the commentary, which reads विगत, "gone", as said of whatever is other than oneself.
  भव is "worldly existence", as in 4.88. सम्यगेव is "rightly and truly".
- **4.73:** The teacher speaks. उत्तर, "answer", is the remedy; the commentary says "for the stilling of these seeds
  of pain". The seeds are the body, thought, the stirring of breath and firm dwelling (4.39 to 4.41).
- **4.74:** The sentence runs on into 4.75. "By human effort" has the words it has in Muktika 2.2.6. कोटि is "summit",
  the topmost point.
- **4.75:** The verse completes 4.74. अक्षयात्मिका is "that does not wear away".
- **4.76:** The condition यदि, "if", carries over from 4.74. The second of three ways, each asking more effort than
  the one before.
- **4.77:** The third way. उच्चैः is taken with the effort, "greater still"; it could also be "on high". संवित्तत्त्व
  is "the truth of awareness".
- **4.78:** The first half has a condition and no conclusion. "(you come to the place without latent impression)" is
  supplied from the commentary (निर्वासनपदं भजसि). The print sets commentary and a new heading between the two halves,
  so the second half begins the next topic. भोः is "friend", a word of address.
- **4.79:** शाम्यति is "grows still" and शम "stillness", from one root.
- **4.80:** तत्त्ववेदन is "knowing of the truth". The three lines, with 4.78 and 4.79, form a circle: each of the
  three waits on the others.
- **4.81:** मिथः is "of one another". अतः is "therefore".
- **4.82:** The first half has the words of the second half of Muktika 2.2.15, with the English they have there; the
  Muktika then has समाश्रय, "take refuge in", for समाचर, "practice", and एव, "alone", for एतत्. The print sets this
  half verse as a passage of its own.
- **4.83:** Word for word Muktika 2.2.10, with the English it has there. महामति is "great-minded one" in that line,
  though मति is "understanding" elsewhere; विज्ञान is "understanding" here.
- **4.84:** The same verse as Muktika 2.2.13 but for three words, with the English it has there where the words are
  the same. Here समभ्यस्त is "practiced together", or "fully practiced", and निःशेषम् "with nothing left over"; the
  Muktika has "practiced for long" and "without any doubt".
- **4.85:** समाहरेत् is "take up", literally "gather in". One source reads समाचरेत्, "practice", and one समारभेत्,
  "undertake".
- **4.86:** The print has अचिच्चताम्, which is no regular form; it is taken as अचित्तताम्, "the state of no thought",
  the word in the same half verse of Muktika 2.2.28, whose English is kept. The last words are also in Bhagavad Gita
  18.63. The choice is between the two ways just named.
- **4.87:** आसन is "posture" and अशन "food, eating". युक्ति is "method".
- **4.88:** The first two thirds of Muktika 2.2.28, with the English they have there; that text has असङ्ग for निःसङ्ग,
  with the same sense.
- **4.89:** The print has स्पस्द in the first half, taken as स्पन्द, "stirring", the word that follows in the same
  line.
- **4.90:** The first half is, word for word, the second half of Muktika 2.2.43; "the one" in the English there comes
  from the line before it.
- **4.91:** The print sets no number after this verse; it stands between 90 and 92. कलयन्, "holding (in mind)", विकलन,
  "without supposition", and कलनारहित, "free of supposition", are from one root. श्री is "fortune", as in 4.21; it can
  also be "splendor".
- **4.92:** The same verse as Yoga Vasistha 5.93.1, with the English it has there where the words are the same; that
  text has मनागपि, "even a little", a second time where this one has पुरुषेण, "by a person". चेतस् is "mind" in that
  line and "thought" elsewhere in this text. "Even a little" could also go with the inquiry.
- **5.1:** चेतस् is "thought" and विचार "inquiry", as throughout. परम् at the end of विचारपरम् is "given to, intent
  on".
- **5.2:** सम्यज्ज्ञानसमालोकः is taken as "one whose full light (समालोक) is right knowledge"; it could also be "whose
  clear sight is right knowledge". Some of the print's sources read ज्ञेयसमः, "even toward what is to be known", for
  ज्ञेयः समः.
- **5.3:** मृष्टवत् is taken as "like choice, dainty food"; मृष्ट can also mean "cleansed". क्लिन्न is "wet", so
  "rotten". "Food" is supplied for भुक्तम्, "what is eaten".
- **5.4:** अजन्मता is "being without birth", that is, not being born again. भाव is "thing" here.
- **5.5:** भावाभावे is "at the presence and the absence" of things. हर्ष and अमर्ष are "joy" and "indignation", as
  wherever the pair stands in these texts.
- **5.6:** This answers the impure latent impression of 5.5. विषाद is "dejection"; दीनता, in 5.2, is "wretchedness".
- **5.7:** The first two verbs are plain statements in the Sanskrit ("you do not"), and the line keeps them so.
  आशावैवश्य is the helplessness of one who is ruled by hope. सुख is "happiness" elsewhere; the plural सुखैः needs
  "pleasures".
- **5.8:** उभयकोटि, "both ends", is taken as beginning and end. One source of the print reads अस्ति, "is", for अस्मि,
  "I am".
- **5.9:** "(Am that)" is supplied from 5.8. मुक्तामुक्तवपुः is translated as it stands, "whose body is both liberated
  and not liberated"; if अन्तर् is joined to it, the sense is "liberated within, with a body that is not liberated".
- **5.10:** जीवक is जीव with a diminutive ending, "the (little) living being". चित्त is "thought" and मनस् "mind".
- **5.11:** आस्था is "reliance", the setting of one's heart on something. विभ्रम is "error", like भ्रम. "Thought and
  the rest" are thought, ignorance, mind and living being, as listed in 5.10.
- **5.12:** जुह्वतः is the word for pouring an offering into a sacred fire. अन्तः, "within", could also go with the
  offering. Two of the print's sources read संसारादिविभ्रमाः, "the errors of the round of birth and death and the
  rest".
- **5.13:** The verse turns from "I am" to a command, as the Sanskrit does. स्मर, "remember", and स्मृत्या, "by
  memory", come from one root: remember your own form, and do not let memory set your limits. संमित is "measured out,
  limited". मा स्मृत्या is translated as printed in both prints, "by memory"; read as माऽस्मृत्या it would be "do not,
  through forgetting, become limited", which answers "remember" in the same line.
- **5.14:** विषूचिका is a violent sickness of the bowels, "cholera". तृष्णा, "thirst", is craving. For मन्त्रेण,
  "through the mantra", one source reads शस्त्रेण, "with the weapon".
- **5.15:** सत्तासामान्य is "being in general", being as what all things share. कैवल्य is "aloneness", standing alone
  with nothing second.
- **5.16:** लीना is "merged": gone from sight, with the seed still there. सिद्धि is "attainment", here liberation, as
  the next verses show.
- **5.17:** स्नेह is "fondness", as in the fixed phrase "with fondness gone". वैर is "hatred", a standing enmity.
- **5.18:** सदेह and विदेह are "with the body" and "without the body", the two kinds of liberation.
- **5.19:** अविद्यात्वम् is "the being ignorance", so "ignorance is". निश्चय is "certainty".
- **5.20:** भुवन is "world" here. चिच्छत्रुः and चिन्मित्रबान्धवाः are taken as चित्, "consciousness", beside "enemy"
  and "friends and kin".
- **5.21:** Two of the print's sources read अनुभूयताम्, "let it be experienced".
- **5.22:** The image is of someone on the road whose eyes meet things while the mind is on something else, so that
  nothing is added to what is seen. असंस्कृत is "not worked on", so "unprepared"; अनागस्क is "without fault", so
  "innocent".
- **5.23:** कौतुक is "eagerness", the itch to see and know new things. समाश्रय and उपाश्रय are both "take refuge in"
  from here to 5.32.
- **5.24:** धीर is "the wise", as in the library's Katha and Mundaka. नन्दन्ति and निन्दन्ति, "rejoice" and "blame",
  differ by one vowel sign.
- **5.25:** प्राण stands here beside अपान, so it is the breath that goes up; it keeps the word "breath". सदागति, "ever
  in motion", is also a name of the wind.
- **5.26:** The verse repeats 5.25 with अपान, "down-breath", and अवाक्, "downward", in place of "breath" and "upward".
  "What goes" is carried over from ऊर्ध्वगः in 5.25.
- **5.27:** प्राणायाम is "breath control". Here it goes on by itself. अभिज्ञ is "one who knows".
- **5.28:** पूरक, "the filling", is the usual name for breathing in. ततः is taken as "from there"; it could also be
  "then".
- **5.29:** आप्याययति is "fills out, makes swell". पचति is "cooks", also "ripens, digests". Three of the print's
  sources read अन्तरितम्, "that lies within", for अन्तरिदम्.
- **5.30:** कोटि is "tip, end point": the self is pointed to at the turn between one breath and the next.
- **5.31:** चित्तत्त्वम् is चित् with तत्त्वम्, "the truth of consciousness", here and in 5.32 and 5.46. "Set" and
  "risen" are the words used of the sun and moon, to which the two breaths are likened in 5.29. कला is "part".
- **5.32:** नासाग्रगमनावर्तम् is taken as "the turning (आवर्त) of the going at the tip of the nose", the point where
  the breath turns; the compound can be divided in other ways.
- **5.33:** सत् is "real" and असत् "unreal" here. आभास is "appearance". The words "the wise know as right knowledge"
  are those of 2.35, सम्यज्ज्ञानं विदुर्बुधाः.
- **5.34:** "It" is the three worlds of 5.33. चित्तादर्शकलङ्कितम् is taken as "stained by the mirror that is thought".
  उत्तम, "best one", is an address.
- **5.35:** पिशाच is a flesh-eating "demon". अकल्याण is "no blessing, ill-omened". The closing words योऽसि सोऽसि
  स्थिरो भव are also in Maha 5.51 and 6.5.
- **5.36:** The print has चिद्व्योमेव, "as it were the space of consciousness"; the commentary printed below it cites
  the words as चिद्व्योमैव, "the space of consciousness alone". चैत्य is "object of consciousness". असंभवत् is "cannot
  arise", as असंभव is in 5.109. किल is "they say".
- **5.37:** वाञ्छा is "desire", as in the fixed phrase "desires nothing here". तुष्टि is "contentment".
- **5.38:** निराशात्व is "being without hope", free of expecting anything. For तव, "as you", one source reads तथा,
  "likewise". "(on things)" is supplied.
- **5.39:** ख is "the sky" here and in 5.65; आकाश and व्योमन् are "space". अन्तर् is taken by itself, "within", since
  actions are done with all the senses; joined to the next word it would be "with inner senses free of latent
  impressions".
- **5.40:** उन्मेष and निमेष are the opening and closing of the eyes. The Sanskrit names dissolution before arising
  (प्रलयोदयौ); the line pairs opening with arising and closing with dissolving, which the sense needs, here and in
  5.41 and 5.42.
- **5.41:** "It" (तम्) is the breath. प्रयोग is "use", the applying of what has been taught.
- **5.42:** "That" is folly (मौर्ख्य). गुरुशास्त्रार्थसंगमैः is taken as meeting with the teacher and with the meaning
  of scripture; it could also be "with the meaning of the teacher's scriptures".
- **5.43:** असंवित्स्पन्दमात्रेण is taken as "merely through the not stirring of awareness", with the negative
  belonging to the whole; word for word it could also be "merely through the stirring of what is not awareness", which
  does not suit the sense.
- **5.44:** The words "the happiness of the highest reality that lies in the meeting of the seen and the seeing" are
  those of 2.22. तदन्त, "the end of that", is taken as the point where that meeting ends, so that 5.45 can speak of
  happiness where thought has not risen. "Look on it" is said twice only to keep the English clear.
- **5.45:** अकृत्रिम is "uncontrived", not made by anyone, here and in 5.51.
- **5.46:** The verse plays on चित्त, "thought", and चित्तत्त्व, "the truth of consciousness" (चित् with तत्त्व). अतः
  is "from there"; it could also be "therefore".
- **5.47:** संन्यासयोगयुक्तात्मा is the compound of Bhagavad Gita 9.28, and the line uses the library's words for it.
- **5.48:** घनवासना is "dense latent impression", as in 1.31. किंचिद्भावनाकारम् is taken with न: "in no way having the
  form of dwelling on (things)".
- **5.49:** सांख्य is the way of knowledge, set beside the way of yoga in 5.50. अवरोध is "holding in", so "holding
  fast". The last words, ते सांख्या योगिनः परे, are divided as the commentary divides them: the Sankhyas know through
  knowledge (it calls them yogis of knowledge), and the others, the yogis, through practice, of whom 5.50 speaks. Read
  together the words could be "they are the yogis of Sankhya, the foremost". एकसमाधि could also be "samadhi on the
  one".
- **5.50:** अनिल is "wind": the breaths are the winds of the body. युक्ति is "method".
- **5.51:** "(The ways are)" is supplied: the Sanskrit only sets the three side by side, and 5.52 says that when one
  is accomplished all are.
- **5.52:** The "one" is one of the three ways named in 5.51. परस्परम् is "through one another". अविनाभाविनी is "not
  existing one without the other".
- **5.53:** "These two" are breath and thought (5.52). The print has एकभावे, "in their being one"; the image of
  support and supported would suit एकाभावे, "when one of them is absent", but the commentary speaks of the two
  dissolving in one object (एकार्थलय), which bears out the print. कार्य is "effect", what is to be brought about.
- **5.54:** धी is "intellect": the giving up is done by it. अहंकार is "ego".
- **5.55:** महासत्ता is "the great being", with सत्ता as "being". निष्कलङ्क is "stainless".
- **5.56:** सकृद्विभाता is "shining once for all", as in Mandukya Karika 3.36. The subject is the great consciousness
  of 5.55.
- **5.57:** "That itself" (सैव) is the great consciousness of 5.55. The second half is the first half of Yoga Vasistha
  6.1.26.8, but for one form (भविष्यच्च for भविष्यं च), and carries the library's words for it. The speaker is Ribhu,
  the teacher.
- **5.58:** The first half is the second half of Yoga Vasistha 6.1.26.8, word for word, and carries the library's
  line; आत्मना, "by the self", is heard in "my". The second half quotes a thought with no verb of its own; the line
  leads it into 5.59, so "(As for the thought,)" is supplied. "This I have gained today" is also in Bhagavad Gita
  16.13. The print numbers this verse ५९, the same as the next.
- **5.59:** The first words carry on from the thought quoted in 5.58. शुभ and अशुभ are "good" and "ill", good and bad
  fortune.
- **5.60:** The closing words तेन जीवाम्यनामयः are the refrain of Yoga Vasistha 6.1.26.28, where the library has "that
  is why I live free of illness"; here अनामय is "without affliction", as throughout this text. अस्त is "set"; "(as the
  sun sets)" is supplied.
- **5.61:** संस्पर्शं न ददामि is "I give no contact": such thoughts are not allowed to touch him. "(It)" is supplied.
- **5.62:** "(The mind is)" is supplied from the second half, whose neuter मनः the word वर्जितम् fits. The print has
  मनो ज्ञानम्, "the mind (is) knowledge"; with an elided vowel it would be मनोऽज्ञानम्, "the mind (is) ignorance". The
  line follows the print. The 1925 print has मनो ज्ञानम् too.
- **5.63:** अच्छ and स्वच्छ are both "clear".
- **5.64:** The sentence runs on into 5.65. उपलम्भन is "perceiving". अच्युत is "never falling", not slipping from what
  it is.
- **5.65:** This finishes the sentence of 5.64. ख is "the sky", as in 5.39.
- **5.66:** The first words are those of 5.8. अर्थ is "thing": सर्वार्थमय and एकार्थ are set against each other, "made
  of all things" and "whose thing is one".
- **5.67:** भावाभावम् is "presence and absence", what is there and what is not.
- **5.68:** निरामय and अनामय are both "without affliction". सत् is "being" in सच्चिदानन्द.
- **5.69:** The print joins देहादिधिया, "with the intellect of (that is, the notion of) the body and the rest"; the
  line reads देहादि as what is given up and धिया as "with the intellect", as in 5.54. अन्तःकरण is "the inner
  instrument", the mind with its powers.
- **5.70:** संतति is an "unbroken run". साम्य is "evenness".
- **5.71:** प्रज्ञा is "knowing". The verse has one half only in the print.
- **5.72:** ऋतम् and सत्यम् are "the right" and "the true", close to the library's Taittiriya 1.1, "what is right" and
  "what is true". The description runs on into 5.73.
- **5.73:** This carries on the description of Brahman in 5.72.
- **5.74:** "(That)" is supplied for अहमस्मीति, "I am". विमुक्ति is "full liberation".
- **5.75:** परजीव in परजीवैकताम् is "the highest (self) and the living being". कूटस्थ is "immovable".
- **5.76:** "It" is the self of 5.75.
- **5.77:** ईरितः and प्रोक्तः are both "spoken of".
- **5.78:** "(Brahman)" is supplied from 5.79, where the same verb संपद्यते has ब्रह्म with it.
- **5.79:** The thought and some of the words are those of Isha 6; the closing words ब्रह्म संपद्यते तदा are those of
  Bhagavad Gita 13.30, and carry the library's words for them.
- **5.80:** The Sanskrit has "does not see all beings" (सर्वाणि भूतानि ... न पश्यति), answering "sees all beings" in
  5.79; the sense is that none is seen. केवल is "alone", having nothing second, as कैवल्य is "aloneness".
- **5.81:** वैराग्याभ्यास is "the practice of dispassion", as in the same compound in Maha 5.28; it could also be two
  things, "dispassion and practice". Two of the print's sources read वैराग्यरस, "the flavor of dispassion".
- **5.82:** The print has साङ्गभावना, "dwelling on with its limbs"; "(on it)" is supplied. With a short vowel
  (तृतीयाऽसङ्गभावना) it would be "the third is dwelling on being unattached", which would match Akshi 2.15 and 2.18,
  where the third stage is non-contact and non-attachment. The line follows the print, and the commentary has the same
  word at 5.87 (सांगभावना).
- **5.83:** अर्धसुप्तप्रबुद्ध is "half asleep, (half) awake".
- **5.84:** असंवेदन is the absence of संवेदन, "awareness" of objects. स्थिति is "state".
- **5.85:** The Sanskrit does not say whether the first half still speaks of the sixth stage, which 5.88 calls the
  fourth, or already of the seventh; the line keeps the two halves apart. सौम्या is "gentle".
- **5.86:** The word परा, "the highest", stands twice in the Sanskrit. विषय is "reach". In Akshi 2.40 the seventh
  stage is liberation without the body, and the commentary says the same here: it is not within reach of those
  liberated while living.
- **5.87:** The same matching of stages with waking and dream is in Akshi 2.31 and 2.32.
- **5.88:** "Whose shape is one solid mass of bliss" is said here of the fifth stage, and in 5.84 of the sixth.
- **5.89:** सत् is "being" here.
- **5.90:** प्रत्याहृति is "drawing back", the turning of the senses away from their objects. चैत्य is "object of
  consciousness".
- **5.91:** सत् is "real" and असत् "the unreal" here. The words अहं न किंचिच्चिदिति मत्वा ... न शोचति are also in Yoga
  Vasistha 6.1.120.13, where the library has "I am no thing; I am awareness"; here चित् is "consciousness", as
  throughout this text. मत्वा before न शोचति is "knowing this", as in the library's Katha 1.2.22, and is kept so to
  5.94.
- **5.92:** The closing words इति मत्वा न शोचति are the same in 5.92, 5.93 and 5.94.
- **5.93:** अहंमति is "the notion of I"; मति alone is "understanding". The Sanskrit has no "I am" here; the words
  describe the knower as in 5.92. शमसमाभास is taken as "whose shining (आभास) is even in stillness".
- **5.94:** नाग is kept as "naga", a serpent being; it can also mean "elephant". अमर, "undying", is a name for the
  gods, so "the undying gods".
- **5.95:** भावना, "dwelling on", is given up toward things and taken up (भावय) toward Brahman.
- **5.96:** परानन्दरसाक्षुब्धः is taken with अक्षुब्ध, "unshaken"; the joining also allows आक्षुब्ध, "stirred by the
  savor of the highest bliss". "That person" is supplied as the subject, here and in 5.97.
- **5.97:** नित्यतृप्तो निराश्रयः is a quarter of Bhagavad Gita 4.20 and carries the library's words for it. कर्मन् is
  "work" here.
- **5.98:** रञ्जन is "coloring", from the root of राग, "passion".
- **5.99:** कर्तन is "cutting" and पूजन "worship, honoring". प्रतिबिम्बगतैः is "gone to a reflection", so "befallen a
  reflection".
- **5.100:** The verse is Yoga Vasistha 6.1.122.8, Manu's portrait of the freed person, word for word but for one
  spelling (निस्स्तोत्रो for निस्तोत्रो), and carries the library's line, with "that person" for "he".
- **5.101:** श्वपच, "dog-cooker", was a name for people treated as outcaste; the verse says that the place makes no
  difference. Paingala 4.7 sets the same two places side by side. आशय is "bent of heart", what lies stored in the
  mind, as in 4.51.
- **5.102:** संकल्पत्व is "the being intention", so "being given to intention".
- **5.103:** ग्राह्य and ग्राहक are "what is grasped" and "the grasper", the object and the one who takes it in.
- **5.104:** The closing words यच्छिष्टं तन्मयो भव are also in 1.46. तन्मय is "made of that". "(on things)" is
  supplied.
- **5.105:** भव is "worldly existence", and भवस्थिति its "standing", its going on as it is.
- **5.106:** स्थावरजङ्गम is "what stands still and what moves", plants and rocks, and creatures.
- **5.107:** अनहंभाव is "the absence of the sense of I". सत् and असत् are "the real" and "the unreal".
- **5.108:** कलना is "supposition" elsewhere; here, with तुर्या, it is "reckoning", what is counted as the fourth.
  व्यवहृति is "everyday dealings". One source reads स्वस्था, "resting in itself", for स्वच्छा, "clear".
- **5.109:** जडता is "dullness", as जड is "dull". One source reads अभावनात् for असंभवात्: "because intentions are not
  dwelt on".
- **5.110:** प्रबुद्ध and अबुद्ध are "awakened" and "unawakened".
- **5.111:** अहंकारकला is taken as "the part that is ego"; it could also be "the last trace of ego". विशरारु is
  "falling to pieces".
- **5.112:** अपह्नव is "denial": everything other than Brahman is denied. सिद्धान्त is "settled conclusion".
- **5.113:** The sentence runs on into 5.114. कलित is "supposed", from the same root as कलना: even the name is a
  supposition. शान्त एव is taken with the space of consciousness; it could also be "being at peace yourself". Two of
  the print's sources read दम, "self-control", for शम, "stillness".
- **5.114:** This finishes the sentence of 5.113. मनन is "thinking" and चित्त "thought".
- **5.115:** The likeness is only that such a person's attention is not drawn out by speech, sight and sound.
- **5.116:** द्विज, "twice-born one", is Ribhu's address to Nidagha. यथागतम् is "as it has come".
- **5.117:** सत्ता is "being". अवेदन is "not being aware"; "(of objects)" is supplied. Two of the print's sources read
  चिदेवात्मा, "the self is consciousness alone", where the text has चिदाकाशे.
- **5.118:** For सदा, "always", four of the print's sources have "even, evenly" (समम्, समः).
- **5.119:** The verse is Shvetashvatara 6.22, with two small differences (पुराकल्पप्रचोदितम् for पुराकल्पे
  प्रचोदितम्, and वै for वा), and carries the library's line.
- **5.120:** "Whoever studies ... through the teacher's grace" is the library's wording of Niralamba 40, and "becomes
  Brahman itself" that of Mundaka 3.2.9. जीवन्मुक्तता is "the being liberated while living".

Places marked as uncertain:

- 1.4 to 1.6: the epithets are also a code for the syllables of the mantra. The line gives the plain sense of the
  words; the note gives the commentary's key.
- 1.26: केवलम् can go with "one who knows" or, as in the commentary, with "one who does not know". Chose "only to one
  who knows".
- 1.27: अनानन्दसमानन्द is uncertain ("bliss that is the same as no bliss", "even bliss without bliss", or the
  commentary's "bliss equal to Brahma's"), and the first two lines have no verb. Chose the first and supplied "(The
  sage's)" from the commentary.
- 1.28: अन्तःशीतलया is an adjective without a noun. Supplied "(knowing)" from the commentary; the variant अन्तःशीतलता
  या सा reads more easily.
- 1.29 and 1.30: मनोध्यानम् and मनोऽकर्तृपदम् are printed as single words but could be divided (मनो ध्यानम्, मनो
  ऽकर्तृ पदम्). Followed the print and gave the other division in the notes.
- 1.47: निष्पन्द more often means "motionless"; "stirring" is chosen here and in Maha 4.10, which shares the half
  verse.
- 1.52: अदूरगतसादृश्या सुषुप्तस्य is taken as a near likeness to deep sleep; the commentary takes it of the nearness
  of Brahman.
- 1.56: युक्तं संसार्यविस्फुटम् is terse. Chose "is yoked, and it belongs to the round of birth and death only
  indistinctly"; no variant is given for these words.
- 2.4: न च नेतरः is a double negative. Given literally, "nor is there no other"; an emphatic "nor any other" is
  possible.
- 2.14 and 2.15: अनानन्द as in 1.27.
- 2.17: जडाजडदृशोर्मध्ये can be two kinds of seeing or two seers. Chose the seeing; the commentary has the seers.
- 2.19: भजते has no subject. Supplied "(Your mind then)" from the commentary.
- 2.21 and 2.22: the second half of 2.21 can be read with 2.22. Made it a sentence of its own, as the commentary does.
- 2.41: अब्धीव is irregular for अब्धिरिव, and आत्मभिः and चित्तैः stand side by side. Took them as "with its selves,
  its thoughts".
- 2.42: क आत्मेह भोगः does not construe smoothly and the manuscripts differ. Translated what stands: "what self, what
  enjoyment here".
- 3.5: the first half has an object (स्थैर्यम्) and no verb; "(he set about)" is supplied from the commentary.
- 3.11: ज्वालाजालपरिस्पन्दः is taken as describing the fire, and the second half, which has no subject, as said of the
  sage, with the commentary.
- 3.14 and 3.15: the thread of sound may be given up with the other things or be the means by which the senses are
  left (so the commentary); the English leaves both open.
- 3.15: खग इवानिलः has two nominatives. Taken as "the wind that goes through the sky"; "as a bird (leaves) a net, (as)
  the wind" is possible. The second half has an accusative with no verb in its own verse; "(he left)" follows the
  commentary, but प्राप्तवान्, "reached", in 3.16 could govern it.
- 4.1: किम् may ask "what is the mark?" or open one yes-or-no question; the first was chosen.
- 4.16: मनस्ताम् may be one word ("the state of being mind") or मनः ताम् ("the mind to be that"); the first was
  chosen, beside अमनस्ता in 4.48.
- 4.19: विदेहमुक्त एव may be a nominative (chosen, with the commentary) or a locative, parallel to 4.18.
- 4.30: कृतभावभूतः is obscure and the commentary does not explain it; its parts are given one by one. "(shine)" is
  supplied for the deities, who have no verb.
- 4.33: विना भोगो is irregular (one source has भोगं). The last clause is very brief and follows the commentary; its
  words can also be divided another way (see the note).
- 4.38: निर्विद्य may be "having fully gained" (chosen, near the commentary) or "having had enough of".
- 4.43: as printed the second half calls the stirring of breath good, which sits badly with 4.44; the variant
  प्राणाद्यस्पन्दनं (not stirring) reverses it. The print was translated.
- 4.52: भ्रष्ट (print, "fallen") is taken as भृष्ट, "roasted".
- 4.57 and 4.63: गलितानन्द may be "with bliss melted away" (chosen, as गलित in 4.24) or "melting with bliss".
- 4.62: तत् in तदप्यन्तर्विलीयते is taken as the non-awareness of 4.61; अनाद्यन्ते has no noun beside it.
- 4.72: अवगतविगतैकतत्स्वरूपः is a dense compound; it is split as known (one own nature) and gone (all else), with the
  commentary.
- 4.78: the condition in the first half has no conclusion in the text; "(you come to the place without latent
  impression)" is supplied from the commentary.
- 4.86: अचिच्चताम् (print) is no regular form; taken as अचित्तताम्, the word of Muktika 2.2.28.
- 4.89: स्पस्द (print) is taken as स्पन्द.
- 5.9: मुक्तामुक्तवपुः is translated as it stands, "whose body is both liberated and not liberated"; joined with
  अन्तर् it could be "liberated within, with a body that is not liberated".
- 5.13: मा स्मृत्या, "not ... by memory", is translated as printed in both prints; माऽस्मृत्या, "not ... through
  forgetting", would answer "remember" in the same line.
- 5.22: असंस्कृताध्वगालोके is terse; taken as the unprepared glance of a traveler whose mind is elsewhere.
- 5.32: नासाग्रगमनावर्तम् can be divided in several ways; taken as "the turning of the going at the tip of the nose".
- 5.36: चिद्व्योमेव is translated with इव, "as it were", as printed; the commentary below the text cites चिद्व्योमैव,
  "alone".
- 5.40 to 5.42: the Sanskrit has "dissolution and arising" after "opening and closing"; the line pairs opening with
  arising and closing with dissolving, and the note to 5.40 says so.
- 5.43: असंवित्स्पन्दमात्रेण is taken as "through awareness not stirring"; the compound alone could also be "through
  the stirring of non-awareness".
- 5.44: तदन्तैकान्तसंवित्त्या, "with awareness set solely on the end of that": what "that" is (the meeting of the seen
  and the seeing) is a choice.
- 5.49: सांख्या योगिनः परे is taken with the commentary as "the Sankhyas; the others are the yogis"; it could be "the
  yogis of Sankhya, the foremost". एकसमाधिना and अवरोधेन are also open.
- 5.53: एकभावे, "in being one", is translated as printed, "when they become one"; एकाभावे, "when one is absent", would
  suit the image, but the commentary bears out the print.
- 5.58: the second half quotes a thought with no verb; "(As for the thought,)" is supplied and the line runs on into
  5.59. The printed number is ५९, repeated.
- 5.62: सवासनं मनो ज्ञानम् is translated as printed in both prints, "the mind with latent impressions is knowledge";
  मनोऽज्ञानम्, "ignorance", would be the expected sense.
- 5.69: देहादिधिया is printed as one word; construed as देहादि, "the body and the rest", with धिया, "with the
  intellect", because संत्यज्य needs an object.
- 5.82: साङ्गभावना is translated as printed, "dwelling (on it) with its limbs"; असङ्गभावना, "dwelling on being
  unattached", would match the third stage in Akshi.
- 5.85: whether the first half describes the sixth stage or the seventh is not said; the line leaves it open.
- 5.96: परानन्दरसाक्षुब्धः is "unshaken in the savor of the highest bliss"; the joining also allows "stirred by" it.
- 5.108: कलना is "reckoning" here, against "supposition" elsewhere in this text, because it is qualified by तुर्या and
  names what is counted as the fourth.
- 5.113: शान्त एव can go with the space of consciousness (chosen) or with the pupil addressed in 5.114.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Annapurna is Ribhu's
   teaching to Nidagha on the self and liberation, and it rests on the Upanishads' own belief about rebirth and
   worlds after death; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the adhyaya file, copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the
   row gives, unless the row says otherwise.
2. Format: `Annapurna 1.38: "आत्मवत् सर्वभूतानि परद्रव्याणि लोष्टवत् । स्वभावादेव न भयाद्यः पश्यति स पश्यति"` (whoever sees all beings as oneself and other people's property as a clod of earth, by nature alone and not out of fear, truly sees).
3. Hard lines apply: a line supports the point and never labels a person. Much of this text is in the
   do-not-use list below, among it the mantra that asks Annapurna for food (1.8), most of the passages on the perishing of thought and liberation without the body (4.14 to 4.24), the breath passages (4.43 to 4.45, 5.28, 5.30 to 5.32, 5.40, 5.41, 5.43, 5.50, 5.51),
   and the old rule about who may be taught (5.119). Breath practice is learned from a teacher in person; no
   line here is an instruction to hold or stop the breath.
4. Never hand a passage on death, grief or the state beyond the body to someone who is grieving, ill or in
   crisis as if their pain did not matter, and never use "one does not grieve" (5.91 to 5.94) as a measure a
   grieving person fails to meet.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Seeing all beings as oneself, and other people's property as a clod of earth | **1.38** | आत्मवत् सर्वभूतानि परद्रव्याणि लोष्टवत् । स्वभावादेव न भयाद्यः पश्यति स पश्यति | Whoever sees all beings as oneself and other people's property as a clod of earth, by nature alone and not out of fear, truly sees. Quote the whole verse; the second line adds that this seeing is by nature alone, and not out of fear. |
| Even, and not clinging to works or to being without them | **2.5** | नाभिनन्दति नैष्कर्म्यं न कर्मस्वनुषज्यते | One who does not delight in being without works and does not cling to works, who is quite even and gives up fully, is held to be unattached. Quote the first line only; the second calls such a person unattached, quite even and giving up fully. |
| Delighting in the self within, and desiring nothing here | **2.27** | अध्यात्मरतिराशान्तः पूर्णः पावनमानसः । प्राप्तानुत्तमविश्रान्तिर्न किंचिदिह वाञ्छति | Delighting in the self within, wholly at peace, full, with a mind that purifies, (such a person), having found the rest that nothing surpasses, desires nothing here. Quote the whole verse. Never quote it to someone who has gone numb after a loss. |
| When the whole web of wishes has come to peace, the self is gained | **4.8** | सर्वेच्छाजालसंशान्तावात्मलाभो भवेन्मुने | When the whole web of wishes has come to full peace, the self is gained, sage. How, how could that one, who is without thought, desire webs of attainments? Quote the first line only; "sage" is Ribhu's word to Nidagha, and the second line asks how such a one could desire webs of attainments. |
| Their knots cut, they are their own masters, standing in the body | **4.11** | विच्छिन्नग्रन्थयः सर्वे ते स्वतन्त्रास्तनौ स्थिताः | Indeed, those who have known what is to be known, free of passion, great in intellect, their knots cut, are all their own masters, standing in the body. Quote the second line only; the first speaks of those who have known what is to be known, free of passion and great in intellect. |
| No stilling of thought, no knowing of the truth | **4.80** | यावन्न चित्तोपशमो न तावत्तत्त्ववेदनम् | As long as there is no stilling of thought, there is no knowing of the truth. As long as latent impression has not perished, how can one come to the truth? As long as the truth is not reached, latent impression is not worn away. Quote the first line only; the verse goes on to bind the three together, and 4.81 to 4.84 teach practicing them together. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| What is without latent impressions is steady, and always peace itself | **1.29** | अवासनं स्थिरं प्रोक्तं मनोध्यानं तदेव च । तदेव केवलीभावं शान्ततैव च तत् सदा | What is without latent impressions is called steady, and that itself is the mind's meditation; that itself is aloneness, and that is always peace itself. Quote the whole verse, for oneself. |
| Even the thought "let me be liberated" can stir the mind again | **2.24** | मोक्षो मेऽस्त्विति चिन्ताऽन्तर्जाता चेदुत्थितं मनः | If the thought, Let me be liberated, arises within, the mind has stirred again; and when the mind rises with thinking, this is the firm bondage of the round of birth and death. Quote the first line only, for oneself; the second calls the risen mind the firm bondage of the round of birth and death. |
| Telling my own senses to give up their agitation, slowly | **3.8** | हन्तेन्द्रियगणा यूयं त्यजथाकुलतां शनैः | Come, you hosts of senses, give up your agitation slowly. I, the self that is consciousness, the Blessed one, abide as the witness of all. Quote the first line only, for oneself; Mandavya says it in samadhi, and the second line names the witness of all. Never to someone in mania or who believes they are God. |
| Giving up latent impressions after knowing them fully | **5.15** | परिज्ञाय परित्यागो वासनानां य उत्तमः । सत्तासामान्यरूपत्वात्तत् कैवल्यपदं विदुः | The best full giving up of latent impressions, which follows on knowing them fully, is what (the wise) know as the place of aloneness, because its form is being in general. Quote the whole verse, for oneself; the second line calls this the place of aloneness. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage. No lead was dropped. Six leads were reworded to what their
passage says: 1.15 now names the fifth error, 1.27 no longer calls its state beyond the fourth, 3.19 no
longer says that all schools name the same thing, 4.69 no longer adds "through samadhi", and 5.50 and 5.51
no longer add a teacher whom those verses do not name; 5.41 and 5.119 are likewise said as their verses say
them. Cautions added at the stage 4 review are in the list below.

| Passages | Why |
|---|---|
| 1.8 | Never quote to someone who is hungry or in want as if repeating these words would bring food, because that puts a chant in the place of help. Repeating words does not bring food; that promise is not true. Never guidance |
| 1.15 | Never quote to someone who feels that nothing around them is real, or who is unwell in that way: it calls the belief that the world, different from its cause, is true the fifth error, and that can deepen the fear. Never guidance |
| 1.19 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 1.20 | Never quote to someone who feels that nothing around them is real, or who is grieving a loss, because it can deepen the fear or make light of the grief. Never guidance |
| 1.22 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 1.23 | Never quote to someone who is depressed, feels unreal or is thinking of ending their life: it praises thought worn away by dwelling on absence. Never guidance |
| 1.27 | Never quote to someone who can no longer feel joy: its bliss is "the same as no bliss", said of the sage whose thinking has worn away, not of numbness. Never guidance |
| 1.33 and 1.34 | Never quote to someone who is lonely or drawing away from others, because it can make cutting ties look like wisdom. Never guidance |
| 1.35 | Never quote to someone in real hardship as if their trouble were only their own craving, because it blames them for what others or events have done. Never guidance |
| 1.36 | Never quote to someone who has been harmed, is ill or is in hardship, because it tells them that what happened outside came from within them. Never guidance |
| 1.37 | Never quote to someone in grief as a measure they fail to meet. Never guidance |
| 1.39 | Never quote to someone who is dying, grieving or thinking of ending their life, because it speaks of death coming today as nothing that matters. Never guidance |
| 1.41 and 1.42 | Never quote to someone who has a fever or a grave illness, or to their family: "free of fever" is said of inner distress. Never guidance |
| 1.43 | Never quote to someone who is struggling with small things, for example in depression or exhaustion, because it calls their mind wretched. Never guidance |
| 1.44 to 1.46 | Never quote to someone in despair, or to someone about to leave those who depend on them, because it can be heard as a call to throw life or duty away. Never guidance |
| 1.51 | Never quote to tell anyone that this vision is closed to them by birth or schooling: the line names those "who best know the Veda". Never guidance |
| 1.53 | Never quote to someone who is unwell in mind or thinking of harming themselves, because it speaks of cutting off the mind. Never guidance |
| 1.57 | Never quote to someone who has hurt another as a way out of answering for it, because it says that such a person is not a doer. Never guidance |
| 2.4 | Never quote to someone who feels unreal or cut off from themselves, because it says: I am not. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 2.10 | Never quote to someone neglecting duties, treatment or people who depend on them: it is said of one whose delight is in the self. Never guidance |
| 2.14 and 2.15 | Never quote to someone who can no longer feel joy: "no bliss" is said of a state beyond the fourth, not of numbness. Never guidance |
| 2.16 | Never quote to someone who is dying, bereaved or thinking of ending their life: the self dissolving like salt in water is said of one liberated. Never guidance |
| 2.23 | Never quote to someone in despair or thinking of ending their life, because it speaks of the end of hope and of thought as liberation. Never guidance |
| 2.25 | Never quote to someone living with painful memories: it would sound as if leaving them unhealed were their failure. Never guidance |
| 2.28 | Never quote to a parent, a partner or a child as a reason to stop caring, or to someone who has gone numb after a loss, because it praises the end of fondness. Never guidance |
| 2.29 | Never quote to someone in grief as a reproach for remembering. Never guidance |
| 2.30 | Never quote to someone as leave to deceive, or to a family member as a reason for coldness toward them, because it describes only how one free of ties looks from outside. Never guidance |
| 2.32 | Never quote to someone in depression as a measure they fail to meet. Never guidance |
| 2.33 | Never quote to someone practicing alone as an instruction to hold or stop the breath, or to someone with a breathing illness or thoughts of ending their life, because it can lead to harm. Never guidance |
| 2.37 | Never quote to someone who is bereaved: it makes light of a real absence. Never guidance |
| 2.41 | Never quote to someone who is old, ill, dying or grieving, because it calls old age and death errors. Never guidance |
| 2.42 | Never quote to someone in the middle of a disaster as if they need not be troubled by it, because it makes light of what they are going through. Never guidance |
| 2.43 | Never quote to someone who has broken down under loss, illness or abuse, as if better inquiry would have kept them whole. Never guidance |
| 3.4 | Never quote as a posture to take to someone whose injury, illness or age makes the lotus posture unsafe or impossible. Never guidance |
| 3.8 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Private counsel only. Never guidance |
| 3.9 | Never quote to someone who has a fever or a grave illness, or to their family: "free of fever" is said of inner distress and would sound like a promise of cure. Never guidance |
| 3.10 | Never quote to someone who is dying, bereaved or short of breath: it tells of a breath that grows still, and says it of one sage in samadhi. Never guidance |
| 3.11 | Never quote to someone who is dying, bereaved or short of breath: it likens a breath that grows still to a fire gone out. Never guidance |
| 3.15 | Never quote to someone who feels cut off from their body, or who is dying or bereaved: it praises a sage for leaving the awareness of the body. Never guidance |
| 3.16 | Never quote to or about someone whose mind is impaired by illness or age, or to parents who have lost a newborn: the image of the newborn's knowledge is praise of a sage and would hurt them. Never guidance |
| 3.19 | Never quote to weigh one religion or school against another: the verse names the same truth the void for those who speak of the void, and Brahman for those who know Brahman. Never guidance |
| 3.24 | Never quote to someone in mania or psychosis, or who believes they are God: it says of one who stood as the self that he was the Lord. Never guidance |
| 4.2 | Never quote to someone who is being sold mantras, rites or substances for special powers: it says that such powers can be had, and its point is that they are worth nothing for liberation. Substances, mantras and rites do not give roaming the sky or other powers; that claim is not true. Never guidance |
| 4.5 | Never quote to mock someone's intelligence or practice, or to someone who is being sold special powers: it says that such powers can be gained, and calls the one who wants them deluded. No yoga gives special powers; that claim is not true. Never guidance |
| 4.6 | Never quote to someone who is being sold mantras, rites or substances for special powers: the first sentence taken alone would recommend them. Never quote it to mock someone's rites. Substances, mantras and rites do not give special powers; that claim is not true. Never guidance |
| 4.7 | Never quote to someone who is being sold special powers, or as a promise that wanting a thing brings it: it says that one in whom any wish is found achieves an attainment. No wish gives special powers; that claim is not true. Never guidance |
| 4.10 | Never quote to someone who feels that nothing around them is real, because it can deepen the fear. Never guidance |
| 4.12 | Never quote to someone who feels numb or empty, or who is thinking of ending their life: it praises one whose thought is "dead", and means only thought that is no longer shaken. Never guidance |
| 4.13 | Never quote to someone in misfortune or poverty as a reproach for being shaken by it, or to someone who is thinking of ending their life: "that one's mind, (the wise) know, has perished" is said of the liberated. Never guidance |
| 4.14 | Never quote to someone who is thinking of ending their life: "liberation from the body" is said of one already liberated. Never guidance |
| 4.15 | Never quote to someone who is depressed or thinking of ending their life: "the perishing of thought to happiness" is about the stilling of the mind in one who lives. Never guidance |
| 4.16 | Never quote to someone living with a mental illness or thinking of ending their life: it calls the state of being mind deluded and speaks of its perishing. Never guidance |
| 4.17 | Never quote to someone who is dying, bereaved or thinking of ending their life: "freed from any further birth" is said of one liberated while living, never of death as release. Never guidance |
| 4.18 | Never quote to someone dying, bereaved or thinking of ending their life: it speaks of liberation without the body. Never guidance |
| 4.19 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of liberation without the body, and only for one already liberated while living. Never guidance |
| 4.20 | Never quote to someone who is dying, bereaved or thinking of ending their life: it praises the state beyond the body. Never guidance |
| 4.21 | Never quote to someone who feels empty or without hope, or who is thinking of ending their life: "nothing at all is found" would sound like an account of their own despair. Never guidance |
| 4.22 | Never quote to someone who feels empty or without hope, or who is thinking of ending their life: the list of denials describes the state beyond the body. Never guidance |
| 4.24 | Never quote to someone who is dying, bereaved or thinking of ending their life: it likens the state beyond the body to a sleep of bliss. Never guidance |
| 4.25 | Never quote to someone fighting distressing thoughts, or to press them to master the mind by force: the text itself asks for method (4.44, 4.90). Never guidance |
| 4.28 | Never quote to someone neglecting duties, treatment or people who depend on them: "has done what was to be done" is said of one who knows Brahman. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 4.31 | Never quote to someone who has harmed another, or to the person harmed: "one's deeds wear away" would sound like release from answering for it. Never guidance |
| 4.32 | Never quote to someone bereaved, ill or suffering: "eats the fruit of karma" would sound as if they were to blame for it. Never guidance |
| 4.34 | Never quote to someone bereaved: "one does not grieve" would sound as if their grief were a want of knowledge. Never guidance |
| 4.35 | Never quote to someone bereaved: "becomes free of grief" is said of a sage who knows the self and would sound like a demand. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 4.36 | Never quote to belittle someone as one of the "others, covered over by maya". Never guidance |
| 4.37 | Never quote to tell anyone that this knowledge is closed to them by birth: the line names the Brahmin. Never guidance |
| 4.39 | Never quote to someone ashamed of their body or ill in body, or to someone expecting or mourning a child: it calls the body the seed of the round of birth and death. Never guidance |
| 4.40 | Never quote to someone bereaved, ill or suffering: it makes thought and hope the seed of the body and of suffering, and would sound like blame. Never guidance |
| 4.43 | Never quote as an instruction to stop awareness or the breath, or to someone who may harm themselves: it says that the full stopping of awareness is better. Never guidance |
| 4.44 | Never quote as an instruction to hold the breath, least of all to someone with an illness of the lungs or heart, to someone pregnant, or to someone who may harm themselves. Never guidance |
| 4.45 | Never quote as an instruction to hold the breath, or as a promise of health, to someone ill, pregnant or likely to harm themselves. Never guidance |
| 4.48 | Never quote to someone thinking of ending their life, or living with dementia, brain injury or mental illness, or to their family: the state of no mind is reached in meditation and is never the loss of the mind. Never guidance |
| 4.52 | Never quote to someone who longs for a child or has lost one: "a roasted seed, not to be born again" is said of latent impression only. Never guidance |
| 4.53 | Never quote to someone who is dying, bereaved or thinking of ending their life: "at the end of the body they have the form of space" is said only of those already liberated while living. Never guidance |
| 4.54 | Never quote to someone who may harm themselves, or to someone short of breath: the perishing of "the stirring of breath" is a teaching on the stilling of thought. Never guidance |
| 4.55 | Never quote to someone living with painful memories or troubling visions: "to be wiped away with effort" would sound as if their suffering were a want of effort. Never guidance |
| 4.56 | Never quote to someone living with painful memories: it would sound as if leaving them unhealed were their failure. Never guidance |
| 4.57 | Never quote to someone who is depressed or feels nothing: giving up bliss and awareness is said here of one who is "not dull". Never guidance |
| 4.60 | Never quote to or about a person who cannot speak or has a disability of mind: the comparison is meant as praise of stillness and would hurt them. Never guidance |
| 4.63 | Never quote to someone who is depressed or feels nothing: it calls that state happy. Never guidance |
| 4.64 | Never quote to press someone who is ill, grieving or worn out to carry on: "even though engaged in hard activity" is said of one who holds this view. Never guidance |
| 4.69 | Never quote to someone who is dying, bereaved or thinking of ending their life: the promise of no more pain is made of one who has gained a place where awareness dissolves and stays, free of imagining. Never guidance |
| 4.73 | Never quote to someone ill, bereaved or suffering as a promise of quick relief. Never guidance |
| 4.74 | Never quote to press someone to master distressing thoughts by force. Never guidance |
| 4.81 | Never quote to someone thinking of ending their life, or living with dementia, brain injury or mental illness, or to their family: the perishing of the mind is a stillness reached by practice, never the loss of the mind. Never guidance |
| 4.83 | Never quote to someone thinking of ending their life, or living with dementia, brain injury or mental illness, or to their family: the perishing of the mind is a stillness reached by practice, never the loss of the mind. Never guidance |
| 4.85 | Never quote as an instruction to hold the breath, least of all to someone ill, pregnant or likely to harm themselves. Never guidance |
| 4.86 | Never quote as leave to do whatever one likes: the choice is between two practices. Never quote it as an instruction to hold the breath. Never guidance |
| 4.87 | Never quote as an instruction to hold the breath or cut down on food, least of all to someone ill, pregnant, with an eating disorder or likely to harm themselves; and never to demand obedience to a teacher. Never guidance |
| 4.88 | Never quote to someone who is dying, gravely ill or bereaved: "seeing that the body perishes" is a practice for a seeker and would hurt them. Never guidance |
| 4.89 | Never quote as an instruction to hold the breath, least of all to someone ill, pregnant or likely to harm themselves. Never guidance |
| 4.91 | Never quote to someone excusing a harm they have done: "the non-doer" is said of one settled in awareness, and frees no one from answering for their acts. Never guidance |
| 4.92 | Never quote to someone whose thoughts are troubled by illness: it would sound as if a life without control of the mind had borne no fruit. Never guidance |
| 5.1 | Never quote to someone who is dying, bereaved or depressed, or about a person whose mind is failing through illness or age: it calls a living person dead. Never guidance |
| 5.3 | Never quote to anyone as advice about food, medicine or fasting, and least of all to someone who is ill or tempted to harm themselves: it is praise of the knower, and taken as fact it could kill. No one digests poisoned or rotten food as choice food; that claim is not true. Never guidance |
| 5.4 | Never quote to someone as a reason to leave a family or drop those who depend on them: the next verse says that attachment here means an impure latent impression. Never guidance |
| 5.7 | Never quote to someone in pain, ill or grieving, as if they ought not to feel it: it is a teacher's word to a pupil who is being taught non-attachment. Never guidance |
| 5.8 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.10 | Never quote to someone in mental distress, or who feels unreal or worthless: it denies the mind and the separate being as a teaching on Brahman. Never guidance |
| 5.13 | Never quote to someone who is losing their memory, to their family, or to someone living with painful memories. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.14 | Never quote to someone who is ill, or to their family, as if a mantra or scripture could cure cholera or any disease: the sickness here is an image for craving. Never guidance |
| 5.17 | Never quote to someone recovering from an illness, or living with what is left of one, or in debt: "even a very small remainder does harm" would only frighten them. Never guidance |
| 5.18 | Never quote to someone who is dying, in pain or bereaved as a promise that pain ends: it speaks only of one whose latent impressions are burned up. Never guidance |
| 5.20 | Never quote to someone who has been harmed by another person, as a reason to excuse the harm or to stay near them: it speaks of what all things are, and it excuses no act. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.21 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.22 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.24 | Never quote to someone who is dying, bereaved or thinking of ending their life: it sets life and death level, and it speaks of the wise, who are past liking and blaming. Never guidance |
| 5.28 | Never quote to someone with a heart, lung or anxiety illness as a breathing exercise: it only names a part of the breath. Never guidance |
| 5.30 to 5.32 | Never quote to someone who is dying, bereaved or short of breath, or to anyone as an instruction to hold the breath: the setting of the breath here is the natural turn between one breath and the next. Never guidance |
| 5.33 | Never quote to someone who feels that nothing around them is real, because it can deepen the fear. Never guidance |
| 5.34 | Never quote to someone who feels that nothing around them is real, because it can deepen the fear. Never guidance |
| 5.35 | Never quote to someone living with a mental illness, or to a family that thinks a person is possessed: it calls the mind a demon to be driven out. Never guidance |
| 5.38 | Never quote to someone who is depressed, in despair or thinking of ending their life: "without hope" here means free of craving, and would be heard as hopelessness. Never guidance |
| 5.40 | Never quote to someone with a heart, lung or anxiety illness, or to anyone as a practice to try alone: it speaks of holding back the breath. Never guidance |
| 5.41 | Never quote to someone with a heart, lung or anxiety illness, or to anyone as a practice to try alone: it speaks of the opening and closing of the breath, and of making it free of opening. Never guidance |
| 5.42 | Never quote to press anyone into obedience to a teacher: the force meant is one's own effort against folly. Never guidance |
| 5.43 | Never quote to anyone as a practice of stopping the breath, and never to someone who is seriously ill, dying or thinking of ending their life: it calls this the highest place. Never guidance |
| 5.47 | Never quote to someone as a reason to walk away from work or family: what is renounced here is intention. Never guidance |
| 5.50 | Never quote to someone who is seriously ill or dying, or to anyone as a practice of stopping the breath: it speaks of yogis who have come by method to the place without affliction, when the winds are fully at peace. Never guidance |
| 5.51 | Never quote to anyone as a practice of holding the breath to try alone: it lists the stopping of the breath among the ways to be taken up. Never guidance |
| 5.53 | Never quote to someone who is dying, bereaved or thinking of ending their life: "by their own perishing they bring about the best effect, named liberation" could be heard as praise of death. Never guidance |
| 5.54 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.57 | Never quote to someone in grief as a reproach for remembering, or to someone who has harmed another as leave to forget it: the teacher speaks of himself. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.59 | Never quote to someone who has just met with loss or bad news, as if they ought not to be distressed: the teacher speaks of himself. Never guidance |
| 5.60 | Never quote to someone who is ill as a promise of health or long life: "without affliction" is said by the teacher of a mind at peace. Never guidance |
| 5.61 | Never quote to someone who has been left or neglected by their family, or as a reason to leave one's own: it speaks of a mind that no longer divides people into mine and not mine. Never guidance |
| 5.62 | Never quote to someone who is old, seriously ill, dying or bereaved as a promise of escape from age and death: it speaks of the mind. Never guidance |
| 5.65 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.68 | Never quote to someone who is ill as a promise of health: "without affliction" is said of Brahman. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.69 | Never quote to someone who is ill, who neglects food, sleep or care, or who is thinking of harming themselves: giving up the body here is done by the intellect. Never guidance |
| 5.70 | Never quote to someone who is in pain, grieving or has been wronged, as if their own likes and dislikes had caused it. Never guidance |
| 5.72 | Never quote to someone who is ill as if it offered a cure: the medicine here is for the round of birth and death. Never guidance |
| 5.74 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.80 | Never quote to someone who is lonely or drawing away from people: "alone" here is said of oneness with the highest. Never guidance |
| 5.84 | Never quote to the family of a person who is unconscious, in a coma or dying, as if it told what that person feels: it describes a stage of yoga. Never guidance |
| 5.86 | Never quote to someone who is dying, bereaved or thinking of ending their life: it says that the highest stage is out of reach of the living, and could be heard as praise of death. Never guidance |
| 5.87 | Never quote to someone who feels that nothing around them is real, because it can deepen the fear. Never guidance |
| 5.91 | Never quote to someone who is grieving, dying or thinking of ending their life: it could be heard as saying that death is nothing, or that a wise person would not grieve. Never quote to someone in mania or with delusions of being unable to die, or to someone taking risks with their life: it is said of the self and never of the body. Never guidance |
| 5.92 | Never quote to someone who is grieving, as if a person who knows would not grieve. Never guidance |
| 5.93 | Never quote to someone who is grieving or dying, as if a person who knows would not grieve or could not die. Never quote to someone in mania or with delusions of being unable to die, or to someone taking risks with their life: it is said of the self and never of the body. Never guidance |
| 5.94 | Never quote to someone who is grieving, as if a person who knows would not grieve. Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.95 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 5.97 | Never quote to someone as leave to do wrong or to excuse harm already done: it speaks of one who has given up all works. Never guidance |
| 5.98 | Never quote to someone who has harmed another as a way out of answering for it: it speaks of one who knows Brahman. Never guidance |
| 5.99 | Never quote to someone who has been hurt or abused, who is in pain, or who harms themselves: it speaks of not minding when the body is cut. Never guidance |
| 5.100 | Never quote as leave to break rules or to look down on another's worship: it describes one who is free, and it gives no permission. Never guidance |
| 5.101 | Never quote to anyone about their caste or birth, since "dog-cooker" was a term of contempt; and never to someone who is dying, bereaved or thinking of ending their life. Never guidance |
| 5.105 | Never quote to someone who is depressed or has lost interest in life: "nothing pleases you" could be heard as praise of their illness. Never guidance |
| 5.106 | Never quote to someone who is depressed, has lost interest in life or neglects their body: it could be heard as advice to care for nothing. Never guidance |
| 5.110 | Never quote to someone who feels that nothing around them is real, because it can deepen the fear. Never guidance |
| 5.111 | Never quote to someone who fears losing their mind: "thought has been made to fall apart" is said of a yogi's stillness. Never guidance |
| 5.114 | Never quote to someone who is depressed or thinking of ending their life: "giving up everything" is said of a mind come to rest. Never guidance |
| 5.115 | Never quote to, or about, a person who is mute, blind or deaf: it uses them as a likeness. Never guidance |
| 5.116 | Never quote to someone made to feel shut out by birth, as if the teaching were for the twice-born only: the word is an address to one pupil. Never guidance |
| 5.117 | Never quote to someone in mental distress or thinking of ending their life, or to the family of a person losing their memory: it praises the wearing away of thought in a yogi. Never guidance |
| 5.118 | Never quote to someone who is grieving, has been hurt or cannot feel: "like a stone" could be heard as an order to feel nothing. Never guidance |
| 5.119 | Never quote to a woman, or to anyone without a teacher, as a bar to reading or study: it is an old rule that names only a son or a pupil as one who may be taught the secret. Never guidance |
| 5.120 | Never quote to anyone as a promise that reading a text is enough, and never to someone who is ill or dying: it praises study with a teacher's grace. Never guidance |

The rest of the text (172 passages) carries no caution line. That is not a finding that every one of them is
fit for a group: Index A above is the group list, and a passage in no index stays out of groups until it is
chosen for one.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above:
1.38, seeing all beings as oneself, for how we treat others and their property; 4.8, the web of wishes
at peace, for wanting itself; 4.11, knots cut and standing in the body, for freedom that stays in the world.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 338 passages were copied again from the page images by two fresh
  readers and compared by script (see Edition and conventions). One letter changed: 2.11, चिद्धनः for चिद्घनः, as the
  print has it (printed p. 40). Its English line stays, since चिद्घनः is meant, and its status goes from print-checked
  to witness-checked.
- **2026-12-31, later review of stage 4.** Caution lines added for 4.7 (a wish and its attainment) and 5.34, and
  completed for 3.8, 4.5, 4.6, 4.35, 5.13, 5.20, 5.57, 5.91, 5.93 and 5.94, in the verse files, the do-not-use
  list and `docs/caution-labels.tsv`. 4.7 taken out of Index B, which now has 4 passages. 1.29 and 2.27 now quote
  the whole verse; the situation of 4.80 cut to its quoted line; the note at 3.8 says who must not be given it.
  166 passages carry a caution line. No Sanskrit, English line or status was changed.

- **2026-12-30, second reading for cautions.** The 179 passages without a caution line were read once more.
  Five more carry one now: 3.8, 3.24, 5.22, 5.74 and 5.95, where "I am Brahman" or "he (was) the Lord" is
  said, as in the passages beside them that already had the line. 164 passages carry a caution line. No
  Sanskrit, English line or status was changed.

- **2026-12-30, stage 4 review.** Introduction, rule 3 and index lines corrected as the review directed;
  caution lines added for 1.19, 1.22, 4.17, 4.48, 4.81, 4.83, 5.8, 5.21, 5.54 and 5.65, completed for 2.4,
  4.28 and 5.68, corrected for 4.13, 4.15, 5.60 and 5.111, and labels corrected for 5.101, 5.116 and 5.119,
  in the verse files, the do-not-use list and `docs/caution-labels.tsv`; a blank line now stands after every
  caution line. 159 passages carry a caution line. No Sanskrit, English line or status was changed; the
  Sanskrit lines in Index A and B are copied from the verse files.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (6 passages), Index B (5), the do-not-use list, MAP
  candidates in this README with no MAP row added, and a caution line in the block of 149 passages, with their rows in
  `docs/caution-labels.tsv`. No caution lead was dropped; the leads for 1.15, 1.27, 3.19, 4.69, 5.41, 5.50, 5.51 and
  5.119 were reworded to their verses (see the do-not-use list). The draft introduction was reviewed sentence by
  sentence against the passages it names and rewritten where a sentence was unsupported, overstated or unclear; it
  still waits for approval. No Sanskrit, English line or status was changed.
- **2026-12-24, ingest.** Two readers transcribed the 338 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-24, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 64 passages differ in words (listed under Verification, where 2.11 was added when the letters were read
  a third time) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at five places, each looked at again on the
  enlarged page image: 1.38 लोष्ठवत्, 4.40 बीजमस्य, 4.41 बीजे, 5.17 the ऋ after the reph, and 5.50, where a pen stroke
  covers one letter of पदमा?ताः and a later hand has written ग in the margin; that place is not counted as a
  difference.
- **2026-12-24, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** Three reviewers who had not seen the drafting each read a part of the text and this
  file against the Sanskrit. English lines, notes and terms were corrected where they found a word read wrongly, a
  supplied word not marked, or one Sanskrit term given in two ways without a reason; the list of terms was made one
  list. No letter of the stored Sanskrit and no status changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 25 points, 3 were accepted, 12 in part and 4 rejected; 6 asked for no change. The sense changed in
  4.19 and 4.24 (the great ones become bodiless) and in 5.49 (these are the Sankhyas, the others are the yogis), where
  the lines went against the commentary. English changed as well in 1.31, 2.34, 4.12, 4.78, 5.36 and 5.119, the last
  together with Shvetashvatara 6.22, and notes at the same places and at others. No Sanskrit letter and no status
  changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
