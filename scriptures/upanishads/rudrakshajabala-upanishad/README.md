# Rudrakshajabala Upanishad: the whole text

The *Rudrakshajabala Upanishad*: 49 numbered passages, verse with prose at the opening, at 26 and in the last four, in
one file, [`rudrakshajabala.md`](rudrakshajabala.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text रुद्राक्षजाबालोपनिषत्, so that is the registry's Devanagari title, and the
library's English title follows it. The text calls itself by the same name in 49 (रुद्राक्षजाबालोपनिषदं). The 1925
Nirnaya Sagar print adds ॥ ९१ ॥, its number in that book, and closes the text इति रुद्राक्षजाबालोपनिषत्समाप्ता. The
1925 Adyar print has no closing line that names the text, which ends with इत्युपनिषत् inside 49; the closing line of
its commentary has the same name and counts the text number 88 of the 108. The rudraksha (रुद्राक्ष) is the bead that
worshipers of Shiva wear (17); 47 explains the word as Rudra's eye.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Rudrakshajabala Upanishad is about the rudraksha, the rough brown seed that worshipers of Shiva wear as beads.
> The word means "the eye of Rudra", and Rudra is a name of Shiva. Bhusunda asks Kalagnirudra, whose name means Rudra
> as the fire of time, how the beads arose and what comes from wearing them (1). The answer is a story: he closed his
> eyes for the slaying of the demons of the three cities, drops of water fell from them and became the rudrakshas (2);
> his eye was held open for thousands of divine years, and the teardrops became great rudraksha trees (4, 5). Then the
> text sorts the beads. It gives their sizes (8, 9), says which are good and which to avoid (13 to 17), and tells how
> many to wear and where, "asleep or drinking, at all times", with three hundred called the lowest number and a
> thousand the highest (17 to 22) and with which mantras, sacred words (23 to 25). It goes through the beads of one to
> fourteen faces, the lines that run down the seed, and says for each what it is or which deity goes with it (27 to
> 42).
>
> The text makes large promises for the beads. Merely saying the name is said to give the fruit of giving ten cows
> (2), and wearing a bead is said to bring merit counted in crores, tens of millions (6 to 8), to take away the sin
> done by day and by night (6) and, on days such as an eclipse or the full moon, to free the wearer at once from all
> sins (44). Of the five-faced bead it says that Shiva, the Five-faced one, drives away even the killing of a man
> (31). The six-faced and the seven-faced are said to give great prosperity and health (32, 34) and intelligence,
> knowledge and purity (33, 35), the eleven-faced to increase good fortune (39), the thirteen-faced to give what is
> desired (41) and the fourteen-faced to take away every disease (42). One who wears a one-faced bead and has
> conquered the senses is said to dissolve into the highest reality (27). None of this is true as a promise: a seed
> cures nothing, wipes out no wrong, undoes no killing, grants no wish, frees nobody and brings no money, and a costly
> bead or a thousand beads do no more than one cheap bead. The text also lists liquor, meat, garlic, onion and "the
> village pig" as food to avoid (43); that is a rule for those who wear the beads and no judgment on what anyone eats.
> There is a second hard part. The text says that the trees were born in four classes by Shiva's command, sorts the
> beads by color into the same four, white for Brahmins (priests), red for Kshatriyas (rulers and warriors), yellow
> for Vaishyas (farmers and traders) and black for Shudras (those set to serve the others), and tells each to wear its
> own (10 to 12). We do not share that ranking. At the end Sanatkumara and others ask once more, the name is explained
> again (46, 47), and wearing the beads is said to give the fruit of giving thousands of cows, up to a crore (48). A
> Brahmin who studies the text is promised that he is purified of killing a Brahmin, drinking liquor, stealing gold,
> "going to the teacher's wife" and talking with "the fallen", gains union with Shiva and does not return (49). That
> is not true: no reading undoes a killing or a theft. The same passage tells people to tie on the body something that
> "kills demons and carries across death", and says that the whole earth is not enough for the teacher's fee, and that
> any cow given with faith therefore counts as the fee. Nothing tied on the body keeps death away, and no student owes
> a teacher a gift they cannot afford. We do not promise anything after death, and we do not share the limit by birth
> or the shunning of those it calls fallen.

## Numbering

By passage number (`Rudrakshajabala 12`), 1 to 49, as the 1925 Adyar print numbers them. No number is missing, doubled
or wrong. The print sets commentary and a topic heading between the two lines of 8 and of 17, and each is stored
whole. The 1925 Nirnaya Sagar print numbers its verses in two series, 1 to 23 and again 1 to 19, and leaves the prose
between them and after them without numbers. In the first series its 1 holds our 1 to 3, and its 2 to 23 are our 4 to
25. The prose between the series is our 26, with the words that introduce the verses at the head of our 27. In the
second series its 1 to 19 are our 27 to 45, and the prose after it is our 46 to 49. No number stands for the same
passage in both prints but the first. The sentences often run on into the next verse, as in 7, 13, 15, 16, 19 and 20.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 156 to 164. It is chosen as the base because it numbers the whole text once, 1 to 49, the
  prose included, while the 1925 Nirnaya Sagar print starts its numbers twice and leaves our 26 and 46 to 49 without
  any; and it has in 49 the sentence on study in the morning (प्रातरधीयानो रात्रिकृतं पापं नाशयति), which the other
  print lacks. The other print is the easier one to divide in 24, where it has the separate words व्योमव्याप्यपि
  चोदरे.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n171 to n179 (leaf = printed page plus 15). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 49 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 49 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. The reading
  agrees with the stored text on every letter.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (आप्यायन्तु), the editor's topic headings
  (रुद्राक्षविषयो भुसुण्डप्रश्नः and so on), his footnotes of variant readings, and Upanishad Brahmayogin's commentary
  with its closing line (रुद्राक्षजाबालोपनिषद्विवरणं सम्पूर्णम्); and, from the 1925 Nirnaya Sagar print, the verse
  between the heading and the chant (रुद्राक्षोपनिषद्वेद्यं महारुद्रतयोज्ज्वलम् and so on), the chant before and after
  the text (ओमाप्यायन्त्विति शान्तिः), the words हरिः ॐ before 1, हरिः ॐ तत्सत् at the end, and the closing line (इति
  रुद्राक्षजाबालोपनिषत्समाप्ता).
- **What only one print has:** the Adyar print has in 49 the words प्रातरधीयानो रात्रिकृतं पापं नाशयति, on study in
  the morning, which the 1925 Nirnaya Sagar print lacks. No passage is missing in either.
- **Where the two prints differ in sense:** in 10 the Adyar print says that the four classes were born as trees
  (वृक्षा जाताः), and the other that they were born in vain (वृथा जाताः); in 13 the Adyar print has छिन्नभिन्नं, "cut
  and broken", and the other भिन्नभिन्नं; in 34 the Adyar print has सप्तमात्रा, taken as the seven Mothers, and the
  other सप्तमाला, "seven garlands"; in 35 the Adyar print has धारयतः, "for one who wears it", and the other धारणतः,
  "from wearing it"; in 38 the Adyar print has दर्शात् प्रशान्तिजनकं, "it brings about calm from being seen", and the
  other दशाप्रशान्तिजनकं; in 40 the Adyar print has तत्परः, said of the wearer, and the other तत्परम्.
- **Inside the text, in both prints:** in 2 the eyes are closed (निमीलिताक्षोऽभवम्) when the drops fall, and in 4 the
  eye is held open (चक्षुरुन्मीलितं); and in 48 the ears are given the fruit of eleven thousand cows and then said to
  be beyond telling.
- **Odd forms, kept as printed:** दध्याद् in 18, in both prints; व्योमव्याप्यभिचोदरे in 24, set as one word (there
  व्योमव्याप्यपि चोदरे); अष्टमात्रधिदैवतम् in 35, beside सप्तमात्राधिदैवतम् in 34 with a long vowel (the other print
  has the long vowel in 35 too); यमदैवमुदाहृतम् in 38 (there यमदैवत्यमीरितम्); तन्नाळं in 45 (there तन्नालं);
  पिप्पलादयश्च in 46 (there पिप्पलादादयश्च); and राक्षोघ्नं in 49 (there रक्षोघ्नं). In 25 both prints set पञ्च
  ब्रह्मभिरङ्गैश्च with a space after पञ्च, and our English takes the first two words together.
- **Footnote readings of note:** in 18 one copy of the Adyar print has पञ्चदशं for पञ्चशतं, so fifteen beads and not
  five hundred; in 16 one has साम्येन for सौम्येन; in 23 two have मुखं at कण्ठे; in 38 one has दर्शनाच्छान्ति, and the
  1925 Nirnaya Sagar print gives there दर्शनाच्छान्तिजनकं पापानां नात्र.
- **Broken type:** in लभते (8) and नावकल्पते (49) only the head of the last vowel sign is left, and the ष् of
  श्लेष्मातकं (43) is worn. Both readers read the same letters, and the other print has them too.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 156 to 164, read from the page images of archive.org `dli.ernet.496565` (leaves n171 to n179) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 493 to 495 (leaves n505 to n507; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 32 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 17 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. The two transcriptions of the witness differed at one letter, in 27,
looked at again on the enlarged page image: एकवक्त्नं, with न for र, a slip of that print, recorded on the Check line.
The page or pages named for the witness are those of its own passage that holds the words, so two neighboring passages
here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 2, 10, 11, 13, 14, 18, 24, 25, 27, 34, 35, 38, 40, 41,
46, 48, 49. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: कारणात्, अर्थाय (अनुग्रह) is "for the sake of grace"; लक्ष, कोटि is "lakh, crore"; उत्तम,
मध्यम, अधम is "the highest, middling, the lowest"; कण्टक is "point"; सर is "strand"; माला is "garland"; कण्ठ, गल is
"throat, neck"; स्वरूप, स्वरूपक is "own nature"; परतत्त्व is "the highest reality"; आत्मक is "has ... as its self";
अधिदैवत, अधिदैव is "presiding deity"; मातृ (सप्त, अष्ट) is "the seven, eight Mothers"; महाश्री is "great prosperity";
आरोग्य is "health"; सौभाग्य is "good fortune"; सिद्धि is "accomplishment"; प्रीयते, तुष्यति, प्रसीदति is "is pleased,
is satisfied, becomes gracious"; सुधी, बुध; मनीषिन्; विचक्षण is "the wise (one); the thoughtful; the discerning one";
मूलमन्त्र, बीजमन्त्र, अङ्ग is "root mantra, seed mantra, limb (mantra)"; जाति, जातीय is "class"; संहार, संहाराक्ष is
"destruction, the eye of destruction"; विधि is "rule"; भस्मज्योतिः is "the light of ash"; पतित is "the fallen". The
library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** No passage stands whole in a text stored before this batch, but the last
four share long runs of words with the Brihajjabala, which is added with it. The opening of 46 is Brihajjabala 7.15,
with the same English. 47 has the words of 7.16, with संहारकाले and a few connecting words besides. 48 has the first
part of 7.17, with स एव भस्मज्योती for स एष भस्मज्योती. In 49 the words from स महान् भवति to सा दक्षिणा भवति are those
of 6.18, with two short sentences on the offering and the worship, and the words तथा राक्षोघ्नं, set into them. The
English is the same where the Sanskrit is. The list ब्रह्महत्यासुरापानस्वर्णस्तेय in 49 also stands in Paingala 4.29,
with nearly the same English; there गुरुतल्पगमन follows, and here गुरुदारगमन. The close of 49, न च पुनरावर्तते न च
पुनरावर्तत, also closes Atmabodha 2.31 and, with पुनरावर्तते both times, Chandogya 8.15.1, with the same English,
"does not return again". Inside the text the second line of 32 and of 34 is the same, with the same English. The two
sentences of 49 on study in the morning and in the evening are nearly those of Akshamalika 16 and Ganapati 16,
पतितसंभाषणात् पूतो भवति is also in Surya 8, and सर्वतीर्थफलमश्नुते in Bhasmajabala 1.11, with the same English.

Notes on single lines:

- **1:** रुद्राक्षोत्पत्तिः is "the arising of the rudraksha".
- **2:** त्रिपुर: the three cities of the demons, which Shiva destroyed. निमीलिताक्षः is "with eyes closed"; verse 4
  says that the eye was held open. The text leaves both.
- **3:** कथम्, "how", stands twice. The first question may also be "what is it called when it is placed where?"
- **4:** दिव्यवर्ष: a year of the gods. अक्षिपुट is the hollow, or the lids, of the eye. The verse differs from 2,
  where the eyes are closed.
- **5:** स्थावरत्व, "the state of unmoving things": that of plants.
- **6:** A lakh is a hundred thousand, a crore ten million. दिवारात्रिकृतम् is "done by day and by night".
- **7:** The second half runs on into 8, where the merit is that of murmuring. तस्य is "of it", the rudraksha.
- **8:** तज्जप is "murmuring with it", on the beads; it could also be "murmuring its (mantra)". धात्री is the amalaka.
- **9:** बदरी is the jujube. प्रक्रिया, "procedure", may point back to the sizes or forward to what follows.
- **10:** वृक्षा जाताः is taken as "were born as trees"; the other print has वृथा, "in vain". तज्जातीय is "of those
  classes", the birth groups just named.
- **11:** The words are about beads. वर्ण in रक्तवर्णक is "color".
- **12:** राजन्, "king", stands for the Kshatriya. बिभृयात् and धारयेत् are both "should wear".
- **13:** कण्टक is literally "thorn": the points on the bead. छिन्नभिन्नम् is counted as two, "cut" and "broken",
  since 14 speaks of six. The sentence ends in 14.
- **14:** व्रण, "sore", is a blemish on the bead. अयुक्त is "not fitting", or "not joined".
- **15:** क्षौम is "linen". The sentence runs on into 16, where "the discerning one" is its subject.
- **16:** सर्वगात्रेण सौम्येन is taken of the beads; it could be said of the wearer, "with the whole body gentle". The
  second sentence ends in 17.
- **18:** मणिबन्धे, "wrist", and स्कन्धे, "shoulder", are singular; the numbers may be meant for each.
- **19:** मालामुपवीतम्: a garland worn as the sacred thread is worn, across the chest; or "a garland (and) a sacred
  thread". The sentence ends in 20.
- **20:** The second sentence ends in 21.
- **21:** सूत्रम् is "thread". सुप्ते पीते is literally "when (one has) slept, when (one has) drunk".
- **22:** Beads on the whole body are meant.
- **23:** कण्ठ is "throat" and गल "neck"; the verse keeps them apart.
- **24:** व्योमव्याप्यभिचोदरे is hard. The commentary takes उदर, "belly", as the hollow inside the bead, filled with
  space, and the fifty as the letters of the alphabet placed on the string. The line takes उदर as the wearer's belly,
  since 23 and 24 name parts of the body. व्योमव्यापिन्, "pervading space", is the name of a Shaiva mantra; "(with the
  mantra)" is supplied.
- **25:** अङ्ग: the mantras placed on the limbs. The print divides पञ्च from ब्रह्मभिः; they are taken together. What
  the numbers three, five and seven count is not said outright: three garlands, five garlands, seven garlands, or
  strands. The commentary too reads "the five Brahman mantras", and takes the root mantra as the five-syllabled one.
- **26:** The sentence is loose, with both पप्रच्छ, "asked", and होवाच, "said". अरिष्ट is "misfortune", also a sign of
  coming death.
- **27:** मुख, वक्त्र, "face": one of the lines that run down a bead. परतत्त्व is "the highest reality".
- **28:** अर्धनारीश्वर, अर्धनारीश: the Lord who is half woman, Shiva and the goddess in one body.
- **29:** हुतभुज्, "the Eater of offerings", is Agni, fire.
- **30:** चतुर्वक्त्र, "the Four-faced one", is the god Brahma.
- **31:** पञ्चवक्त्रः is masculine, so it is taken as Shiva of the five faces; it could be loosely the bead. पुंहत्या
  is "the killing of a man".
- **32:** अपि, "also", carries little here. The second half is the same as in 34.
- **33:** The verse is taken to go on speaking of the six-faced bead. The compound can also be "for the purity of
  intelligence, understanding and wealth". विनायक is Ganapati.
- **34:** सप्तमात्राधिदैवतम् is taken as मातृ, "mother", with a long vowel for the regular सप्तमात्रधि-, the form 35
  has. Letter for letter it would be "the seven measures". The other print has सप्तमाला-, "seven garlands".
- **35:** The first half still speaks of the seven-faced bead. शुचिः, "pure", stands loose in the sentence.
  अष्टमात्रधि- is from मातृ, "mother".
- **36:** सत्यवादिनः is taken as "with one who speaks the truth", as तस्य stands with "pleased" in 28 to 30; it could
  also describe the gods, "these, who speak the truth".
- **38:** दर्शात् is "from being seen". The other print has दशाप्रशान्तिजनकम्, "it brings about the calming of the
  (planetary) periods". यम is the god of death. The commentary explains it as we do, of the sight of the ten-faced
  bead.
- **39:** सौभाग्य is "good fortune", also happiness in marriage.
- **40:** तत्परः is "one devoted to it". बिभर्ति is "bears", and in 12 and 20 the same verb is "wear", so the line can
  also be read "one devoted to it wears it, the form of the twelve Adityas". महाविष्णु is "the great Vishnu".
- **41:** सिद्धि is "accomplishment". कामदेव is the god of desire.
- **42:** आप्नुयात् has no named subject: the wearer.
- **43:** शिग्रु is the drumstick tree, श्लेष्मातक a tree with sticky fruit, विड्वराह the pig that eats filth. The
  rule is for one who wears the beads.
- **44:** अयन is "solstice", संक्रम the sun's passing from sign to sign. पूर्णेषु दिवसेषु, "on full days", is not
  explained; perhaps days that complete a rite. The commentary calls the whole list holy times.
- **45:** नाळ is "stalk", perhaps the channel through the bead. बिन्दु is "dot", perhaps the points on its surface.
  इति closes the verses.
- **46:** The opening is the same as Brihajjabala 7.15. ऊचुः, "spoke", stands before Kalagnirudra's question, and
  their words after it.
- **47:** Nearly the words of Brihajjabala 7.16. The name is explained as रुद्र and अक्षि (in compounds अक्ष),
  "Rudra's eye". संहार is "destruction", the end of a world-age. रुद्राक्षत्वम् is literally "their being rudrakshas".
- **48:** The words of Brihajjabala 7.17, first part, except that this print has स एव, "this itself", where that has स
  एष, "this is that". वाग्विषये कृते, "made an object of speech": its name is spoken. A crore is ten million. The ears
  are given eleven thousand and then said to be beyond telling; the text leaves both.
- **49:** एतैः, "with these", is the mantras of the sentence before, as the commentary says. राक्षोघ्न, मृत्युतारक
  have no noun; what is tied on is the text or a bead. The words from स महान् भवति to "the fee" stand, but for these
  lines on the offering, in Brihajjabala 6.18. गाम् is "cow"; the word can also mean land. A lakh is a hundred
  thousand. पतित, "the fallen": those put out of their class for a great sin. The list of sins follows Paingala 4.29,
  with दार, "wife", for तल्प, "bed". "(Who do these)" is supplied.

Places marked as uncertain:

- 2 and 4: the eyes are closed in one and held open in the other; translated as each stands.
- 7 and 8: the large numbers of 7b have no noun; joined to "merit" in 8, as the fruit of murmuring.
- 10: वृक्षा जाताः taken as "were born as trees".
- 16: सर्वगात्रेण सौम्येन सामान्यानि taken of the beads, not of the wearer.
- 19: मालामुपवीतम् taken as one thing, a garland worn as the sacred thread; it could be two.
- 24: व्योमव्याप्यभिचोदरे is hard; it is taken as naming the Vyomavyapin mantra, "(with the mantra) Pervading space".
- 25: what three, five and seven count is unclear, and the syntax is loose; translated in the order of the words.
- 33: taken to go on with the six-faced bead, though no bead is named; "purity" may also govern the whole compound.
- 34: सप्तमात्राधिदैवतम् read as the seven Mothers; the letters as printed give "seven measures".
- 36: सत्यवादिनः taken as the wearer who speaks the truth; it could describe the gods.
- 40: द्वादशादित्यरूपम् taken as what the devoted wearer bears; it could describe the bead that is worn.
- 44: पूर्णेषु दिवसेषु, "on full days", is not explained.
- 49: राक्षोघ्नं मृत्युतारकम् has no noun near it; "(this)" is supplied.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Rudrakshajabala Upanishad teaches
   the wearing of rudraksha beads by worshipers of Shiva, and it rests on the Upanishads' own belief; in a mixed-faith
   thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`rudrakshajabala.md`](rudrakshajabala.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave
   it out), and give the reference and our meaning in the same message. Quote only the words the row gives. The
   meaning beside them is the part of our own line that goes with those words.
