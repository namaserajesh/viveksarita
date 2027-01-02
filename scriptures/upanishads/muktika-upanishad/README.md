# Muktika Upanishad: the whole text

The *Muktika Upanishad*: 137 passages in two adhyayas, 129 of verse and eight of prose, all stored in one file, [`muktika.md`](muktika.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-24, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-24 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-24: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the Corrections log). The text is registered
in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text मुक्तिकोपनिषत्, so the registry's Devanagari title is मुक्तिकोपनिषत्. The 1925
print adds ॥ ११२ ॥, its number in that book, where it is the last text, and closes it इति शुक्लयजुर्वेदगता
मुक्तिकोपनिषत्समाप्ता. The Adyar print has no closing line that names the text, which ends with ॐसत्यमित्युपनिषत्,
followed only by the closing line of the adhyaya; the closing line of the commentary counts it number 108. The text
names itself, as मुक्तिका, last in its own list of the hundred and eight Upanishads (1.1.39) and among those of the
White Yajurveda (1.2.2).

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Muktika Upanishad is a dialogue in which Rama teaches Hanuman the kinds of liberation and names one hundred and eight Upanishads (1.1.4 to 1.1.6, 1.1.30 to 1.1.39). Maruti asks Rama to tell him that by which he may be freed from the bondage of worldly existence (1.1.4 to
> 1.1.6). Rama points him to the Vedanta (the teaching at the end of the Veda), which stands in the Veda as oil in sesame seeds (1.1.7 to 1.1.9), and
> says that each branch of the four Vedas has its Upanishad (1.1.11 to 1.1.14). Liberation is then said to be of
> four kinds, sharing Rama's world, sharing his form, nearness to him and union with him, coming about through
> meditating on him (1.1.17 to 1.1.25); the liberation of aloneness, by contrast, is reached by reading the
> Mandukya, or the ten, or the thirty-two, until knowledge is firm (1.1.26 to 1.1.28); the hundred and eight are for one who wishes for liberation without the body (1.1.29). Rama names the hundred and eight in order (1.1.30 to 1.1.39), says how they are received and to whom
> they may and may not be given (1.1.40 to 1.1.52), and gives the peace chant for each Veda's group (1.2.1 to
> 1.2.5). The first adhyaya (chapter) ends by saying that the liberation of aloneness comes by knowledge alone (1.2.7).
>
> The second adhyaya asks what liberation while living and liberation without the body are, and how they are
> reached (2.1.1). The answer is a person's own effort in three practices followed together for long: wearing
> away latent impressions (the traces past experience leaves in the mind), understanding, and the perishing of the mind (2.2.10 to 2.2.15). Then come the two
> forms of the perishing of thought, with form and without form (2.2.32 and 2.2.35), ways of conquering the
> mind, with a warning against mere force (2.2.38 to 2.2.50), breath and samadhi (deep stillness of thought) (2.2.51 to 2.2.56), and latent
> impression itself, pure and impure (2.2.57 to 2.2.71). The text closes with Rama's formless nature, words to
> dwell on as one's own self, and liberation without the body (2.2.72 to 2.2.77). It promises liberation to one who dies in Kashi (the city of Varanasi) (1.1.19 to 1.1.21), and we do not promise that; gives its teaching to the twice-born (men of the three upper classes, by the old rule) and withholds it from others it names (1.1.42, 1.1.47, 1.1.48), and calls the body utterly impure (2.2.67); no body is utterly impure, and that claim is not true. It says that hearing the hundred and eight once cuts away the whole flood of evil (1.1.44); hearing a text does not undo a wrong, and that promise is not true.

## Numbering

By adhyaya, section and passage (`Muktika 1.1.30`). The Adyar print divides the first adhyaya into two khandas and
starts its numbers again in each: verses 1 to 52, which are 1.1.1 to 1.1.52 here, and prose passages 1 to 7, which are
1.2.1 to 1.2.7. It names no khanda in the second adhyaya, but numbers the opening prose ॥ १-१ ॥ and then starts again
at 1 with the verses, 1 to 77. Here that prose is 2.1.1 and the verses are 2.2.1 to 2.2.77, so the split of the second
adhyaya is ours. The print sets no number after 1.1.32, 1.1.52 and 2.2.72 (after 1.1.32, at the foot of a page, no
danda shows either); each is numbered by its place. At 2.2.77 it sets the number before the closing words
ॐसत्यमित्युपनिषत्, and here the number is written after them. The 1925 Nirnaya Sagar print numbers the first 49
verses, the prose of 1.2.1 to 1.2.5 and most verses of the second adhyaya with the same figures, but it has no khanda
labels, runs 1.1.50 to 1.1.52 together under ॥ १ ॥, leaves 1.2.6, 1.2.7, 2.1.1 and 2.2.77 unnumbered, and cuts the
verses differently at 2.2.33, 2.2.34, 2.2.36 to 2.2.39, 2.2.62 and 2.2.63, so its numbers cannot be used. Many
sentences run on from one verse into the next, for example 1.1.1 through to 1.1.4, 1.1.14 into 1.1.15, 1.1.18 into
1.1.19, 2.2.3 through to 2.2.6 and 2.2.43 into 2.2.44.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 345 to 356, 358 to 372 and 375. It is chosen as the base because it marks the two khandas of
  the first adhyaya and numbers every passage but three, while the 1925 Nirnaya Sagar print has no khanda labels,
  leaves the prose of 1.2.6, 1.2.7 and 2.1.1 unnumbered and runs 1.1.50 to 1.1.52 together as one passage.
- **The scan.** Read from archive.org `wg1243`, leaves n378 to n389, n391 to n403 and n406 (leaf = printed page plus
  33 up to printed p. 365 and plus 31 from printed p. 368 on). Both readers opened the title page first. That scan
  lacks printed pp. 366 and 367 of this text, read in a second scan of the same print, archive.org `dli.ernet.326036`,
  leaves n400 and n401, and each Check line that rests on it says so.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 137 passages but two, looked at again on the enlarged page image: in
  1.1.28 one reader keyed द्वात्रिंशाख्योषनिषदं and the other द्वात्रिंशाख्योपनिषदं, and द्वात्रिंशाख्योपनिषदं is
  stored, where प and ष differ only by a faint cross-stroke in this worn type, and the witness has प; in 2.2.59 one
  reader keyed मद्वस्त्विति and the other सद्वस्त्विति, and सद्वस्त्विति is stored, where the letter स is worn to the
  shape of म in संपश्यति and वासना on the same page, and the witness has स.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 137 passages again from the enlarged page
  images, told to write the misprints too, and a script compared every letter with the stored text. Every passage was
  read, printed pp. 366 and 367 in the second scan named above. Where the reading differed from the stored text,
  another fresh reader looked at the page again without being told which reading is stored. One slip of type came to
  light that the first two readers had put right without noticing: the print has क्कचित् for क्वचित् in 2.2.14. The
  stored letter stays, the Check line names the slip, and the passage is now `witness-checked`. The द्व्य of
  अतद्व्यावृत्ति in 2.2.55 is set with a single sign that looks like द्द्य. That is this type's own form: it stands
  for द्व्य in other Upanishads of the Adyar prints too, and a real द्द्य, as in Savitri 6, is set in two pieces. Worn
  type seen again: a स that looks like म in 1.1.2, 2.2.58 and 2.2.59, and a ष that looks like प in 1.1.11 and 1.2.2.
  In 1.1.28 this reader too saw द्वात्रिंशाख्योषनिषदं.
