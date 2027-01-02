# Panchabrahma Upanishad: the whole text

The *Panchabrahma Upanishad*: 41 numbered passages, verse after a short prose opening, in one file,
[`panchabrahma.md`](panchabrahma.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text पञ्चब्रह्मोपनिषत्, so that is the registry's Devanagari title, and the library's
English title follows it. The 1925 Nirnaya Sagar print adds ॥ ९६ ॥, its number in that book, and closes the text इति
पञ्चब्रह्मोपनिषत्समाप्ता; one of its two readers saw श्च for ञ्च in the large letters of the heading, while the
running title and the closing line have ञ्च. The 1925 Adyar print has no closing line that names the text, which ends
with इत्युपनिषत् inside 41; the closing line of its commentary has the same name and counts the text number 93 of the
108. The five Brahmans (पञ्चब्रह्म) of the name are Sadyojata, Aghora, Vamadeva, Tatpurusha and Ishana, named in that
order in 1.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Panchabrahma Upanishad is a short text about five names of the god Shiva, which it calls the five Brahmans (26).
> Brahman is the Upanishads' word for the highest reality. It opens with questions: what was there in the beginning,
> and what was born? The answers are the names Sadyojata, Aghora, Vamadeva, Tatpurusha and Ishana (1). The commentary
> printed with the text takes Shakala, who is addressed later (5, 34), as the one who asks and Paippalada as the one
> who answers; the words of 1 can also be read with Paippalada asking. Then Mahesha, the great Lord, who is Shiva,
> speaks (4). Each name is matched with other things, among them an element: Sadyojata with earth, Aghora with water,
> Vamadeva with fire, Tatpurusha with air and Ishana with space (5 to 20). The text also says that these names give
> the fruit of every wish, good fortune and lordship, destroy all evils and quell all that is wicked, and it calls one
> of them a medicine for all ailments (6, 8, 9, 13, 17). That is praise and it is not true as a promise: a name heals
> no illness, brings no wealth and shields nobody from harm.
>
> Beyond the five is one who shines by his own light and through no other cause (22, 23), and all the gods, the text
> says, are deluded and do not know him (24). Whatever is seen and heard has the five as its self (26). One who has
> dissolved in the self all that has the five as its self is to know "I am that"; the text says that such a person
> becomes Brahman, deathless, and is liberated, with no doubt (28, 29). We do not promise that, and knowing this
> spares nobody from dying. The mantra (sacred words) of five syllables, which begins with na and ends with ya, is to
> be murmured, after one has known Shambhu, a name of Shiva, whose own nature is the highest Brahman (30). The last
> part gives reasons. From one lump of clay all that is made of clay is understood, since the thing made is not
> different from what it is made of (35); in the same way the cause of everything is one, and difference is only a
> false appearance (37 to 39). That teaching is about the one cause, and it does not make the differences between
> people's lives, or a wrong done to someone, unreal. The text ends in the heart: the small space within it is Shiva,
> being, consciousness and bliss (40), who stands there as the witness of all, without distinction, and whom the text
> calls the one who frees from the round of birth and death (41). We do not promise that freedom.

## Numbering

By passage number (`Panchabrahma 12`), 1 to 41, as the 1925 Adyar print numbers them. No number is missing or doubled;
only the double danda before the number of 12 is not printed. The 1925 Nirnaya Sagar print has the same text under 36
numbers. Its 1 holds our 1 to 5, its 2, 3 and 4 are our 6, 7 and 8, its 10 to 15 are our 15 to 20, its 20 to 23 are
our 25 to 28, its 26 to 32 are our 32 to 38, and its 36 is our 41. Elsewhere it cuts the verses at other places, so
that our 10, 11, 12, 13, 22, 23, 24, 30, 39 and 40 are each divided between two of its numbers. After 1 no number
stands for the same passage in both prints. The descriptions run on over several numbers: Sadyojata in 5 and 6, Aghora
in 7 to 9, Vamadeva in 10 to 14, Tatpurusha in 15 to 18, and Ishana from 19 on.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 79 to 86. It is chosen as the base because it numbers the question, the answer and the prose
  opening separately and keeps each verse under one number, while the 1925 Nirnaya Sagar print, which also has the
  whole text, puts our 1 to 5 under one number and divides ten verses between two numbers.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n96 to n103 (leaf = printed page plus 17). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 41 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 41 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. The reading
  agrees with the stored text on every letter. The dark marks over स in शक्तिद्वयसमन्वितम्, 12, and over रा in
  अकारादिस्वराध्यक्ष, 20, are specks.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु), the editor's topic headings
  (पञ्चब्रह्मणां आदौ जनिः and so on), his footnotes of variant readings, and Upanishad Brahmayogin's commentary with
  its closing line (पञ्चब्रह्मोपनिषद्विवरणं सम्पूर्णम्); and, from the 1925 Nirnaya Sagar print, the verse between the
  heading and the chant (ब्रह्मादिपञ्चब्रह्माणो यत्र and so on), the chant before and after the text (ॐ सह नाववत्विति
  शान्तिः), the words हरिः ॐ before 1, हरिः ॐ तत्सत् at the end, and the closing line (इति पञ्चब्रह्मोपनिषत्समाप्ता).
