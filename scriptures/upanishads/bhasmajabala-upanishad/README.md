# Bhasmajabala Upanishad: the whole text

The *Bhasmajabala Upanishad*: 41 numbered passages in two adhyayas, eleven in the first and thirty in the second, in
prose, in one file, [`bhasmajabala.md`](bhasmajabala.md):

| Adhyaya | Passages | Print-checked | Witness-checked |
|---|---|---|---|
| 1 | 11 | 9 | 2 |
| 2 | 30 | 17 | 13 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-27. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text भस्मजाबालोपनिषत्, and that is the registry's Devanagari title, which the English
title follows. The 1925 Nirnaya Sagar print adds ॥ ९० ॥, its number in that book, and closes the text इति
भस्मजाबालोपनिषत्समाप्ता; the running head of its p. 491 is misprinted भस्मजालोपनिषत्. The base print has no closing
line that names the text. The closing line of its commentary counts it as the 87th (सप्ताशीति) and names it
भस्मजाबालोपनिषद्. The name does not stand in the text itself: भस्म is ash, and the one who asks is Bhusunda Jabala
(जाबालो भुसुण्डः in 1.1, भुसुण्डो जाबालो in 2.1).

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Bhusunda Jabala asks Mahadeva for the rule of the tripundra, the lines of ash (1.1). The answer tells how ash is
> made, purified and placed on the body with mantras (1.3 to 1.6). Brahmins must wear it three times a day, with a
> penance for a lapse (1.7 to 1.9), and its use removes grave sins (1.11). Asked again, the god teaches bathing,
> rudraksha beads, the linga and the five-syllabled mantra (2.1 to 2.4), and says that he is Soma, Rudra and the self
> (2.5 to 2.14). The rest is about Kashi: dying there (2.15), its rules (2.16), the Vishveshvara linga and the fruits
> of bathing it (2.18 to 2.26), the place where he teaches the freeing mantra (2.28), and the torment of those who
> break the rules (2.30).

## Numbering

By adhyaya and passage (`Bhasmajabala 2.4`). The base print starts its numbers again in the second adhyaya: 1 to 11
and then 1 to 30, 41 in all, with no number missing, doubled or out of order. The 1925 Nirnaya Sagar print has the
same two adhyayas, each set as one paragraph with single dandas and no passage numbers, so nothing in it can be cited
by number. At one place the two divide the sense differently: 2.14 ends with न पुनरावर्तन्ते said twice, where the
other print has it once and goes straight on to the trident and Kashi of 2.15.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 129 to 146. It is chosen as the base because it divides the two adhyayas into 41 numbered
  passages, while the 1925 Nirnaya Sagar print sets each adhyaya as one long paragraph without a number. The 1925
  Nirnaya Sagar print is the better one in places: it has समासेन, "in brief", for समानेन in 2.2, त्रिशूलगां, "resting
  on the trident", for the odd form त्रिशूलायां in 2.15 and नावपश्यति and नावपश्यन्ति without the stray dots in 2.29,
  and the first page of this text in the base print is worn.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n144 to n161 (leaf = printed page plus 15). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 39 of the 41 passages. The other two: 1.1, the two reads differing in one word
  (वेदसारमुद्धृत्य and वेदसारमुद्धृय), settled as वेदसारमुद्धृत्य: a letter is lost in printing in both scans, and its
  gap is left; 2.2, the two reads differing in one sign (श्वेतेनैव and श्वतेनैव), settled on the enlarged page image
  as श्वतेनैव.
