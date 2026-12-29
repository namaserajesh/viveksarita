# Atharvashiras Upanishad: the whole text

The *Atharvashiras Upanishad*: 70 numbered passages, prose with verses set into it from 41 on, in one file,
[`atharvashiras.md`](atharvashiras.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-27. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** The 1925 Nirnaya Sagar print heads the text अथर्वशिरउपनिषत्, which is the registry's Devanagari title, adds
॥ २३ ॥, its number in that book, and closes it इत्यथर्वशिरउपनिषत्समाप्ता. The base print has the same heading with a
hyphen after अथर्वशिर. It has no closing line that names the text, which ends with the words सत्यमित्युपनिषत् in 70;
the closing line of its commentary, अथर्वशिरआख्योपनिषद्विवरणं सम्पूर्णम्, counts the text as the 22nd of the 108. The
text names itself अथर्वशिरस्, "the head of Atharvan", in 68, and 70 plays on the name. The Ganapati also calls itself
अथर्वशिरो (16), but it is another text.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> The gods ask Rudra who he is (1). He answers that he alone was, is and will be (2), and that he is all things (3,
> 4); whoever knows him knows all the gods (5). They praise him as gods, worlds, elements, time and death (6 to 39)
> and as Brahman (40), and bow to him as the great swallower (42), who is in the heart, beyond the three measures
> (43). The names of the syllable and of Rudra are listed (44) and explained one by one (45 to 60). Verses tell of his
> presence everywhere and in the heart (61 to 66). The Pashupata vow of ash follows (67), the fruits of study (68),
> homage (69) and a prayer that the breath may guard the head of Atharvan (70).

## Numbering

By passage number (`Atharvashiras 43`). The base print (Adyar, 1925) numbers its passages in one row from 1 to 70,
without khandas. It sets only a double danda after 66; the number is supplied from the commentary, which closes that
passage with ॥ ६६ ॥. It leaves out the double danda before the number of 21. Passages 6 to 39 are 34 salutations,
printed as one paragraph: 6 is given in full, and from 7 on rows of three dots stand for the words that repeat. The
print has no dots before the words of 35, and one more row of dots after the number of 39. A sentence can run on from
one passage into the next, as from 56 into 57. The 1925 Nirnaya Sagar print divides its text into seven numbered
sections. Its 1 holds our 1 to 5 and the opening of 6; its 2 is a row of 32 salutations with numbers of their own; its
3 holds the last words of 6 and our 40 to 44; its 4 holds 45 to 60 and the first words of 61; its 5 holds the verses
from 61 on, in another order, and 67; its 6 holds 69 and 70, with much that is not here; and its 7 is our 68. The
numbers of the two prints do not match, so those of the Nirnaya Sagar print cannot be used.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 20 to 37. It is chosen as the base because it numbers every salutation and every explanation
  of a name, 70 passages in all, while the 1925 Nirnaya Sagar print has seven sections with long paragraphs. The two
  prints have different forms of the text, and each has passages that the other lacks; the Nirnaya Sagar print is the
  fuller one near the end, and it writes out each salutation that the base print shortens with dots.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n37 to n54 (leaf = printed page plus 17). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of 69 of the 70 passages. The other: 68, the two reads differing in one word (पङ्क्तिं
  and पङ्किं), settled on the enlarged page image as पङ्किं.
- **Slips of type corrected,** each named, with its ground, on its Check line: 68 पङ्क्तिं, printed पङ्किं. A letter
  is corrected only where the print's letters cannot be read as they stand. Everything else is the base print's, odd
  forms included.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः, closed by इति शान्तिः), the editor's
  topic headings above the passages (the first is देवानां रुद्रस्वरूपजिज्ञासा), the row of dots after the number of
  39, the footnotes of variant readings, Upanishad Brahmayogin's commentary with its closing line (इति
  श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on) and, from the 1925 Nirnaya Sagar print, the verse between its
  heading and its chant (अथर्वशिरसामर्थमनर्थप्रोतवाचकम् and so on), the ॐ before the text, the peace chant (ॐ भद्रं
  कर्णेभिरिति शान्तिः), its closing line (इत्यथर्वशिरउपनिषत्समाप्ता) and the passages that only it has, named below.