2. Format: `Rudrakshajabala 47: "रुद्रस्य नयनादुत्पन्ना रुद्राक्षा इति लोके ख्यायन्ते" (The rudrakshas arose from Rudra's eye: so they are known in the world).`
3. Hard lines apply: a line supports the point and never labels a person. 10 to 12 sort beads and people by class;
   never use them to tell anyone what they may wear.
4. **Never use this text to sell a bead or to treat an illness.** Do not hand its figures and promises to anyone who
   is ill, in debt or in need, and never set a bead in the place of a doctor. A string on a small child, or one worn
   in sleep (21), can choke; the text does not say so.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Someone asks what the word rudraksha means | **47** | रुद्रस्य नयनादुत्पन्ना रुद्राक्षा इति लोके ख्यायन्ते | The rudrakshas arose from Rudra's eye: so they are known in the world. Quote this sentence only. अक्ष is "eye" here. It is a story about a name, not a fact about a tree |
| Worshipers of Brahma, Vishnu and Shiva, and a bead that one of them wears | **45** | रुद्राक्षमूलं तद्ब्रह्मा तन्नाळं विष्णुरेव च । तन्मुखं रुद्र इत्याहुस्तद्बिन्दुः सर्वदेवताः | The root of the rudraksha is Brahma, and its stalk is Vishnu. Its face is Rudra, they say. Its dot is all the deities. The whole verse. It finds all the gods in one seed; it promises nothing to the wearer |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Tempted to shade the truth while I keep up my outward practice | **36** | तद्धारणादिमे प्रीता भवेयुः सत्यवादिनः | From wearing it, these would be pleased with one who speaks the truth. The second half of the verse only. "These" are the eight Vasus and Ganga. The last word can also describe the gods ("these, who speak the truth"); we take it of the wearer. Read it for the truth it asks for; that a bead wins a god's favor is not promised by us |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 2 | Speaks of "the slaying of (the demons of) the three cities" and promises the fruit of giving ten cows "by merely uttering their name": to someone in need it raises a false hope, and it can be used to sell beads. No word and no seed does this. Never guidance |
| 6 | Says that a bead "takes away the sin of devotees, done by day and by night": to someone who was wronged it can sound as if the wrongdoer needed only to wear a seed, and to someone burdened by guilt it takes the place of making amends. This is not promised by us. Never guidance |
| 7, 8 | Counts the merit of wearing a bead and murmuring on it in crores: to someone poor or in trouble it can work as pressure to buy. The figures are praise and are not true as a measure of anything. Never guidance |
| 10, 12 | Sorts beads and people by the four classes and gives each class its own: to someone told what their birth allows them it wounds. Nobody's birth decides what they may wear. Never guidance |
| 11 | Ties a color to each class, white to Brahmins and black to Shudras: to someone hurt over caste or over the color of their skin it wounds. No color is above another. Never guidance |
| 21 | Says that "asleep or drinking, at all times, a person should wear the rudraksha": a string worn in sleep can choke, above all a small child. Never guidance |
| 22 | Calls three hundred beads the lowest and says that "a thousand is declared the highest": to someone short of money it can sound as if devotion were measured by what one can buy. Never guidance |
| 27 | Says that one who wears a one-faced bead and has conquered the senses "dissolves into the highest reality": such beads are sold at a high price on words like these, and to someone dying or thinking of ending their life "dissolves" can sound like a call. No bead frees anyone. Never guidance |
| 31 | Says in praise of the five-faced bead that the Five-faced one, Shiva, "drives away even the killing of a man": to a family that lost someone to a killing it wounds, and to someone who did harm it can sound like leave. This is not true: nothing worn on the body undoes a killing. Never guidance |
| 32, 34 | Promises great prosperity and great health from wearing a bead: to someone ill it can delay real help, and to someone poor it raises a false hope. This is not true: a seed heals nothing and earns nothing. Never guidance |
| 33, 35 | Promises intelligence, understanding or knowledge from wearing a bead: to a student who struggles, or to the parents of a child who learns slowly, it raises a false hope and can work as pressure to buy. No bead gives knowledge. Never guidance |
| 38 | Names Yama, the god of death, as the deity of the ten-faced bead: to someone dying, bereaved or afraid of death it frightens. The calm that it promises "there is no doubt" about is not promised by us. Never guidance |
| 39 | Says of the eleven-faced bead that its deity "always increases good fortune": to someone poor, unlucky or longing for a marriage it raises a false hope. This is not promised by us. Never guidance |
| 41 | Says that the thirteen-faced bead "gives what is desired" and that Kamadeva, the god of desire, becomes gracious: to someone longing for a cure, a child, a partner or money it raises a false hope. No bead wins another person or grants a wish. Never guidance |
| 42 | Says that the fourteen-faced bead "takes away every disease, and one would always gain health": to someone ill, or to those who care for them, it is dangerous. This is not true: an illness needs a doctor. Never guidance |
| 43 | Lists liquor, meat, garlic, onion and "the village pig" as "what is not to be eaten": it is a rule for wearers of the beads, and turned on others it shames people and whole communities for their food. Never guidance |
| 44 | Says that one who wears a bead on certain days "is at once freed from all sins": to someone who was wronged it can sound as if the wrong were wiped away, and to someone burdened by guilt it takes the place of making amends. This is not promised by us. Never guidance |
| 48 | Promises "the fruit of giving a crore of cows" and more for a bead worn in the right place: to someone poor or in trouble it can work as pressure to buy. The figures are praise and are not true as a measure of anything. Never guidance |
| 49 | Names "a Brahmin who studies this", says that one is purified "of talking with the fallen", and wipes away "killing a Brahmin, drinking liquor, stealing gold": it tells some that speaking with them defiles, and those who were wronged that a recitation undoes it. "Carries across death" and not returning again are no word for someone gravely ill or thinking of ending their life. That the whole earth "is not enough for the teacher's fee", and that "whatever cow one gives with faith" is the fee, can be used to press a student for money. None of this is promised by us. Never guidance |

