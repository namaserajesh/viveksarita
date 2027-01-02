# Akshi Upanishad: the whole text

The *Akshi Upanishad*: 49 passages in two khandas: one of prose, then 48 verses, the first of them opening with two sentences of prose, all stored in one file, [`akshi.md`](akshi.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2027-01-02.

**Name.** Both prints head the text अक्ष्युपनिषत्, so the registry's Devanagari title is अक्ष्युपनिषत्. The 1925 print
adds ॥ ७५ ॥, its number in that book, and closes the text इत्यक्ष्युपनिषत्समाप्ता. The Adyar print ends it with
इत्युपनिषत् and no closing line that names it; the closing line of the commentary counts it number 72.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Akshi Upanishad has two khandas, or sections. In the first, the venerable Samkriti goes to the world of
> Aditya, the sun, and praises him with the Chakshushmati knowledge, a prayer for sight. The sun is pleased and
> promises that the Brahmin who studies it every day gets no disease of the eye, and that no one in that family
> is blind (1.1). That promise is not true: no prayer prevents or treats an eye disease, and anyone who has one
> needs an eye doctor. In the second khanda Samkriti asks for the knowledge of Brahman, and Aditya promises that
> merely by understanding it he will be liberated while living (2.1).
>
> The teaching opens: see everything as one, unborn, at peace, and stay at your ease (2.2). Yoga is called
> non-perceiving, the mind no longer taking up objects, and the wearing away of thought (2.3). Then come seven
> stages of yoga. The first is a life of gentle deeds, kind words, serving good people and study (2.4 to 2.9).
> The second, inquiry, is learning with the best of the learned and casting off pride, envy, greed and delusion
> (2.10 to 2.14). The third, non-contact, is of two kinds (2.15 to 2.29). The common kind holds the thought that
> I am not the doer: the Lord is, or my own earlier karma, the deeds of the past (2.21 to 2.25). The best kind
> puts even that thought away and is silence (2.26). In the fourth stage the world is seen as like a dream (2.30
> to 2.32). The fifth is named the state of deep sleep, though one is awake within (2.32 to 2.36). The sixth is
> named turya, "the fourth", the state beyond waking, dream and deep sleep, and it is liberation while living
> (2.37 to 2.39). The seventh is liberation without the body (2.40, 2.41).
>
> The close says to give up following the world, the body and the scriptures (2.41, 2.42). It joins the sounds
> of Om, a, u and m, to the self in waking, dream and deep sleep (2.42 to 2.44), and has everything dissolved
> into the self that is consciousness (2.45). It gives the meditator two sayings: I am Vasudeva (2.46), and, as
> its last words, I am Brahman (2.48).

## Numbering

By khanda and passage (`Akshi 2.4`). The Adyar print divides the text into two khandas. The first is one passage of
prose with no number in the print; it is 1.1 here. The second opens with two unnumbered sentences of prose, stored at
the head of 2.1, and its verses carry the print's numbers 1 to 48, which are 2.1 to 2.48 here. The 1925 Nirnaya Sagar
print has no khanda labels. It sets ॥ १ ॥ after the prose, starts again at 1 and counts 49 verses, because it divides
the lines differently in places (some of its verses are half-verses and some have three lines), so its numbers cannot
be used. Many sentences run across two passages, for example 2.9 into 2.10, 2.25 into 2.26 and 2.41 into 2.42.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 1 to 10. It is chosen as the base because it numbers all 48 verses and marks the two
  khandas, while the 1925 Nirnaya Sagar print has no khanda labels and divides some of the verses differently (see
  Numbering).
- **The scan.** Read from archive.org `wg1243`, leaves n34 to n43 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 49 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the closing words
  इत्युपनिषत्, which stand after the number of 2.48, the closing lines of the two khandas (इति प्रथमः खण्डः, इति
  द्वितीयः खण्डः), the editor's topic headings above the passages, his footnotes of variant readings, and Upanishad
  Brahmayogin's commentary with its closing lines.
- **Readings that look odd, kept as printed:** परमानन्दसंदेहो in 2.46, where both readers found दे clear, and
  चिदात्मानं in 2.45 beside the nominative सदद्वयः, where a footnote gives हं for नं. The 1925 print has संदेहो and
  चिदात्मानं too.
- **Verses parted by the commentary:** in 2.10 and 2.42 the commentary and a topic heading stand between the first
  line and the second, and the number comes only after the second. The two lines are stored together.
- **Footnote variants of note:** in 1.1 the editor gives पुरुषः for प्राणः from four of his sources, and in 2.22 he
  gives कैवात्र for नैवात्र and तव for मम. The 1925 print has all three of these readings in its text.
- **Worn type in the scan:** the vowel sign े often shows only its slanting head, without the thin stem; both readers
  told it from the round anusvara dot by its shape and place.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 1 to 10, read from the page images of archive.org `wg1243` (leaves n34 to n43) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 442 to 445 (leaves n454 to n457; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 37 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 12 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (one place in this text; see the Corrections log). The page or pages named for the witness are
those of its own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 2.1, 2.2, 2.12, 2.22, 2.24, 2.26, 2.28, 2.33,
2.35, 2.38, 2.43. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: चित्त is "thought"; चित्, चिदात्मन् is "consciousness, the self that is consciousness";
मति, धी is "understanding"; तत्त्व is "truth"; संसार is "the round of births"; विचार is "inquiry"; शास्त्र is
"scripture"; अभ्यास is "practice; repeated study in 2.18"; योग is "yoga; practice in 2.25"; कर्म is "work, works or
deeds; karma in 2.22 and 2.25"; असंसर्ग is "non-contact"; असङ्ग, असङ्गम is "non-attachment"; सामान्य, श्रेष्ठ is
"common, best"; भावना, भावन, विभावयेत् is "dwelling on, one should dwell on"; संकल्प is "intention"; अद्वैत, द्वैत is
"non-duality, duality"; सत्ता is "being"; भूमि, भूमिका is "stage"; तुर्य is "the fourth (turya)"; निर्वाण is "blown
out"; दुःख, सुख is "pain, pleasure"; भगवत् is "blessed one; venerable (of Samkriti)"; श्री is "revered"; नमः is
"homage"; स्वाहा is "svaha"; विश्व, तैजस, प्राज्ञ is "Vishva, Taijasa, Prajna"; अकार, उकार, मकार is "the sound a, the
sound u, the sound m". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath". Words in
parentheses are supplied, or give the Sanskrit name beside its English (as in "the swan (Hamsa)"). "The commentary" in
the notes is that of Upanishad Brahmayogin, printed below the text in the base print.

**Words shared with other stored texts.** The three petitions in 1.1, असतो मा सद्गमय, तमसो मा ज्योतिर्गमय and
मृत्योर्माऽमृतं गमय, are the words of Brihadaranyaka 1.3.28, and the English follows the line stored there. The second
half of the verse in 1.1, from सहस्ररश्मिः to सूर्यः, is word for word the second half of Prashna 1.8, and the English
is the same; the first halves differ. The words योगस्थः कुरु कर्माणि in 2.3 are also the opening of Bhagavad Gita
2.48, with the same English. The second line of 2.41 and the first line of 2.42 are together word for word Adhyatma
2.3, and the English is the same. The matching of the sounds a, u and m with Vishva, Taijasa and Prajna in 2.43 and
2.44 is also taught in Mandukya 9 to 11, where the first is named Vaishvanara; अकार, उकार and मकार are "the sound a",
"the sound u" and "the sound m" in both texts.

Notes on single lines:

- **1.1:** चाक्षुष्मतीविद्या is the knowledge (a prayer formula) that gives sight; its name is kept. तमस्, रजस् and
  सत्त्व are the three qualities: darkness or inertia, restless activity, and clarity. तमस् is kept as a name among
  the three qualities and is "darkness" in the petition. The three petitions from असतो मा are also found in the
  Brihadaranyaka (1.3.28), and the English follows the line stored there. The second half of the verse, from
  सहस्ररश्मिः, is word for word Prashna 1.8; its first half differs (घृणिनं for हरिणं, इरामयं ज्योतीरूपं for परायणं
  ज्योतिरेकं). "(I praise)" is supplied, because the words from विश्वरूपं to तपन्तम् are objects with no verb. "(each
  form)" fills out प्रतिरूपः. For प्राणः a footnote variant reads पुरुषः, "the person of creatures". अहोवाहिनी वाहिनी
  वा is taken as "the day-bearer, the bearer indeed". स्वाहा is the call made with an offering. The commentary
  supplies "I dwell on" for these objects, and explains घृणिनम् as "compassionate", इरामयम् as "made of the
  deathless", and अहोवाहिनी as the sun's host of rays, asked not to burn the one who prays.
- **2.1:** The first two sentences are the unnumbered prose that opens the second khanda; the rest is verse 1. तत्त्व
  is "truth", the way things really are.
- **2.2:** भूतार्थ is what is really the case, so भूतार्थचिद्रूपं is read as "its form the consciousness that is truly
  so".
- **2.3:** अवेदन is "non-perceiving", the mind no longer taking up objects. चित्त is "thought" throughout, to keep it
  apart from मनस्, "mind". नीरसः, "without taste", is taken with the second choice; it could also cover both (free of
  taste, act or do not act). The words योगस्थः कुरु कर्माणि are also the opening of Bhagavad Gita 2.48, and the
  English is the same.
- **2.4:** Verses 4 to 9 describe one person on the first stage. The Sanskrit verbs have no stated subject; "(that
  person)" is supplied, and "they" in the next lines is the same person.