- **Slips of type corrected,** each named, with its ground, on its Check line: 2.2 श्वेतेनैव, printed श्वतेनैव; 2.22
  दध्नाऽभिषिच्य, printed दध्नाऽाभिषिच्य; 2.29 पश्यति, printed पश्ंयति; 2.29 पश्यन्ति, printed पश्ंयन्ति. A letter is
  corrected only where the print's letters cannot be read as they stand. Everything else is the base print's, odd
  forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only before the text (भद्रं कर्णेभिः), the headings of the
  two adhyayas (प्रथमोऽध्यायः and द्वितीयोऽध्यायः), the closing line of the first (इति प्रथमोऽध्यायः; the second has
  none), the editor's topic headings, his footnotes of variant readings, and the commentary with its closing line;
  and, from the 1925 Nirnaya Sagar print, the verse set between its heading and the chant
  (यत्साम्यज्ञानकालाग्निस्वातिरिक्तास्तिताभ्रमम् and so on), the words हरिः ॐ before the first passage, and its
  closing chant with हरिः ॐ तत्सत् and its closing line.
- **What only one print has:** the base print has न पुनरावर्तन्ते twice at the end of 2.14 and the 1925 Nirnaya Sagar
  print once. In 2.19 that print has वायुः, the wind, after fire (भानुश्चन्द्रोऽग्निर्वायुः), where the base print has
  only वा, "or" (भानुश्चन्द्रोऽग्निर्वा). In 1.7 it has विधिवत्, "according to the rule", where the base print has
  विधि joined to the next word.
- **Places where the two prints say different things:** in 2.27 the ones who bear four forms are the gods here
  (देवाश्चतुर्मूर्तिधराः) and the Vedas there (वेदाश्चतुर्मूर्तिधराः); in 2.30 the sacrifice given up is that of the
  house here (गृहयाग) and that of the planets there (ग्रहयाग); in 2.7 the speaker says "I alone am the self" here
  (अहमेवात्मा) and "this alone is the self" there (अयमेवात्मा); in 2.19 the sun, the moon and fire do not light up the
  linga here (भासयन्ति), and there the verb is भावयन्ति, with भासयन्ति in a footnote. The stored text has the words of
  the base print.
- **Footnotes of the base print** give variant readings, each marked with a letter for its source. The one marked मु.,
  त्रिशूलगां in 2.15, is the reading of the 1925 Nirnaya Sagar print, and so is ग्निर्वायुः in 2.19, given from three
  other sources. Others, among them these, stand in neither print: रुद्रसूक्तैः for रुद्रमन्त्रैः in 1.4, हरिहिरण्य
  for हरिहरहिरण्य in 2.3, एवं for एव in 2.4, वसन्तश्च for वसन्तं in 2.29 and कूटे for कुण्डे in 2.30.
- **A suggestion in brackets:** in 2.24 the print has कापिलेना[ला]ज्यान्वितगन्धसारधूपैः. The bracketed ला is the
  editor's and is not stored; the 1925 Nirnaya Sagar print has the word without it.
- **Odd forms and marks, kept as printed:** समानेन (2.2); यतीन्त्सालावृकेभ्यः with a half त् (1.9); मामेवप्राप्तुम्
  without a space (2.14); and त्रिशूलायां (2.15).