- **No mark is supplied, and one letter is corrected with the help of the witness:** क्वचित् in 2.2.14, printed
  क्कचित्, which is no word. Everything else is the base print's.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (पूर्णमदः—इति शान्तिः), the headings of the two
  adhyayas (प्रथमोऽध्यायः, द्वितीयोऽध्यायः), the closing lines of the two khandas and the two adhyayas (इति प्रथमः
  खण्डः, इति द्वितीयः खण्डः, इति प्रथमोऽध्यायः, इति द्वितीयोऽध्यायः), the editor's topic headings above the passages,
  the letters set in square brackets, the footnotes of variant readings, and Upanishad Brahmayogin's commentary with
  its closing lines.
- **Square brackets:** the print sets तासामेकामृचं [मृगेकाऽपि]येन in 1.1.14, त्रयमेते [एते] in 2.2.11, संकीर्ण[र्णि]ता
  in 2.2.12 and विप[म]न्यवो in 2.2.77. The brackets are the print's own suggestions and are not stored; the stored
  text has the words without them. The 1925 print reads यश्च पठते, त्रय एवं, संकीर्तिता and विपन्यवो in these places.
- **Readings that look odd, kept as printed:** शुभाशुभाम्यां in 2.2.5, where both readers saw म् although the next
  word, मार्गाभ्यां, has a clear भ्, and where the 1925 print has शुभाशुभाभ्यां; कौषितकी in 1.1.32 with a short vowel,
  though 1.2.1 has कौषीतकि; तदेतदृचाभ्युक्तम् in 2.2.77 without the avagraha that 1.1.51 has in तदेतदृचाऽभ्युक्तम्;
  and विमुक्तॐ in 2.2.73, printed as one word in both prints.
- **Long and short verses:** 2.2.21 and 2.2.39 have only one line, and 1.1.37, 2.2.16, 2.2.28, 2.2.50 and 2.2.63 have
  three. In 1.1.15 a block of commentary and a topic heading stand between the two lines, and the number comes only
  after the second; the two lines are stored together. 1.1.18, 1.1.51, 2.2.1 and 2.2.77 open with a few words of
  prose, stored with the verse, and 2.2.77 also closes with a few.