- **The one who is taught** has four names in both prints: Paippalada is named in 1, Shakala is addressed in 5 and 34
  and Gautama in 35, and 33 says that Mahadeva showed compassion to Galava and vanished. The teaching goes on after
  that verse. The commentary explains part of it: Shakala asks and Paippalada answers, telling him what Mahesha once
  taught (4, 5), and 33 looks back to that teaching. It does not explain the names Galava and Gautama.
- **Where the two prints differ in sense:** in 1 the Adyar print has देवयोनिनाम्, taken as "born of the gods", and the
  other देवयोगिनाम्; in 11 the Adyar print has गानाष्टक, "the eight songs", and the other नानाष्टक; in 22 the first
  half ends in संस्थितम् in the Adyar print, so that it still describes Ishana in the neuter, and in संस्थितः in the
  other; in 23 the Adyar print has भासते, "he shines", and the other भाससे, "you shine"; in 26 the Adyar print has
  पञ्चब्रह्ममिदं and the other पञ्चब्रह्म परं, with the reading of the Adyar print in its footnote (ब्रह्ममिदं
  विद्यात्).
- **Odd forms, kept as printed:** देवयोनिनाम् in 1, with a short vowel before the ending, and नॄणां in 13, with the
  long vowel (the other print has नृणां). In 37 the other print has कार्य for कार्यं.
- **Footnote readings of note:** two copies of the Adyar print have पावकात्मजम् for पावकात्मकम् in 10, one has मथर्वेद
  for मथर्ववेद in 16, and one has गुणा for गणा in the same verse. The 1925 Nirnaya Sagar print gives विद्यानां for
  दिव्यानां in 1, सत्यचित्सुखम् for ब्रह्मसंज्ञितम् in 18 and श्रुत्वा for ज्ञात्वा in 27.