- **Worn type:** p. 129, with the first part of 1.1, is lightly inked, and several letters there are read from
  fragments, among them the first प and the ध of पञ्चविधपञ्चाननं. In वेदसारमुद्धृत्य the half त् did not print, in
  either scan, and only its gap is left. In 2.24 the vowel sign of महाव्यतीपाते is broken and could be taken for a
  dot. No word in the text is divided at a line end without a hyphen.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 129 to 146, read from the page images of archive.org `dli.ernet.496565` (leaves n144 to n161) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 487 to 492 (leaves n499 to n504; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 26 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 15 (the witness differs in words, with the base kept and the reading on the Check line; or, in 2.22, the print has a slip of type or its two reads differed in a letter, settled on the page) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.7, 2.2, 2.7, 2.14, 2.15, 2.16, 2.17, 2.19,
2.20, 2.23, 2.27, 2.29, 2.30. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: परमेश्वर is "the highest Lord"; विश्वेश्वर is "the Lord of all (2.13); Vishveshvara as the
name of the linga (2.19 on)"; आशास्य is "to be hoped for"; धर्म is "duty"; प्रत्यवैति is "falls into fault"; नित्य (of
duty) is "constant"; तारक (of the five-syllabled mantra) is "that carries across"; उपास् is "meditate on"; पूज्, अर्च्
is "worship"; अभिषिच्, स्नपन is "bathe, bathing"; मार्जन is "the purifying rub"; रुद्रसूक्त, रुद्रमन्त्र, रुद्रानुवाक
is "Rudra hymn, Rudra mantra, Rudra section"; अभ्यर्हित is "most honored"; अन्तर्गृह, मुक्तिमण्डप is "the Inner House,
the Pavilion of Liberation"; अविमुक्त is "Avimukta"; कुणप is "corpse"; प्रयत is "pure in mind"; चतुर्जालं ब्रह्मकोशम्
is "the sheath of Brahman with its four nets"; अवपश्यति is "look down on"; किल्बिष, अघ is "fault, evil"; काम is
"wish"; कापिल is "of a tawny cow"; विरूपाक्ष is "of uneven eyes"; महाप्रस्थ is "great prastha"; निरञ्जन, अनामय is
"stainless, free of ill"; तपस् is "austerity". The library's shared choices hold for आत्मन् "self", पुरुष "person".
Words in parentheses are supplied.

**Words shared with other stored texts.** The first sentence of 2.9, from यतो वा इमानि to अभिसंविशन्ति, is that of
Taittiriya 3.1, with the same English. 2.10 is the opening of Taittiriya 2.8, with the same English; it stops before
the words मृत्युर्धावति पञ्चम इति. The words ब्रह्मविदाप्नोति परम् in 2.12 open Taittiriya 2.1, with the same English.
In 2.16 the words तद्धि तपस्तद्धि तपः are the end of Taittiriya 1.9, with the same English, and the rules with
प्रमदितव्यम् follow the pattern of Taittiriya 1.11, which also has एष आदेशः । एष उपदेशः where 2.15 has एष एवादेशः । एष
उपदेशः. The words मयि सर्वं प्रतिष्ठितम् in 2.11 and 2.26 also stand in Kaivalya 19, with the same English, "in me all
is founded". The words निष्कलं निष्क्रियं शान्तं in 2.3 also open Shvetashvatara 6.19, where शान्तं is "calm"; here it
is "peaceful". The words विश्वाधिको रुद्रो महर्षिः in 2.6 are close to विश्वाधिपो रुद्रो महर्षिः in Shvetashvatara 3.4
and 4.12. The words न स पुनरावर्तते, said twice at the end of 2.25, also stand twice in Niralamba 40, Brihajjabala 7.4
and 7.14, Kalagnirudra 9, Jabali 22 and Sharabha 39. The clauses सुरापानात् पूतो भवति and स्वर्णस्तेयात् पूतो भवति in
1.11 and 2.22 also stand in Mudgala 4.10, and nearly so in Sharabha 39; ब्रह्महत्यायाः पूतो भवति in 2.22 is also in
Kaivalya 24. In 1.5 the words from अग्निरिति भस्म to व्योमेति भस्म are also in Atharvashiras 67, with the same
English, and the words from the five Brahman mantras to अग्निरिति भस्म are in Jabali 19. The number of beads for each
place and the two sentences on the twilight worship and the fire, at the end of 2.2, are nearly those at the end of
Brihajjabala 7.17. सर्वतीर्थफलमश्नुते in 1.11 is also in Rudrakshajabala 49, and 2.7 is close to Atharvashiras 69 as
well as to Shvetashvatara 2.17.

Notes on single lines:

- **1.1:** त्रिपुण्ड्र, the tripundra, is the three lines of ash drawn across the forehead and body. उमाऽर्धकृतशेखरम्
  is taken as the form whose one half is Uma, seen at the crest; the compound is odd. श्रीफल is the bilva. चतुर्थ,
  "the fourth", is what lies beyond the three states and the three gods. आशास्य is "to be hoped for"; it can also be
  "to be prayed to". मनवः is "mantras". आमोक्षम् is "until liberation". "That ash" (तेन भस्मना) has nothing before it
  to point to, unless it is the ash on the god's body.
