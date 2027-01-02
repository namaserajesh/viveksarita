# Akshamalika Upanishad: the whole text

The *Akshamalika Upanishad*: 16 numbered passages, all in prose, in one file, [`akshamalika.md`](akshamalika.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text अक्षमालिकोपनिषत्, so that is the registry's Devanagari title. The 1925 Nirnaya
Sagar print adds ॥ ७० ॥, its number in that book, and closes the text इत्यक्षमालिकोपनिषत्समाप्ता. The base print has
no closing line that names the text, which ends with the words प्रजापतिमित्युपनिषत् in 16; the closing line of its
commentary, अक्षमालिकोपनिषद्विवरणं सम्पूर्णम्, counts the text as the 67th of the 108. The string of beads that the
text teaches is called अक्षमाला in 1, 14 and 15 and अक्षमालिका in 6 to 8, 15 and 16; the title, and the library's
English name with it, has the second form.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Akshamalika Upanishad is a short text on how a string of prayer beads is made, blessed and used (1 to 16).
> Prajapati, the lord of creatures, asks the blessed Guha (Skanda, the son of Shiva) what kinds of string there are, how
> one is put together, what its letters are, which deity presides over it and what its fruit is (1). Guha names ten
> kinds of bead, among them coral, pearl, sandalwood and rudraksha (a seed used for beads), and three threads, of gold,
> silver and copper (2). Each part stands for something: the inner thread is Brahman, the highest reality, the face of
> the bead is the goddess Sarasvati, and its hole is knowledge (3). The string is purified and bathed with the five
> products of the cow, urine and dung among them, and with scented water, and is worshiped with rice and flowers (4).
> That is for the string, never for a person to drink or put on the body.
>
> Then each letter of the alphabet is called into its own bead, fifty beads and a crest jewel, the head bead (5). Many
> of these calls name powers: to take away poison, fever and all diseases, to destroy death, to give riches, and to
> strike down sorcery, witchcraft and spirits, but also to bring persons under control, to cause hatred and to drive
> away (5). These are formulas of ritual magic, and they are not true as promises: no letter, bead or mantra (sacred
> words) cures a fever, an illness or a poisoning, keeps death away or brings riches, none gives power over another
> person, and nothing here is a reason to call anyone a witch. A poisoning needs a doctor at once. Homage goes to the
> gods of earth, of the space between and of heaven (6 to 8), to the mantras and the knowledges (9), to the gods Brahma,
> Vishnu and Rudra, a name of Shiva (10), to the principles of Samkhya, a school of thought (11), to the followers of
> Shiva, of Vishnu and of the goddess Shakti together (12) and to the powers of Death (13). The string is touched a
> hundred and eight times (14) and praised as a goddess, the mother of mantras, who brings all under control, brings
> everything to a standstill and drives away (15). At the end the text says that one who studies it morning and evening
> becomes free of sin, and that a mantra murmured with the string gives accomplishment at once (16). None of that is
> true as a promise: no recitation undoes a wrong, makes a wish come true or gives power over anyone.

## Numbering

By passage number (`Akshamalika 15`). The base print (Adyar, 1925) numbers its passages in one row from 1 to 16. It
sets only a double danda after 14; the number is supplied from the commentary, which closes that passage with ॥ १४ ॥.
Passage 5 is one long passage of 51 calls, one for each letter: fifty beads and the crest jewel. The calls of 6 to 13
are numbered one by one, and all eight open with the words अथोवाच ("Then he said"). The 1925 Nirnaya Sagar print has
no passage numbers at all. It runs the whole text on as one paragraph, with single dandas only, up to the double danda
after its last word.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 1 to 9. It is chosen as the base because it divides the text into 16 numbered passages,
  while the 1925 Nirnaya Sagar print runs it on as one paragraph without a number, and because its text is whole and
  could be read in every letter. The Nirnaya Sagar print has the easier reading in several places, as in 11
  (विरोधेऽनुवर्तध्वम्), 14 (आदिक्षान्तैरक्षरैर्, "with the letters from a to ksha") and 15 (सकललोकरक्षाधिके); these
  are on the Check lines.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n18 to n26 (leaf = printed page plus 17). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 15 of the 16 passages. The other: 5, the two reads differing in one letter
  (भुक्तिमुक्तिप्रद and मुक्तिमुक्तिप्रद), settled on the enlarged page image as भुक्तिमुक्तिप्रद, the head line
  standing open as in भ.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 16 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. Where the
  reading differed from the stored text, or a letter was worn, another fresh reader looked at the page again without
  being told which reading is stored. No letter changed. Two marks look like a dot and are taken as blots: over the
  last letter of धर्मप्राप्तिकर in 5, where every other epithet of the kind ends in कर, and over प्रतिष्ठापयति in 10.
  A spot of this size stands at the same place on many leaves of the scan. The heavy ink of भुक्ति in 5 and of
  स्तम्भिन्यों in 15 was looked at again and has भु and म्भि.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (वाङ् मे मनसि, closed by इति शान्तिः), the editor's
  topic headings above the passages (the first is अक्षमालालक्षणादिजिज्ञासा), the letter set in square brackets in 15,
  the footnotes of variant readings, Upanishad Brahmayogin's commentary with its closing line (इति
  श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on) and, from the 1925 Nirnaya Sagar print, the verse between its
  heading and its chant (अकारादिक्षकारान्तवर्णजातकलेवरम् and so on), the words हरिः ॐ before the text, the peace chant
  before and after it (ॐ वाङ्मे मनसीति शान्तिः), हरिः ॐ तत्सत् after it and its closing line
  (इत्यक्षमालिकोपनिषत्समाप्ता).