- **Broken type:** the vowel sign of वे in ऋग्वेदो (6) and the first letter of भगवन् (1) are partly worn away. Both
  readers read the same letters.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 79 to 86, read from the page images of archive.org `dli.ernet.496565` (leaves n96 to n103) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 510 and 511 (leaves n522 and n523; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 34 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 7 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 11, 13, 22, 23, 26, 37. Each reading is on that
passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: पञ्चब्रह्मात्मक, आत्मक is "having the five Brahmans as its self; having ... as its self";
स्वर is "tone; vowel in 16 and in अकारादिस्वर (20)"; वर्ण is "color in 2, 6, 12, 17; letter in 8, 16"; बोध is
"awareness"; संहार, उपसंहार, संहृ is "drawing in, draw in"; स्थिति, सृष्टि, लय is "continuance, creation,
dissolution"; प्रेरक, प्रेरयितृ is "impeller"; अध्यक्ष is "overseer"; नियन्तृ, नियामक is "controller"; कार्य, कारण is
"effect, cause"; मृषा, मिथ्या is "false, a false appearance"; अघ is "evil"; धामत्रय is "the three abodes"; ऐश्वर्य,
वैभव is "lordship, glory"; ब्रह्माण्ड is "Brahma-egg"; विश्व, जगत् is "universe, world"; महेश is "Mahesha"; चैतन्य is
"consciousness"; महात्मन् is "great-souled". The library's shared choices hold for आत्मन् "self", पुरुष "person".
Words in parentheses are supplied.

**Words shared with other stored texts.** No passage stands whole in another stored text, but several take up lines of
older ones. The words ईशानो भूतभव्यस्य in 1 also stand in Katha 2.1.13, and as ईशानं भूतभव्यस्य in 2.1.5 and 2.1.12, with the
same English, "lord of what was and what will be". In 24 the words न संदृशे तिष्ठति रूपमस्य also stand in Shvetashvatara 4.20, with the same
English, "His form does not stand within sight", and in Katha 2.3.9, where the English has "Its form"; and परात् परं
पुरुषं stands in Kaivalya 1, with the same English, "the person higher than the high". 34 to 37 retell Chandogya 6.1.3
to 6.1.6 in verse. The words एकेन लोहमणिना सर्वं लोहमयं in 36 and सर्वं कार्ष्णायसं in 37 are the same there, in 6.1.5
and 6.1.6, and the English is the same where the words are. 40 retells the opening of Chandogya 8.1.1 (the city of
Brahman, the small lotus, the dwelling and the small space) with nearly the same English, and 41 explains हृदयं from
हृदि and अयं, as Chandogya 8.3.3 does.

Notes on single lines:

- **1:** The Sanskrit marks each answer with इति and has no verb for Paippalada. The commentary takes Shakala as the
  one who asks and Paippalada as the one who answers, and the line follows it; the words can also be read with
  Paippalada asking. The five names are the five faces of Shiva, the five Brahmans of this text. The second ईशानः is
  read as the word "lord", in the English the library has for ईशानो भूतभव्यस्य (Katha 2.1.13). सद्योजात
  means "born this very moment", an answer to "what was born?". देवयोनिनाम् is taken as "of those born of the gods",
  an odd form for देवयोनीनाम्; the other print has देवयोगिनाम्.
- **2:** वर्ण is "color" here, because each of the five is given its color below; it can also be "letter".
- **3:** महारुद्र is "the great Rudra".
- **4:** "Him" is Paippalada, as the commentary says: Mahesha once taught him, and he now tells it to Shakala. महेश,
  "the great Lord", is Shiva.
- **5:** The one addressed is Shakala here and in 34, who asked Paippalada in 1, as the commentary says. It does not
  explain the names Galava (33) and Gautama (35). रमा is Lakshmi, and पूषन् is a sun god. स्वर is "tone", and "vowel"
  where letters are meant (16, 20). The list runs on into 6. The commentary takes स्वर in 5, 7 and 11 as sounds: the
  vowels that begin with a (5), u (7) and am (11).
- **6:** The list began in 5. वर्ण is "color". सप्त स्वराः are the seven notes of music.
- **7:** The second of the Vedas is the Yajurveda. "(in color)" is supplied, since each of the five is given a color.
  The list runs on through 9.
- **8:** वर्ण is "letter" here: the fifty letters of the alphabet. स्थिति is "continuance", the keeping of the world
  in being. शक्तिरक्षण is taken as "the protecting of power", with the commentary; it can also be "power and
  protection". अघ is "evil", kept apart from पाप "sin".
- **9:** The list on Aghora ends here. दुष्ट is "wicked"; it can also be "spoiled, harmful". ऐश्वर्य is "lordship".
- **10:** बोध is "awareness", as in the library's Shukarahasya 42. विद्यालोक is taken as विद्या + आलोक, "the light of
  knowledge"; it can also be विद्या + लोक, "the world of knowledge". कोटि is ten million. The list runs on through 14.
- **11:** अधीन is "under control, dependent"; the text does not say on what. The other print has नानाष्टक, "various
  groups of eight", for गानाष्टक, "the group of eight songs". The commentary explains the eight as the seven songs of
  the Samaveda and the song of Bharata's treatise.
- **12:** संहार is "drawing in", the dissolution of the world, and with knowledge it makes the two powers. तमस् is
  translated as "darkness" because a color is meant; as one of the three qualities it keeps its name.
- **13:** The three abodes (धामत्रय) can be waking, dream and deep sleep, or the three worlds or lights; the
  commentary takes them as waking and the other states. This still describes Vamadeva.
- **14:** अक्षर is "syllable". The eight petals are most likely those of the lotus of the heart. The list on Vamadeva
  ends here. The commentary takes the eight syllables as the eight groups of letters or as the mantra om namo
  mahadevaya, and the petals as those of the lotus of the heart.
- **15:** The list runs on through 18.
- **16:** स्वर is "vowel" and वर्ण "letter" here, because the alphabet is meant. गण is "host", the attendants of
  Shiva. ब्रह्माण्ड is "Brahma-egg", a whole universe, as in Paingala.
- **17:** आधि is an ailment of the mind and व्याधि one of the body. वर्ण is "color".
- **18:** The three states are waking, dream and deep sleep. The list on Tatpurusha ends here; the verse could also be
  taken with Ishana in 19.
- **19:** The list runs on through 22. प्रेरक is "impeller", as प्रेरयितृ in 1.
- **20:** शान्त्यतीत, "beyond peace", is also a technical name for the highest of the five kalas, the powers under
  which Shaiva teaching groups the levels of the world. स्वर is "tone" in the first place and "vowel" in the second.
  The commentary names Peace as one of these kalas, and this as what lies beyond it.
- **21:** The five acts (पञ्चकृत्य) of Shiva are usually given as creating, keeping, drawing in, hiding and showing
  grace; the text does not list them.
- **22:** The first half still describes Ishana from 19. From the second half on the Sanskrit is masculine, so the
  line turns to "he"; that sentence is finished in 23. वैभव is "glory".
- **23:** The sentence began in 22. आत्मक is "having ... as its self" throughout this text.
- **24:** न संदृशे तिष्ठति रूपमस्य is also in Shvetashvatara 4.20 and Katha 2.3.9 and carries the English of the
  first. परात् परं पुरुषम् has the English of Kaivalya 1; it is an object without a verb, so "(They do not know)" is
  repeated from the first half.
- **25:** पद is "place"; it can also be "state".
- **26:** The other print has पञ्चब्रह्म परं, "the five Brahmans as the highest", for पञ्चब्रह्ममिदं.
- **27:** कार्य is "effect", set against कारण "cause" in 37 to 39. वर्तमानं तम् is masculine beside the neuter
  स्मृतम्; the sense is not touched.
- **28:** ब्रह्मामृतः is one word, "Brahman and deathless"; it can also be "deathless in Brahman".
- **29:** इति is taken as "so", as taught in the verses before. The optatives जानीयात् here and भवेत् in 28 are taken
  as plain statements.
- **30:** The five syllables are na, mah, shi, va, ya: namah shivaya, "homage to Shiva".
- **31:** पञ्चात्मक is "having five as its self", in line with पञ्चब्रह्मात्मक. तत्त्व is "truth".
- **32:** पञ्चात्मकता is the state described in 31.
- **33:** Galava is named only here as the one taught; see 5. The last words are literally "he went into his own
  vanishing".
- **34:** The thought is that of Chandogya 6.1.3, and carries its English where the words are the same; this verse has
  ज्ञातम्, "known", for विज्ञातम् there. "(That)" is supplied: the verse is a clause without its main sentence. The
  commentary joins it to 33: it is the one who vanished, the cause of all, by hearing of whom the unheard is heard.
- **35:** The example is that of Chandogya 6.1.4. The one addressed there is Shvetaketu; here he is Gautama, which is
  a family name.
- **36:** The example is that of Chandogya 6.1.5, and the second begins that of 6.1.6; it is finished in 37.
- **37:** The first half finishes 36. "That" is the iron of the nail cutter.
- **38:** मृषा is "false", as in Maha 4.63. भिन्न is "divided"; it can also be "different" (from the effect). "Both"
  is, for the commentary, effect and cause at once, which one thing cannot be; it could also be divided and undivided
  at once.
- **39:** मिथ्या is "a false appearance", kept apart from मृषा "false" in 38. धर्म is "attribute" here, a property
  that would mark one thing off from another. चैतन्य is "consciousness".
- **40:** The verse retells Chandogya 8.1.1 and carries its English where the words are the same. The city of Brahman
  is the body and the lotus is the heart.
- **41:** The line plays on the word: हृदि अयम्, "in the heart (is) this one", gives हृदयम्, "heart", as in Chandogya
  8.3.3. अविशेषतः is "without distinction": he is the same in everyone.

Places marked as uncertain:

- 1: देवयोनिनाम् is an odd form (for देवयोनीनाम्). Chosen: of all who are born of the gods. The other print has
  देवयोगिनाम्.
- 33 and 35: the names Galava and Gautama are not explained; each is given as it stands.
- 11: अधीनम् stands without the word it depends on. Chosen: under control.
- 22 to 23: the gender changes from neuter to masculine inside 22. The line follows the print, with "its" and then
  "his".
- 34: a clause without a main sentence; "(That)" is supplied.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Panchabrahma Upanishad teaches
   five names of Shiva and the one cause behind them, and it rests on the Upanishads' own belief; in a mixed-faith
   thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`panchabrahma.md`](panchabrahma.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it
   out), and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning
   beside them is the part of our own line that goes with those words.