- **1.2:** The Pramathas (प्रमथ) are a troop of Shiva's attendants. The speech begins in 1.3.
- **1.3:** ब्रह्मपर्ण, a leaf of the brahma tree, and पर्ण, parna, both mean the palasha. उदयात् has no word for
  "before", so "from sunrise" is given; "before sunrise" may be meant, as in 2.2 (प्रागुदयात्). स्वगृह्य is one's own
  Grihya, the household rule book. The sentence on the ladle recalls the Taittiriya Samhita, where the one whose ladle
  is of parna hears no evil report (3.5.7). Svishtakrit (स्विष्टकृत्) is the offering that makes the rite well
  offered; bali (बलि) is food set out for beings. त्र्यम्बकम् is Rigveda 7.59.12. The commentary reads सार्धम् as
  "together with" and अयं तेन as the opening of a mantra: a thousand and eight offerings with it, together with the
  mantra To Soma, svaha. पाप is "evil" here, since it is something heard; elsewhere it is "sin".
- **1.4:** The Gayatri here is the mantra of that name, spoken over the ash. संप्रोक्ष्य and अभ्युक्ष्य are both
  "sprinkle".
- **1.5:** The mantras are named by their opening words: मानस्तोके (Rigveda 1.114.8), सद्योजातम्, वामदेवाय,
  त्र्यम्बकम् and शुद्धं शुद्धेन (Rigveda 8.95.7, where these words open the second quarter of the verse). "(saying)"
  is supplied for इति. अघ is "evil" and पाप "sin". तेनैव may also be "with that same (mantra)".
- **1.6:** The Sanskrit openings, in order: अग्नेर्भस्मासि, मूर्धानम्, त्र्यम्बकम्, नीलग्रीवाय, त्र्यायुषम्, वाम,
  कालाय, त्रिलोचनाय, शृणवाम, प्रब्रवाम, आत्मनः, नाभिः, भवाय, रुद्राय, शर्वाय, पशुपतये, उग्राय, अग्रेवधाय, दूरेवधाय,
  नमो हन्त्रे, शंकराय, सोमाय, आपः पुनन्तु. Several are names of Rudra; from भवाय to शंकराय they are words of the Rudra
  hymn of the Yajurveda (Taittiriya Samhita 4.5.5 and 4.5.8). कालाय is "To Kala", Shiva as time. शंकराय is taken with
  the wearing as a whole; it could also belong to the shoulder. सोमाय can be heard as "to the one with Uma". पिबेत्:
  the commentary says that it is the water with that ash which is drunk. अग्रे is taken as "the front" of the head; it
  can also be "first", since the list starts there.
- **1.7:** "(morning)" is supplied from त्रिकालेषु, "at the three times", since the print names only midday and
  evening. पतित, "fallen", is one who has lost standing.
- **1.8:** धर्म is "duty" here. The negative of न जुहुयात् is carried on to तर्पयेत्, "satisfy" (with offerings of
  water). अश्नीयात्, "eat", governs the water too, so "take" is used. नित्य is "constant", said of a duty that never
  lapses. प्रत्यवैति is "falls into fault".
- **1.9:** प्रणव, the pranava, is the syllable Om. The last sentence recalls Kaushitaki 3.1, where Indra says he gave
  the ascetics to the wild dogs (सालावृक).
- **1.10:** नर्य, narya, is probably the name of the household (Garhapatya) fire; the word also means "of men, manly".
  It is left as it stands. Literally "produced by the burning of narya ash".
- **1.11:** उपस्थान, "the standing worship", is the praise of the sun said standing. अनपब्रुवः is "speaking no
  denial", one who does not speak against (it). "(this)" is supplied for what is studied (अधीयानः). साम्ब is "with
  Amba", the Mother.
