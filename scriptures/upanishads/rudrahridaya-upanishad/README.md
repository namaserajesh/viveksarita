# Rudrahridaya Upanishad: the whole text

The *Rudrahridaya Upanishad*: 51 numbered passages, all in verse, in one file, [`rudrahridaya.md`](rudrahridaya.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text रुद्रहृदयोपनिषत्, "the Upanishad of Rudra's heart", so that is the registry's
Devanagari title, and the library's English title follows it. The 1925 Nirnaya Sagar print adds ॥ ८८ ॥, its number in
that book, and closes the text इति रुद्रहृदयोपनिषत्समाप्ता. The 1925 Adyar print has no closing line that names the
text, which ends with इत्युपनिषत् inside 51; the closing line of its commentary has the same name and counts the text
number 85 of the 108. The word हृदय does not occur in the 51 stored passages.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Rudrahridaya Upanishad is a short verse text on Rudra, a name of the god Shiva, and on the one consciousness
> that it finds in Shiva and in every living being. Shuka bows to his father Vyasa and asks which god is in all the
> gods (1). Vyasa answers that Rudra has the nature of all the gods, and all the gods have the nature of Shiva (3).
> Those who bow to Govinda, a name of Vishnu, bow to Shankara, a name of Shiva (5). The other side of this is hard:
> those who hate Virupaksha, a name of Shiva, it says, hate Janardana, a name of Vishnu, and those who do not know
> Rudra do not know Vishnu either (6). Then Rudra and the goddess Uma, his wife, are greeted as pairs, among them man
> and woman, sun and shadow, day and night, sacrifice and altar, tree and vine, scent and flower, and the linga, a
> sign of Shiva, and its base (17 to 23). In several of these pairs Uma is given the lesser place, as shadow to the
> sun and night to the day, in the terms of that time. The text says that whoever says "Revered Rudra, Rudra, Rudra"
> is freed from all sins (16), and even that a killer of a Brahmin, a member of the priestly class, is freed from all
> sins by uttering the mantra (sacred words) made of the greetings to Rudra and Uma in the middle of water (24, 25).
> That is not true: no word undoes a killing, and this is never a practice to try.
>
> From 26 the text turns to knowledge. The highest Brahman, the highest reality, is the ground of all and out of the
> range of speech and mind (26). Two kinds of knowledge are named, a lower one, the Vedas (the oldest sacred
> collections) and the studies that go with them, and a higher one by which the self is reached (28 to 30). All the
> worlds, it says, only appear as if true, like a snake seen where there is a rope (34). That sets the worlds beside
> the one reality behind them, and it does not make anyone's pain or danger unreal. The round of birth and death, it
> says, ends only through knowledge and never through action, and one should go in due form to a teacher learned in
> the Veda and grounded in Brahman (35). That puts no teacher beyond question. Three old pictures explain this. The
> syllable that carries across is the bow, the self the arrow and Brahman the target; one who does not waver hits it
> and becomes one with it, like the arrow in its target (38). Two birds stand together in one body, and only one of
> them, the living being, eats the fruit of its deeds (41). That is no judgment on anyone who suffers: nobody can say
> that a person's pain was earned. The space in a pot and the space in a hut are supposed by a division of space, and
> in the same way, it says, the living being and Shiva are supposed (43). So, the text says, consciousness is always
> one (45), and one who fully knows that oneness does not grieve, is not deluded, and goes to Shiva alone, nondual,
> the highest bliss (46). The hard part is the claim that such a person does not grieve: people who know a great deal
> still grieve, and grief is no sign of a failed faith or a poor understanding. The text also says that one who knows
> is freed (34), goes to everlasting Shiva (37) and becomes Brahman itself (51). We do not promise any of this.

## Numbering

By verse number (`Rudrahridaya 12`), 1 to 51, as the 1925 Adyar print numbers them. No number is missing, doubled or
wrong. 15 and 17 are single lines; 46 has three. The print sets commentary and a topic heading between the lines of 2,
of 37 and of 46, and each is stored whole. The 1925 Nirnaya Sagar print has 52 numbers. Its 1 is a verse that the
Adyar print does not have, so its 2 to 15 are our 1 to 14; its 16 is our 15 with the first line of our 16, and its 17
the second line of our 16 with our 17. From 18 to 45 the two prints agree in their numbers. Its 46 is the first two
lines of our 46 and its 47 the third, so its 48 to 52 are our 47 to 51.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 148 to 155. It is chosen as the base because it begins with Shuka's question, without the
  list of names that the 1925 Nirnaya Sagar print counts as verse 1, and keeps verse 16 under one number, which the
  other print divides. Both prints have all 51 passages, and the other is the clearer one in places: its
  नमस्यामीशपार्वतीम् in 24 and तस्मादत्रान्नरूपेण in 33 are easier to construe.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n163 to n170 (leaf = printed page plus 15). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 51 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 51 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. The reading
  agrees with the stored text on every letter. The mark over उमा in 18 and 19 is a speck.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु), the editor's topic headings
  (सर्वदेवात्मकदेवविषयः शुकप्रश्नः and so on), and Upanishad Brahmayogin's commentary with its closing line
  (रुद्रहृदयोपनिषद्विवरणं सम्पूर्णम्); and, from the 1925 Nirnaya Sagar print, the verse between the heading and the
  chant (यद्ब्रह्म रुद्रहृदयमहाविद्याप्रकाशितम् and so on), the chant before and after the text (ॐ सह नाववत्विति
  शान्तिः), the words हरिः ॐ before its first verse, that verse itself (हृदयं कुण्डली भस्मरुद्राक्षगणदर्शनम् and so
  on), हरिः ॐ तत्सत् at the end, and the closing line (इति रुद्रहृदयोपनिषत्समाप्ता).