- **2.5:** विचिकित्सते is "doubts, hesitates", here "holds back from". मर्माणि are the vulnerable spots, the things it
  hurts a person to have mentioned.
- **2.6:** पाप is "wrongdoing" here.
- **2.8:** शास्त्र is "scripture" throughout. A footnote variant reads अपेक्षते, "looks to", for अवेक्षते.
- **2.9:** The second sentence runs on into verse 10. संसार is "the round of births". विचार is "inquiry".
- **2.10:** The first half completes verse 9; the second half begins the second stage and runs on into verse 11. आर्य
  is "noble": the verse seems to grant the rest good character while keeping the word "stage" for the one who
  inquires.
- **2.11:** श्रुति is "the revealed texts" (the Veda) and स्मृति "the remembered texts" (the later tradition). मुख्य
  is "chief", here "excellent". For सदाचार a footnote variant reads समाचार, "conduct".
- **2.12:** पदार्थ is "things", literally what words mean. श्राव्य is what is to be heard, the teaching.
- **2.13:** ईषत्, "slightly", is taken with आस्थिताम्, "taken on"; it could also go with त्यजति, "casts off little by
  little".
- **2.14:** "(the teaching)" is supplied; the Sanskrit verb has no object beyond सरहस्यम्, "with its secret". मति is
  "understanding".