- **2.1:** नित्यम् is "constant", as in 1.8; it can also be "daily".
- **2.2:** The print has समानेन, "likewise", which hardly fits; the 1925 Nirnaya Sagar print has समासेन, "in brief",
  and that is probably meant. मार्जन is "the purifying rub", a wiping or sprinkling with water. अहत is new, unwashed
  cloth. संमर्श is "weighing" (of whether to do it); it can also be "touching". तथाऽन्ये is "so too (do) others": the
  commentary quotes the rule of Rudrakshajabala 12, that a Brahmin wears white beads, and the others may then be the
  other classes with their own colors. संध्याम् उपासीत is "attend on the twilight", the prayer at dawn and dusk.
  अग्निर्ज्योतिः is "Fire is light".
- **2.3:** The ash and the leaves go with "bathe", as the commentary takes them. विरूपाक्ष, "of uneven eyes", is a
  name of the three-eyed Shiva. शिवम् stands among adjectives and is "gracious"; it is also his name. संस्पर्श is
  "touching"; the commentary says that it concerns the substances of this bath. The elevenfold Rudra is the Rudra hymn
  murmured eleven times; "the single one" is one murmuring, endless (in fruit).
- **2.4:** The words of the two mantras are kept in Sanskrit because their syllables are counted: ओं नमः शिवाय (six),
  ओं नमो महादेवाय (eight): homage to Shiva, homage to Mahadeva. Without Om the first has five. नमः is "homage". तारक
  is "that carries across", from तारयति. Avimukta, "never left" (by Shiva), is the sacred ground in Kashi. शैव is
  "Shaiva", belonging to Shiva.
- **2.5:** The words of Rigveda 9.96.5, a verse to the soma, are taken apart, with सोमोऽहम्, "I am Soma", put after
  each piece. Soma can also be heard as स + उमा, "the one with Uma". पवन is "purifier", also a word for the wind. The
  syllables bhuh, bhuvah, svah are the three worlds.
- **2.6:** विश्वाधिको रुद्रो महर्षिः is close to words of Shvetashvatara 3.4 and 4.12. विश्वाधिक is "greater than
  all", here and in 2.7, and is said of the speaker, as the commentary takes it: though the cause of all, I am beyond
  all. The grammar leaves the first list open; "(that)" gathers it.
- **2.7:** "(am I)" is supplied for एवमेव, "just so". The second sentence quotes a Rudra verse of the Yajurveda
  (Taittiriya Samhita 5.5.9), close also to Shvetashvatara 2.17. यस्मात् is taken as "since".
- **2.8:** The name Rudra is explained by sound from रुजं द्रावयति, "drives away the pain". तरति शोकम् is also in
  Chandogya 7.1.3 and Mundaka 3.2.9. The commentary takes the god as the one who drives away the pain of the person
  who knows him, which is why he is called Rudra.
- **2.9:** The first sentence is that of Taittiriya 3.1, with the English it has there. तं मामेव is "that to be me
  alone". उपासीत is "meditate", the library's word for उपास्.
- **2.10:** The opening of Taittiriya 2.8, with the English it has there. The text stops before "and death runs
  fifth", so the last clause has no verb of its own.
- **2.11:** सोऽहम्, "that one am I", is repeated before each word and is carried once by "I am that". तेजस् is "fire"
  as an element. मयि सर्वं प्रतिष्ठितम् is also in Kaivalya 19, with the same English.
- **2.12:** The first sentence opens Taittiriya 2.1 and has the English it has there. The second is the end of the
  Ishana mantra, in Taittiriya Aranyaka 10. शिवः is "gracious" here. सदाशिवोम् joins Sadashiva and Om; it can also be
  read "(may I be) ever Shiva, Om".
- **2.13:** विद्यामन्त्रैकसंश्रय is "the one resting place of knowledge and mantra"; it can also be "one whose only
  resting place is the mantra of knowledge". विश्वेश्वर is "the Lord of all" here and the name Vishveshvara from 2.19
  on.