2. Format: `Panchabrahma 3: "तस्मै नमो महादेवाय महारुद्राय" (To him be homage, to Mahadeva, to Maharudra).`
3. Hard lines apply: a line supports the point and never labels a person. The text places Shiva above all the gods
   (18, 24); never use it to rank one person's god over another's.
4. **The names are no medicine and no source of money.** Never offer a name, a mantra or a color of this text to
   someone who is ill or in need. Never use the lines on oneness (37 to 39) to tell a person that their pain, or a
   wrong done to them, is not real.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Opening a reading among worshipers of Shiva | **3** | तस्मै नमो महादेवाय महारुद्राय | To him be homage, to Mahadeva, to Maharudra. The whole passage. Both names are of Shiva: the great god, and the great Rudra |
| A talk on cause and effect: what stays the same in all the things made from one stuff | **35** | एकेनैव तु पिण्डेन मृत्तिकायाश्च गौतम । विज्ञातं मृण्मयं सर्वं मृदभिन्नं हि कार्यकम् | By just one lump of clay, Gautama, all that is made of clay is understood, for the effect is not different from clay. The whole verse. Chandogya 6.1.4 has the same picture. It is about things and their cause, never about people being all alike |
| Someone asks where Shiva is to be looked for, among people who worship him | **40** | पुण्डरीकं तु तन्मध्ये आकाशो दहरोऽस्ति तत् । स शिवः सच्चिदानन्दः | a lotus, and in the middle of it a small space: that is Shiva, being, consciousness and bliss. Quote these words only. The lotus is the heart, inside the "city of Brahman", which is the body |
| The one presence within everyone, in a group that shares the tradition | **41** | अयं हृदि स्थितः साक्षी सर्वेषामविशेषतः | This one stands in the heart as the witness of all, without distinction. The first half of the verse only. "Without distinction" says that no one is left out |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I collect facts and still miss what they rest on | **34** | यस्य श्रवणमात्रेणाश्रुतमेव श्रुतं भवेत् । अमतं च मतं ज्ञातमविज्ञातं च | by the mere hearing of which even the unheard would become heard, and the unthought thought, and what is not understood known. The verse without the name Shakala. It points to one cause behind many things; it does not make study needless |
| Before a practice: turning to what sees my thoughts | **19** | ईशानं परमं विद्यात् प्रेरकं बुद्धिसाक्षिणम् | One should know Ishana as the highest, the impeller, the witness of the intellect. The first half of the verse only. ईशान is "the ruler", a name of Shiva |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 6 | Says that the name Sadyojata "gives the fruit of everything wished for": to someone longing for a child, a cure, a partner or money it raises a false hope. No name does this, and it is not promised by us. Never guidance |
| 8, 9 | Praises the name Aghora as a power that destroys all evils, quells the wicked and gives all lordship: to someone who was harmed it can sound as if a name would have protected them, and to someone in a quarrel it can feed the wish to crush the other side. A name does neither. Never guidance |
| 13 | Calls the name Vamadeva "the giver of every good fortune to people, the giver of the fruit of all deeds": to someone poor, ill or unlucky it raises a false hope, and it can sound as if their lack were a lack of devotion. This is not promised by us. Never guidance |
| 17 | Calls the name Tatpurusha "the medicine for all ailments of mind and body" and says "it grants desires": this is not true, and to someone with an illness of the body or the mind it can delay real help. A person who is ill needs a doctor. Never guidance |
| 18 | Says that Tatpurusha, a name of Shiva, is "worthy to be served by Brahma, Vishnu and the rest, the highest begetter of all": to a worshiper of Vishnu it puts their god down. It is one side's claim of rank. Never guidance |
| 24 | Says that "all the gods do not know Mahadeva" and that they are "deluded by the maya of Shambhu": to someone who prays to another god it calls that god blind. It is praise from within one faith. Never guidance |
| 25 | Says "That Brahman I am, the highest place": to someone in mania or psychosis, or who believes they are God, it can feed the delusion. It speaks of Brahman, by which the universe shines, and it gives no person a god's power or rank. Never guidance |
| 28, 29 | Says that one who knows this becomes Brahman and deathless, and is liberated without a doubt: to someone dying or bereaved it reads as a promise about death that nobody can make, and to someone who believes they are God or cannot die it can feed the delusion. Never guidance |
| 39 | Says that "difference is everywhere only a false appearance": to someone treated unjustly, or who is told that their pain is not real, it wounds, and to someone for whom the world feels unreal it can make that worse. It speaks of the one cause behind things, not of people's lives. Never guidance |