- **The rows of dots:** in 7 to 39 the dots are the print's own marks for the words यो ह वै रुद्रः स भगवान् before
  each name and तस्मै वै नमो नमः after it, given in full in 6. They are stored as printed, but a row that stands alone
  on its line in the print (12 and seven others) is set with the words it belongs to, and nothing is filled in; by the
  commentary Om, भूर्भुवः सुवः and the closing words of 6 are to be repeated as well. The English supplies the shorter
  formula in parentheses.
- **What only the base print has:** the salutations to Maheshvara, Uma, Vinayaka, the world of men (जनः), the world of
  discipline (तपः), the stars, breath, and what has been, is and will be (8, 9, 10, 18, 19, 28, 30 and 35), and one of
  the two to truth (20 and 39); भूर्भुवः सुवः in 6; the name महादेवः in 44 and 60 (the Nirnaya Sagar print explains
  भगवान्महेश्वरः as one name, with words of 58 and 60); the verse 62; the first line of 66; and the prayers for
  fortune, knowledge and liberation that close 70, where the other print has only शिरोऽन्तमथो मनः.
- **What only the 1925 Nirnaya Sagar print has:** salutations to the eight counter-graspers (प्रतिग्रहाः), the space
  between, heaven, the gross, the subtle, the white and the black (its 10, 16, 17 and 26 to 29); an explanation of the
  name रुद्रः alone, in the place of एको रुद्रः; in its section 5 a passage that gives each measure of Om a deity, a
  color and a goal (from या सा प्रथमा मात्रा ब्रह्मदेवत्या to पदमनामयम्), and before it a second form of our 66 and 67
  with "the measure of three and a half"; and in its section 6 a second and longer homage to Rudra after our 69, and
  after our 70 a long close (from न च दिवो देवजनेन गुप्ता to the end of the section), in which time comes from the
  syllable, and waters, an egg, Brahma, wind, Om and the worlds come forth in turn.
- **The order differs too:** the Nirnaya Sagar print sets यच्च सत्यम् before यच्च सर्वम्, explains शुक्लं before
  सूक्ष्मं, sets the verse of 55 after that of 61 and 65 before 63, and puts the fruits of study, our 68, at the very
  end.
- **Places where the two prints say opposite things:** in 6 the gods did not see Rudra (रुद्रं नापश्यन्) here, and saw
  him (रुद्रमपश्यन्) there; in 42 the person cannot be grasped (पुरुषमग्राह्यमग्राह्येण) here, and can be (पुरुषं
  ग्राह्यमग्राह्येण) there; in 63 what words declare is alone to be grasped (तदेव ग्राह्यम्) here, and there is no
  grasping of it (न तस्य ग्रहणम्) there. In 67 one touches the limbs with the ash; the Nirnaya Sagar print has यद्भस्म
  नाङ्गानि संस्पृशेत्, which with this word space would mean that one does not touch them, though the same letters can
  be read as भस्मनाङ्गानि, "the limbs with ash". The stored text has the words of the base print.
- **Odd forms, kept as printed:** दक्षिणाञ्चोदञ्चोऽहं in 4; शीर्षञ्जनदों in 6, one word, repeated so in the
  commentary; अमृत with no anusvara in 41; ओंङ्कारो and ओंङ्कारः in 44, with the dot and the letter ङ् together,
  beside ओङ्कारो in 45; ईशनीयुर्जननीयुः in 55; प्रत्यञ्जनास् in 55 beside प्रत्यङ्जनास् in 61; निरीक्षित्य in 58;
  निदिध्यात्तारं in 65; अथर्वशिरोऽथर्वशिरः, the name twice, in 68; वीरुधः before आविवेश in 69, with the visarga left
  standing; and संशीर्योऽथर्वा and मन्मस्तिष्कादूर्ध्वं in 70.