- **Square brackets:** in 15 the print sets सकललोकद[र]क्षादिके. The letter in brackets is the editor's own suggestion
  and is not stored; the stored text has सकललोकदक्षादिके. The 1925 Nirnaya Sagar print has सकललोकरक्षाधिके, and a
  footnote of the base print gives त्मिके for दिके from two sources (उ, उ १).
- **Footnote readings of the base print that matter:** in 5, for शूहक, a rare word that the commentary explains, one
  source has गूहक (अ २) and two have ग्रहक (अ, अ १); the 1925 Nirnaya Sagar print has मोहक in its text and गूहक in a
  footnote. In 11 the source marked मु has विरो for वरो, which is the reading of the Nirnaya Sagar print. In 9 one
  source (उ) has कलास्ते after या, in 10 one (क) has द्वितीयम for द्वीर्यम, at the twenty-ninth bead in 5 three (अ, अ
  १, उ १) have विपद्घ्न, "who strikes down misfortune", for विषघ्न, in 15 two (अ १, उ १) have र्मृत्यु for मृत्यो in
  विश्वामृत्यो मृत्युंजय, and in 15 three (उ, मु, अ) have न्तरंया in नद्यन्तरयासि. A note to the first word of 5 says
  that two sources (अ १, अ २) name the letters without the nasal: अकार, आकार and so on.
- **Odd forms, kept as printed:** आदिक्षान्तरमूर्तिसंविधानुभावाः in 2 (the 1925 Nirnaya Sagar print has
  आदिक्षान्तमूर्तिः and सावधानभावा, two words); वरोधेनुवर्तध्वम् in 11, printed as one word, which the commentary
  explains as वरो and धेनु; and, in 5, ढंकार with no ॐ before it, in both prints, and मंकार with ओं spelled out where
  the other consonants have the sign ॐ. In 4 the five products of the cow (पञ्चभिर्गव्यैः) are named three times; the
  Nirnaya Sagar print has गन्धैः, "scents", the first time.
- **A sign that changes the sense:** in 15 the base print has an avagraha in ऽक्षमालिकेऽशेषस्तम्भिन्यों, "who bring
  everything to a standstill". The 1925 Nirnaya Sagar print has ऽक्षमालिके शेषस्तम्भिन्यों, without it. The two are
  one reading in sound, so no Check line counts it.
- **What only one print has:** no passage and no sentence is missing from either print. Single words differ, as शान्त
  at the fourteenth bead in 5, which only the base print has; each is on its Check line.