- **2.15:** पतति is literally "falls". असंसर्ग is "non-contact"; असङ्ग, used for the same stage in verses 18, 21 and
  26, is "non-attachment". कान्त is "one who is loved", here "lover".
- **2.16:** The sentence runs on into verse 17. अध्यात्मकथन is "talk about the self".
- **2.17:** The first half completes verse 16; the second runs on into verse 18. आतत is "stretched out", so "long".
- **2.18:** The first half completes verse 17; the second runs on into verse 19. सुख and सौख्य are near synonyms,
  "pleasure" and "comfort".
- **2.19:** The first half completes verse 18. वस्तु is "what is real", the thing itself. स्वयम् is "for oneself",
  here "directly". "(it)" is supplied.
- **2.20:** सामान्य is "common" and श्रेष्ठ "best" throughout this section.
- **2.21:** भोक्तृ is the one who enjoys or undergoes the results of action. बाध्य and बाधक are "the one afflicted"
  and "the one who afflicts".
- **2.22:** कर्तृता is "being the doer". A footnote variant reads कैवात्र, "what doership is there in this?"; one
  printed source reads तव, "yours", for मम, "mine".
- **2.23:** भोगाभोगाः is read as भोग with आभोग, "enjoyments in their fullness"; it could also be split as भोग and
  अभोग, "enjoyments and the lack of them". आधि is distress of mind and व्याधि disease.
- **2.24:** कलन can be counting, driving on or seizing; "counting off" is our choice. इति, "so", gathers up verses 22
  to 24. भावन is "dwelling on", and अभावन "not dwelling on". वाक्य, "the sayings", are the statements of scripture. A
  footnote variant reads अनन्तरम्, "without a break", for अनारतम्.
- **2.25:** The sentence runs on into verse 26, where even this thought is put away. "(the thought comes)" is
  supplied. महात्मन् is "great one", literally "great self".
- **2.26:** इति points back to the thought in verse 25. "(that remains)" is supplied. शब्दार्थ is "words and
  meanings", or "the meaning of the words". The commentary explains the silence as the senses not grasping their
  objects, the sitting as resting in the inward self, and the peace as not calling outward things to mind.
- **2.27:** आमोद is "joy" and also "fragrance", so the first words could be "sweet with the fragrance of contentment".
  भूमि is both the ground and a stage, a play on words English cannot keep.
- **2.28:** परिमृष्टा is "wiped clean", as a plot is cleared.
- **2.29:** संकल्प is "intention", the mind's framing of what it wants. सर्वगता is "gone everywhere". अत्र is "in it".
  कलन is "forming" here, of intentions; in 2.24, said of time, it is "counting off".