- **2.14:** पशु, literally an animal, is "bound creature", set against पाश, bond. आमानवान्तम् is "as far as human
  beings"; the commentary starts the series with Brahma. युक्तात्मानः, "their selves yoked", it explains as
  "collected". प्राप्यन्ते is passive in form and is taken as "reach". The 1925 Nirnaya Sagar print joins the end of
  this passage to 2.15 in another way.
- **2.15:** त्रिशूलायाम्, "on the trident", is an odd form; the 1925 Nirnaya Sagar print has त्रिशूलगाम्, Kashi "that
  rests on the trident" (of Shiva). The second sentence passes from singular to plural in the Sanskrit. आसादयति is
  "reach", here "come back to". "(a body)" is supplied. एष आदेशः, एष उपदेशः are "This is the rule; this is the
  teaching", as in Taittiriya 1.11. धर्म is "duty". अपि is "even": the commentary says that this is told for those who
  are not able to know the god.
- **2.16:** The wording follows Taittiriya 1.11 (सत्यान्न प्रमदितव्यम्, "do not stray from truth") and 1.9 (तद्धि
  तपस्तद्धि तपः, "for that is austerity, that is austerity").
- **2.17:** "That" (तत्) is Kashi, as the commentary says; it could also be the vow of 2.16.
- **2.18:** अन्तर्गृह, "the Inner House", is the innermost part of the sacred city. अभ्यर्हित is "most honored" (the
  commentary: श्रेष्ठम्, best). विचालन is "setting in motion"; it can also be "moving away". अप्रच्यव is "never
  slipping away". Purandara is Indra. The accusatives मामेव stand beside उपासितव्यम्, "must be meditated on".
- **2.19:** नैव भासयन्ति recalls "The sun does not shine there" (Katha 2.2.15 and Mundaka 2.2.10). Patala (पाताल) is
  the world below the earth. विश्वेश्वर, "Lord of all", is a name here. The 1925 Nirnaya Sagar print has "nor the
  wind" after fire.
- **2.20:** साक्षात् is "in person". दीप्तैः, "with shining ones", is taken of the leaves. संपूजयेत् तदहमश्नामि is
  read as "what (that person) offers in worship, that I eat"; the verb stands twice in the Sanskrit. पयस् is "liquid":
  it can be milk, which 2.22 uses for the bath, or water.
- **2.21:** "That" is the linga of 2.20. रेतस्, "seed", is semen. गव्यानां पञ्च, "the five products of the cow", are
  milk, curds, ghee, urine and dung. रुद्रानुवाक is "the Rudra section" of the Yajurveda. स्वकृतकर्मकृत् is unclear:
  "doing the work that is one's own to do" was chosen; it could also be "one who has done that deed". "one should" and
  "(do)" are supplied in the sentence on the bath, which has no finite verb. यातनामश्नुते is "undergoes torment",
  where अश्नुते is "attains" elsewhere.
- **2.22:** कापिल is "of a tawny cow" (कपिला). गुरुदारगमन, "going to a teacher's wife", is adultery with her.
  सर्वजीववध is literally "the killing of all living beings".
- **2.23:** A prastha (प्रस्थ) is a measure of volume. The Sanskrit is crowded: इत्येकैकम् is taken as "each one of
  these", the amount of each thing used. The commentary gives the unit: a great prastha is a hundred prasthas of
  thirty palas each; and "each one" is each of the things used, milk, curds, ghee, sugar and so on.
- **2.24:** Ardra (आर्द्रा) is the lunar mansion sacred to Rudra. व्यतीपात, vyatipata, is a conjunction held to be of
  great power. संक्रान्ति is the sun's passage into a new sign. गन्धसार is taken as "sandalwood". कापिलेन, "of a tawny
  cow", stands apart from the compound with "ghee" and is taken with it. प्रयत is "pure in mind", as in Katha 1.3.17.