- **Worn and misprinted places:** in 1 the ष of कैषा is broken in the base print, and both readers read it so. Printed
  pp. 421 and 422 of the Nirnaya Sagar print carry the page numbers २२१ and २२२, a misprint.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 1 to 9, read from the page images of archive.org `dli.ernet.496565` (leaves n18 to n26) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 420 to 423 (leaves n432 to n435; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 8 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 8 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 4, 5, 11, 13, 14, 15. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: प्रतिष्ठा, प्रतितिष्ठ is "established, be established"; भेद is "kind; different (11)"; मुख,
पुच्छ is "face, tail"; सूत्र is "thread"; स्वर, स्पर्श is "vowel, consonant of contact"; प्रकृति is "nature"; तत्त्व
is "principle"; वश्यकर, वशंकरी is "who brings under control"; मोहकर, मोहन, संमोहनकर is "who causes delusion, deluding,
who bewilders"; स्तम्भनकर, स्तम्भिनी is "who brings to a standstill"; उच्चाटनकर, उच्चाटनी is "who drives away"; विघ्न
is "obstacle"; सिद्धि is "accomplishment"; धर्म is "dharma"; अभिचार, कृत्या is "sorcery, witchcraft"; अनुमदन्तु is
"may they approve"; शोभा is "beauty"; वीर्य is "might"; मुनि is "sage"; अन्तरिक्ष is "the space between"; अधीयान is
"one who studies". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath", पुरुष
"person". Words in parentheses are supplied.

**Words shared with other stored texts.** The two sentences प्रातरधीयानो रात्रिकृतं पापं नाशयति and सायमधीयानो
दिवसकृतं पापं नाशयति in 16 also stand in Ganapati 16, the one on the evening first, with the same English.
Rudrakshajabala 49 has them too, with दिवसकृतपापं as one compound and with "A Brahmin who studies this Upanishad" for
"One who studies it" in the first. The sentence after them, तत् सायं प्रातः प्रयुञ्जानः पापोऽपापो भवति, is shorter in
Ganapati 16 (सायंप्रातः प्रयुंजानोऽपापो भवति), and the English differs with it. Inside the text, 6, 7 and 8 are one
sentence with another dwelling of the gods named each time (earth, the space between, heaven); only 7 has ॐ before
नमो. The English is the same but for these words.

Notes on single lines:

- **1:** गुह is a name of Skanda, the son of Shiva. वर्णाः is "letters" here, since passages 4 and 5 set a letter in
  each bead; the word also means "colors", which passage 3 gives. प्रतिष्ठा is the establishing of the string, and
  प्रतितिष्ठ in 5 is "be established".
- **2:** अष्टापद is a name of gold. पुत्रजीविका is a tree whose seeds are strung as beads, and अब्ज, "lotus", stands
  for lotus seeds. आदिक्षान्तरमूर्तिसंविधानुभावाः is an odd compound, taken as the commentary takes it: the beads are
  to be contemplated (अनुभाव) as joined (संविधा) with the forms of the letters, which 4 and 5 then do; a and ksha are
  the first and last letters of the alphabet, and "(of the letters)" is supplied from passage 4. "(are the beads)" and
  "(bead)" are supplied. तदन्तरावर्तनक्रमेण is taken of the turn or knot made between one bead and the next.
- **3:** स्पर्श, "contact", is the grammarians' name for the 25 consonants from k to m; "those that come after" (पराः)
  are the letters from y onward. प्रकृति is "nature".
- **4:** The five products of the cow are milk, curd, ghee, cow urine and cow dung. The print names them three times;
  the other print has "five scents" the first time. The commentary tells them apart: those "that are nectar" are the
  milk of the five cows, Nanda and the rest; those of the body (तनु) are cow urine and the rest; and the third time
  only curds are meant. प्रत्यक्षम् is read as प्रति-अक्षम्, "bead by bead", which the next passage carries out; the
  common word means "before the eyes". भावयेत् is "contemplate".
- **5:** Each letter is spoken to by its epithets and set in its bead, fifty letters in fifty beads and ksha in the
  crest jewel (शिखामणि), the head bead. The letters are given in plain type: ri and li are the vowels ऋ and ऌ; am is
  अं, with the nasal dot, and ah is अः, with the breathing; ng is ङ and ny is ञ; the "hard" letters are those said
  with the tongue turned back, ट ठ ड ढ ण ष ळ; sh is श. शूहक, in the ninth bead, is a rare word, kept in its Sanskrit
  form; the commentary explains it as "one who reckons (ऊह्) all that is other than the self as empty (शून्य)"; the
  other print has मोहक, "deluding". In the calls every letter but ah carries the nasal dot (अं, कं and so on), which
  the English gives only for am; so the first and the fifteenth calls both open ओमंकार. The print has no Om before
  ढंकार. भूत is "spirits"; the word also means beings. कृत्या, "witchcraft", is a harmful power raised by a rite. गरुड
  is the great bird, the enemy of snakes. पुष्टिदाक्षोभकर is divided as पुष्टिद-अक्षोभकर, "who makes unshaken".
  सार्ववर्णिक can also mean "belonging to every class". अणिमादि: the eight powers that begin with becoming minute.
- **6:** The speaker is not named; the passages from 6 to 13 are the calls spoken over the string. शोभायै is "for
  beauty". पितरः, "the fathers", are the ancestors. The same sentence stands in 7 and 8.
- **7:** अन्तरिक्ष is "the space between" earth and heaven. This passage has Om before नमः; 6 and 8 do not.
- **9:** विद्या in the plural, beside mantras, is "knowledges", and the word is also used of the mantras of goddesses.
  तेभ्यः, "to those", is for the mantras and ताभ्यः, "to these", for the knowledges. अस्याः is a genitive where an
  object is expected: literally "their power establishes of this". The commentary takes विद्याः as the sixty-four
  arts.
- **10:** सगुण is "having qualities", the gods as they have form. वीर्य is "might". अस्याः is a genitive, as in 9.
- **11:** तत्त्व is "principle". वरोधेनुवर्तध्वम् is read as वरो धेनु वर्तध्वम्, after the commentary printed with the
  text: being the best of all, be like the cows that grant every wish, for the one who worships the string. The
  grammar is loose. The other print has विरोधेऽनुवर्तध्वम्, "follow along even in opposition".
- **12:** शैव, वैष्णव, शाक्त are the followers of Shiva, of Vishnu and of the goddess Shakti.
- **13:** याः is feminine; "(powers)" is supplied. प्राणवत्यः is "that have breath", living. एताम् is taken as the
  string of beads; the other print has एतम्, "to this one", a man. The commentary takes प्राणवत्यः as the powers on
  which Death lives.
- **14:** सर्वात्मकत्व is "the state of being the self of all". पूर्वमालिका, "the former string", seems to be the
  string as built up in thought in the passages before. The print has अक्षैः, "with the beads"; the other print has
  अक्षरैः, "with the letters", which fits "from a to ksha" better. The commentary explains the count: the letters from
  a to the hard l twice, a hundred, then the eight that open the classes of letters; ksha stands once, at the head
  bead.
- **15:** The string is spoken to as a goddess. मन्त्रमातृका is "mother of mantras", and मातृका is also the name of
  the alphabet as the source of mantras. Para, Pashyanti, Madhyama and Vaikhari are the four levels of speech: the
  highest, the seeing, the middle and the uttered. विश्वामृत्यो is read as विश्व-अमृत्यो. सकललोकदक्षादिके is hard: it
  is taken as "Daksha and the rest", the lords of creatures; the other print has सकललोकरक्षाधिके, "foremost in
  protecting all the worlds". वासयसि is "you give a dwelling"; the other print has वाससि, for "you dwell". The
  commentary reads दक्षा as रक्षा, "protection": as the Lord, whose self is the protection of all the worlds. It
  explains विश्वामृत्यो मृत्युंजय as the knowledge that swallows the death called the universe, and नद्यन्तरयासि as
  "you go into the mass of rivers".
- **16:** The sentences on morning and evening stand also in Ganapati 16, in the other order. पापः is an adjective
  here, "sinful", and "(though)" is supplied. सिद्धिकर is "gives accomplishment".

Places marked as uncertain:

- 2: आदिक्षान्तरमूर्तिसंविधानुभावाः is an odd compound; the commentary is followed. तदन्तरावर्तनक्रमेण is read of the
  turn of thread between two beads.
- 9, 10: अस्याः (genitive) with प्रतिष्ठापयति is taken as the object, "this (string)".
- 11: वरोधेनुवर्तध्वम् is loose in its grammar; it is taken as the commentary of the base print takes it, and the note
  says so.
- 14: पूर्वमालिकामुत्पाद्यारभ्य तन्मयीं is loose; taken as the string first built up in thought, then presented.
- 15: सकललोकदक्षादिके, taken as "Daksha and the rest for all the worlds"; विश्वामृत्यो, taken as "deathless one for
  all", could also be "death of all".

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Akshamalika Upanishad teaches the
   making, blessing and use of a string of beads for the murmuring of mantras, and it rests on the Upanishads' own
   belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`akshamalika.md`](akshamalika.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it
   out), and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning
   beside them is the part of our own line that goes with those words.