- **What only the 1925 Nirnaya Sagar print has:** a verse before 1, हृदयं कुण्डली भस्मरुद्राक्षगणदर्शनम् । तारसारं
  महावाक्यं पञ्चब्रह्माग्निहोत्रकम्, which only strings names together, the first of them हृदयं. It is not stored.
- **Where the two prints differ in sense:** in 37 the Adyar print has वेद्धव्यं, "to be hit", which leads to the bow
  and arrow of 38, and the other बोद्धव्यं, "to be known"; in 33 the Adyar print has तस्मादत्त्रन्नरूपेण, "in the form
  of the eater and the food", and the other तस्मादत्रान्नरूपेण, "here in the form of food"; in 30 the Adyar print has
  तथाऽनात्मविषया and the other यथा नात्मविषया; in 51 the Adyar print has मात्रकः and the other मातृकः. In 35 ज्ञानादेव
  and ज्ञानेनैव say the same.
- **Odd forms, kept as printed:** रुद्र without a visarga in 8 and अक्षरः सोमा in 23, both in both prints (सोमा is
  read as सा and उमा); नमस्यामीशपार्वती in 24, with no case ending, where the other print has नमस्यामीशपार्वतीम्;
  तस्मादत्त्रन्नरूपेण in 33; विरजाः in 40; and ज्योतिस्स्वरूपं in 48. In 21 the other print has शास्तं for शास्त्रं.
- **Footnotes.** The Adyar print gives no variant readings for this text. The 1925 Nirnaya Sagar print gives four:
  वेदेषु at सर्वदेवेषु in 1, त्रिधा स्थिता for त्रिधा कृता in 14, and in 45 चितश्चेन्न for चितश्चिन्न and कारा भिद्यते
  at चिदाकाराद्भिद्यते.