- **2.25:** शतैः is a plural, "with hundreds", as in 2.23. माष is black gram, a bean. चतुर्जालं ब्रह्मकोशम्, "the
  sheath of Brahman with its four nets", is what one passes beyond. It comes again in 2.29. The commentary takes the
  sheath of Brahman as the pranava, and its four nets as the gross, the subtle, the seed and the half measure.
  अवपश्यति is "look down on", "look upon".
- **2.26:** The limbs (अङ्ग) of the Veda are its six fields of study, grammar and the rest. एव after प्रयतैः is
  "only". मयि सर्वं प्रतिष्ठितम् is also in 2.11 and Kaivalya 19.
- **2.27:** अभिध्यायन्ति and उपास्ते are both "meditate on"; उपास्ते also means "wait on, attend". अग्निकायम् is taken
  with "me". The last clause is read apart from Uma's, since its verb is plural. The 1925 Nirnaya Sagar print has "the
  Vedas, who bear four forms", and the commentary explains the four forms of the gods as Brahma, Vishnu, Rudra and
  Indra.
- **2.28:** मुक्तिमण्डप is "the Pavilion of Liberation". वेदिका is a raised platform, on which the god sits. भसित is a
  name of ash. तत ओंकाररूपम् has no verb; "(comes)" is supplied, and it could also be "that has the form of the
  syllable Om". नान्येषाम् can also be joined to what follows: "not for others is this knowledge of Brahman".
- **2.29:** विड्भावम् is taken as the commentary takes it, विराड्भावम्, the state of Viraj, the gross form of the
  world; विष् can also mean filth. भूति, bhuti, means well-being and is a name of ash. चन्द्रकोटि is "ten million
  moons". किल्बिष is "fault". हैमम्, "golden", is taken with Shiva; it could also describe the sheath.
- **2.30:** Bhairava is the terrible form of Shiva who guards Kashi. नीललोहित, "blue and red", is a name of Rudra.
  "(Those who)" is supplied. गृहयाग is "the household sacrifice", as the commentary has it, the offerings in the
  household fire; the 1925 Nirnaya Sagar print has ग्रहयाग, "the sacrifice to the planets". रेतस्, "seed", is semen.
  लिङ्गरूपिण्याम् is said of Kashi, which has the form of the linga.

Places marked as uncertain:

- 1.1: उमाऽर्धकृतशेखरम् is an odd compound; taken as a form whose crest is on one half Uma.
- 1.3: प्रातरुदयात् lacks a word for before; "from sunrise" was given. अयं तेनाष्टोत्तरसहस्रं सार्धमेतद्वा is loose:
  taken as a thousand and eight, or half as much again.
- 1.6: the order of mantra and place shifts once (कण्ठस्य दक्षिणे पार्श्वे त्र्यायुषमिति); शंकराय was taken with the
  whole wearing and वाम with the cheeks.
- 1.10: नर्यभस्मदाहनजन्यम्: the sense of नर्य and how ash is produced by burning ash are uncertain; translated as it
  stands.
- 2.2: समानेन is probably a slip for समासेन ("in brief", the other print); "likewise" translates what stands. नैतत्र
  संमर्शः and तथाऽन्ये are terse.
- 2.3: नैतत्र संस्पर्शः is terse; given literally as no touching, which the commentary ties to the substances of the
  bath.
- 2.11: सोऽहम् is carried once, by "I am that", and not before each word.
- 2.14: प्राप्यन्ते is passive in form and was taken as active in sense.
- 2.15: त्रिशूलायां is irregular and the number shifts from असौ to प्राप्नुवन्ति; translated as it stands.
- 2.20: दीप्तैर्वा may be leaves or lamps; leaves were chosen. स्नपनं पयः may be water or milk; "bathing liquid" was
  chosen.
- 2.21: स्वकृतकर्मकृत् may be one doing the proper rites or one who did the misdeed; the first was chosen.
- 2.23: how the two measures of the sentence, महाप्रस्थशतं and महाप्रस्थशतमानैः शतैः, are joined is not plain;
  translated in order.