2. Format: `Akshamalika 3: "यदस्यान्तरं सूत्रं तद्ब्रह्म" (Its inner thread is Brahman).`
3. Hard lines apply: a line supports the point and never labels a person. The text is about a string of beads of one
   tradition; never use it to say that prayer without beads, or with other beads, is worth less.
4. **The letters and beads are no cure and no weapon.** Never act on the calls in 5 or 15 to control, drive away or
   cause hatred, and never offer a letter, a bead or a mantra in place of a doctor. The five products of the cow in 4,
   cow urine and cow dung among them, are for bathing the string, never for a person to drink or to put on a wound.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Someone asks what holds a string of prayer beads together, among people who use one | **3** | यदस्यान्तरं सूत्रं तद्ब्रह्म | Its inner thread is Brahman. Quote these words only. The next words give the threads on the right and the left to Shiva and to Vishnu |
| A gathering of worshipers of Shiva, of Vishnu and of the goddess, each greeting the others | **12** | ये शैवा वैष्णवाः शाक्ताः शतसहस्रशस्तेभ्यो नमो नमो भगवन्तोऽनुमदन्त्वनुगृह्णन्तु | Those of Shiva, those of Vishnu and those of Shakti, in hundreds of thousands, to them homage, homage. May the blessed ones approve; may they show favor. The whole call but for "Then he said". It names three groups of one tradition; the step from there to other faiths is the speaker's own |
| Someone asks where the count of a hundred and eight comes in the use of the beads | **14** | तन्मयीं महोपहारैरुपहृत्यादिक्षान्तैरक्षैरक्षमालामष्टोत्तरशतं स्पृशेत् | having presented it, made of that, with great offerings, one should touch the string of beads, with the beads from a to ksha, a hundred and eight times. Quote these words only. "Made of that" points back to the string first built up in thought. The text gives the count and no reason for it; the commentary explains it by the letters. No number of repetitions brings a result by itself |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| My fingers move over the beads while my mind is elsewhere | **4** | प्रत्यक्षमादिक्षान्तैर्वर्णैर्भावयेत् | one should contemplate it, bead by bead, with the letters from a to ksha. Quote these words only. प्रत्यक्षम् is read as "bead by bead"; the common word means "before the eyes" (see Meanings) |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 5 | Calls a power into each letter, "remover of all diseases", "who strikes down poison and fever", "conqueror of death", and also "who causes hatred" and "who brings persons under control": to someone ill, bitten or poisoned, dying or afraid of spirits it raises a false hope, and to someone who was controlled or driven out it wounds. This is not true: no letter cures, wards off death or rules another person, and an illness or a poisoning needs a doctor at once. Never guidance |
| 13 | Does homage to the powers "of Death that have breath" and asks them to "be kind": to someone dying, or to the newly bereaved, it can sound as if death could have been turned aside by a prayer. Never guidance |
| 15 | Praises the string of beads as a power "who bring all under control", "who bring everything to a standstill" and "who drive away": to someone who is or was controlled, silenced or driven out it wounds, and to someone fixed on another person it can feed harm. No string of beads gives power over anyone. Never guidance |
| 16 | Says that study "destroys the sin done at night" and that a mantra murmured on the beads "gives accomplishment at once": to someone who did or suffered a wrong it can sound as if a recitation wipes the deed out, and to someone in need it raises a false hope. Neither is promised by us, and a wrong still has to be made good. Never guidance |