The rest of the text (1 to 5, 7, 10 to 12, 14 to 16, 19 to 23, 26, 27, 30 to 38, 40, 41) carries no caution. Of it, 3,
35, 40, 41 are in Index A and 19, 34 in Index B. 1, 2, 4 and 5 lead into the teaching, 7, 10 to 12, 14 to 16 and 20 to
23 describe the five names and the one beyond them, 26, 27 and 30 to 33 tell how to know and to murmur them, and 36 to
38 carry the reasoning on; they are in no index.

**Leads tested.** The leads in 6, 8, 9, 13, 17 and 39 held and none was dropped; 8 and 9 share one caution, since the
sentence runs on. Added on reading every passage: 24 (the gods called deluded), 25 ("I am" Brahman) and 28 and 29
(deathless and liberated). Added at the second reading: 18 (Vishnu as one who serves). 38 calls speech of difference
false; it was looked at with 39 and is covered by rule 4.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- One stuff in many things: Panchabrahma 35 (Index A), beside Chandogya 6.1.4.
- Looking for the divine within, for a group that shares the tradition: Panchabrahma 40 and 41 (Index A).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 41 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 41 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 7 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1, 8, 33, 35 and 41. The commentary explains who speaks:
  Shakala asks and Paippalada answers.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 28 and 29 ("becomes" and "knows" for "would become" and "would know"). No Sanskrit
  letter and no status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (4 lines), Index B (2 lines), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of
  10 passages (6, 8, 9, 13, 17, 24, 25, 28, 29, 39), with their rows in `docs/caution-labels.tsv`. No Sanskrit,
  English line or status was changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not written stage 4 tested the introduction, the
  indexes, the MAP candidates and the cautions against every passage. Changed: two places in the introduction (the
  promises of 8 and 9, and who asks in 1), a new caution on 18, the last sentence of the caution on 25, and the list
  of passages without a caution. 11 passages now carry a caution. No Sanskrit, English line or status was changed. The
  introduction is approved after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second
  reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