- 2.24: कापिलेन is outside the compound it belongs to; taken with the ghee.
- 2.27: अग्निकायम् was taken with "me", and the gods as a separate subject.
- 2.28: तत ओंकाररूपम् and नान्येषाम् can each be divided in two ways.
- 2.29: विड्भावम् is taken with the commentary as the state of Viraj; it could also be read as the state of filth.

## Corrections log

- **2026-12-24, ingest.** Two readers transcribed the 41 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 1.1 and 2.2; each place was looked at
  again on the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 14 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1.1, 1.3, 1.11, 2.2 to 2.4, 2.14, 2.15, 2.18, 2.23, 2.25,
  2.26 and 2.29, for the most part after the commentary printed with the text.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  reported 30 points. A fresh reader checked each against the Sanskrit and the commentary printed with the base text.
  English changed in 1.6, 2.2, 2.5, 2.6, 2.25 and 2.28; the sense changed in 1.6 (the ash is drunk in the water), 2.6
  (greater than all is said of the speaker) and 2.25 (hundreds of prasthas). No Sanskrit letter and no status changed.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator,
  for whoever writes that list:
  - **1.6:** Never quote as health advice: drinking water mixed with ash is part of an old rite and is no remedy for
    illness.
  - **1.7:** Never quote to someone anxious or scrupulous about missed prayers or rites: it calls a careless person
    fallen.
  - **1.8:** Never quote to anyone as a rule for people today, nor to a person who has been shut out or shamed over
    caste: it speaks of the duties of one class and forbids food and prayer to those who miss a rite.
  - **1.9:** Never quote to someone anxious or scrupulous about missed rites, or who fasts to punish the body: it sets
    fasting as penance and threatens a violent end.
  - **1.11:** Never quote to someone who has done or suffered a grave wrong, as if a rite wiped it away: the passage
    says that ash frees from theft, drink and the killing of a mother or father. Never to a grieving family of a
    person who was killed.
  - **2.8:** Never quote to a person in grief or in physical pain as if knowing God should have ended it.
  - **2.14:** Never quote to someone who is dying, bereaved or thinking of ending their life: it says that those who
    reach the god do not return again. It also calls people "bound creatures", literally animals.
  - **2.15:** Never quote to a person who is suicidal, dying or bereaved, nor to a family whose dead did not die in
    Kashi: it promises release to those who die in one place.
  - **2.16:** Never quote to someone who is ill or frail and cannot control the bowels: it speaks of soiling a temple
    as a fault.
  - **2.17:** Never quote to a dying person or a bereaved family far from Kashi, as if another place were worth less.
  - **2.20:** Never quote to someone who has done or suffered a grave wrong, as if a rite wiped it away: it promises
    freedom from great sins for a rite. Never as health advice about drinking temple water.
  - **2.21:** Never quote to someone anxious or scrupulous about rites, with an eating disorder, or who has missed
    worship: it compares food eaten without worship to foul things and threatens torment after death.
  - **2.22:** Never quote to someone who has done or suffered a grave wrong, as if a rite wiped it away: it says that
    bathing a linga frees from killing and from adultery. Never to a victim of violence or betrayal or to the family
    of a person who was killed.
  - **2.23:** Never quote to a poor person or to someone in need as a promise: it ties wishes granted and liberation
    to very large gifts.
  - **2.25:** Never quote to a poor, dying or bereaved person as a promise: it ties the worlds after death to the size
    of a gift. Nor to someone thinking of ending their life: it speaks of a world from which one does not return.
  - **2.28:** Never quote to a person who is suicidal, dying or bereaved, nor to a family whose dead did not die in
    Kashi: it promises release to devotees who die in one city and says it is not for others.
  - **2.29:** Never quote to someone who is dying, bereaved or thinking of ending their life: "their bonds given up,
    they are dissolved in me" could sound like a call to die.
  - **2.30:** Never quote to a person who is dying, ill, incontinent or bereaved, nor to anyone afraid of punishment
    after death: it describes torments for lapses of rite and of the body.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1925 Adyar print as the base for this text
  is ours.