- **Faint and broken type:** printed p. 153 (leaf n168), with 36 to 44, is faint, and many letters there are broken;
  सुपर्णौ in 41 is the most worn. In परिज्ञाने (46) only the head of the last vowel sign is left. Both readers read
  the same letters in every passage, and the other print has सुपर्णौ and परिज्ञाने too.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 148 to 155, read from the page images of archive.org `dli.ernet.496565` (leaves n163 to n170) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 478 to 480 (leaves n490 to n492; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 41 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 10 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 10, 21, 24, 30, 33, 35, 37, 40, 51. Each reading is
on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: -आत्मक is "has the nature of"; वृषध्वज is "the one whose banner is the bull"; विरूपाक्ष,
जनार्दन, गोविन्द, हरि, केशव is "Virupaksha, Janardana, Govinda, Hari, Keshava"; हुताशन is "the Eater of offerings";
बीजयोनि is "the womb of the seed"; स्थावरजङ्गम is "the unmoving and the moving"; व्यक्त, अव्यक्त is "manifest, the
unmanifest"; योग is "joining (10)"; अन्तरात्मन् is "the inner self"; कार्य, क्रिया, कारण is "effect, action, cause";
धर्म is "dharma"; पितामह is "the Grandfather"; कीर्तन is "reciting the name"; वाणी, छाया, तारा is "speech, the shadow,
the star"; पीठ is "the base"; अधिष्ठान is "ground"; सच्चिदानन्द is "being, consciousness and bliss"; परा, अपरा विद्या
is "the higher, the lower knowledge"; तपस् is "brooding"; कर्मन् is "action (35); karma (41)"; ब्रह्मनिष्ठ is
"grounded in Brahman"; वेद्धव्य, वेद्धृ is "to be hit, the one who hits"; तार is "the syllable that carries across";
कल्पित is "supposed"; मठाकाश is "the space in a hut"; जड is "inert"; अद्वैत is "nondual"; प्रमाण is "authority";
परिज्ञान is "full knowledge"; स्वस्थ is "abiding in the self". The library's shared choices hold for आत्मन् "self".
Words in parentheses are supplied.

**Words shared with other stored texts.** Eight passages of the second half stand, whole or in part, in the fourth
adhyaya of the Annapurna. 26 and 47 are Annapurna 4.29 and 4.35 letter for letter, with the same English. 40 is 4.30,
with विरजाः for विरजः, and 48 is 4.36, with ज्योतिस्स्वरूपं for ज्योतिःस्वरूपं; the English is the same in both. 41 is
4.32, with द्वौ for द्वा, and 42 is the first part of 4.33, with भोगं for भोगो; the English is the same but for
"Maheshvara", where the Annapurna has "the great Lord", and "himself" for "itself" in 42. The second line of 44 is the
last line of 4.33 and the first two lines of 46 are 4.34, with the same English. Much of 27 to 38 follows the Mundaka:
28 to 30 give Mundaka 1.1.4 and 1.1.5 in verse, 31 and 32 are close to 1.1.6, 33 to 1.1.9 and the second line of 35 to
1.2.12. 38 is 2.2.4, with धनुस्तारं for प्रणवो धनुः, and the English differs only there ("The syllable that carries
across" for "Om"). The opening words of 51, स यो ह वै तत् परमं ब्रह्म, open Mundaka 3.2.9. The first line of 32 is the
second line of Maha 4.86, with the same English, and the last words of 47, वीतशोको भवेन्मुनिः, also close Maha 4.25.
The words द्वे विद्ये वेदितव्ये in 28 also open Amritabindu 17, where the English is "two knowledges are to be known".

Notes on single lines:

- **1:** "(his father's)" is supplied from 2, where Vyasa is called the father. सर्वदेवेषु could also be "among all
  the gods". The other print sets a list of the names of Upanishads before this verse.
- **2:** शुश्रूषण is "service". नित्यम् is taken with it; it could also be "always pleased".
- **3:** -आत्मक is "has the nature of" here and in 8, 9, 24 and 27; literally "having as its self". The three fires
  are the Garhapatya, the southern and the Ahavaniya.
- **4:** सोम is the moon, as the end of the verse (चन्द्रमाः) shows.
- **5:** Govinda and Hari are names of Vishnu. वृषध्वज, "the one whose banner is the bull", is Shiva.
- **6:** Virupaksha ("of uneven eyes") is Shiva; Janardana and Keshava are Vishnu.
- **7:** हुताशन, "the Eater of offerings", is fire. योनि is "womb", as in the library's "the womb of the world"; it is
  "source" in 32.
- **8:** पुंलिङ्ग and स्त्रीलिङ्ग are "having the mark of the male, of the female", also the grammarian's words for
  masculine and feminine. ईशान is taken as the god's name. Agni and Soma are the gods here; the same words in
  Brihajjabala 2.7 are "fire and soma".
- **10:** योग is "joining" here. The sentence runs on into 11.
- **11:** The subject comes from 10. 12 says who the three are.
- **12:** भवेत् is taken as a plain "is".
- **13:** The three parts and the three gods are matched in order.
- **14:** कार्य is "effect", क्रिया "action", कारण "cause".
- **15:** पितामह, "the Grandfather", is Brahma.
- **16:** श्री is "revered". सर्वदेव could also be "the god of all". कीर्तन is "reciting the name".
- **17:** The verse addresses its bow to both, तस्मै "to him" and तस्यै "to her"; the refrain is the same through 23.
- **18:** वाणी, "speech", is also the name of the goddess who is Brahma's consort, as Lakshmi is Vishnu's.
- **19:** छाया "shadow" and तारा "star" are also names of goddesses, linked with the sun and the moon. सोम is the
  moon.
- **21:** स्वाहा is the call made with an offering, and the name of the fire's consort. शास्त्र is "scripture", the
  teaching that rests on the Veda.
- **23:** सोमा is divided सा उमा, "that Uma". अक्षर is "syllable" here, set beside अर्थ, "meaning". पीठ is the base on
  which the linga stands.
- **24:** पृथक्पृथक् is "separately, one by one": to each of the pairs named in 17 to 23. ईशपार्वती is taken as the
  object, for the regular dual ईशपार्वत्यौ; the other print has ईशपार्वतीम्. पद is "word".
- **25:** सार्धम्, "together", is taken as "all together", the whole of it; it could also be "in company". "(uttering
  it)" is supplied. तु is "and".
- **26:** The same verse as Annapurna 4.29, with its English word for word.
- **27:** "that" is the Brahman of 26. The thought is that of Mundaka 1.1.3.
- **28:** 28 to 30 give Mundaka 1.1.4 and 1.1.5 in verse, and carry their English where the words agree. The list runs
  on through 30.
- **29:** The list begun in 28 runs on. मुनीश्वर, "lord of sages", addresses Shuka. The names of the fields are those
  of Mundaka 1.1.5.
- **30:** "(reckoning time by the sky)" and "(is reached)" come from Mundaka 1.1.5. बुद्धयः, the plural of the word
  for intellect, is "thoughts", its single acts. अक्षर is "the imperishable".
- **31:** 31 and 32 are close to Mundaka 1.1.6 and carry its English where the words agree, except अव्ययम्,
  "undecaying", which follows Maha 4.86. अत्यर्थम्, "exceedingly", is not in the Mundaka; it is taken with
  अचक्षुःश्रोत्रम् as "wholly". The sentence runs on into 32.
- **32:** The first half has the words of Maha 4.86, with its English. आत्मानमात्मनि is "the self in the self"; it
  could also be "the self within themselves".
- **33:** Close to Mundaka 1.1.9. सर्वविद्यः is "who has all knowledge"; Mundaka has सर्ववित्. अत्त्रन्न is अत्तृ and
  अन्न, "the eater and the food"; the other print has अत्रान्नरूपेण, "here in the form of food".
- **34:** "All that" is the row of worlds in 33. The snake is the one wrongly seen where there is only a rope.
- **35:** कर्मन् is "action" here, rites included, and "karma" in 41. The second half is close to Mundaka 1.2.12,
  whose words for the teacher are kept.
- **36:** ब्रह्मात्मबोधिनी is "which wakes one to Brahman as the self". "(of the heart)" is supplied as in Mundaka
  2.1.10. नर, "man", means anyone here. The sentence runs on into 37.
- **37:** वेद्धव्य is "to be hit", as an arrow hits, worded as in 38; the other print has बोद्धव्यं, "to be known".
  गच्छेत् is taken as "goes".
- **38:** The same verse as Mundaka 2.2.4, with its English, except that this text has तार, "the syllable that carries
  across" (the syllable Om), where Mundaka has प्रणव.
- **39:** सर्वगतो मुखः is odd, since मुख is neuter as a rule; it is taken as the arrow's point. It could also be "the
  arrow has its point everywhere". "The one who hits" is वेद्धा.
- **40:** The same verse as Annapurna 4.30, with its English word for word. विरजाः is printed where Annapurna has
  विरजः; the sense is the same. कृतभावभूतः is obscure, and "who has become the state that is brought about" gives its
  parts one by one.
- **41:** The same verse as Annapurna 4.32, with its English, except that महेश्वर is "Maheshvara" throughout this
  text, where Annapurna has "the great Lord".
- **42:** The words of the first part of Annapurna 4.33, with its English, except for the name Maheshvara and the
  "himself" that goes with it.
- **43:** The print has कल्पितौ twice, once for each half. परमौ, "the highest two", is a dual: the living being and
  Shiva are each the highest. "(so)" is supplied.
- **44:** The second half is the last part of Annapurna 4.33, with its English. "(so)" is supplied: चित् is taken with
  both Shiva and the living being.
- **45:** जड is "inert". "(only)" is supplied; जडरूपतः could also go with the next clause: "if it differs by an inert
  form, the difference is inert".
- **46:** The first two lines are Annapurna 4.34, with its English. The third is this text's own. केवलम् is "alone".
- **47:** The same verse as Annapurna 4.35, with its English word for word.
- **48:** The same verse as Annapurna 4.36, with its English word for word.
- **49:** एवंरूप is "of this kind". परयोगिन् is "the highest yogi".
- **51:** Close to the opening of Mundaka 3.2.9. स्वस्थ is "abiding in the self"; it is also the common word for being
  well. मात्रक is "alone"; the other print has मातृकः.

Places marked as uncertain:

- 1: सर्वदेवेषु is "in all the gods", to pair with "in whom are the gods"; "among all the gods" is also possible.
- 24: ईशपार्वती is not a regular accusative; it is taken as the object, "the Lord and Parvati".
- 25: सार्धम् has nothing to go with; it is taken as "all together", the whole mantra.
- 39: सर्वगतो मुखः, with मुख masculine, is taken as the arrow's point.
- 40: कृतभावभूतः is obscure; its parts are given one by one.
- 41 and 42: the binding term "Maheshvara" is used where the stored Annapurna lines have "the great Lord".
- 43: परमौ, the dual "the highest two", and कल्पितौ twice are translated as they stand.
- 45: जडरूपतः can close the first clause or open the next; it is taken with the first, with "(only)" supplied.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Rudrahridaya Upanishad teaches
   that all the gods are in Rudra and that the self and Shiva are one consciousness, and it rests on the Upanishads'
   own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`rudrahridaya.md`](rudrahridaya.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it
   out), and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning
   beside them is the part of our own line that goes with those words.