- **Footnote readings of the base print that matter:** in 4 four sources (अ, अ १, अ २, क) have ब्रह्माहं ब्र for
  ब्रह्माहमब्र, that is, without "not Brahman"; in 42 the same four have तस्मादुप, as the Nirnaya Sagar print has; in
  51 three (अ १, अ २, क) have क्लमयते; in 65 two (अ २, क) have निदिध्यायात्तारं; in 68 one (क) has देवमेव प्र; and in
  70 two (अ १, क) have अद्य for the first अस्य.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 20 to 37, read from the page images of archive.org `dli.ernet.496565` (leaves n37 to n54) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 154 to 158 (leaves n166 to n170; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted but for the slips of type named above |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 22 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 39 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 9 (8, 9, 10, 18, 19, 28, 30, 35, 62: the witness does not have them) |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 3, 4, 5, 6, 14, 15, 16, 20, 40, 41, 42, 44, 45,
46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 63, 64, 65, 66, 67, 68, 69, 70. Each reading is on
that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: वर्तामि is "I am"; नित्यानित्य is "the lasting and the passing"; तेजस् is "fire (as an
element); light (Rudra's own)"; गौरी is "Gauri"; नमो नमः is "we bow, we bow"; जनत् is "janat"; महः, जनः, तपः is
"mahah, janah, tapah"; सत्य is "truth; the true (सत्यः in 4)"; विश्व is "the universe; all"; परायण is "the highest
refuge"; परमपरम् is "the higher and the lower"; ग्रस्, महाग्रास is "swallow, the great swallower"; सर्वव्यापिन् is
"all-pervading"; अनन्त is "without end"; शुक्ल is "bright"; वैद्युत is "of lightning"; सृजति, विसृजति, वासयति is
"creates, lets go, makes dwell"; ईशनी, जननी is "the powers that rule, the powers that bring to birth"; भाव is "thing";
ऐश्वर्य is "lordship"; चरित is "story"; उपासितव्य is "to be worshiped"; निदिध्या is "meditate deeply on"; तृष्णा is
"thirst"; तपस् is "discipline"; शाश्वत is "lasting"; धर्म is "dharma"; गाणापत्य is "lordship over the hosts"; मूर्धन्
is "the crown of the head". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath",
पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** 62 is word for word Shvetashvatara 3.3, with the same English. The second
half of 64, तमात्मस्थं येऽनुपश्यन्ति धीरास्तेषां शान्तिः शाश्वती नेतरेषाम्, is word for word the second half of Katha
2.2.13, with the same English but for "him", which is "it" there. As far as धीरास्तेषां the words also stand in Katha
2.2.12 and Shvetashvatara 6.12. The verse in 55 is close to Shvetashvatara 3.2. It differs in एक एव (there एको हि),
इमान् लोकान् (य इमाँल्लोकान्), ईशनीयुर्जननीयुः (ईशनीभिः), प्रत्यञ्जनास् (प्रत्यङ्जनास्), सञ्चुकोचान्तकाले
(संचुकोपान्तकाले) and गोप्ता (गोपाः), and the English follows the stored line where the words agree. The words
लोकानीशत ईशनीभिः in 56 stand in Shvetashvatara 3.1 and 3.2. The verse in 61 is close to Shvetashvatara 2.16, which has
ह twice for हि, स एव जातः for स विजायमानः, प्रत्यङ्जनांस् for प्रत्यङ्जनास् and सर्वतोमुखः for विश्वतोमुखः; the
English differs only with the words. The first quarter of 65, यो योनिं योनिमधितिष्ठत्येको, opens Shvetashvatara 4.11
and 5.2, with the same English ("who alone rules over every source"). Its third quarter is that of 4.11 with पुरुषं
for वरदं, and its last words, शान्तिमत्यन्तमेति, also close 4.14 ("reaches peace forever"), and, with इमां before
them, 4.11 ("reaches this peace forever") and Katha 1.1.17 ("comes to this peace forever").
Clauses of 68 stand in the closing passages of other texts. सोऽग्निपूतो भवति स
वायुपूतो भवति is in Kaivalya 24, Mudgala 4.10, Niralamba 40, Paingala 4.29 and Maha 6.83; स आदित्यपूतो भवति in Mudgala
4.10 and Paingala 4.29; स सोमपूतो भवति स सत्यपूतो भवति स सर्वपूतो भवति and स सर्वैर्देवैर्ज्ञातो भवति in Maha 6.83; स
सर्वेषु तीर्थेषु स्नातो भवति in both of these last two; and स सर्वेषु वेदेष्वधीतो भवति स सर्ववेदव्रतचर्यासु चरितो भवति
in Paingala 4.29. The English of these clauses is that of the Paingala and the Maha. The clause प्रणवानामयुतं जप्तं
भवति is in both too, with the same English, "the syllable Om"; elsewhere in this text प्रणव is "the pranava". The
mantra in 67, from अग्निरिति भस्म to व्योमेति भस्म, stands word for word in Bhasmajabala 1.5, with the same English.
Kalagnirudra 3 has it with खमिति भस्म ("space is ash") after the air and without the last words. The words तस्मै
रुद्राय नमो अस्तु, which close 69, also close Sharabha 9 to 15 and 26, with the same English. The words भूतं भव्यं
भविष्यत् in 35 stand in Mudgala 2.3 (there भविष्यच्च), with the same English.

Notes on single lines:

- **1:** "indeed" is ह वै. भवान् is the polite "you".
- **2:** एकः is "alone" (literally one). वर्तामि is "I am", that is, I go on being.
- **3:** अन्तरादन्तरम्, literally "from the inward the inward", is taken as a comparison. It could also be "he entered
  one inward place after another". संप्राविशत् is "entered fully", set against प्राविशत् "entered".
- **4:** नित्यानित्य is "the lasting and the passing". दक्षिणाञ्चोदञ्चः is an irregular joining of दक्षिणाञ्चः and
  उदञ्चः. Trishtubh, Jagati and Anushtubh are meters. तेजस् is "fire" where it stands beside water, and "light" where
  it is Rudra's own (6, 42). गौरी is the goddess's name; the word also means the white one. अक्षर is "the
  imperishable" here, set against क्षर; it is also "syllable" (42). पुष्कर, "lotus", also means the sky and water; the
  commentary takes it as a holy place. The last words, सर्वे च मामेव, have no verb; "(may you) ... (know)" is supplied
  from the commentary, where Rudra says to the gods: may you all know me alone as all this.
- **5:** ब्राह्मण्य is "Brahminhood", the state of being a Brahmin. तर्पयामि is "I satisfy", the word used for giving
  gods and forefathers their fill. The commentary takes गोभिः as the rays of the sun and गाम् as the earth.
- **6:** स्वेन तेजसा is taken with what follows, as the commentary takes it: his light was too great for the gods to
  look at. The other print ends the sentence of 5 after these words, "I satisfy with my own light". भूर्भुवः सुवः are
  the three utterances. शीर्षञ्जनदों is read as शीर्षम्, जनत्, ओम्: "head", then जनत्, an utterance that the
  Atharvaveda school adds after भूः, भुवः, स्वः, then Om. It could also be divided शीर्षम्, जनद, ओम्: "head, giver of
  people, Om". "Blessed one" is भगवान्.
- **7:** The words in parentheses are those of 6, which the print replaces with dots here and in every salutation down
  to 39. "him" is Rudra each time, so it stands even where the named thing is feminine or neuter. By the commentary,
  Om at the start, the three utterances in the middle and the closing words of 6 (शीर्षञ्जनदों विश्वरूपोऽसि) are to be
  repeated in every salutation; the English supplies only the shorter formula.
- **9:** The pronoun is feminine (या).
- **10:** विनायक is a name of Ganapati.
- **13:** अग्नि is the god's name here, after Indra; the word is also "fire".
- **14:** भूः is the first of the seven worlds named in 14 to 20; the word means the earth. The library writes these
  names small. The pronoun is feminine.
- **15:** भुवः, the space between, is the second world. The pronoun is masculine.
- **16:** सुवः, heaven, is the third world. The pronoun is masculine.
- **17:** महः is the fourth world.
- **18:** जनः is the fifth world. The pronoun is masculine.
- **19:** तपः is the sixth world; the word is also "discipline".
- **20:** सत्यम् is the seventh world, the world of truth. The same words come again in 39.
- **21:** The five elements follow, 21 to 25.
- **23:** तेजस् is "fire" as an element.
- **24:** वायु is "air" in the row of elements; it is also the god Vayu.
- **27:** सोम after the sun is the moon.
- **29:** ग्रह is literally "grasper"; after the sun, the moon and the stars it is taken as "planet". Brihadaranyaka
  3.2.1 has eight graspers of another kind.
- **32:** यम is the lord of the dead.
- **34:** अमृत is "the deathless" here, set against मृत्यु in 33; it could also be "nectar".
- **35:** भूतं भव्यं भविष्यत् has the English of Mudgala 2.3. The print has no dots before यच्च here; the opening
  words are supplied as in the others.
- **36:** विश्व is "the universe".
- **37:** कृत्स्न is "the whole".
- **38:** सर्व is "all".
- **39:** The same words as 20, where the row of worlds shows that the world of truth is meant.
- **40:** Still the praise spoken by the gods, which began in 6 and closes with इति here. पुष्टि is "thriving", तुष्टि
  "contentment". परमपरम्, "the higher and the lower", and परायण, "the highest refuge", come again in 63.
- **41:** Rigveda 8.48.3. अराति is "ill will", धूर्ति "malice". अमृत is a form of address, for the commentary to
  Rudra; in the Rigveda verse it is Soma; the other print has अमृतं.
- **42:** अक्षर is "syllable" (Om) here; it could also be "the imperishable". सौम्य is "of Soma", to match सोमं
  सौम्येन; by itself it can also mean "gentle". अग्राह्यम् is taken with पुरुषम्. महाग्रास is "the great swallower";
  it can also be "the great mouthful". The commentary takes the syllable as the one named Rudra, सौम्यम् as "gentle"
  to those devoted to it, and only अग्राह्यम् as what is swallowed.
- **43:** "three measures": the measures of the syllable Om. The line names "you" and then "he"; both are taken as
  Rudra. यो नित्यम् could also be joined to the measures: "you who are forever the three measures".
- **44:** "his": of him who is beyond the measures (43). उत्तरतः and दक्षिणतः could also be "on the left" and "on the
  right". पादः is singular; the other print has पादौ, "feet". शुक्ल is "bright" (literally white), वैद्युत "of
  lightning". The names listed here are explained one by one, in this order, in 45 to 60. ईशान is a name here; 56 and
  57 explain it from ruling. The commentary takes "his" as the heart's, the head being the sound m and the foot the
  sound a.
- **45:** A play of sound between ओङ्कार and ऊर्ध्वमुन्नामयति, "raises upward". The other print has the breaths rising
  instead of the body.
- **46:** A play between प्रणव and प्रणामयति, "makes bow". अथर्वाङ्गिरसः is taken as the object, with ऋग्यजुस्साम.
  ब्रह्म may mean the sacred word here.
- **47:** पलल is ground sesame (the word can also mean flesh). शान्तमूलम्, "whose root is at rest", is hard. The
  commentary takes the image as fat in a lump of flesh cut away from its root; we keep ground sesame and oil. The
  other print has शान्तरूपम्, "whose form is at rest". ओतं प्रोतम्, "warp and weft", is the library's wording from
  Brihadaranyaka 3.8.7. व्यतिषिक्त is "poured all through"; the other print has व्यतिषक्त, "interlaced".
- **49:** A play between तार and संतारयति, "carries across".
- **50:** परशरीराणि is "the bodies of others"; it could also be "the highest bodies". एव is "very". The other print
  reads: it presides over bodies and touches all the limbs.
- **51:** क्लन्दते and क्लामयते are taken as the commentary printed with the text takes them, प्रकाशते "shines" and
  प्रकाशयति "makes shine"; by their usual roots they would be "cries out" and "makes weary". The other print sets this
  sentence before the one on "subtle".
- **52:** A play between वैद्युत and विद्योतयति, "lights up".
- **53:** A play between ब्रह्म and बृहति, बृंहयति. The object "(others)" is supplied.
- **54:** From here the names are those of a god, and the pronoun is "he". विसृजति is "lets go", set beside सृजति
  "creates"; it could also be "sends forth". The same three verbs come again in 59.
- **55:** The verse is close to Shvetashvatara 3.2 and carries its English where the words agree. ईशनीयुर्जननीयुः is
  an odd form where Shvetashvatara has ईशनीभिः; it is taken as "having the ruling powers, having the birth-giving
  powers", which agrees with ईशनीभिः जननीभिः in 56. प्रत्यञ्जनास् is taken as प्रत्यङ् जनान्, "facing people". संचुकोच
  is "drew together". The commentary reads the two as plural verbs, the worlds being set to their work and brought to
  birth, and प्रत्यञ्जनाः as "in the heart of each person".
- **56:** The answer runs on through the verse in 57, which ends "Therefore he is called Ishana". A play between ईशान
  and ईशते, "rules". शक्ति is "power". The commentary makes the powers three: ruling is action, bringing to birth is
  knowledge, and the highest is will.
- **57:** Rigveda 7.32.22, a verse to Indra. The print sets नो नुमः as two words; it is taken as the one word नोनुमः,
  "we call out in praise". As two words it would be "we praise, for us". ईशान is "the lord" in the verse and the name
  Ishana after it. जगतः and तस्थुषः have the English of Surya 3. The commentary keeps the two words apart: "we praise"
  him, who is to protect "us" as an owner keeps cows that give no milk.
- **58:** भाव is "thing" here and in 60; it can also mean "state" or "being". निरीक्षित्य is an irregular form for
  "having looked over". "(one)" is supplied.
- **59:** संभक्षः संभक्षयति is "the devourer devours". The other three verbs are those of 54.
- **60:** A play between महादेव and महति महीयते, "is exalted in the great". ऐश्वर्य is "lordship".
- **61:** Close to Shvetashvatara 2.16, whose English is used where the words agree. चरित is "story": the words close
  all that has been told since 1, as the commentary says. विजायमान is "being born"; the prefix may add "in many ways".
  प्रत्यङ्जनास् is taken as "facing people", as in 55; for the commentary it is "in the heart of each person".
- **62:** The same verse as Shvetashvatara 3.3, with its English word for word.
- **63:** उपासितव्य is "to be worshiped". The other print has न तस्य ग्रहणम्, "there is no grasping of it", which
  turns the sense of the first sentence around; the line follows our print. उत्तरेण is "by the north"; it could also
  be "by the higher (way)". परमपरं परायणं च is worded as in 40.
- **64:** The second half is that of Katha 2.2.13 and carries its English, with "him" for "it" because देवम् stands
  before it. जातवेद is "who knows all that is born" (as in Katha 2.1.8), also a name of Agni. विश्व is "the all" here.
  The whole is in the accusative, the object of "see".
- **65:** The first line and the end are close to Shvetashvatara 4.11 and carry its English where the words agree.
  निदिध्यात्तारम् is divided निदिध्यात् तारम्: "one should meditate deeply on", an irregular form, and तार, taken with
  the commentary as "one who carries across"; it is also the word of 44 and 49. ईशान is "the Lord" here, as in
  Shvetashvatara. The other print has it in another form, before our 63.
- **66:** लिङ्ग is "mark" here, the sign by which the mind is known; in the other Shaiva Upanishads it is the linga.
  "(the mind)" is supplied as the object of स्थापयित्वा; the commentary supplies the self, and takes प्राणेषु as "in
  living beings". रुद्र एकत्वम् is रुद्रे एकत्वम्, "oneness in Rudra"; the other print has रुद्रमेकत्वम्. तु is not
  carried.
- **67:** नियच्छत, "hold fast", is a command to several people. इषम् ऊर्जम् is "nourishment and strength". The mantra
  is अग्निरिति भस्म and what follows it. विमृज्य is "having rubbed"; it could also be "having wiped (the limbs)". The
  commentary supplies the mind with नियच्छत, "by reflection restrain the mind", and takes इषम् as what is desired and
  ऊर्जम् as food.
- **68:** पशु is "bound creature" (literally an animal) and पाश "bond". The opening words are placed here as the print
  sets them; the commentary joins them, as we do, to the one who studies. The list has the wording used in all the
  Shaiva Upanishads, close to Paingala 4.29 and Maha 6.83. रूपे रूपे, "in form after form", may mean in each birth.
  "ten before and ten after" are generations. शतसहस्राणि, of the histories, the Puranas and the Rudra hymns, is
  plural, "hundreds of thousands"; शतसहस्रम्, of the Gayatri, is singular. गाणापत्य is "lordship over the hosts", the
  rank of Ganapati. The name अथर्वशिरः is printed twice; the second may only mark the close.
- **69:** Close to Atharvaveda 7.87.1 and in thought to Shvetashvatara 2.17, whose "homage" is used for नमः here,
  since नमो अस्तु is "let there be homage".
- **70:** The first part is close to two verses of Atharvaveda 10.2, 26 and 27, and our print's letters differ from
  them; the Veda has संसीव्य, "having sewn together". संशीर्योऽथर्वा is divided, with the commentary, संशीः यः अथर्वा,
  with संशीः for शंसीः, "has declared"; "this and this" are for it the world and the body. प्रेरयन् has no finite
  verb, so "(is)" is supplied. मन्मस्तिष्कात् is taken as "from my brain". पवमान, "the one who purifies", is also the
  wind. अथर्वशिरः is "the head of Atharvan", the name of this text. देवकोशः is "the casket of the gods" and समुज्झित
  "let loose"; for the commentary they are the covering of the god, fallen away, and a verb of giving is understood
  with fortune, food and the rest.

Places marked as uncertain:

- 6: शीर्षञ्जनदों is read शीर्षम् + जनत् + ओम्, with जनत् as the Atharvan utterance that follows भूः, भुवः, स्वः; the
  other division is शीर्षम् + जनद + ओम्, "giver of people".
- 42: whether सौम्य is "of Soma" or "gentle", and whether अग्राह्यम् goes with पुरुषम्; "of Soma" and "the person, who
  cannot be grasped" were chosen.
- 43: यो नित्यं तिस्रो मात्राः can be divided in two ways; the clause is ended at नित्यम्.
- 55: ईशनीयुर्जननीयुः is not a regular form; it is taken as "having the powers that rule and the powers that bring to
  birth", with 56. प्रत्यञ्जनास् is taken as प्रत्यङ् जनान्.
- 57: नो नुमः is taken as नोनुमः.
- 63: the other print has the opposite sense (न तस्य ग्रहणम्); the line follows ours.
- 65: निदिध्यात्तारम् is divided निदिध्यात् तारम्; the form is irregular.
- 66: the object of "set in Rudra" is supplied.
- 68: अथर्वशिरोऽथर्वशिरः, the name twice, is kept as printed.
- 70: the first sentence is irregular as printed (संशीर्यः, मन्मस्तिष्कात्, प्रेरयन् with no finite verb); the
  commentary's division is followed, with "(is)" supplied.

## Corrections log

- **2026-12-24, ingest.** Two readers transcribed the 70 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found a difference in 68; each place was looked at again on
  the enlarged page image on 2026-12-27 (see Edition and conventions).
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 39 passages differ in words (listed under Verification), 9 are not in it and the
  rest only in spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 4, 6, 45, 49, 51, 61, 65 and 70 after the commentary
  printed with the text; three Check lines (2, 57, 64) no longer count differences of spelling.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 68: "hundreds of thousands of times", since the Sanskrit is plural. No Sanskrit letter
  and no status changed.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator,
  for whoever writes that list:
  - **32:** Never quote to someone grieving or gravely ill: it bows to Yama, the lord of the dead.
  - **33:** Never quote to someone grieving or gravely ill, because it bows to death itself.
  - **46:** Never quote to someone hurt by caste, because it sets the Brahmins in the place of honor at the sacrifice.
  - **49:** Never quote to someone who is pregnant or has a newborn, or to someone old or dying, because it names the
    womb, birth, old age and death as one great fear.
  - **50:** Never quote to someone who fears possession, or whose body has been controlled by another: it says that
    the syllable presides over the very bodies of others.
  - **59:** Never quote to someone living through a disaster or a sudden loss, because it says that the god devours
    all the worlds.
  - **67:** Never quote to someone newly bereaved, because after a cremation the words that all this, the mind and the
    eyes are ash would wound.
  - **68:** Never quote to someone hurt by caste, or as a promise to someone ill, grieving or burdened by guilt,
    because it names the Brahmin as the one who studies and promises purity to that person and to twenty generations
    for reciting.
  - **70:** Never quote to someone with an illness or injury of the head, or to someone dying, because it speaks of
    the heart being sent up out of the head.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1925 Adyar print as the base for this text
  is ours.
