# Mudgala Upanishad: the whole text

The *Mudgala Upanishad*: 30 numbered passages in four khandas: nine verses with a prose opening, then 21 passages of prose, all stored in one file, [`mudgala.md`](mudgala.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are
listed below. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2027-01-02.

**Name.** Both prints head the text मुद्गलोपनिषत्, so the registry's Devanagari title is मुद्गलोपनिषत्. The 1925 print
adds ॥ ६० ॥, its number in that book, and closes the text इति मुद्गलोपनिषत्समाप्ता. The Adyar print has no closing
line that names the text, which ends with इत्युपनिषत् inside 4.11; the closing line of the commentary counts it number
57.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Mudgala Upanishad explains the settled meaning of the Purusha Sukta, the hymn of the person, Rigveda 10.90
> (1.1). The first khanda, or section, goes through the hymn by the opening words of its verses and says what
> they teach: Vishnu's pervading of place and time, his gift of liberation, his fourfold form, the arising of
> nature and of the person from Hari, who is Vishnu, and creation as a sacrifice (1.1 to 1.9).
>
> In the second khanda Vasudeva teaches the god Indra the supreme secret by means of the two Purusha Suktas
> (2.1). The person, Narayana, takes on a form that gives liberation by merely being seen (2.2, 2.3) and makes
> himself fourfold (2.4). Through the fourth part, Aniruddha Narayana, he teaches the god Brahma to create:
> Brahma is to meditate on his senses as the priests and on his body as the offering (2.5). The way of
> liberation is told with this sacrifice of creation (2.6), and whoever knows it is promised the full span of
> life (2.7), which no teaching can give. The third khanda says that the one god, though never being born, is
> born in many ways (3.1) and is meditated on differently by different beings (3.2). One becomes what one
> meditates on, so a Brahmin is told to hold in mind: I am the highest Brahman itself (3.3).
>
> The fourth khanda describes Brahman as beyond the three burnings, which are torments, the six sheaths of the
> body from skin to marrow, the five sheaths from food to bliss, the six waves, hunger, grief and death among
> them, and the six changes of state, such as being born and perishing (4.1 to 4.7). It counts birth group and
> class among six errors (4.8), and says that the highest person, joined with these, becomes the living being
> (4.9). Daily study is promised to bring health, wealth and sons and to make one pure of grave wrongs, incest
> and theft among them (4.10). Study cures no disease, and it clears no one of a wrong done to another person.
> The meaning is called exceedingly secret, is closed to the uninitiated and to those not devoted to Vishnu, and
> is taught in the student's right ear (4.11).

## Numbering

By khanda and passage (`Mudgala 2.4`): the Adyar print heads four khandas and starts its numbers again in each, 1 to
9, 1 to 7, 1 to 3 and 1 to 11. The unnumbered prose that opens the first khanda is stored at the head of 1.1. The 1925
Nirnaya Sagar print numbers the nine verses of the first section the same way, but prints each of the other three as
one unbroken passage of prose, with ॥ २ ॥ and ॥ ३ ॥ after the second and third and no number after the fourth. From
2.1 on its numbers cannot be used.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 378 to 387. It is chosen as the base because it numbers the passages of all four khandas,
  while the 1925 Nirnaya Sagar print runs each of the last three khandas on as one unbroken passage.
- **The scan.** Read from archive.org `wg1243`, leaves n409 to n418 (leaf = printed page plus 31). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 30 passages but one: in 2.5 one reader keyed पश्चाद्याः and the other
  पश्वाद्याः, and the enlarged page image shows पश्वाद्याः (the conjunct is the one in विश्वान्यासन् on the same
  page), which the witness also reads.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (वाङ्मे मनसि—इति शान्तिः), the headings and closing
  lines of the four khandas (प्रथमः खण्डः, इति प्रथमः खण्डः and so on), the editor's topic headings above the
  passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing lines.
- **Square brackets:** in 1.1 the print sets सशब्दो[हस्रो]ऽनन्तवाचकः. The bracket is the print's own suggestion and is
  not stored; the stored text has सशब्दोऽनन्तवाचकः, and the 1925 print has सशब्दो too.
- **Readings that look odd, kept as printed:** पुरुषंसूक्तार्थ at the start of 4.11, with a dot of full anusvara size,
  though the same passage later has पुरुषसूक्तार्थ (both readers call it a possible misprint, and one of them a
  possible speck); वेदोजन्महानात् in 4.10, where the 1925 print has वेदिजन्महानात्; and हासीते in 2.4, where a
  footnote gives भासते and the 1925 print has चासीत्.
- **Passages that begin inside a line:** the print runs several prose passages on in one block, so a passage can begin
  or end in the middle of a printed line. Each is stored with only its own part of that line.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 378 to 387, read from the page images of archive.org `wg1243` (leaves n409 to n418) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 351 to 353 (leaves n363 to n365; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 23 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 7 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 2.2, 2.4, 2.5, 3.2, 4.6, 4.10, 4.11. Each reading is
on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: पुरुषसूक्त is "the Purusha Sukta"; वैभव is "majesty"; चतुर्व्यूह is "the fourfold form";
पादनारायण is "the quarter Narayana"; प्रकृति is "nature"; सृष्टियज्ञ is "the sacrifice of creation"; योजन is "league";
खण्ड is "section"; भगवत् is "the Blessed One"; क्लेश is "affliction"; वेष is "guise"; ताप is "burning"; ऊर्मि is
"wave"; भाव is "state"; भ्रम is "error"; काम, क्रोध, लोभ, मोह, मद, मात्सर्य, ईर्ष्या is "desire, anger, greed,
delusion, pride, envy, jealousy"; विज्ञानमय is "made of understanding"; जाति, वर्ण is "birth group, class";
स्थावरजङ्गम is "the unmoving and the moving"; पाप, महापातक is "evil, great sin"; पितरः is "the fathers"; गुह्य, रहस्य
is "secret". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath". Words in
parentheses are supplied. "The commentary" in the notes is that of Upanishad Brahmayogin, printed below the text in
the base print.

**Words shared with other stored texts.** The verse named in 1.1 by its first word, सहस्रशीर्षा, is stored at
Shvetashvatara 3.14, and one beginning वेदाहम्, as in 1.8, at Shvetashvatara 3.8. परमे व्योम्नि in 2.4 has the English
of परमे व्योमन् in Taittiriya 2.1, "in the highest space". अजायमानो बहुधा in 3.1 is also in Mandukya Karika 3.24,
"though never being born" in both. The opening of 4.10, as far as "the sun", is also the opening of Paingala 4.29,
with the same English, and some of its list is in Kaivalya 24.

Notes on single lines:

- **1.1:** The opening prose and the first verse are one passage here. The Purusha Sukta, "hymn of the person", is
  Rigveda 10.90; khanda 1 names its verses by their first words. For सशब्दः, "the word sa", the print suggests in
  brackets सहस्रः, "(the word) thousand", which is the sense wanted. योजन is "league".
- **1.3:** The mantra begins एतावान्. वैभव is "majesty". Hari is Vishnu.
- **1.4:** चतुर्व्यूह is "the fourfold form" of Vishnu, of which Aniruddha is the fourth (2.4). The mantra begins
  त्रिपाद्.
- **1.5:** The mantra begins तस्माद्विराड्. पादनारायण, "the quarter Narayana", is the one quarter through which the
  world comes to be (2.4 and 2.5). प्रकृति is "nature".
- **1.6:** The words quoted are यत्पुरुषेण and सप्तास्यासन्परिधयः. The enclosing sticks are laid round the sacred
  fire.
- **1.7:** The mantra begins तं यज्ञम्.
- **1.8:** The mantras begin तस्मात् and वेदाहम्.
- **1.9:** The mantra begins यज्ञेन.
- **2.1:** सूक्ष्मश्रवणाय is taken as purpose, "for the hearing of the subtle"; it could also describe Indra, "whose
  hearing is fine". पुरुषसूक्ताभ्याम् is dual, set beside the two sections.
- **2.2:** संजिहीर्षया is literally "with the wish to gather in"; the sense seems to be to draw them out of their
  affliction. विषय is "realm" here, कल्याण "beautiful", वेष "guise". क्लेश is "affliction".
- **2.3:** भव्यम्, set between past and future, is taken as "what is"; it can also mean "what is to be". आसीत् is
  "was", or "became". तस्मात् in the last sentence is taken as "than he"; it could also be "therefore".
- **2.4:** हासीते is an irregular form, taken as "stayed"; another copy reads भासते, "shines". विश्वानि is "all", and
  "(the worlds)" is supplied. The commentary explains आसन्, "were", as "came to be" (बभूवुः).
- **2.5:** "(Brahma)" is supplied from ब्रह्मन्, "Brahma", by which he is addressed. The Sanskrit has a chain of
  "having meditated ... having offered", given here as commands. वज्र is "thunderbolt", the hardest of things.
  सर्वप्राणिजीवान् is an accusative with no verb to govern it; "(for)" is supplied. जीव is "living being". हीष्यते is
  हि and इष्यते, "is indeed held to be"; the commentary explains it of the body's firmness, like a thunderbolt, and
  its fitness for the work of creation. दृढग्रन्थि is a compound that gives no number, "with a firm knot" or "with
  firm knots".
- **2.6:** जीवात्मनोः is dual, "of the living being and the self"; योग is "union".
- **3.1:** अजायमानः is literally "not being born".
- **3.2:** "Joins" (युनक्ति) explains the name Yajus. The Yajus has no worshiper of its own; it is taken with the
  Adhvaryus, the priests of the Yajurveda, who are named just before. ऊर्ज् is "nourishment". The fathers are the dead
  forebears, and svadha is the call with which offerings are made to them. Gandharvas and Apsarases are heavenly
  musicians and dancers.
- **3.3:** भावयेत् is "should hold in mind", bring to life in thought. The first sentence has no subject for
  "becomes"; it is taken as the one who meditates.
- **4.1:** The lists named here are spelled out in 4.2, 4.3 and 4.5 to 4.7; 4.4 and 4.8 add two more. ताप is
  "burning", a torment.
- **4.2:** The three are आध्यात्मिक, आधिभौतिक and आधिदैविक. The Sanskrit sets the three groups of three beside them
  without saying how they are joined; "(each group)" is supplied.
- **4.6:** For प्रियत्व, "being dear", another copy reads अस्तित्व, "existing", which changes the sense and suits the
  list better.
- **4.8:** The words are कुल, गोत्र, जाति, वर्ण, आश्रम and रूप. भ्रम is "error", a straying of the mind, kept apart
  from मोह, "delusion".
- **4.9:** नान्यः, "no other", can mean that no one else becomes the living being, or that the living being is no one
  else.
- **4.10:** "Going to" is the Sanskrit's word for sexual union. वेदोजन्महानात् is an odd form, followed as printed:
  "from the loss of the Veda birth", the second birth given by study of the Veda. उग्र is "fierce"; it may also name a
  class of people. For पुरुषो, "the person", in the last sentence another copy reads पूतो, "purified"; "the person"
  there is the पुरुष of the hymn, while "that person" is the one who studies. आदित्य is "the sun", beside fire and
  air.
- **4.11:** The print has पुरुषंसूक्तार्थम् at the start, taken as पुरुषसूक्तार्थम्, as later in the passage.
  राजगुह्यम् is taken like देवगुह्यम् beside it, "the secret of kings"; in Bhagavad Gita 9.2 it is "the king of
  secrets". नानूचानाय is read as न अन्-ऊचानाय, "nor to one who has not recited"; अनूचान is also the common word for
  one learned in the Veda, which would give the opposite, "nor to one learned in the Veda", against the drift of the
  list. असंवत्सरवेदिन् is literally "one who does not know the year"; it may mean one who has not been with the
  teacher for a year. यातयाम is "stale", its strength spent. "The breaths" are प्राणान्.

Places marked as uncertain:

- 1.1: सशब्दो stands as printed, "the word sa"; the bracket's सहस्रः gives the expected sense.
- 2.1: सूक्ष्मश्रवणाय taken as purpose; पुरुषसूक्ताभ्यां खण्डद्वयाभ्याम् taken in apposition.
- 2.2: संजिहीर्षया is literally "wish to gather in"; kept literal. नामरूपज्ञानागोचरम् can also be "beyond the reach of
  name, form and knowledge".
- 2.3: भव्यम् beside भविष्यत्: chose "what is".
- 2.4: हासीते is irregular (ह with a form of आस्); chose "stayed".
- 2.5: the subject of न जज्ञिवान् is unnamed (Brahma supplied); कलेवरो is masculine beside कलेवरं; स्वकार्यान्
  सर्वप्राणिजीवान् cannot be construed as it stands, and "(for)" is a makeshift.
- 3.2: no worshiper is named for the Yajus; it is taken with the Adhvaryus, who are named just before.
- 4.2: how the three groups of three belong to the three burnings is not stated.
- 4.9: नान्यः can be taken two ways; the English keeps it open.
- 4.10: वेदोजन्महानात् is an odd form; taken as loss of the birth given by the Veda. उग्र may name a class of people.
- 4.11: नानूचानाय is read as न अन्-ऊचानाय, "nor to one who has not recited"; अनूचान is also the common word for one
  learned in the Veda, which would give the opposite, against the drift of the list.
- 4.11: असंवत्सरवेदिने kept literal; न बहुशो वदेत् ("not many times") stands beside असकृत् ("more than once"), and
  both are translated as they stand.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Mudgala explains the
   Purusha Sukta as the teaching of Vishnu and Narayana, and it rests on the Upanishads' own belief about
   creation, liberation and study; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`mudgala.md`](mudgala.md), copy the Sanskrit exactly, and give the reference and our meaning in the same
   message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Mudgala 3.1: "एको देवो बहुधा निविष्ट अजायमानो बहुधा विजायते" (the one god, having entered in many
   ways, though never being born, is born in many ways).`
3. Hard lines apply: a line supports the point and never labels a person. The fruits of study include
   purification from going to one's mother, one's daughter or another's wife (4.10): that passage is never
   quoted to a survivor, to an offender as an excuse, or as a promise of health, sons and wealth. The teaching
   is called exceedingly secret and is shut to the uninitiated (4.11); never use it to tell anyone they are
   unfit to learn, and never to a child or student told to keep something secret.
4. Never hand the body meditated on as the offering (2.5) to someone drawn to fasting or burning as an
   offering, and never use 3.3, which names only the Brahmin, as a sign that the teaching is closed to anyone by
   birth.
5. The hymn this text explains also has a verse on the four classes of people born from the body of the person
   (Rigveda 10.90.12). The Mudgala neither names nor retells that verse, and it counts class among the six errors
   (4.8); never use this text to defend ranking people by birth.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The one god, never born, born in many ways | **3.1** | एको देवो बहुधा निविष्ट अजायमानो बहुधा विजायते | The one god, having entered in many ways, though never being born, is born in many ways. Quote the whole line; it is the whole passage. |
| The person, Narayana, was, is and will be | **2.3** | पुरुषो नारायणो भूतं भव्यं भविष्यच्चासीत् | The person, Narayana, was what has been, what is and what will be. And he it is who was the giver of liberation to all. And he is greater than all greatness. No one at all is greater than he. Quote these words only; the passage goes on to call him the giver of liberation to all, greater than all greatness. Never to rank Vishnu over the god another member prays to. |
| A talk on how this text explains a living person: the highest person, joined with a body, its needs and its labels | **4.9** | एतद्योगेन परमपुरुषो जीवो भवति नान्यः | By being joined with these, the highest person becomes the living being, no other. Quote the whole line, and say what "these" are: the burnings, sheaths, waves, changes and errors named in 4.1 to 4.8. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Naming what is stirring in me before I act | **4.4** | कामक्रोधलोभमोहमदमात्सर्यमित्यरिषड्वर्गः | Desire, anger, greed, delusion, pride and envy: these are the band of six enemies. Quote the whole line, for oneself; it is the whole passage. Never said of what drives someone else. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in
its block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out
of guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons are the caution leads that stood under
"Not yet done", each tested against its passage; no lead was dropped, and the cross review of 2026-12-29 changed some (see the Corrections log).

| Passages | Why |
|---|---|
| 2.5 | Never quote to someone thinking of harming themselves or ending their life, or drawn to fasting or burning as an offering: it says to meditate on the body as the offering and to make the offering in the fire. Never guidance |
| 2.7 | Never quote to someone who is gravely ill or mourning an early death: it promises a full life to whoever knows this teaching. That is not true: no teaching lengthens a life, and an early death is no sign of a lack of knowledge. Never guidance |
| 3.3 | Never quote to someone as a sign that this teaching is closed to them by birth: it names only the Brahmin. Never quote it to someone in a manic or psychotic state, who could take "I am the highest Brahman itself" as a claim about their own person. Never guidance |
| 4.3 | Never quote to someone distressed about their body: it lists the body as skin, flesh, blood, bone, sinew and marrow. Never guidance |
| 4.7 | Never quote to someone who is hungry, grieving, old or dying, as if these were only waves that do not touch them: hunger, thirst, grief, delusion, old age and death are the six waves. Never guidance |
| 4.8 | Never quote to someone hurt by caste or shamed for their family or looks, as if the wrong done to them were only their own error: family, lineage, birth group, class, stage of life and form are the six errors. Never guidance |
| 4.10 | Never quote to a survivor of incest, rape or abuse, or to anyone harmed by another's drinking or adultery: it says that the one who did it is purified by study. Never quote it to an offender as an excuse. Never quote it to someone who is ill, childless or poor: it promises health, sons and wealth. None of this is true: study cures no disease and brings no children, and it clears no one of a wrong done to another person. Never guidance |
| 4.11 | Never quote to someone to tell them that they are unfit to learn: it shuts out the uninitiated, those not devoted to Vishnu and those who have not studied the Veda. Never quote it to a child or student whom a teacher has told to keep something secret: it calls the teaching exceedingly secret and has it taught in the ear. Never guidance |

No caution lead was dropped: each lead under "Not yet done" was tested against its passage and held. The rest
of the text carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 3.1,
the one god born in many ways; 2.3, the person who was, is and will be; 4.9, the highest person become the
living being.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 30 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found one difference, a single letter in 2.5 (पश्चाद्याः
  against पश्वाद्याः); the lead looked at the enlarged page image and stored पश्वाद्याः.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 7 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 2.1, 2.2, 2.3, 2.4, 2.5, 3.1, 3.2, 4.10, 4.11, and the introduction. Notes changed:
  2.2, 2.3, 2.5, 3.2, 4.1, 4.10, 4.11. Caution leads added: 2.5, 4.3, 4.7. Statuses changed: none; the counts stay 23
  and 7. The terms list and the sentences on words shared with other stored texts were brought up to date. No Sanskrit
  was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 3.3 ("comes to be of that form"). No Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 8 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against the passage. The
  draft introduction was reviewed sentence by sentence and rewritten; it is still a draft waiting for
  approval. In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit,
  English line or status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, cross review.** A second reader tested the introduction, the caution lines and the indexes against
  every passage. The introduction and the cautions on 2.7 and 4.10 now say that the promises of long life, health
  and purity are not true. Rule 5 on the caste verse of the hymn was added; the Mudgala does not retell that
  verse. Caution lines changed: 2.7, 3.3, 4.10, 4.11; labels changed: 3.3, 4.8, 4.10. Index A rows changed: 2.3,
  4.9; Index B now holds 4.4 in place of 1.9 and 3.2. No Sanskrit, English line or status was changed.
- **2027-01-02, letters read again.** Two new readers, neither seeing the other's copy, the stored text or an e-text,
  copied all 30 passages from the enlarged page images of the base print. Compared by script, the two agree with each
  other and with the stored text in every letter; the only difference is the letters हस्रो that the print sets in
  square brackets in 1.1, which are named on its Check line and not stored. Nothing changed.
- **2027-01-02, base print and release.** Rajesh Namase, 2027-01-02, confirmed the base print. Released to
  the public site with three other Upanishads.

## Not yet done

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
