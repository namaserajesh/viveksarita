# Rudrahridaya Upanishad: the whole text

The *Rudrahridaya Upanishad*: 51 numbered passages, all in verse, in one file, [`rudrahridaya.md`](rudrahridaya.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-27. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text रुद्रहृदयोपनिषत्, "the Upanishad of Rudra's heart", so that is the registry's
Devanagari title, and the library's English title follows it. The 1925 Nirnaya Sagar print adds ॥ ८८ ॥, its number in
that book, and closes the text इति रुद्रहृदयोपनिषत्समाप्ता. The 1925 Adyar print has no closing line that names the
text, which ends with इत्युपनिषत् inside 51; the closing line of its commentary has the same name and counts the text
number 85 of the 108. The word हृदय does not occur in the 51 stored passages.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> Shuka asks his father Vyasa which god is in all the gods (1, 2). Vyasa answers that Rudra has the nature of all the
> gods, and that Uma, Vishnu and Brahma are not apart from him (3 to 15). A litany bows to Rudra and Uma as pairs,
> such as sun and shadow (17 to 23). Then come Brahman, the ground of all (26, 27), the lower and the higher knowledge
> (28 to 32), and freedom through knowledge, not action (34 to 37). The self is the arrow and Shiva the target (38,
> 39). The living being and Shiva are held apart only through maya, for consciousness is one (41 to 46). One who knows
> this goes nowhere and becomes Brahman (49 to 51).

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

## Corrections log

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

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator,
  for whoever writes that list:
  - **16:** Never quote to someone burdened by guilt or by harm done to others, as a promise that saying a name
    removes it.
  - **19:** Never quote to tell a woman that she is second to a man or his shadow: it pairs Rudra with the sun and Uma
    with the shadow.
  - **25:** Never quote to anyone who has caused a death, or to someone grieving a killing, because it promises
    release from that sin for reciting in water; nor to someone hurt by caste, because it sets the killing of a
    Brahmin apart.
  - **34:** Never quote to someone who feels that nothing is real: it says that the whole world only appears as if
    true, like a snake seen in a rope.
  - **35:** Never quote to someone who is leaving duties, work or treatment undone: it says that action never brings
    release.
  - **46:** Never quote to someone in fresh grief, because it says that one who knows does not grieve.
  - **47:** Never quote to someone in fresh grief, because it makes freedom from grief the mark of a sage.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1925 Adyar print as the base for this text
  is ours.