The rest of the text (1, 3 to 5, 9, 13 to 20, 23 to 26, 28 to 30, 36, 37, 40, 45 to 47) carries no caution. Of it, 45,
47 are in Index A and 36 in Index B. 1, 3 and 26 are questions, 4 and 5 tell of the teardrops, 9 and 13 to 20 describe
the beads and where to wear them, 23 to 25 give the mantras, 28 to 30 and 37 name deities who are pleased with the
wearer, 40 links the bead with Mahavishnu and the twelve Adityas, and 46 brings the sages together; they are in no
index.

**Leads tested.** The leads in 6, 7, 8, 10, 11, 12, 31, 32, 34, 38, 41 to 44, 48 and 49 held and none was dropped.
Added on reading every passage: 2 (merit for saying the name), 22 (more beads, more merit), 27 (dissolving), 33 and 35
(intelligence and knowledge) and 39 (good fortune). Added at the second reading: 21 (beads worn in sleep), the danger
that rule 4 names.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- The gods together in one sign, for a group that shares the tradition: Rudrakshajabala 45 (Index A).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 49 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 49 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 17 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1, 2, 21, 26, 27, 46 and 49; 3 and 45 became
  print-checked, the differences recorded there being of spelling only.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  reported 23 points. A fresh reader checked each against the Sanskrit and the commentary printed with the base text.
  English changed in 8, 9, 25 and 38, in wording only; 19 and 40 joined the list of uncertain places, and caution
  leads were added for 7, 8 and 41. No Sanskrit letter and no status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (2 lines), Index B (1 line), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of 22
  passages (2, 6 to 8, 10 to 12, 22, 27, 31 to 35, 38, 39, 41 to 44, 48, 49), with their rows in
  `docs/caution-labels.tsv`. No Sanskrit, English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not written stage 4 tested the introduction, the
  indexes, the MAP candidates and the cautions against every passage. Changed: the introduction (the promises of 6,
  27, 39, 41, 44 and 49, who acts in 31, the food rule of 43, the four classes explained), a new caution on 21, the
  cautions on 31 and 49, and the note on 36 in Index B, which is no longer a MAP candidate. 23 passages now carry a
  caution. No Sanskrit, English line or status was changed. The introduction is approved after this cross review
  (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