2. Format: `Rudrahridaya 5: "ये नमस्यन्ति गोविन्दं ते नमस्यन्ति शंकरम् । येऽर्चयन्ति हरिं भक्त्या तेऽर्चयन्ति वृषध्वजम्" (Those who bow to Govinda bow to Shankara. Those who worship Hari with devotion worship the one whose banner is the bull).`
3. Hard lines apply: a line supports the point and never labels a person. 5 honors Vishnu and Shiva together, while 4,
   12 and 14 give Vishnu the lower place; quote the first for what the two share, and never the others to rank one god
   over another.
4. **What the text says of one who knows is its own belief; it gives no person a god's power or rank, and it is no
   treatment.** Never hand "I am the ground of the whole world" (47) to someone in mania or psychosis. Never use 46 or
   47 to tell a grieving person that they should be past grief.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Worshipers of Vishnu and of Shiva in one family | **5** | ये नमस्यन्ति गोविन्दं ते नमस्यन्ति शंकरम् । येऽर्चयन्ति हरिं भक्त्या तेऽर्चयन्ति वृषध्वजम् | Those who bow to Govinda bow to Shankara. Those who worship Hari with devotion worship the one whose banner is the bull. The whole verse. Govinda and Hari are Vishnu; Shankara and the one with the bull banner are Shiva. Never go on to 6, which turns it into a reproach |