- **Worn type in the scan:** the letter स has often lost its lower stroke, so that it looks like म (in संपश्यति and
  सद्वस्त्विति in 2.2.59, for example), the inner stroke of ष is often faint, so that it looks like प, and घ is often
  filled in. The letters are given by the traces that remain and by the same letters elsewhere in the print.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 345 to 356, 358 to 372 and 375, read from the page images of archive.org `wg1243` (leaves n378 to n389, n391 to n403 and n406 and, for printed pp. 366 and 367, `dli.ernet.326036`, leaves n400 and n401) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 556 to 563 (leaves n568 to n575; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 96 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 41 (the witness differs in words, with the base kept; the reading is on the Check line; 2.2.14 is counted here because the base print has a slip of type there that the witness does not have, and 1.1.28 and 2.2.59 are counted here because the two reads of the base differed there in a letter, settled on the page) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (one letter in this text, in 2.2.13; see the Corrections log). The page or pages named for the
witness are those of its own passage that holds the words, so two neighboring passages here can name the same page
turn.

**Passages where the witness differs in words, the base kept:** 1.1.1, 1.1.4, 1.1.11, 1.1.12, 1.1.14, 1.1.19, 1.1.24,
1.1.25, 1.1.31, 1.1.32, 1.1.34, 1.1.48, 1.1.51, 1.1.52, 1.2.1, 1.2.3, 1.2.5, 1.2.6, 2.1.1, 2.2.3, 2.2.5, 2.2.8,
2.2.11, 2.2.12, 2.2.15, 2.2.17, 2.2.19, 2.2.20, 2.2.24, 2.2.26, 2.2.28, 2.2.30, 2.2.32, 2.2.49, 2.2.50, 2.2.68,
2.2.70, 2.2.72. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-24.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: वासना is "latent impression"; समाधि is "samadhi"; मुक्ति, मोक्ष, विमुक्ति is "liberation";
कैवल्यमुक्ति is "the liberation of aloneness"; जीवन्मुक्ति, जीवन्मुक्त is "liberation while living, liberated while
living"; विदेहमुक्ति, वैदेही मुक्ति, अदेहमुक्तत्व is "liberation without the body"; सालोक्य, सारूप्य, सामीप्य, सायुज्य
is "sharing (my) world, sharing (my) form, nearness (to me), union (with me)"; मनोनाश, चित्तनाश is "the perishing of
the mind, the perishing of thought"; मनस् is "mind"; चित्त, चेतस् is "thought"; बुद्धि, धी is "intellect"; अमनस्ता,
अचित्तता is "the state of no mind, the state of no thought"; भावना, भावन, भावय is "dwelling on, dwell on"; ध्यान,
उपासना is "meditation"; निदिध्यासन is "deep meditation"; ज्ञान, विद्या is "knowledge"; भजन is "worship"; शुभ, अशुभ;
शुद्ध, मलिन is "good, bad; pure, impure"; ओघ is "flood"; पाप, अघ is "evil"; पौरुष; पुरुषप्रयत्न is "human effort; a
person's effort"; प्राणस्पन्द, प्राणपरिस्पन्द is "the stirring of breath"; वृत्ति is "movement (of thought or mind)";
संकल्प is "intention"; संसार; भव is "the round of birth and death; worldly existence"; शम; उपशम; शान्ति is "stillness;
stilling or stillness; peace"; कुम्भक is "kumbhaka"; संप्रज्ञात, असंप्रज्ञात is "samprajnata, asamprajnata"; प्रारब्ध
is "karma that has begun to bear fruit; begun karma"; संवित्; चित् is "awareness; consciousness"; सच्चिदानन्द,
सच्चित्सुख is "being, consciousness and bliss; being, consciousness and happiness"; परमात्मन् is "the highest self";
स्वरूप is "own nature"; धामन्; पद is "abode; place"; वस्तु is "reality"; प्रमाण is "authority"; शान्ति (of an
Upanishad) is "peace chant"; तार is "Tara (mantra)"; द्विज is "twice-born"; हरि is "Hari; monkey"; श्री is "revered";
गुण is "quality; thread"; पठ् is "read"; तदेतदृचाऽभ्युक्तम् is "This is said in a verse"; इत्युपनिषत् is "This is the
Upanishad". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman". Words in parentheses are supplied.

**Words shared with other stored texts.** The two verses in 2.2.77, तद्विष्णोः परमं पदं and तद्विप्रासो विपन्यवो, are
also Paingala 4.30 and 4.31, stand in Skanda 14 and 15 and in Subala 6.7, and have the same English in all four texts.
The closing words of 2.2.77, ॐसत्यमित्युपनिषत्, are the whole of Paingala 4.32, with the same English, and its opening
words, तदेतदृचाभ्युक्तम्, which also open 1.1.51, are in Prashna 1.7 and Mundaka 3.2.10 too. 2.2.76 is word for word
the last two lines of Paingala 3.11, and the English is the same. The first half of 2.2.72, from
अशब्दमस्पर्शमरूपमव्ययं to यत्, is the first half of Katha 1.3.15 and of Paingala 3.12, with the same English; the
second halves differ. The second half of 2.2.5 and the first half of 2.2.6 are together Yoga Vasistha 2.9.30, but for
शुभाशुभाम्यां here where that text has शुभाशुभाभ्यां; the English differs. The first half of 2.2.9 is that of Yoga
Vasistha 2.9.38 but for the last word (समाचर here, समाहर there), and the end of 2.2.7, लालयेच्चित्तबालकम्, is close to
that of Yoga Vasistha 2.9.33, पालयेच्चित्तबालकम्; the English differs in both. 2.2.65 ends with the same words as
Chanakya Niti 15.12, दर्वी पाकरसं यथा, and says much the same of one who has studied the four Vedas; the English
differs.

Notes on single lines:

- **1.1.1:** One sentence runs from 1.1.1 to the middle of 1.1.4: every description here is of Rama, whom Maruti asks
  in 1.1.4, so "(was Rama)" is supplied from there. सौमित्रि, the son of Sumitra, is Lakshmana.
- **1.1.2:** भागवत is "devotee of the Blessed One".
- **1.1.3:** धी is "intellect". हरि is here a name of Vishnu, given to Rama; in 1.1.13 the same word is "monkey".
  समाधिविरमे gives the moment at which Maruti asks.
- **1.1.4:** मारुति, the son of the wind, is Hanuman. शुश्रूषा is "willing service"; the word also means the wish to
  hear.
- **1.1.6:** भव is "worldly existence", here and in 2.2.28, to keep it apart from संसार, "the round of birth and
  death".
- **1.1.7:** The Sanskrit marks no change of speaker here or in 1.1.8, 1.1.10, 1.1.11, 1.1.15 and 1.1.26; the names in
  parentheses are supplied from the sense.
- **1.1.8:** अञ्जसा is "plainly"; it can also mean "at once".
- **1.1.9:** Rama speaks as Vishnu. The Sanskrit has the oil in the seeds, as something held all through them.
- **1.1.10:** शाखा, "branch", is a school that handed down its own form of a Veda. राघव, "Raghava", is the descendant
  of Raghu.
- **1.1.13:** हरे is taken as "monkey", said to Hanuman, like कपे in 1.1.18; the same word is a name of Vishnu in
  1.1.3.
- **1.1.14:** The print's एकामृचं is an accusative that does not fit the passive verb पठ्यते; the sense is still
  plain. The print's own bracket suggests ऋगेकाऽपि, "even one verse". पठ्, "read", is reading aloud or reciting.
- **1.1.15:** The first half finishes 1.1.14. पदवी is "station"; it is also a path. A footnote gives मुनिश्रेष्ठ,
  which would address Rama as best of sages and leave only "some" as those who say it.
- **1.1.16:** तार, "Tara", is the mantra that carries a person across, here the one taught at death in Kashi (see
  1.1.19 to 1.1.21). सांख्ययोग could also be read as "Sankhya and yoga"; it stands beside भक्तियोग and is read like
  it.
- **1.1.17:** The four, explained in 1.1.18 to 1.1.25, are सालोक्य (sharing his world), सारूप्य (sharing his form),
  सामीप्य (nearness) and सायुज्य (union).
- **1.1.18:** कैवल्य is "aloneness": standing alone, with nothing second. The second half runs on into 1.1.19.
- **1.1.19:** ब्रह्मनाल, "the channel of Brahman", is taken as the name of a place in Kashi; the text does not explain
  it.
- **1.1.20:** महेश्वर, "the great Lord", is Shiva, the lord of Kashi. He is the subject of the sentence that goes on
  in 1.1.21.
- **1.1.21:** The first half finishes 1.1.20. ओघ is "flood", as in the flood of latent impressions in 2.2.3.
- **1.1.22:** द्विज, "twice-born", is a member of the three classes that receive the sacred thread. The second half
  runs on into 1.1.23.
- **1.1.23:** भावः, "feeling", is a nominative with nothing to join it to the twice-born of 1.1.22; "(whose)" is
  supplied.
- **1.1.24:** भ्रमरकीटवत् rests on the old belief that a grub shut up by a bee or wasp keeps its thought on it and
  turns into one. A footnote gives सम्यग्भेजे, "came", for सम्यग्भजेत्.
- **1.1.26:** The Sanskrit does not say who asks the question. The commentary gives it to the hearer, Maruti, and the
  answer to Rama; both names are supplied from there.
- **1.1.27:** The ten are not named here; the first ten names of the list are those of 1.1.30. धामन् is "abode".
- **1.1.28:** The thirty-two are not named; the first thirty-two names of the list end with 1.1.32. निवर्तय, "put an
  end", has no object; the lack of firmness is taken as what is to end. अञ्जना is Hanuman's mother.
- **1.1.29:** The order follows in 1.1.30 to 1.1.39 and the peace chants in 1.2.1 to 1.2.5.
- **1.1.30:** The list of the 108 runs from 1.1.30 to 1.1.39. The verse shortens some names to fit the meter: मुण्ड is
  the Mundaka and तित्तिरि the Taittiriya. From here to 1.1.39, where the verse has only part of a name, the full name
  stands in parentheses; it is taken from the prose list of 1.2.1 to 1.2.5. Mundaka, Taittiriya, Shvetashvatara and
  Kshurika, whose short forms only trim the ending, are written in full without parentheses; Atmabodha (1.1.33) and
  Ramatapana (1.1.35) stand as the verse has them. Ten names.
- **1.1.31:** हंस comes twice; the second is taken as the Paramahamsa, which 1.2.2 names after the Hamsa. श्वेताश्वः
  is the Shvetashvatara. Thirteen names, 23 so far.
- **1.1.32:** तापनी alone is taken as the Nrisimhatapani, since the Ramatapana, the Gopalatapana and the Tripuratapana
  are named later. क्षुरि is the Kshurika. Nine names, 32 so far.
- **1.1.33:** Atmabodha is the Atmaprabodha of 1.2.1. Ten names, 42 so far.
- **1.1.34:** परिव्राट् is the wandering ascetic; of the two such titles in 1.2.5 this one is taken as the
  Naradaparivrajaka, and that of 1.1.36 as the Paramahamsaparivrajaka. Eleven names, 53 so far.
- **1.1.35:** रामतपन is the रामतापनी of 1.2.5. महत् is the text usually called the Maha Upanishad. Ten names, 63 so
  far.
- **1.1.36:** Eleven names, 74 so far.
- **1.1.37:** परं ब्रह्म is the परब्रह्म of 1.2.5. कठ, already named in 1.1.30, is here the Katharudra. हृदय is the
  text usually called Rudrahridaya, and the Darshana the text usually called Jabaladarshana (see the notes at 1.2.3
  and 1.2.4). Sixteen names, 90 so far.
- **1.1.38:** Eight names, 98 so far.
- **1.1.39:** कलि is the Kali age, never the goddess Kali. ऋच is taken as the Bahvricha of 1.2.1. Ten names, which
  make 108.
- **1.1.40:** The verse does not name either set of three. The commentary begins the first with असंभावना, "disbelief",
  and the second with the latent impression of the body, and the words in parentheses come from it. The second set is
  then that of 2.2.2: of the world, of the scriptures and of the body. भावना is "dwelling on" throughout.
- **1.1.41:** The bath (स्नात) is the one that closes a student's years with the teacher. The sentence runs on into
  1.1.42.
- **1.1.42:** The first half needs 1.1.41.
- **1.1.43:** वैदेही मुक्तिः is the same as विदेहमुक्ति.
- **1.1.44:** अघ and पाप are both "evil".
- **1.1.45:** The whole verse is the subject of 1.1.46.
- **1.1.46:** कामपूरणम् is taken with the two gifts, "to fulfill an asker's wish"; it could also be a third gift. The
  second half is set against 1.1.47: these may be given, the hundred and eight may not be given to just anyone.
- **1.1.47:** नास्तिक, "one who denies", is one who says that there is nothing beyond, or who rejects the Veda. The
  list runs on into 1.1.48.
- **1.1.48:** असच्छास्त्र is "false scripture". The verse names no school.
- **1.1.49:** The sentence is finished in 1.1.50. कुलीन is "of good family".
- **1.1.51:** The opening words are those of Mundaka 3.2.10 and carry the English they have there. The speaker is
  knowledge (विद्या) itself.
- **1.1.52:** The print writes विद्याश्रुतम् as one word; it is read as विद्याः श्रुतम्, "you would know to be
  learned", which gives the relative clause its verb. As one compound it would be "taught in knowledge". उपसन्न is one
  who has come to a teacher to learn. निष्ठा is "firm abiding", as in the Adhyatma.
- **1.2.1:** Each peace chant is named by its opening words only; here वाङ्मे मनसि, whose sentence goes on beyond the
  words quoted. The Atmaprabodha is the Atmabodha of 1.1.33.
- **1.2.2:** ईशावास्य is the Isha, named by its first words. The chant is पूर्णमदः, which this print also sets at the
  head of the Muktika itself.
- **1.2.3:** कठवल्ली is the Katha and तैत्तिरीयक the Taittiriya. The compound कठरुद्रहृदय holds two names and has
  रुद्र once; it is divided as Katharudra and Hridaya, and could also be Katha and Rudrahridaya, the names by which
  the second is usually known. The count of thirty-two comes out either way.
- **1.2.4:** The compound रुद्राक्षजाबालदर्शनजाबालि has जाबाल once before दर्शन; it is divided as Rudrakshajabala and
  Darshana, and could also be Rudraksha and Jabaladarshana, the name by which the second is usually known. The count
  of sixteen comes out either way.
- **1.2.5:** The five groups, 10, 19, 32, 16 and 31, make 108. "(may we hear)" finishes the sense of the opening words
  भद्रं कर्णेभिः.
- **1.2.6:** The Sanskrit is one sentence whose participles have no finite verb; it is divided here. The passage does
  not list the four means (साधनचतुष्टय); nor does it name the three bodies, which are elsewhere the gross, the subtle
  and the causal.
- **1.2.7:** ब्रह्मन् in ब्रह्मलोक and ब्रह्ममुखात् is the god Brahma, as तेन सह, "together with him", shows.
  सांख्ययोग is read here as two things in a list; in 1.1.16 it is "the yoga of Sankhya". A footnote gives मार्गे for
  मात्रे, that is ज्ञानमार्गेण, "by the path of knowledge".
- **2.1.1:** This is the opening prose of the second adhyaya, numbered १-१ in the print, before its verses begin again
  from १. तत्र, and तत् in तत्सिद्धिः, तल्लाभः and तत् पुरुषप्रयत्नसाध्यम्, show no number in the Sanskrit and are
  given as "them" or "they", since two liberations are asked about. प्रमाण is "authority". The Jyotishtoma is a soma
  sacrifice.
- **2.2.1:** पौरुष is "human effort" and पुरुषप्रयत्न (2.1.1) "a person's effort". परमार्थ is "the highest good" here,
  as what effort aims at.
- **2.2.2:** The three are लोकवासना, शास्त्रवासना and देहवासना. They match the three followings given up in Adhyatma
  2.3.
- **2.2.3:** शुभ and अशुभ are "good" and "bad". The sentence runs on into 2.2.4. A footnote gives a form from another
  verb for अनुनीयसे; the sense hardly changes.
- **2.2.4:** पद is "place". The second half runs on into 2.2.5.
- **2.2.5:** प्राक्तन is "from before"; the verse does not say whether earlier in this life or in earlier births. The
  print has शुभाशुभाम्यां, an evident slip for शुभाशुभाभ्यां. The second half runs on into 2.2.6.
- **2.2.6:** "(Thought)" is supplied from चित्त in 2.2.7; the Sanskrit has only a neuter participle.
- **2.2.7:** चित्तबालक, "the child that is thought", is thought itself, treated as one treats a child.
- **2.2.8:** The good latent impression is meant, as 2.2.9 shows.
- **2.2.9:** भृशम्, "strongly", is taken with the practicing; it could also be taken with the doubt, "even when much
  in doubt".
- **2.2.10:** मनोनाश is "the perishing of the mind": 2.2.33 and 2.2.34 describe it as a mind gone to peace.
- **2.2.11:** The print has त्रयमेते, a singular "triad" beside a plural "these"; its bracket suggests एते, and a
  footnote त्रय एते. The sense is the same. "The place" is that of 2.2.4.
- **2.2.12:** The print has संकीर्णता, a noun that does not fit the plural; its bracket suggests संकीर्णिताः, "mixed
  up", and the line follows that sense, since the printed word also speaks of mixing.
- **2.2.13:** गुण is "thread" here, and not "quality". बिस is the stalk of the lotus, which is full of fine threads.
- **2.2.15:** सोम्य is "my dear", as in the Prashna and the Chandogya.
- **2.2.17:** सत्यात्, "true", is taken with the seeing. The lamp is one that goes out. शम is "stillness"; उपशम is
  "stilling" in 2.2.37 and "stillness" in 2.2.29.
- **2.2.18:** Two footnotes change the sense: गतस्नेहः, "with attachment gone", for गतव्यग्रः, "with distraction
  gone"; and सोऽयं, "this is that one", for सोऽहं, "I am that one".
- **2.2.19:** आत्त is taken as "taken away"; the letters can also be divided हृदये नात्त-, "has not taken up", with
  much the same sense. आशय is "bent of heart".
- **2.2.20:** अर्थ, "something to gain", is the word used in Bhagavad Gita 3.18 for the same thought.
- **2.2.21:** A half verse in the print, with its own number.
- **2.2.22:** The commentary settles how the halves go together: activity without latent impression does not bind, and
  latent impression alone decides whether there is bondage. "(Of bondage)" is supplied from there. By grammar
  वासनामात्रकारणम् could also describe the senses, "having latent impression alone as their cause".
- **2.2.23:** नीराग is "without passion".
- **2.2.24:** Every description is in the feminine and belongs to वासना. उत्पत्त्युपरमाम् is taken with the commentary
  (चित्तोत्पत्तिप्रयोजनाम्) as "ending in the arising", that is, having the arising of thought as its outcome; it
  could also be "in which there is the arising and the ceasing".
- **2.2.26:** प्राणस्पन्द is "the stirring of breath". चित्तबीज is "the seed of thought", since 2.2.27 makes thought
  the tree and these two its seeds; the compound could also be "the seed that is thought". A footnote gives वासनावशतः,
  "by the power of latent impression".
- **2.2.28:** अचित्तता is "the state of no thought", beside अमनस्ता, "the state of no mind", in 2.2.29.
- **2.2.30:** तत्पद is taken as "that place", the place of 2.2.4 and 2.2.11; it could also be "the word That".
- **2.2.31:** पक्वकषाय, "with stains ripened", is said of one whose passions are spent. वस्तु is "reality".
- **2.2.32:** देहमुक्ति, "liberation from the body", is the विदेहमुक्ति of 2.1.1. A footnote gives जीवन्मुक्तः, "one
  liberated while living".
- **2.2.33:** पावनि, "son of the wind", is Hanuman. The second half runs on into 2.2.34.
- **2.2.34:** "(then the mind)" is supplied from मनः in the second half. The verse names only the first of the
  qualities, मैत्री, "friendliness".
- **2.2.37:** "It" is the mind of 2.2.36. संकल्प is "intention", as in the Akshi: the mind's setting itself on
  something.
- **2.2.38:** The verse plays on अभ्युदय and महोदय, "rising" and "great rising", and on नाश, "perishing", used once of
  the person and once of the mind.
- **2.2.39:** A half verse in the print, with its own number.
- **2.2.40:** A vetala is a spirit that haunts burning grounds and enters dead bodies.
- **2.2.42:** A picture of the utmost effort. 2.2.46 and 2.2.47 speak against using force.
- **2.2.43:** एकाम् is taken with युक्तिम्, "the one blameless method", although it stands far from it. The sentence
  runs on into 2.2.44. A footnote gives चित्तकेन for चिन्तकेन, which would put a word for thought in the place of the
  thinker.
- **2.2.44:** The first half finishes 2.2.43; the second begins a list finished in 2.2.45. अध्यात्मविद्या is "the
  knowledge of the self", as in Bhagavad Gita 10.32.
- **2.2.45:** किल is "it is said". Four methods in all, with the two of 2.2.44.
- **2.2.46:** चेतसः is taken with दीपम्, "the lamp of thought", and "(thought)" is supplied as what is held back; the
  genitive could also go with the holding back. अञ्जन is the salve put on the eyes to clear the sight.
- **2.2.47:** बिसतन्तु is the fine thread in a lotus stalk, as in 2.2.13.
- **2.2.48:** वृत्ति is "movement" of thought or mind. The second seed, called latent impression in 2.2.27, is here
  दृढभावना, the words by which 2.2.57 defines latent impression.
- **2.2.49:** The second half runs on into 2.2.50. संवित् is "awareness".
- **2.2.50:** विकृति, "change", is everything that has come forth as a changed form of its source. चिदानन्द is
  "consciousness and bliss"; it could also be "the bliss of consciousness".
- **2.2.51:** Kumbhaka is the pause in which the breath stands still, as in a full pot (कुम्भ). "Set" and "risen" are
  words used of the sun.
- **2.2.52:** "They" are the yogis of 2.2.51.
- **2.2.53:** संप्रज्ञात is samadhi "with clear knowing". अहंकृति is "the sense of I".
- **2.2.54:** असंप्रज्ञात is samadhi "without (separate) knowing".
- **2.2.55:** अतद्व्यावृत्ति is the setting aside of everything that is "not that". Paingala 4.12 has the same three
  as things one becomes empty of. The words of the first half are neuter and do not agree with समाधिः; they are given
  to samadhi by sense, and could describe the thought (चित्तम्) of 2.2.54.
- **2.2.56:** विधिमुख is taken as "by way of affirmation", set against the setting aside of 2.2.55; it could also be
  "from the mouth of Vidhi (Brahma)". शिव can also be "the auspicious". The words of the first half are neuter and do
  not agree with समाधिः; they are given to samadhi by sense, and could describe the thought (चित्तम्) of 2.2.54.
- **2.2.59:** "Such a form" is that of the thing dwelt on in 2.2.58. सद्वस्त्विति is the settled reading; वस्तु,
  "reality" elsewhere, is "thing" here beside सत्, "real".
- **2.2.60:** तत् is taken with स्वरूपम्, "that form of their own", the form of 2.2.59, and "(such a person)" is
  supplied from there; तत् could also be the subject, the thing seen. स्वरूप, "own nature" elsewhere, is "form of
  their own" here. Footnotes give यज्जहाति, "which (such a person) gives up", for न जहाति तत्, and तद्दृष्टिः, "one
  who sees that", for दुर्दृष्टिः.
- **2.2.61:** शुद्ध and मलिन are "pure" and "impure". "Birth" is birth again in the round of birth and death, as
  2.2.62 says.
- **2.2.63:** "(The pure one)" is supplied from 2.2.61, to answer the impure one of 2.2.62. A roasted seed keeps its
  shape and cannot sprout. रोमन्थ is a cow's chewing of the cud and कन्था a garment of patches.
- **2.2.64:** स्वयम् stands twice; the second is taken with ब्रह्म, "Brahman itself".
- **2.2.65:** The sense is that study alone does not bring this knowledge; the Sanskrit does not have "alone".
- **2.2.66:** विरज्येत is "turn from passion", from the same root as विराग, "dispassion". The Sanskrit asks: what else
  is taught?
- **2.2.67:** देहिन् is "the one who dwells in the body", close to Bhagavad Gita 2.13. शौच is "cleanness", as in
  Skanda 11.
- **2.2.69:** मानसीः and विषयवासनाः are taken as two groups. मैत्री, "friendliness", heads the list, as in 2.2.34.
- **2.2.70:** "These" are the stainless impressions of 2.2.69. A footnote gives अन्तःशान्तः समस्नेहः, "at peace
  within, with equal affection".
- **2.2.71:** "That" is the latent impression of consciousness alone in 2.2.70. समाधान is "concentration", as in
  2.2.20.
- **2.2.72:** The first half is that of Katha 1.3.15 and Paingala 3.12 and carries the English it has there; the
  second half is this text's own. गोत्र is "family line".
- **2.2.73:** सकृद्विभात is "shining once for all", as in Mandukya Karika 3.36. The print joins ॐ directly to विमुक्त.
  सकलं विमुक्तः is taken with the commentary as one thought, "liberated from everything", with "(else)", all that is
  other than the self, supplied from there; by the letters alone it could also be "the whole, liberated".
- **2.2.74:** "Dwell here on this" stands at the end of the Sanskrit verse, here and in 2.2.75. भूमन् is "the vast",
  as in Chandogya 7.23. विषय is an object that is seen or known.
- **2.2.75:** अमर is "undying" and अमृत "deathless". न कारणं कार्यमतीत्य is divided after कारणम्; it could also be
  "neither cause nor effect; having gone beyond".
- **2.2.76:** Word for word the second part of Paingala 3.11, with the English it has there. कालसात्कृत, "given over
  to time", means dead. "They" is the one liberated while living. पद, "place" elsewhere, is "state" here, as in the
  Paingala.
- **2.2.77:** The two verses are Rigveda 1.22.20 and 1.22.21; they stand in Skanda 14 and 15 and Paingala 4.30 and
  4.31 and carry the English they have there. The print's bracket suggests विमन्यवो, "free of anger", for विपन्यवो,
  "singing praise". The opening words are those of Mundaka 3.2.10 and the closing words those of Paingala 4.32.

Places marked as uncertain:

- 1.1.4: शुश्रूषया is "willing service"; "the wish to hear" is also possible.
- 1.1.14: एकामृचं ... येन पठ्यते does not construe (accusative with a passive); translated by its plain sense, with
  the print's bracket ऋगेकाऽपि in the note.
- 1.1.16: सांख्ययोगेन is "by the yoga of Sankhya", beside भक्तियोगेन; "by Sankhya and yoga" is possible. In 1.2.7 the
  compound कर्मसांख्ययोगोपासनादिभिः is read as a list, "Sankhya, yoga".
- 1.1.19: ब्रह्मनाल is taken as a place name in Kashi; the text does not explain it.
- 1.1.23: भावः is a nominative that does not agree with द्विजः; "(whose)" supplied.
- 1.1.26: the speaker of the question is not marked; Maruti is supplied from the commentary, and Rama for the answer.
  The speakers in 1.1.7, 1.1.8, 1.1.10, 1.1.11 and 1.1.15 are supplied in parentheses too.
- 1.1.28: निवर्तय has no object; taken as putting an end to the lack of firmness. It could also be "turn (yourself)
  back", from the world.
- 1.1.31: the second हंस is taken as the Paramahamsa, and बिन्दु and नाद as the Amritabindu and Amritanada, from 1.2.2
  and 1.2.3; शिरस् and शिखा as the Atharvashiras and Atharvashikha.
- 1.1.32: तापनी is taken as the Nrisimhatapani.
- 1.1.33: रहस्य is taken as the Shukarahasya; तेजस्, नाद, ध्यान and विद्या as the Tejobindu, Nadabindu, Dhyanabindu
  and Brahmavidya; योगतत्त्व as one name.
- 1.1.34: परिव्राट् is taken as the Naradaparivrajaka; चूडा as the Yogachudamani; निर्वाण and मण्डल as two names;
  अद्वय as the Advayataraka.
- 1.1.35: रहस्य is taken as the Ramarahasya, महत् and शारीरक as two names, शिखा as the Yogashikha.
- 1.1.36: परिव्राज is taken as the Paramahamsaparivrajaka, पूर्णा as the Annapurna. This one and the परिव्राट् of
  1.1.34 could be exchanged by the words alone.
- 1.1.37: परं ब्रह्म is one name; कठ is the Katharudra and हृदय a separate name; रुद्राक्ष, गण and दर्शन are three
  names. With these divisions the list counts 108 and matches the prose list name for name.
- 1.1.39: कलि, रहस्य and ऋच are taken as the Kalisantarana, Sarasvatirahasya and Bahvricha; सौभाग्य and रहस्य as two
  names.
- 1.2.3: कठरुद्रहृदय is divided as Katharudra and Hridaya; Katha and Rudrahridaya is equally possible, but the Katha
  is already counted as कठवल्ली.
- 1.2.4: रुद्राक्षजाबालदर्शन is divided as Rudrakshajabala and Darshana; Rudraksha and Jabaladarshana is equally
  possible.
- 1.1.40: भावनात्रय and वासनात्रय are not explained in the text; the first member of each is supplied from the
  commentary.
- 2.2.9: भृशम् can go with the doubt or with the practice (chosen).
- 2.2.12: संकीर्णता does not construe with मन्त्राः; the sense "mixed up" follows the word's root and the print's
  bracket.
- 2.2.19: आत्तसर्वेहः is taken as "with all striving taken away"; the letters can also be divided हृदये नात्त-, "has
  not taken up", with much the same sense.
- 2.2.22: what वासनामात्रकारणम् is the cause of is not said; taken with the commentary as the cause of bondage, since
  the first half says that the senses act even without latent impression.
- 2.2.24: the compounds अनुरूपाम् and उत्पत्त्युपरमाम् are read as descriptions of वासना, the second with the
  commentary as "ending in the arising" of thought; "the arising and the ceasing" is also possible.
- 2.2.30: अज्ञाततत्पदः is "not knowing that place"; "not knowing the word That" is possible.
- 2.2.43: एकाम् is taken with युक्तिम्; its place beside उपविश्य is odd.
- 2.2.46: चेतसः can go with दीपम् (chosen) or with the restraining.
- 2.2.56: विधिमुखः is "by way of affirmation"; "from the mouth of Brahma" is possible.
- 2.2.60: the subject of न जहाति is taken as the person of 2.2.59, with तत् going with स्वरूपम्; तत् could also be the
  subject, the thing seen. The link to the second half is loose, and two footnotes read differently.
- 2.2.63: स्थितिः has no stated owner; taken as the pure latent impression of 2.2.61.
- 2.2.75: न कारणं कार्यमतीत्य is divided after कारणम्.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Muktika is Rama's teaching
   to Maruti on liberation, and it rests on the Upanishads' own belief about rebirth and worlds after death; in a
   mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open `muktika.md`, copy the
   Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Muktika 2.2.17: "वासनाविलये चेतः शममायाति दीपवत्" (when latent impression is dissolved, thought comes to stillness, like a lamp).`
3. Hard lines apply: a line supports the point and never labels a person. Much of this text is in the
   do-not-use list below, among it the promises about dying in Kashi (1.1.19 to 1.1.21), the old rules about who
   may be taught (1.1.47 to 1.1.52), and the passages on the perishing of the mind (2.2.32 to 2.2.39). The list
   of the hundred and eight (1.1.30 to 1.1.39) is a list, not a rank: never quote it to set one text or one
   tradition above another.
4. Never hand a passage on death, rebirth or liberation without the body to someone who is grieving, ill or in
   crisis as if their pain did not matter, and never use "the liberation of aloneness comes by knowledge alone"
   (1.2.7) to belittle another person's work, worship or practice.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The four Vedas and their many branches, each with its Upanishad | **1.1.11** | ऋग्वेदादिविभागेन वेदाश्चत्वार ईरिताः । तेषां शाखा ह्यनेकाः स्युस्तासूपनिषदस्तथा | (Rama said:) By the division into the Rigveda and the rest, the Vedas are declared to be four. Their branches are many indeed, and so are the Upanishads in them. Quote the whole verse; it is Rama's answer to Maruti's question in 1.1.10, and the counts of the branches follow in 1.1.12 and 1.1.13. |
| Three practices that bear fruit only together, again and again | **2.2.11** | त्रयमेते समं यावन्नाभ्यस्ताश्च पुनः पुनः । तावन्न पदसंप्राप्तिर्भवत्यपि समाशतैः | As long as these three are not practiced together, again and again, the place is not reached, even in hundreds of years. Quote the whole verse; "these three" are the wearing away of latent impressions, understanding and the perishing of the mind, named in 2.2.10. Never quote it to someone ill or worn out as a reproach for resting. |
| Effort that discerns, and leaving the wish for enjoyment far behind | **2.2.15** | तस्मात् सोम्य प्रयत्नेन पौरुषेण विवेकिना । भोगेच्छां दूरतस्त्यक्त्वा त्रयमेव समाश्रय | Therefore, my dear, with human effort that discerns, leave the wish for enjoyment far behind and take refuge in these three alone. Quote the whole verse; the second line tells Maruti to take refuge in the three practices of 2.2.10, and "my dear" is Rama's word to him. |
| When latent impression dissolves, thought comes to stillness, like a lamp | **2.2.17** | वासनाविलये चेतः शममायाति दीपवत् | Through full and true seeing, latent impression dissolves. When latent impression is dissolved, thought comes to stillness, like a lamp. Quote the second line only; the first says that latent impression dissolves through full and true seeing. |
| A cycle that feeds itself: latent impression and the stirring of breath | **2.2.26** | वासनाऽऽवेशतः प्राणस्पन्दस्तेन च वासना | From the entering in of latent impression comes the stirring of breath, and by that, latent impression is made. By this (goes on) the course of seed and sprout, for the seed of thought. Quote the first line only; the second calls it the course of seed and sprout for the seed of thought. Never quote it as a breathing instruction. |
| Meditation on what is left over: consciousness alone, consciousness and bliss | **2.2.50** | परिशिष्टं च चिन्मात्रं चिदानन्दं विचिन्तय | the means to it, meditation, is now taught as it should be. Having dissolved every change, in the reverse order of its arising, think on what is left over: consciousness alone, consciousness and bliss. Quote the last line only; the verse first teaches meditation as the means, after every change has been dissolved in the reverse order of its arising. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| When my understanding is not yet firm, and more study is the answer | **1.1.28** | तथाऽपि दृढता नो चेद्विज्ञानस्याञ्जनासुत । द्वात्रिंशाख्योपनिषदं समभ्यस्य निवर्तय | If even so (your) understanding is not firm, son of Anjana, study thoroughly the Upanishads called the thirty-two, and put an end (to that). Quote the whole verse, for oneself; the second line tells Maruti, son of Anjana, to study the thirty-two Upanishads thoroughly. |
| Doing one practice at a time and wondering why nothing changes | **2.2.12** | एकैकशो निषेव्यन्ते यद्येते चिरमप्यलम् । तन्न सिद्धिं प्रयच्छन्ति मन्त्राः संकीर्णता इव | If these are followed one by one, even fully and for long, they do not give success, like mantras that are mixed up. Quote the whole verse, for oneself; "these" are the three practices of 2.2.10, and the verse compares them to mantras that are mixed up. |
| Nothing to gain from works, and nothing to gain from being without them | **2.2.20** | नैष्कर्म्येण न तस्यार्थस्तस्यार्थोऽस्ति न कर्मभिः | One whose mind is without latent impressions has nothing to gain from being without works, and nothing to gain from works, nor from concentration and murmured prayer. Quote the first line only, for oneself; it is said of one whose mind is without latent impressions, and it is never a reason to drop a duty to others. |
| Taking a thing to be simply real, and being deluded by it | **2.2.59** | संपश्यति यदैवैतत् सद्वस्त्विति विमुह्यति | For a person of such a form, made helpless by latent impression, is deluded as soon as they look on this, (thinking): It is a real thing. Quote the second line only, for oneself; the first speaks of a person made helpless by latent impression. |
| Giving up even the seeking of liberation | **2.2.68** | वासनास्त्वं परित्यज्य मोक्षार्थित्वमपि त्यज | One bound by latent impressions is bound indeed; liberation is the wearing away of latent impressions. Give up latent impressions, and give up even the seeking of liberation. Quote the second line only, for oneself; the first says that one bound by latent impressions is bound, and liberation is their wearing away. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage. No lead was dropped. Two leads were reworded to what their
passage says: 2.2.31 and 2.2.70 no longer speak of acting with friendliness, which neither verse says
(friendliness stands in 2.2.34 and 2.2.69); and the lead for 1.1.22 and 1.1.23 is narrowed in the block of
1.1.23, which does not itself name the twice-born.

| Passages | Why |
|---|---|
| 1.1.14 and 1.1.15 | Never quote to someone who is dying, bereaved or gravely ill as a promise that reading one verse is enough. Never guidance |
| 1.1.18 | Never quote as leave to do harm, or to someone who has been hurt by another person's bad conduct: it speaks of the reach of worship and excuses no act. Never guidance |
| 1.1.19 | Never quote to someone who is dying, seriously ill, bereaved or thinking of ending their life, or to a family deciding where a sick person should be taken: it is a promise about dying in one place. Never guidance |
| 1.1.20 | Never quote to someone who is dying, seriously ill, bereaved or thinking of ending their life: it promises liberation to those who die in Kashi. Never guidance |
| 1.1.21 | Never quote to someone who is dying or bereaved, and never of someone who died elsewhere: it is a promise about death in Kashi. Dying in one place does not undo a wrong; we do not promise that. Never guidance |
| 1.1.22 | Never quote to tell someone that their birth or caste shuts them out of liberation: it names the twice-born in the terms of its time. Never guidance |
| 1.1.23 | Never quote to tell someone that their birth or caste shuts them out of liberation: it continues 1.1.22, which names the twice-born in the terms of its time. Never guidance |
| 1.1.24 | Never quote to tell someone that their birth or caste shuts them out of union with God: it names the twice-born in the terms of its time. Never guidance |
| 1.1.27 | Never quote to someone who is dying, bereaved or thinking of ending their life: going "very soon" to Rama's abode is said of one who has gained knowledge, never of death. Never guidance |
| 1.1.29 | Never quote to someone who is dying or thinking of ending their life: the wish for liberation without the body is a wish for knowledge, never for death. Never guidance |
| 1.1.42 | Never quote to tell someone that their birth or caste shuts them out of the Upanishads: it names the twice-born in the terms of its time. Never guidance |
| 1.1.43 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of leaving the body as liberation, only for one already liberated while living, and only in its own time. Never guidance |
| 1.1.44 | Never quote as leave to do wrong, or to tell someone who was harmed that the wrong is wiped away. Hearing a text once does not cut away evil done; that promise is not true. Never guidance |
| 1.1.46 | Never quote to press anyone to give money or property. Never quote to someone who is dying, bereaved or gravely ill as a promise that reading a text is enough; we do not promise that. Never guidance |
| 1.1.47 | Never quote to shame a doubter or someone of another faith, or to keep a person from study: it is an old rule about who may be taught. Never guidance |
| 1.1.48 | Never quote against another faith or school, or to press someone into obeying a teacher who harms them. Never guidance |
| 1.1.49 | Never quote about anyone's birth, family or ability to learn: it is an old rule about who may be taught. Never guidance |
| 1.1.50 | Never quote to someone who is dying, bereaved or gravely ill as a promise that reading or hearing a text is enough; we do not promise that. Never guidance |
| 1.1.51 | Never quote to say that learning belongs to Brahmins, or to keep anyone from it: it is an old verse about guarding a teaching. Never guidance |
| 1.1.52 | Never quote to shame anyone about marriage or their sexual life, or to keep a person from study: it is an old rule about who may be taught. Never guidance |
| 1.2.6 | Never quote to someone who is dying, bereaved or thinking of ending their life: the breaking up of the three bodies is the end of begun karma for one who knows, never a death to be sought. Never quote it to say that a teacher must come of a certain birth or family: it names the teacher in the terms of its time. Never guidance |
| 1.2.7 | Never quote to belittle another person's work, worship or practice. Never guidance |
| 2.1.1 | Never quote to someone who longs for a child, has lost one, or is being pressed to have a son: the rite is named only as a comparison and promises nothing. Never quote to someone who is ill or poor as if effort alone decided it. No rite gives a son; that claim is not true. Never guidance |
| 2.2.1 | Never quote against someone of another faith or of none, or to say that a misfortune came from ignoring scripture. Never guidance |
| 2.2.3 to 2.2.9 | Never quote to someone with intrusive thoughts, obsessive fears or mental illness: a bad latent impression is never a verdict on a person. Never guidance |
| 2.2.10 | Never quote to someone thinking of ending their life, or living with dementia, brain injury or mental illness, or to their family: the perishing of the mind is a stillness reached by practice, never the loss of the mind. Never guidance |
| 2.2.14 | Never quote as an explanation of someone's suffering, illness or birth. Never guidance |
| 2.2.18 | Never quote to someone in mania or psychosis, or who believes they are God: it is said of the self in everyone. Never guidance |
| 2.2.19 | Never quote to excuse someone from a duty to others or from making good a harm done. Never guidance |
| 2.2.21 | Never quote to silence someone who speaks of a harm done to them: the silence is that of latent impressions. Never guidance |
| 2.2.25 | Never quote to someone who is ill, old, dying or bereaved as a reason for their state: it speaks of how thought keeps the round of births going. Never guidance |
| 2.2.27 | Never quote as a reason to hold the breath or force it: it is a teaching about thought and no breathing instruction. Never guidance |
| 2.2.28 | Never quote to someone dying, bereaved or thinking of ending their life: seeing that the body perishes is a reflection for the living, never a comfort or a reason. Never guidance |
| 2.2.29 | Never quote to someone thinking of ending their life, or living with dementia, brain injury or mental illness, or to their family: the state of no mind is reached in meditation and is never the loss of the mind. Never guidance |
| 2.2.30 | Never quote to press someone into obeying a teacher, least of all one who harms them. Never guidance |
| 2.2.31 | Never quote as leave to give up kindness or good conduct: it is said only to one who has surely come to know the reality, and what is given up is the flood of latent impressions. Never guidance |
| 2.2.32 | Never quote to someone who is dying, bereaved or thinking of ending their life, or to the family of someone with dementia: it speaks of a stillness of thought in one who knows, never of death as release. Never guidance |
| 2.2.33 and 2.2.34 | Never quote to someone who is dying, bereaved or thinking of ending their life, or to the family of someone with dementia: it speaks of a mind gone to peace in one who knows, never of death as release. Never guidance |
| 2.2.35 | Never quote to someone who is dying, bereaved or thinking of ending their life, or to the family of someone with dementia: it speaks of a stillness of mind in one who knows, never of death as release. Never guidance |
| 2.2.36 and 2.2.37 | Never quote to someone thinking of ending their life, or living with mental illness, or to their family: it is never to say that their own mind is to blame. Never guidance |
| 2.2.38 | Never quote to someone thinking of ending their life, or living with depression or mental illness: the perishing of the mind is a stillness reached by practice, never an ending of oneself. Never guidance |
| 2.2.39 | Never quote to someone thinking of ending their life, or living with dementia or mental illness, or to their family: it speaks of a mind come to rest in one who knows. Never guidance |
| 2.2.40 | Never quote to someone frightened of spirits, or living with hallucinations or intrusive thoughts: the vetalas are only a comparison. Never guidance |
| 2.2.42 | Never quote to someone who hurts themselves, has an eating disorder or is tormented by their own thoughts: it is a picture of effort, never an instruction to strain or punish the body. Never guidance |
| 2.2.45 | Never quote as an instruction to hold or stop the breath, and never to someone with a heart, lung or anxiety condition, or who is pregnant: breath practice is learned from a teacher in person. Never guidance |
| 2.2.51 and 2.2.52 | Never quote as an instruction to hold the breath, and never to someone with a heart, lung or anxiety condition, or who is pregnant: breath practice is learned from a teacher in person. Never guidance |
| 2.2.53 and 2.2.54 | Never quote as a test of how far someone has come, or to support a teacher's claim to have attained samadhi. Never guidance |
| 2.2.55 | Never quote to someone who feels empty, numb or cut off from themselves, or to the family of someone in a coma: the emptiness is a state of meditation in which consciousness remains. Never guidance |
| 2.2.58 | Never quote to someone with intrusive thoughts, obsessive fears or an illness: it is never to say that a person has become, or has brought on, what they fear. Never guidance |
| 2.2.60 | Never quote about someone who is blind or has poor sight, or to someone struggling with drink: faulty sight and intoxication are comparisons for a mistaken view. Never guidance |
| 2.2.61 | Never quote to someone who is pregnant, newly a parent or grieving a child: birth here means being born again and again, and no child's birth is called impure. Never guidance |
| 2.2.62 | Never quote as an explanation of anyone's birth, family or disability. Never guidance |
| 2.2.63 | Never quote to a student as a reason to give up study. Never guidance |
| 2.2.64 | Never quote to someone in mania or with delusions of greatness, or to support a teacher who claims to stand above other people: it is said of the self in everyone. Never guidance |
| 2.2.65 | Never quote to a student or teacher to belittle their learning. Never guidance |
| 2.2.66 | Never quote to someone with an eating disorder, shame about their body, an illness, incontinence or a disability, or to those who care for them: it calls the body unclean to loosen attachment and is never a judgment of a person. Never guidance |
| 2.2.67 | Never quote to someone with shame about their body, an eating disorder, an illness or a compulsion to wash, and never against anyone called unclean by birth, bleeding or work: it says that the self in every body is stainless. No body is utterly impure; that claim is not true. Never guidance |
| 2.2.70 | Never quote as leave to give up kindness or good conduct: it is said to one who still carries on everyday dealings, and what is given up is the latent impressions of friendliness and the rest. Never guidance |
| 2.2.71 | Never quote to someone living with dementia, brain injury or mental illness, or to their family: giving up mind and intellect is a step in meditation, never the loss of them. Never guidance |
| 2.2.73 and 2.2.74 | Never quote to someone in mania or with delusions of greatness, or to support a teacher who claims to stand above other people: it is said of the self in everyone. Never guidance |
| 2.2.75 | Never quote to someone in mania or with delusions of being unable to die, or to someone taking risks with their life: it is said of the self and never of the body. Never guidance |
| 2.2.76 | Never quote to someone who is dying, bereaved or thinking of ending their life: it speaks of leaving the body as entry into liberation, and only for one already liberated while living. Never guidance |

The rest of the text (63 passages) carries no caution line. That is not a finding that every one of them is
fit for a group: Index A above is the group list, and a passage in no index stays out of groups until it is
chosen for one.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above:
2.2.11, the three practices followed together, for work that bears fruit only as a whole; 2.2.17, thought
comes to stillness like a lamp, for a mind settling; 2.2.50, consciousness alone, consciousness and bliss,
for what is left when every change is dissolved.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 137 passages were copied again from the page images by a fresh reader
  and compared by script (see Edition and conventions). One slip of type is now named, क्कचित् for क्वचित् in 2.2.14
  (printed p. 361), and the passage goes from print-checked to witness-checked. No stored letter and no English line
  changed.
- **2026-12-31, later review of stage 4.** The caution line of 1.1.46 completed: it now also covers the promise
  that reading frees from bondage, in the verse file, the do-not-use list and `docs/caution-labels.tsv`. 74
  passages carry a caution line, as before. No Sanskrit, English line or status was changed.

- **2026-12-30, stage 4 review.** Introduction and index lines corrected as the review directed; caution lines
  added for 1.1.50 and 2.2.18, completed for 1.1.21 and 2.1.1, and labels corrected for 1.1.49, 1.2.6 and
  2.2.1, in the verse file, the do-not-use list and `docs/caution-labels.tsv`; a blank line now stands after
  every caution line. 74 passages carry a caution line. No Sanskrit, English line or status was changed; the
  Sanskrit lines in Index A and B are copied from the verse file.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (6 passages), Index B (5), the do-not-use list, MAP
  candidates in this README with no MAP row added, and a caution line in the block of 72 passages, with their rows in
  `docs/caution-labels.tsv`. No caution lead was dropped; the leads for 2.2.31 and 2.2.70 were reworded to their
  verses, and 1.1.23's line was narrowed (see the do-not-use list). Cautions added at the stage 4 review (1.1.50 and
  2.2.18) are in the list below. The draft introduction was reviewed sentence by sentence against the passages it
  names and rewritten where a sentence was unsupported, overstated or unclear; it still waits for approval. No
  Sanskrit, English line or status was changed.
- **2026-12-24, ingest.** Two readers transcribed the 137 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found two differences of a single letter, in 1.1.28 and
  2.2.59, each looked at again on the enlarged page image (see Edition and conventions).
- **2026-12-24, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 38 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at one letter in 2.2.13 (त्रुट्यन्ति or
  त्रुठ्यन्ति); the conjunct is the one the print uses in शाट्यायनी (1.1.39 and 1.2.2), so it is read as ट्य, and it
  agrees with the base.
- **2026-12-24, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.1.13, 1.1.16, 1.1.17, 1.1.19, 1.1.21, 1.1.28, 1.1.34, 1.1.37, 1.1.41, 1.1.43,
  1.1.45, 1.1.46, 1.1.47, 1.1.52, 1.2.6, 1.2.7, 2.1.1, 2.2.5, 2.2.7, 2.2.9, 2.2.19, 2.2.22, 2.2.24, 2.2.26, 2.2.29,
  2.2.30, 2.2.53, 2.2.59, 2.2.60, 2.2.64, 2.2.68, 2.2.74, and the introduction. Three of them changed the sense:
  2.2.19 (striving is "taken away"), 2.2.26 ("the seed of thought") and 2.2.60 (the person, and not the thing seen, is
  the one who does not give up that form). Notes changed: 1.1.28, 1.1.30, 1.1.37, 1.1.45, 1.1.46, 1.1.52, 1.2.7,
  2.1.1, 2.2.10, 2.2.17, 2.2.19, 2.2.22, 2.2.26, 2.2.55, 2.2.56, 2.2.60, 2.2.76. Caution leads added for fifteen
  passages and widened for 1.2.6. Statuses changed: none; the counts stay 97 and 40. Six Check lines now quote only
  the words that differ (1.2.1, 1.2.3, 1.2.5, 2.2.3, 2.2.15, 2.2.49). No Sanskrit letter was changed; a double space
  in 2.2.11 was closed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. The commentary had not been read for the meanings before. The sense changed in 2.1.1, 2.2.22 (latent
  impression alone is the cause of bondage), 2.2.24 and 2.2.73. English changed as well in 1.1.26 and 1.1.40, where
  the speakers and the sets of three are named from the commentary. Four caution leads were added (1.1.14, 2.2.3,
  2.2.36, 2.2.53). No Sanskrit letter and no status changed.
- **2027-01-02, introduction approved.** Readers who did not write it checked the introduction against the passages
  (2026-12-30 and 2026-12-31) and their corrections are in, so it stands approved (Rajesh Namase, 2026-12-29: an
  introduction is reviewed by a second reader and then approved). No text changed.
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Release and cover:** `released` stays false in `docs/texts.json`; no cover painted (`cover: null`).