- **2.30:** Here "ignorance" is अज्ञान; in verse 47 it is अविद्या. समम् is "evenly", or "as the same".
- **2.32:** The second sentence begins the account of the fifth stage.
- **2.33:** सत्ता is "being", bare existence. विकल्प is the mind's constructing of differences, here "imagining".
- **2.35:** घन is a solid mass, one thing all through.
- **2.36:** परिश्रान्ततया is literally "by reason of being tired out"; इव, "as if", is taken to cover it too.
- **2.37:** तुर्य, "the fourth", is the state beyond waking, dream and deep sleep; here it is the name of the sixth
  stage. पतति as in verse 15.
- **2.38:** मनन is "thinking" here; elsewhere in the library it is "reflection", as the second of hearing, reflection
  and deep meditation. केवलम् is "simply", or "alone".
- **2.39:** निर्वाण is "blown out", said of a flame, and also the word for final release: the painted lamp neither
  burns nor goes out. विभावन is read as "without dwelling on (things)", beside अभावन in verse 24.
- **2.40:** विदेहमुक्तता is "the state of being liberated without the body".
- **2.41:** The first sentence is about the seventh stage; the second runs on into verse 42. अनुवर्तन is "following",
  going along with.
- **2.42:** The first half completes verse 41; the second runs on into verse 43. The words from लोकानुवर्तनं in 2.41
  to कुरु here are word for word Adhyatma 2.3, and the English is the same. स्वाध्यास is taken as what is superimposed
  on oneself, taking the self for what it is not; it could also be "your own superimposition". "(this)" is supplied
  from the commentary: all this is Om. विश्व, तैजस and प्राज्ञ are the self in waking, dream and deep sleep.
- **2.43:** The first half gives the reason for verse 42; the list runs on into verse 44. वाच्य is what is named and
  वाचक the name.
- **2.44:** The first half completes verse 43; the second runs on into verse 45. The three sounds a, u and m make up
  Om. "(it)" is supplied and stands for the whole correspondence.
- **2.45:** The first sentence completes verse 44. "(One should dwell on)" is supplied from the commentary (भावयेत्)
  and from विभावयेत् in verse 48, because चिदात्मानं is an object with no verb while the words that follow are in the
  subject case. A footnote variant reads चिदात्माहं, "I am the self that is consciousness", which joins smoothly to
  verse 46.
- **2.46:** The first half completes verse 45; the second runs on into verse 47. The print has संदेह, whose usual
  sense, "doubt", does not fit; we take its older sense, "body" (in Chandogya 5.15.2 and 5.18.2 the same word is
  "trunk", the middle of the body). The expected word would be संदोह, "mass".
- **2.47:** The first half completes verse 46; the second runs on into verse 48 and describes Brahman. अनघ, "sinless
  one", is Samkriti. आभास is "appearance", what only seems to be.
- **2.48:** Completes verse 47. आनन्दम्, "bliss", stands twice in the Sanskrit. विभावयेत् is "one should dwell on".
  The first person is the meditator's. प्रज्ञानघन is "a mass of knowing" in Mandukya 5; "solid" follows घन in 2.35.

Places marked as uncertain:

- 1.1: अहोवाहिनी वाहिनी वा has no clear construction (feminine forms after datives of the sun). Taken as "the
  day-bearer, the bearer indeed"; अहो could also be an exclamation, and variants have the vocative वाहिनि.
- 1.1: the accusatives विश्वरूपं to तपन्तम् have no verb; "(I praise)" is supplied.
- 1.1: अक्षितेजसे is read as "to the light of the eye" (अक्षि, तेजस्), in keeping with the text's subject.
- 2.3: नीरसः is taken only with "do not do it"; it may cover both choices.
- 2.10: शेषस्त्वार्य इति स्मृतः is terse; taken as "the rest are held to be noble", without a stage.
- 2.13: बहिरप्यास्थितामीषत् is taken together, "taken on only slightly and outwardly"; ईषत् could go with "casts off".
- 2.23: भोगाभोगाः is split as भोग and आभोग (fullness); भोग and अभोग is also possible.
- 2.24: कलन is "counting off"; "driving on" or "seizing" is also possible.
- 2.27: प्रोदितमात्रः is masculine and does not agree with सा or अंकुरिका; taken with the stage all the same.
- 2.45: चिदात्मानं is accusative beside nominatives; "(One should dwell on)" is supplied from the commentary and 2.48.
  The variant चिदात्माहं removes the difficulty.