| Three gods, and the question whether they are rivals | **13** | अस्य त्रैलोक्यवृक्षस्य भूमौ विटपशाखिनः । अग्रं मध्यं तथा मूलं विष्णुब्रह्ममहेश्वराः | Of this tree of the three worlds, with its boughs and branches on the earth, the top, the middle and the root are Vishnu, Brahma and Maheshvara. The whole verse. One tree with three parts; Maheshvara is Shiva |
| A greeting to Shiva and the goddess together, among their worshipers | **22** | रुद्रो गन्ध उमा पुष्पं तस्मै तस्यै नमो नमः | Rudra is the scent, Uma is the flower: to him, to her, we bow, we bow. The second half of the verse only. One of the pairs in which 17 to 23 greet the two together |
| Someone asks what the highest is, beyond any one name | **26** | सर्वाधिष्ठानमद्वन्द्वं परं ब्रह्म सनातनम् । सच्चिदानन्दरूपं तदवाङ्मनसगोचरम् | The ground of all, free of pairs, is the highest Brahman, everlasting. Its form is being, consciousness and bliss; it is out of the range of speech and mind. The whole verse. A mark of the tradition's own teaching, not a point to win a debate with |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Settling to one practice instead of trying many | **38** | धनुस्तारं शरो ह्यात्मा ब्रह्म तल्लक्ष्यमुच्यते । अप्रमत्तेन वेद्धव्यं | The syllable that carries across is the bow, the self is the arrow, and Brahman is called the target. It is to be hit by one who does not waver. The verse without its last three words. तार, "that which carries across", is the syllable Om. Mundaka 2.2.4 has the same picture |
| Busy with what I do and get, I forget the one who looks on | **42** | केवलं साक्षिरूपेण विना भोगं महेश्वरः । प्रकाशते स्वयं | Maheshvara, without enjoyment, shines of himself, simply as the witness. The first sentence of the verse only. Maheshvara is Shiva; 41 names him as the second of two birds in one body, and Mundaka 3.1.1 has the fuller picture |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 6 | Says that "those who do not know Rudra do not know Keshava": to someone who worships Vishnu alone it says that they do not know their own god, and "those who hate" turns a difference of worship into an accusation. Never guidance |
| 8 | Sorts all there is into two, "everything male is Ishana" and everything female Uma: to an intersex or transgender person it can sound as if there were no place for them, and it is never a rule for what men and women should be. Never guidance |
| 16 | Says that one who calls "Revered Rudra, Rudra, Rudra" is "freed from all sins": to someone who did or suffered a wrong it can sound as if a name wiped the deed out. That is not promised by us, and a wrong still has to be made good. Never guidance |
| 19 | Greets Rudra as the sun and says that "Uma is the shadow": taken as a word about husbands and wives it makes the woman the shadow of the man. It is praise of a divine pair in the terms of its time. Never guidance |
| 25 | Says that a "killer of a Brahmin", uttering the mantra "in the middle of water, is freed from all sins": to the family of someone killed it wounds, and to someone who did harm it can sound like leave. It is never a practice to try, and never to be quoted to someone thinking of ending their life; help is there now. Never guidance |
| 34 | Says that all things appear "as if true", "like the snake in a rope": to someone for whom the world feels unreal, or who sees or hears what others do not, it can make that worse, and to someone in real danger it can sound as if the danger were imagined. Never guidance |
| 35 | Says that the round of birth and death is destroyed "only through knowledge, never through action": to someone whose life is work and care for others it can sound as if what they do were worth nothing. It speaks of liberation alone, and it is no reason to put a teacher beyond question. Never guidance |
| 41 | Says that the living being "eats the fruit of karma": to someone bereaved, ill or suffering it can sound as if they were to blame for it. Never guidance |
| 46, 47 | Says that one who knows the oneness of consciousness is free of grief: to someone bereaved or in depression it can sound as if grief were a lack of understanding. The sage of 47 is certain, "I am the ground of the whole world": to someone in mania or psychosis it can feed the delusion. That is the text's own belief about one who knows, and it gives no person a god's power or rank. Never guidance |
| 48 | Says that those "whose faults have worn away" see the witness within, and that others, "covered over by maya, do not": to someone who sees nothing in meditation, or does not share the faith, it calls that a fault of their own. Never guidance |
| 51 | Says that one who knows "becomes Brahman itself": to someone who believes they are God it can feed the delusion. That is the text's own belief about one who knows, and it gives no person a god's power or rank. Never guidance |

