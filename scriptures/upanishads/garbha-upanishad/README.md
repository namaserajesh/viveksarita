# Garbha Upanishad: the whole text

The *Garbha Upanishad*: 22 numbered passages, prose with seven verses (1 and 12 to 17), all stored in one file, [`garbha.md`](garbha.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (3 passages), Index B (2), the do-not-use list and 16 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** Both prints head the text गर्भोपनिषत् (the 1925 print adds ॥ १७ ॥, its number in that book, and closes it
इति गर्भोपनिषत्समाप्ता ॥ १७ ॥), so the registry's Devanagari title is गर्भोपनिषत्. The 1921 print closes with
इत्युपनिषत् inside passage 22, where the text calls itself पैप्पलादं मोक्षशास्त्रं, the Paippalada treatise on
liberation; the name stands again in the commentary's closing line, गर्भोपनिषद्विवरणं, which counts the text as the
17th.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Garbha Upanishad (garbha means embryo) asks what a body is (1, 19) and follows it through the womb into birth
> (8, 18). It opens with a verse of headings: made of five, resting on six, with seven bodily elements (1). The five
> are earth, water, fire, air and space, each with its work (2 to 3). It turns to the organs (4), the six tastes (5),
> the seven notes (6) and the chain from juice to semen (7). Then it describes growth in the womb month by month (8)
> and gives an old account of how sex, disability and twins arise (9). None of this is medical fact, and the causes it
> names for sex, disability and twins are wrong. It has the unborn reflect on Om (10) and, in the ninth month,
> remember its former birth and deeds (11). The unborn then speaks as "I". It has seen thousands of wombs and is sunk
> in a sea of suffering (12, 13). If it gets free of the womb, it says, it will turn to the yoga of Sankhya, to the
> great Lord and to Narayana (14 to 16), and it burns alone for what it did for its people (17). Once born, it forgets
> (18). The close names three fires in the body (19), likens the body to a sacrifice (20), lists its measures (21) and
> calls itself the Paippalada treatise on liberation (22).

## Numbering

By passage number (`Garbha 8`): the 22 numbers of the base print (Adyar, 1921), which numbers every passage. 6 and 7
are one printed paragraph. The 1925 Nirnaya Sagar print divides the text into five long sections and numbers only the
first four: its 1 holds 1 to 6 here, its 2 most of 7, its 3 the end of 7 through 11, its 4 the passages 12 to 18, with
the verses in another order, and its last section, without a number, 19 to 22. The words ऋतुकाले संप्रयोगतः close
passage 7 here, but in that print the matching words open section 3 and go with what follows in 8. That print also
joins the end of 10 (शरीरे) to the opening of 11 (तस्यैव देहिनः).

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 168 to 180. It is chosen as the base because it numbers all 22 passages, while the 1925
  Nirnaya Sagar print divides the text into five long sections and numbers only four of them.
- **The scan.** Read from archive.org `wg1243`, leaves n201 to n213 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 22 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the editor's topic headings
  above the passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing line.
- **शुक्ल for seed:** the base print has शुक्ल, with क्ल, for semen in 7, 9 and 21, the same letters as शुक्लो,
  "white", at the start of 7. The 1925 print has शुक्र for semen. The base spelling is kept.
- **Kept as printed:** in 7 पाण्डरः, रसोगुणत्वात्, हृदयेऽभ्यन्तराऽग्निः and प्राजापत्य with no ending; in 11
  तस्यैवदेहिनोऽथ, where only a footnote figure stands between the two words; in 21 कुडुपं. The question marks after
  कस्मात् (2, 5, 7, 19) are the print's.
- **Footnote variants of note:** in 1 द्वि for त्रि in त्रियोनिं; in 3 तेजः प्रकाशने for तेजो रूपदर्शने; in 4 a longer
  list that gives each sense and organ its own work; in 6 प्रणिधानाद्दशविधा भवन्ति, "tenfold"; in 19 three additions,
  one of them giving the seeing of forms to दर्शनाग्निः. The 1925 print has the same or a similar reading in each of
  these places.
- **One footnote read two ways:** a variant of कुडुपं in 21 was transcribed as कुडुवं by one reader and कुडुबं by the
  other; ब and व are hard to tell apart at that size. It does not touch the stored text.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 168 to 180, read from the page images of archive.org `wg1243` (leaves n201 to n213) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 134 and 135 (leaves n146 and n147; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 22 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16,
17, 18, 19, 20, 21, 22. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: पञ्चात्मक is "made of five"; धातु is "bodily element"; तेजस् is "fire"; आपः is "water";
वायु is "air"; रस is "taste (5); juice (7, 10)"; गर्भ is "embryo"; योनि is "womb"; शुक्ल is "semen (white in the list
of colors in 7)"; रेतस्, बीज is "seed"; बुद्धि is "intellect"; सङ्कल्पयति is "intends"; आनन्द is "joy"; उपस्थ is "the
generative organ"; उत्सर्ग is "discharge"; शुभाशुभ is "good and evil"; देहिन् is "embodied one"; दुःख is "suffering";
मुक्ति, मोक्ष is "liberation"; प्रकृति is "nature"; विकार is "modification"; बुद्धीन्द्रिय is "organ of knowledge";
सम्यज्ज्ञान is "right knowledge"; दक्षिणाग्नि, गार्हपत्य, आहवनीय is "the southern fire, the householder's fire, the
offering fire". The library's shared choices hold for आत्मन् "self", पुरुष "person". Words in parentheses are
supplied.

**Words shared with other stored texts.** The last sentence of 2, from यत् कठिनं सा पृथिवी on, stands almost word for
word in the Shariraka Upanishad, 1, and is translated the same way.

Notes on single lines:

- **1:** The verse is a list of headings, and the prose after it takes up some of them. तम् ("it") has no verb to
  govern it; "(such is)" is supplied. त्रियोनिम् is "with three wombs"; योनि can also mean a source, and the text
  never says which three are meant; the commentary names plant, man and woman. A variant reads द्वियोनिम्, "two
  wombs". The three impurities (त्रिमलम्) and the four kinds of food are not listed here; passage 19 names what is
  eaten, drunk, licked and sucked. The commentary takes "abiding in five" as the five works of passage 3, the six
  qualities as the six inner foes that begin with desire, and the three impurities as the fluids of the parents.
- **2:** "(is it called)" supplies the sense of इति कस्मात्, and is used the same way in passages 5 and 19. तेजस् is
  "fire" as one of the five elements; the word also means heat and brightness.
- **3:** तत्र is "of these". पिण्डीकरण is making into a lump or mass. A variant has fire प्रकाशने, "for giving light".
- **4:** The first half is clipped in this print and has no verb; the line keeps it as a list. A variant gives a full
  sentence, with each organ at work in its own field: hearing in sound, skin in touch, sight in form, the tongue in
  taste, the nose in smell, speech in speaking, the hand in taking, the foot in going, the anus in discharge, the
  generative organ in joy. चक्षुषी, a dual, is "the two eyes"; चक्षुस् alone is "sight".
- **5:** रस is "taste" here and "juice" in passages 7 and 10, where it is the fluid from which blood is made; the
  Sanskrit has one word for both. विन्दते is "finds", that is, gets or experiences.
- **6:** These are the seven notes of the musical scale. The print sets Panchama before Madhyama, and the line keeps
  that order. प्रतिविधाः is rare and is taken as "each in its kind". A variant reads प्रणिधानाद्दशविधा भवन्ति, "by
  close attention they are of ten kinds". The commentary explains it as "of many kinds".
- **7:** देवदत्त is the stock name for any man at all. परस्पररसोगुणत्वात् is irregular as printed; it is taken as
  "because they have the quality of juice (रस), one for another". A variant has सौम्य ("mild", "of Soma") in place of
  रसो. शुक्ल is "white" in the list of colors and "semen" afterward: one Sanskrit word. गर्भ is "embryo". "(longings)"
  is supplied from the commentary (तद्विषयाः स्पृहाः). हृदि व्यवस्थां नयति is taken with the commentary as the embryo
  taking firm root in the heart. वायु is "air", here the bodily wind. प्राजापत्य is taken with ऋतुकाले, "in the
  fertile season"; a variant reads प्राजापत्यात् क्रमात्, "from the order set by Prajapati". Another variant puts
  sinews between fat and bones. The six kinds of juice are the six tastes of passage 5: रस is both words.
- **8:** The Sanskrit names no subject; "it" is the embryo of passage 7. कलिल is something mixed or thick, "a mingled
  fluid". कुरुते is literally "makes". जीव is "living being".
- **9:** रेतस् and बीज are both "seed". पुरुष is "man" here because it is set against women. नपुंसक is "one who is
  neither man nor woman". व्याकुलितमनसः is an ablative singular, like the ablatives before it; "(parents)" and the
  plural follow the commentary, which speaks of the two at the time of conception. In form it can also be a nominative
  plural describing the children. स्त्रियः is in form "women"; it is taken loosely as "of the woman" with योन्याम्,
  "in the womb", hence the parentheses.
- **10:** The subject is not named; from the passages around it, it is the embryo. इद्ध is "kindled"; the manuscripts
  differ at this word. रस is "juice", as in passage 7. अक्षर is "syllable" and also "the imperishable". "(the breath)"
  and "(it sees)" are supplied from the commentary (पश्यतीति वाक्यशेषः), which gives ज्ञात्वा, "having known", its
  subject: the living being in the womb. The eight natures (प्रकृति) and sixteen modifications (विकार) are not listed
  here; the Shariraka Upanishad, 17, names the eight.
- **11:** The commentary supplies देहः, "the body", after "of that same embodied one", and जीवः, "the living being",
  as the one who remembers; both stand in parentheses. विभाति is "shines out", that is, becomes clear. A variant
  repeats विभाति for विन्दति, "finds". देहिन् is "embodied one".
- **12:** Passages 12 to 17 are spoken in the first person. The text does not name the speaker; from passage 11 it is
  the embodied one in the womb.
- **13:** एव after both जातस्य and मृतस्य gives stress only. दुःख is "suffering" here and in passage 18.
- **14:** योन्याम् is a locative, literally "in the womb"; the sense with प्रमुञ्चामि is getting free of it, and the
  same words open passages 15 and 16. साङ्ख्यं योगम् is taken as one thing, "the yoga of Sankhya", since the closing
  description is singular in the Sanskrit and the commentary reads it so. फलमुक्ति is taken as the fruit that is
  liberation; it could also be "the fruit and liberation".
- **15:** महेश्वर, "the great Lord", is a title of Shiva.
- **16:** भगवन्तम् is "the blessed Lord". A variant names Janardana, another name of Vishnu, in place of these words.
- **17:** परिजन is one's household and dependents, "my people". कर्म is singular in the Sanskrit.
- **18:** यन्त्र is a device that holds or squeezes, "the press": the narrow passage of birth. वैष्णव is "of Vishnu".
  "(or)" is supplied; the Sanskrit sets "birth, death and the rest" and "good and evil deeds" side by side.
- **19:** The question is about the word शरीर, "body". A variant adds अग्नयोऽत्र श्रियन्ते, "the fires rest here",
  which gives the word play that answers it. As printed, the seeing of forms falls to the fire of the belly, and
  "(it)" says so; another variant gives the seeing to दर्शनाग्निः, "the fire of seeing". A third variant adds that the
  fire of knowledge finds good and evil deeds.
- **20:** The three fires are दक्षिणाग्नि, गार्हपत्य and आहवनीय. The text does not say who the sacrificer is. दीक्षा
  is in the nominative and सन्तोषम् in the accusative, so the two do not join cleanly; they are taken as a pair,
  consecration and contentment. बुद्धीन्द्रिय is "organs of knowledge", the five senses. कपाल is the potsherd on which
  the offering cake is baked, and also the skull. केश is the hair of the head and रोमन् the hair of the body. दर्भ is
  "the sacred grass". नवस्नायुशतम् is "a hundred and nine sinews", built like अशीतिसन्धिशतम्, "a hundred and eighty
  joints"; the commentary counts it so (नवाधिकशत), and the 1925 print has the same number. कोटि is ten million.
  यजमानाय is a dative; the commentary takes it as "of the sacrificer".
- **21:** Pala, prastha, adhaka and kudupa (elsewhere kudava) are old weights and measures, kept as names. The end is
  terse. With the commentary, द्वावेव, "just two", goes with urine and feces, and the measure of what is drunk
  (पानपरिमाणम्) is again two; the commentary counts the two of urine and feces as great prasthas, each twice the
  common one. "(so is)" is supplied.
- **22:** पैप्पलाद is "of Pippalada", the sage whose name the treatise carries. The closing words are said twice, as
  is usual at the end of a text.

Places marked as uncertain:

- 1: तम् has no governing verb, and the three wombs, three impurities and six qualities are never explained;
  translated as a bare list.
- 4: the first half is clipped and verbless as printed. Kept as a list, with joy beside the generative organ and
  discharge beside the down-breath.
- 6: प्रतिविधाः is rare; taken as each in its kind.
- 7: परस्पररसोगुणत्वात् is irregular and the clause about Devadatta does not close; taken as because they have the
  quality of juice, one for another. The subject of नयति is taken as the embryo, which settles in the heart, as the
  commentary has it, and प्राजापत्य as a locative with ऋतुकाले.
- 9: स्त्रियः is nominative plural in form; taken loosely as of the woman with योन्याम्. व्याकुलितमनसः is taken as an
  ablative and, with the commentary, of the two parents; it could be a nominative plural describing the children.
- 10: ज्ञात्वा has no main verb in its sentence, and पञ्चात्मकसमर्थः is terse; both are completed from the commentary,
  "(it sees)" and "able through (the breath) made of five".
- 11: the genitive तस्यैव देहिनः has no noun of its own; (the body) is supplied from the commentary.
- 14: योन्याम् (also in 15 and 16) is a locative where from the womb is expected; taken as get free of the womb.
- 19: as printed, the seeing of forms falls to the fire of the belly, and the line keeps that; a footnote variant
  gives it to the fire of seeing.
- 20: दीक्षा and सन्तोषम् differ in case; taken as a pair. षोडश पार्श्वदन्तपटलानि is unclear; taken as sixteen side
  rows of teeth. नवस्नायुशतम् is taken with the commentary as a hundred and nine sinews; nine hundred is possible in
  form.
- 21: the last sentence is terse; taken with the commentary, "just two" being the measure of urine and feces and of
  what is drunk. The words "just two" could also belong to the fat.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Garbha is an old account of the body, the womb and birth inside the Upanishads' own belief about former births and deeds; it is not medical knowledge, and in a mixed-faith thread the references in `../../../sayings/` are the ones to use instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`garbha.md`](garbha.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Garbha 3: "पृथिवी धारणे आपः पिण्डीकरणे" (earth is for holding, water for binding into a mass).`
3. Hard lines apply: a line supports the point and never labels a person. Nothing in this text is quoted as medical fact, as advice in pregnancy, or as an argument about when life begins; its counts and lists are an old account, kept as the text has it.
4. **Never hand any passage on the womb, the unborn or birth (7 to 18) to someone who is pregnant, trying to conceive, afraid of childbirth, or grieving a miscarriage, stillbirth, abortion or a child lost in birth,** and never quote 9 to anyone with a disability or their parents, or to an intersex, transgender or nonbinary person, or to a parent of twins: what it lays to the parents' seed and state of mind is false and wounding. Never hand 13, a cry with no way out, to someone in despair or thinking of ending their life. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A talk on the five elements in the body, as this text lists them | **2** | यत् कठिनं सा पृथिवी यद्द्रवं तदापः यदुष्णं तत्तेजः यत् सञ्चरति स वायुः यत् सुषिरं तदाकाशमित्युच्यते | Why (is it called) made of five? (Because it is) earth, water, fire, air and space. In this body made of five, what is earth, what is water, what is fire, what is air, what is space? In this body made of five, what is hard is earth, what is liquid is water, what is hot is fire, what moves about is air, what is hollow is called space. Quote the last part only; the passage first asks why the body is called made of five and what each element is. An old list of what is hard, liquid, hot, moving and hollow, never a statement about anyone's body or health |
| What each of the five is for, in the same old list | **3** | तत्र पृथिवी धारणे आपः पिण्डीकरणे तेजो रूपदर्शने वायुर्गमने आकाशमवकाशप्रदाने | Of these, earth is for holding, water for binding into a mass, fire for showing form, air for moving, space for giving room. The whole passage. Holding, binding, showing form, moving and giving room are the text's own account, never physiology and never advice |
| The seven notes, named in order | **6** | षड्जर्षभगान्धारपञ्चममध्यमधैवतनिषादाश्चेतीष्टानिष्टशब्दसंज्ञाः प्रतिविधाः सप्तविधा भवन्ति | Shadja, Rishabha, Gandhara, Panchama, Madhyama, Dhaivata and Nishada: these, named as wished-for and unwished-for sounds, each in its kind, are of seven kinds. The whole passage. It names Shadja, Rishabha, Gandhara, Panchama, Madhyama, Dhaivata and Nishada as wished-for and unwished-for sounds; never use "unwished-for" of anyone's voice or music |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Attention to taste: the six tastes, named | **5** | मधुराम्ललवणतिक्तकटुकषायरसान् विन्दत इति | Why (is it called) resting on six? (Because) it finds the sweet, sour, salty, bitter, pungent and astringent tastes. Quote these words only; the passage first asks why the body is called resting on six. A list of sweet, sour, salty, bitter, pungent and astringent, never diet or health advice |
| The fire of the belly that cooks what is eaten and drunk | **19** | कोष्ठाग्निर्नामाशितपीतलेह्यचोष्यं पाचयति | Why (is it called) the body? (Because of) the fire of knowledge, the fire of seeing and the fire of the belly. Of these, the one called the fire of the belly cooks what is eaten, drunk, licked and sucked; (it) brings about the seeing of forms and the rest. Quote these words only; the passage names three fires, of knowledge, of seeing and of the belly, and goes on to the seeing of forms. An old account of digestion, never medical or diet advice and never a remark on anyone's eating or weight |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1 | "Three impurities" in what a body is: shames someone ashamed of their body or ill in it. Never guidance |
| 4 | The generative organ, joy and discharge named: never to a child or as a remark on a body. Never guidance |
| 7 | An old account of conception, fluids and union: wounds someone struggling to conceive, and is never medical fact. Never guidance |
| 8 | Growth in the womb counted month by month, and when the living being joins: wounds in pregnancy, infertility and pregnancy loss, and is never medical fact or an argument about when life begins. Never guidance |
| 9 | Sex, disability and twins laid to the parents' seed and state of mind: false and wounding to anyone with a disability or their parents, to an intersex, transgender or nonbinary person, to a parent of twins, and in pregnancy or infertility. Never guidance |
| 10, 11 | The unborn reflecting on Om, remembering a former birth and its deeds: wounds in pregnancy, infertility and pregnancy loss, and 11 can be heard by someone ill or disabled as blame earned before birth. Never guidance |
| 12 | Words given to the unborn, of wombs and breasts: wounds in pregnancy, infertility and pregnancy loss, and is never a remark on a woman's body. Never guidance |
| 13 | A cry with no way out, sunk in a sea of suffering: deepens despair, depression and fresh grief. Never guidance |
| 14 to 16 | Getting free of the womb, to Sankhya yoga, the great Lord and Narayana: the womb as a place to escape wounds in pregnancy and pregnancy grief. Never guidance |
| 17 | Burning alone for deeds done for one's people, who are gone: wounds a caregiver, the estranged or abandoned, and the bereaved. Never guidance |
| 18 | Pressed hard at the door of the womb and born in great suffering: wounds in pregnancy, fear of childbirth, a hard birth and a child lost in birth. Never guidance |
| 20 | Old counts of joints, sinews and hairs, and the intellect set as wife: never medical fact, and never a married woman's place. Never guidance |
| 21 | Organs, fat and waste weighed out in old measures: wounds someone ill or anxious about body or weight, and is never medical fact. Never guidance |

The rest of the text (2, 3, 5, 6, 19, 22) carries no caution line. Of these, 22, the closing line that names the text the Paippalada treatise on liberation, is in no index. No passage on the womb, the unborn or birth is in either index.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- The five elements and the seven notes, as old lists for discussion: Garbha 2, Garbha 3 and Garbha 6 (Index A).
- Taste and digestion, for one's own reading and never as health advice: Garbha 5 and Garbha 19 (Index B).
- No candidate from the passages on the womb, the unborn or birth (7 to 18).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 22 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 22 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 5, 9, 11, 17, 19, 20, 22. Notes changed: 7, 9, 11, 19, 20. Caution leads added:
  none. Statuses changed: none; the counts stay 0 and 22. Check lines rewritten after a look at the pages of the 1925
  print, which sets the verses in another order: 1, 2, 13 to 15 and 17 to 21. The terms list and the sentences on
  words shared with other stored texts were brought up to date. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 7, 9, 10, 11, 14 (the yoga of Sankhya), 20 (a hundred and nine sinews) and 21. Notes
  changed at 1, 6, 7, 9, 10, 11, 14, 20 and 21, and the draft introduction with 14. No Sanskrit letter and no status
  changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 16 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