- 2.46: संदेहो usually means "doubt", which does not fit; taken in the older sense "body".

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Akshi teaches stages of
   yoga toward liberation while living, and it rests on the Upanishads' own belief about the self, karma and
   release; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`akshi.md`](akshi.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line
   the row gives, unless the row says otherwise.
2. Format: `Akshi 2.7: "देशकालोपपन्नानि वचनान्यभिभाषते" (they speak words suited to the place and the time).`
3. Hard lines apply: a line supports the point and never labels a person. The first khanda promises freedom
   from eye disease for daily recitation and names only the Brahmin as the reciter (1.1): that is never a
   treatment and never a ranking by birth. Passages that lay every event on God or on past deeds (2.22, 2.25)
   are in the do-not-use list below.
4. Never hand a passage on liberation without the body (2.40), being blown out (2.39) or giving up everything
   (2.47) to someone who is dying, bereaved or thinking of ending their life, and never use the stages to rank
   one person's knowing over another's.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Seeing everything as one, and staying at ease | **2.2** | सर्वमेकमजं शान्तमनन्तं ध्रुवमव्ययम् । पश्य भूतार्थचिद्रूपं शान्त आस्स्व यथासुखम् | See everything as one, unborn, at peace, endless, constant, undecaying, its form the consciousness that is truly so. Be at peace and stay at your ease. Quote the whole passage. Never a way to hush someone who is upset. |
| Not speaking of others' sore points | **2.5** | नोदाहरति मर्माणि पुण्यकर्माणि सेवते | They always hold back from coarse, dull doings. They do not speak of (others') sore points. They do deeds of merit. Quote the second line only; the first line holds back from coarse, dull doings. |
| Words suited to the place and the time | **2.7** | देशकालोपपन्नानि वचनान्यभिभाषते | They speak words that hold affection and warmth, pleasant and fitting, suited to the place and the time. Quote the second line only; the first line speaks of words holding affection and warmth, pleasant and fitting. |
| Casting off pride, envy, greed and delusion like a snake its skin | **2.13** | मदाभिमानमात्सर्यलोभमोहातिशायिताम् । बहिरप्यास्थितामीषत्त्यजत्यहिरिव त्वचम् | Excess of pride, self-importance, envy, greed and delusion, even when taken on only slightly and outwardly, they cast off as a snake casts off its skin. Quote the whole passage. Said of oneself or of people in general, never of a member. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Deciding what should be done, as the master of a house knows the house | **2.12** | कार्याकार्यविनिर्णयम् । जानात्यधिगतश्राव्यो गृहं गृहपतिर्यथा | Knowing how things are divided from one another, and having learned what is to be heard, they know how to decide what should be done and what should not, as the master of a house knows the house. Quote these words only, for oneself; the passage begins with knowing how things are divided from one another. |
| Seeing evenly everywhere | **2.30** | समं सर्वत्र पश्यन्ति चतुर्थीं भूमिकां गताः | When ignorance has been worn away through practice of the three stages, those who have reached the fourth stage see evenly everywhere. Quote the second line only, for oneself; the first line says ignorance has been worn away through practice of the three stages, and the seeing belongs to the fourth stage, never a claim about oneself. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped, and the cross review of 2026-12-29 changed some (see the Corrections log).