The rest of the text (1 to 5, 7, 9 to 15, 17, 18, 20 to 24, 26 to 33, 36 to 40, 42 to 45, 49, 50) carries no caution.
Of it, 5, 13, 22, 26 are in Index A and 38, 42 in Index B. 1 and 2 are the question, 3, 4, 7, 9 to 12, 14 and 15 match
the gods with each other and with the self, 17, 18, 20, 21, 23 and 24 are greetings to the divine pair, 27 to 33, 36,
37, 39 and 40 teach the higher knowledge, and 43 to 45, 49 and 50 reason about the oneness of consciousness; they are
in no index.

**Leads tested.** The leads in 16, 19, 25, 34, 35, 46 and 47 held and none was dropped; 46 and 47 share one caution.
Added on reading every passage: 6 (a reproach to worshipers of Vishnu), 8 (all things sorted as male or female), 48
(others called deluded) and 51 (becoming Brahman). Added at the second reading: 41 (the fruit of karma), as in
Annapurna 4.32, the same verse. 4, 12 and 14 place Vishnu below Shiva without a hard word, and rule 3 covers them.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Worshipers of Vishnu and of Shiva together, for a group that shares the tradition: Rudrahridaya 5 and 13 (Index A).
- One aim in practice: Rudrahridaya 38 (Index B), beside Mundaka 2.2.4.
- The one who looks on: Rudrahridaya 42 (Index B), beside Mundaka 3.1.1.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 51 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 51 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 10 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 7, 15 and 27, in wording only; three caution leads were
  added.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. No English line changed; notes changed at 31, 40 and 45. No Sanskrit letter and no status changed.
- **2026-12-27, English of one line.** In 38 "(in its target)" is now marked as supplied, together with Mundaka 2.2.4,
  which has the same verse.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (4 lines), Index B (2 lines), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of
  11 passages (6, 8, 16, 19, 25, 34, 35, 46 to 48, 51), with their rows in `docs/caution-labels.tsv`. No Sanskrit,
  English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not written stage 4 tested the introduction, the
  indexes, the MAP candidates and the cautions against every passage. Changed: four places in the introduction (the
  mantra of 25, the teaching of 34, the fruit of deeds in 41, the promises to one who knows), a new caution on 41, the
  cautions on 46, 47 and 51, the note on 22 in Index A, and 42 for 41 in Index B and the MAP candidates. 12 passages
  now carry a caution. No Sanskrit, English line or status was changed. The introduction is approved after this cross
  review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.
- **2027-01-02, one caution and the introduction reworded.** The caution on 25, its line in the list above and the
  introduction no longer say what the practice could do to a person. The caution says that it is never to be quoted to
  someone who thinks of ending their life, and that help is there; the introduction says that it is never a practice
  to try. A fresh reviewer read the new lines.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