The rest of the text (1 to 4, 6 to 12, 14) carries no caution. Of it, 3, 12, 14 are in Index A and 4 in Index B. 1 is
the question, 2 the materials, 6 to 11 are calls of homage to gods, mantras and principles; they are in no index.

**Leads tested.** The four caution leads held (5, 13, 15 and 16) and none was dropped. Every other passage was read
for a caution as well, and none was added. The cow products in 4 are covered by rule 4.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Keeping the mind on a prayer or a practice: Akshamalika 4 (Index B).
- Worshipers of different gods together, for a group that shares the tradition: Akshamalika 12 (Index A).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 16 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 16 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 5; each place was looked at again on
  the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 8 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 2 and 4 after the commentary printed with the text; notes
  5, 9 and 13 to 15 now give its readings, and one leaf missing from the Check line of 5 is named.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  reported 22 points. A fresh reader checked each against the Sanskrit and the commentary printed with the base text.
  No English line changed; the note on 5 now says that nearly every letter carries the nasal dot in the calls. No
  Sanskrit letter and no status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (3 lines), Index B (1 line), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of 4
  passages (5, 13, 15, 16), with their rows in `docs/caution-labels.tsv`. No Sanskrit, English line or status was
  changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not worked on stage 4 read every passage against the
  introduction, the indexes, the MAP candidates and the cautions. The introduction now names the promises of riches and
  of power over sorcery and spirits, and explains Guha and the crest jewel; the note on 14 in Index A says what "made of
  that" points to. No Sanskrit, English line or status was changed. The introduction is approved after this cross review
  (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