| Passages | Why |
|---|---|
| 1.1 | Never quote to anyone with an eye disease, with failing sight or blind, or to their family: it promises that daily study keeps the reciter free of eye disease and the family free of blindness. That is not true: no recitation prevents or treats an eye disease, and anyone who has one needs an eye doctor. Never quote it to anyone made to feel shut out by birth: it names only the Brahmin as the reciter. Never guidance |
| 2.3 | Never quote to anyone who is depressed or has lost interest in life and work: "do not do it", said of work one has no taste for, could be heard as advice to give up. Never guidance |
| 2.6 | Never quote to anyone anxious or tormented by guilt: it praises being always afraid of wrongdoing, which could feed their fear. Never guidance |
| 2.17 | Never quote to anyone lonely or withdrawing from people, nor to an old person as a picture of their days: it speaks of wearing out a long life on a bed or seat of rock in the forest. Never guidance |
| 2.21 | Never quote to anyone who has been harmed, or who has harmed another: "not the one afflicted and not the one who afflicts" could be heard as denying the hurt or excusing it. Never guidance |
| 2.22 | Never quote to anyone who is suffering, ill, bereaved or abused: it can be heard as saying their pain was earned by past deeds or willed by God. Never quote it to anyone looking to escape blame for a harm they did. Never guidance |
| 2.23 | Never quote to anyone who is grieving, separated, ill or in mental distress: it calls every meeting a road to parting and calls cares a sickness. Never guidance |
| 2.24 | Never quote to anyone who is dying, gravely ill or newly bereaved: it speaks of time counting off all things. Never guidance |
| 2.25 | Never quote to anyone suffering, or to anyone excusing a harm they did: taken alone, it lays every event on God or on past deeds. Never guidance |
| 2.31 | Never quote to anyone who feels the world is unreal, or whose real suffering would be waved away by it: it says the world is seen as like a dream. Never guidance |
| 2.36 | Never quote to anyone exhausted, ill or depressed: looking drowsy and tired out is no sign of a high state in them, and no reason to skip help. Never guidance |
| 2.39 | Never quote to anyone thinking of ending their life or feeling empty: "blown out although not blown out" is an image of peace while living, and could be heard as praise of being gone. Never guidance |
| 2.40 | Never quote to anyone gravely ill, bereaved or thinking of ending their life: liberation "without the body" could be heard as praise of dying. Never guidance |
| 2.41 | Never quote to anyone who neglects or harms their body, who is neglecting food, sleep or medical care, or who is withdrawing from people: it speaks of giving up the world's ways and the body's. Never guidance |
| 2.42 | Never quote to anyone leaving their studies, duties or treatment on the strength of a quotation: taken alone it says to give up following the scriptures. Never guidance |
| 2.46 | Never quote to anyone who is depressed, grieving or thinking of ending their life: "all this is pain, in its beginning, middle and end" could confirm despair. Never quote it to someone in a manic or psychotic state, who could take "I am Vasudeva" as a claim about their own person. Never guidance |
| 2.47 | Never quote to anyone in despair, or to anyone about to leave their family, work or treatment: "give up everything" could be taken as advice. Never guidance |
| 2.48 | Never quote to someone in a manic or psychotic state, who could take "I am Brahman" as a claim about their own person: it is a thought for a meditator to dwell on. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 2.2,
seeing everything as one, for staying at ease; 2.5, not speaking of sore points, for speech in a group; 2.7,
words suited to place and time; 2.13, casting off pride and envy like a snake its skin.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 49 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 12 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness differed at one mark in 2.26 (यन्मौनमासनं or
  यन्मौंनमासनं); on the enlarged page image the dot matches the anusvaras of the same line in size and height, so the
  witness is taken to read यन्मौंनमासनं, though the dot sits unusually far left and a stray bit of type cannot be
  excluded.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.1, 2.3, 2.9, 2.16, 2.19, 2.29, 2.30, 2.42, 2.43, 2.44, and the introduction.
  Notes changed: 1.1, 2.3, 2.29, 2.42, 2.44, 2.46, 2.48. Caution leads added: 2.6, 2.17, 2.31, 2.36, 2.39, 2.42.
  Statuses changed: none; the counts stay 37 and 12. Check lines corrected: 2.26 (a dot that may be stray type is no
  longer counted as a difference) and 2.46 (the witness page). The count of lines in the odd verses of the witness,
  which did not add up, was taken out of Numbering. The terms list and the sentences on words shared with other stored
  texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 2.40, 2.42 and 2.45. Notes were added. No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (4 passages), Index B (2), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 17 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. The
  draft introduction was reviewed sentence by sentence and rewritten; it is still a draft waiting for
  approval. In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit,
  English line or status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, cross review.** A second reader tested the introduction, the caution lines and the indexes against
  every passage. The introduction and the caution on 1.1 now say that the promise about eye disease is not true,
  and the introduction names the Lord (2.21 to 2.25) and Vasudeva (2.46). Caution lines changed: 1.1, 2.3, 2.6,
  2.21, 2.39, 2.46; added: 2.48, so 18 passages carry one. Index lines changed: 2.2, 2.12, 2.13. No Sanskrit,
  English line or status was changed.
- **2027-01-02, letters read again.** Two new readers, neither seeing the other's copy, the stored text or an e-text,
  copied all 49 passages from the enlarged page images of the base print. Compared by script, the two agree with each
  other and with the stored text in every letter; the only difference is the closing word इत्युपनिषत् after 2.48,
  which is named above and not stored. Nothing changed.
- **2027-01-02, base print and release.** Rajesh Namase, 2027-01-02, confirmed the base print. Released to
  the public site with three other Upanishads.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
