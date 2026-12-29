# Aitareya Upanishad: the whole text

The *Aitareya Upanishad* of the Rigveda: three adhyayas, five khandas, 33 passages, all stored, one file per adhyaya:

| Adhyaya | File | Khandas | Passages |
|---|---|---|---|
| 1 | [`aitareya-1.md`](aitareya-1.md) | 1.1, 1.2, 1.3 | 23 (4, 5 and 14) |
| 2 | [`aitareya-2.md`](aitareya-2.md) | 2.1 | 6 |
| 3 | [`aitareya-3.md`](aitareya-3.md) | 3.1 | 4 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-22, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1910 Vani Vilas print of Shankara's
text, the print already chosen for the Katha, Mundaka, Prashna and Mandukya (Rajesh Namase, 2026-12-03);
confirmed for the Aitareya too (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 5 (a fresh-context review of every
English line, the statuses and this file) was done 2026-12-23 and its findings applied (see the corrections log).
Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below.
The introduction below is approved after cross review (see the
Corrections log). The text is registered in `docs/texts.json` and released to the public site on 2026-12-29.

**Name.** The print heads its first page of text ॥ ऐतरेयोपनिषत् ॥ (leaf n264, the page before printed p. 240, read by
both readers), so the registry's Devanagari title is ऐतरेयोपनिषत्.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> In the beginning this was the self alone, one only, and it thought: let me create worlds (1.1.1). It created
> the worlds (1.1.2), drew a person up from the waters and gave it shape (1.1.3), and the person's mouth,
> nostrils, eyes, ears, skin, heart, navel and generative organ broke open one after another, each giving rise
> to a power and to a deity (1.1.4). The deities ask for a dwelling, turn down a cow and a horse, and call the
> human form a thing well made (1.2.1 to 1.2.3). Food is made for them and flees, and speech, breath, sight,
> hearing, touch, mind and the generative organ each fail to seize it, until the down-breath takes it in (1.3.1
> to 1.3.10). Then the self asks how this could be without it, and who it is (1.3.11), enters by the cleft at the
> crown of the head (1.3.12), and sees this very person as Brahman, spread through everything (1.3.13).
>
> The second adhyaya, or chapter, follows one life through what it calls three births: conception, the birth and
> raising of the child, and the birth that follows the father's death (2.1.1 to 2.1.4). In it Vamadeva says that
> while still in the womb he came to know all the births of the gods (2.1.5). The third asks who this self is
> that we meditate on (3.1.1), names awareness, memory, resolve, desire and will among the names of knowing
> (3.1.2), and answers: knowing is Brahman (3.1.3).
>
> The book rests on its own belief about rebirth (2.1.4) and about a heavenly world and deathlessness won on leaving
> this one (2.1.6, 3.1.4), and it speaks of conception and birth with the father at the center (2.1.1 to 2.1.4).
> Those passages are translated as the text states them, and none of them is counsel about a pregnancy, a child or a
> death.

## Numbering

Adhyaya, khanda and passage (`Aitareya 3.1.3`). The base print counts its khandas straight through the book, one to
five (प्रथमः to पञ्चमः खण्डः), and restarts the passage numbers in each: khandas 1 to 3 are adhyaya 1, the fourth khanda
is the whole of adhyaya 2 and the fifth the whole of adhyaya 3. Stored here in the usual count, the khanda numbered
within its adhyaya: 1.1 (4 passages), 1.2 (5), 1.3 (14), 2.1 (6) and 3.1 (4), 33 in all, the count of the witness too.
The Upanishad is adhyayas 4 to 6 of the second Aranyaka of the Aitareya Aranyaka, and the witness's colophons count the
adhyayas both ways. The base print sets no number at one passage, 1.3.10; it is numbered by its place, and its Check
line says so.

## Edition and conventions

- **Base:** the passages of the Aitareya in the 1910 Vani Vilas print of Shankara's commentary (below), printed in
  large type among the commentary, printed pp. 249 to 293. Only the Upanishad's text is taken; the commentary is not
  stored.
- **The scan.** Read from archive.org
  `WUlT_upanishad-bhashya-munda-mandukya-aitareya-of-shankaracharya-part-2-the-works-of-`, a clear scan of the volume,
  leaves n274 to n318 (leaf = printed page plus 25). The other scan of this volume, archive.org `wg1060`, has lost many
  anusvara and visarga dots and was not used for this text.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-22), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 33 passages. Both readers, separately, took a small dot over the second
  इति of 1.3.11 as a paper speck; one noted a faint speck in 2.1.5. The Check lines name them.
- **No Sanskrit wording is corrected from the witness.** The stored wording is the print's throughout, including
  तद्यथा in 2.1.1, where the print's own commentary glosses यदा and the witness reads तद्यदा (see Meanings). One mark
  is supplied: the number at 1.3.10, set by its place (see Numbering).
- **Vedic nasal sign:** the print does not use ꣳ in this text, so the library's rule of writing it ं has nothing to
  act on here.
- **Spelling, sandhi and word division follow the print**, including its candrabindu in इमाँल्लोकान् (1.1.2), its
  anusvara in संतत्या and संतता (2.1.3), its single ङ in पराङत्यजिघांसत् (1.3.3), the space in सु कृतं (1.2.3, first
  line) and the prolonged vowel figure in अदर्शमिती३ (1.3.13). The print writes the avagraha for an अ elided after ओ or ए
  (सोऽद्भ्य, जन्मनोऽग्रेऽधि); the witness also writes it for a merged अ or आ (भूत्वाऽक्षिणी, यथाऽऽयतनं). Such differences are not all
  listed; a Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them, also at 1.3.10 where the
  print's number is missing; the print's dandas inside a passage are kept.
- **Not stored:** Shankara's commentary, the colophons of each khanda and adhyaya, and the peace chant वाङ्मे मनसि
  प्रतिष्ठिता, which the print sets in large type on a leaf of its own before the text (leaf n260) and again after it
  (leaf n320). Both readers transcribed the chant; the two reads match.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vol. 5 (Mundaka, Mandukya and Aitareya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910 (edition `vani-vilas-sankara-works-5-1910`), the Aitareya passages on printed pp. 249 to 293, read from the page images of archive.org `WUlT_upanishad-bhashya-munda-mandukya-aitareya-of-shankaracharya-part-2-the-works-of-` (leaves n274 to n318) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadi Ashtottara Shata Upanishad*, ed. Panshikar, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, the Aitareya on printed pp. 28 to 31 (passages on pp. 28 to 30, the closing lines and chant on p. 31; leaves n40 to n43, leaf = printed page plus 12), page images read once on 2026-12-22. The title page is leaf n0 (third edition, Pandurang Jawaji, Nirnaya Sagar Press, Bombay, Shaka 1847, 1925; seen on the page 2026-12-23) | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 25 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 8 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

By adhyaya, print-checked and witness-checked: 1, 17 and 6; 2, 5 and 1; 3, 3 and 1. A difference of spelling, sandhi,
avagraha, word division or danda in the witness does not lower a status; a likely misprint in the witness is counted as
a difference in words, the stricter reading of the rule, as in the Prashna.

**Recorded readings of the witness, the base kept:** 1.1.4 अक्षीभ्यां for अक्षिभ्यां and औषधिवनस्पतयो for
ओषधिवनस्पतयो (ओषधि in its own 1.2.4, so a likely misprint); 1.2.1 अशनापिपासाभ्याम् for अशनायापिपासाभ्याम् and
अन्वार्जत् for अन्ववार्जत्; 1.2.5 अशनापिपासे for अशनायापिपासे, twice; 1.3.3 तदेतत्सृष्टं for तदेनदभिसृष्टं; 1.3.10
अन्नमायुर्वा for अन्नायुर्वा; 1.3.13 अदर्शमिति for अदर्शमिती३; 2.1.1 तद्यदा for तद्यथा; 3.1.4 इत्योम् added at the end.
The witness's two peace chants differ from the base's and from each other in sandhi and dandas.

Only one witness has been read. A second witness of Shankara's text (the Anandashrama print) would show which of
these eight are readings of another recension and which are slips of the 1925 print.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation,
as the Prashna's were; that comparison is listed under Not yet done.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman",
and in 3.1.3 the sandhi of ब्रह्मैष leaves open ब्रह्म or ब्रह्मा: we read ब्रह्मा, "Brahma", beside Indra and Prajapati, where
Shankara reads the lower Brahman (ब्रह्म अपरम्), whom he calls Hiranyagarbha; प्राण is "breath" and अपान "down-breath"; पुरुष is
"person", but "man" in 2.1.1, where the text sets him against the woman, and "people" for the plural in 3.1.3; गर्भ is
"germ" in 2.1.1, where it is the seed, "the unborn child" in 2.1.3 and "womb" in 2.1.5, where it is the place;
"dwelling" is आयतन in khanda 1.2 and आवसथ in 1.3.12; देवता is "deity" and देव "god"; अमृत is
"deathless"; प्रज्ञान and प्रज्ञा are both "knowing", as in the Mandukya. Words in parentheses are supplied.

Notes on single lines:

- **1.1.2:** अम्भस्, मरीची, मर and आपः are the names of four worlds; the line gives each a plain word (the flood, the
  rays, the mortal, the waters) and the passage itself says which region each one is.
- **1.1.3 and 1.1.4:** the "person" drawn from the waters is, in Shankara's reading, the first embodied being, from
  whose opened organs the powers and their deities arise. अमूर्छयत् is "gave it shape".
- **1.2.1:** तम् is taken as that person, made subject to hunger and thirst; the Sanskrit has only "that".
- **1.2.5:** "(a dwelling)" is supplied from 1.2.1, as Shankara supplies it; अस्याम् is the deity, so hunger and thirst
  share with the deity to whom the offering is made.
- **1.3.3 to 1.3.10:** the Sanskrit has no noun for the one who tries to seize the food; "(the person)" is supplied
  from 1.1.3. In 1.3.3 to 1.3.9 "(everyone) would be satisfied" supplies Shankara's general subject (सर्वोऽपि लोकः);
  the Sanskrit names no new subject. In 1.3.4 प्राण is "breath", as elsewhere; Shankara counts it there among the
  organs (करण) without naming it further. In 1.3.10 आवयत् is "took it in", and वायु is "air", the down-breath being
  the air that takes food in. अन्नायुः is "what lives by food", as Shankara explains it (अन्नजीवनः); the word could
  also be "what gives life by food".
- **1.3.11:** कतरेण asks "by which of two"; Shankara names the two ways as the tip of the foot and the crown.
- **1.3.12:** सीमन् is the parting of the hair, which Shankara takes as the crown of the head; विदृति is "the cleft"
  and नान्दन "the place of delight". तस्य cannot be the door, which is feminine; it is taken as the self that entered,
  as Shankara takes it. The three dwellings and three dreams are explained only in the commentary and are left as
  the text has them.
- **1.3.13:** किमिहान्यं वावदिषत् is hard; the line reads it as the born self finding nothing to name as other than
  itself. ततमम् is "spread through everything". अभिव्यैख्यत् is "looked over"; Shankara takes it as naming the beings
  apart. The drawn-out vowel of इती३ marks, in Shankara, a pause of wonder and thought ("I have seen this, ah!");
  English has no sign for it.
- **1.3.14:** the passage itself gives इदन्द्र as the true name and इन्द्र as the hidden way of saying it; "(the one who saw this)" is
  supplied from इदमदर्शम् in 1.3.13.
- **2.1.1:** the print has तद्यथा ("as that"), the witness तद्यदा ("when that"), and the print's own commentary
  glosses the clause with यदा. Our line says "when", following the commentary; the stored Sanskrit stays the print's.
- **2.1.3 and 2.1.4:** "(the father)" and "(the son)" are supplied from the commentary; the Sanskrit has only "he"
  and "this self of his". जन्मनोऽग्रेऽधि is read as "from the birth onward", as Shankara reads it (the time before
  birth he gives to the woman); the words could also be taken as "before the birth and after it". In 2.1.4 एव is
  kept: the new birth comes in the very act of leaving.
- **2.1.5:** the verse is Rigveda 4.27.1, quoted by the Upanishad as Vamadeva's. "(then, like)" is from the
  commentary; the verse has only "a hawk". अधः, "below", is taken with "guarded", as Shankara takes it (they kept him
  down, from getting out of the noose of rebirth); it could also go with the hawk, "down".
- **3.1.1:** कतरः asks "which of the two", as कतरेण does in 1.3.11: in Shankara the two are what one perceives by and
  the one who perceives, and the second is the self. "Or" stands in the Sanskrit each time (वा).
- **3.1.2:** Shankara takes the heart and mind here as the one inner instrument, and the self as the one who knows by
  it. The sixteen names of knowing are given one English word each; several are close in sense and the choice between
  neighbors (thought, reflection; resolve, purpose) is ours.
- **3.1.3:** एतानि closes the list of the five elements and इमानि च opens the next group, as Shankara divides it;
  क्षुद्रमिश्राणीव is "mixed with the small, as it were"; the egg-born and the rest are the kinds of seed; प्रज्ञानेत्रम् is
  "led by knowing". The print sets a danda after क्षुद्रमिश्राणीव, and the commentary glosses the small mixed creatures
  and the seeds one after the other, so the English keeps them as two groups. उद्भिज्ज is what is born by sprouting,
  breaking up out of the ground.
- **2.1.3:** सा भावयित्री भावयितव्या भवति is "She nourishes, and is herself to be nourished"; an earlier wording of this
  sentence stood word for word in Roer's 1853 translation and was replaced (see the Corrections log).

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Aitareya is a teaching on
   the self and Brahman, and it rests on the Upanishads' own belief about creation, rebirth and a heavenly world
   won after death; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the adhyaya file, copy the
   Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Aitareya 3.1.3: "प्रज्ञानं ब्रह्म" (knowing is Brahman).`
3. Hard lines apply: a line supports the point and never labels a person. The second adhyaya speaks of
   conception and pregnancy in the terms of its time, with the father at the center (2.1.1 to 2.1.3); none of it
   is counsel about a pregnancy, a child or a death, and those passages are in the do-not-use list below.
4. Never hand a passage on birth, death or a heavenly world (2.1.1 to 2.1.6, 3.1.4) to someone who is grieving,
   ill or in crisis as if their pain did not matter, and never use "knowing is Brahman" (3.1.3) to rank one
   person's knowing over another's.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Opening a talk on where the world comes from, in a group that shares the tradition | **1.1.1** | आत्मा वा इदमेक एवाग्र आसीत् । नान्यत्किंचन मिषत् । स ईक्षत लोकान्नु सृजा इति | In the beginning this was the self alone, one only; nothing else at all blinked. It thought: Let me create worlds. The whole passage. It is the text's own account of the beginning, never a claim to press on a mixed group |
| A talk on the self that looks at all beings and finds nothing to call another | **1.3.13** | स एतमेव पुरुषं ब्रह्म ततममपश्यदिदमदर्शमिती३ | Once born, it looked over the beings: What here would one speak of as another? It saw this very person as Brahman, spread through everything, and said: I have seen this. Quote the second sentence; the first asks what here would be spoken of as another |
| The question behind the senses: who is it that sees and hears | **3.1.1** | कोऽयमात्मेति वयमुपास्महे | Who is this self that we meditate on? Which of the two is the self: that by which one sees, or that by which one hears, or that by which one smells scents, or that by which one utters speech, or that by which one tells the sweet from what is not sweet? Quote the question only; the rest lists seeing, hearing, smelling, speech and taste |
| Someone sets the heart against the mind | **3.1.2** | यदेतद्धृदयं मनश्चैतत् | What is this heart is also this mind. Awareness, command, understanding, knowing, intelligence, insight, steadiness, thought, reflection, drive, memory, resolve, purpose, life, desire and will: every one of these is a name of knowing. Quote the first sentence; the list that follows names the rest |
| Knowing itself named as Brahman | **3.1.3** | प्रज्ञानं ब्रह्म | This is Brahma, this is Indra, this is Prajapati, this is all these gods, and these five great elements: earth, air, space, water and the lights; and these mixed with the small, as it were; and seeds of one kind and another: those born from an egg, from a womb, from sweat and by sprouting; horses, cows, people, elephants; whatever breathes here, whether it walks or flies, and whatever stands still. All this is led by knowing and rests on knowing. The world is led by knowing; knowing is its support. Knowing is Brahman. Quote the last words only; the passage before them gathers gods, elements and every kind of being under knowing |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Eating and breathing, taken together, in my own day | **1.3.10** | सैषोऽन्नस्य ग्रहो यद्वायुरन्नायुर्वा एष यद्वायुः | (The person) tried to seize it with the down-breath, and took it in. This air is what seizes food; this air is what lives by food. Quote the last sentence, from "This air is what seizes food", for oneself; the passage before it is the food that flees the senses (1.3.3 to 1.3.9), which stays out of groups |
| Everything seems to run by itself, and I ask what I am in it | **1.3.11** | कोऽहमिति | It thought: How could this be without me? It thought: Through which of the two shall I enter? It thought: If speaking is done by speech, breathing by breath, seeing by sight, hearing by hearing, touching by the skin, thinking by the mind, taking in by the down-breath and emitting by the generative organ, then who am I? Quote "who am I" only, for oneself; the words before it list the acts, emitting among them, and the whole passage carries a caution line and stays out of groups |
| What I am looking for does not show itself plainly | **1.3.14** | परोक्षप्रिया इव हि देवाः | So its name is Idandra (the one who saw this); Idandra indeed is its name. Though it is Idandra, they call it Indra, in a hidden way; for the gods seem to love what is hidden, the gods seem to love what is hidden. Quote these words only; they are said of the gods and a hidden name, not a reason to keep things from people |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here.

| Passages | Why |
|---|---|
| 1.1.4, 1.2.4 | The body made part by part, death from the down-breath, and the generative organ, seed and waters named: never an explanation of someone's breathing trouble or approaching death, and never counsel about the body. Never guidance |
| 1.2.1, 1.2.5 | Hunger and thirst laid on the person, and made sharers in every offering: never a reason to withhold food or water, or to treat hunger and thirst as deserved. Never guidance |
| 1.2.3 | The human form called a thing well made: never to someone living with illness, disability or distress about the body. Never guidance |
| 1.3.3 to 1.3.9 | Food flees, and speech, breath, sight, hearing, touch, mind and the generative organ each fail to seize it, or everyone would be satisfied merely by speaking, breathing, seeing, hearing, touching, thinking or emitting: never to someone hungry or with an eating disorder, as if any of these could take the place of eating. Never guidance |
| 1.3.11 | The list of acts ends with emitting by the generative organ before "then who am I": in Index B for the last words, as private counsel only |
| 1.3.12 | The self splits the parting at the crown of the head and enters by a door called the cleft, the place of delight: never an instruction to injure the head or body, or a promise that injury brings delight. Never guidance |
| 2.1.1 to 2.1.4 | Conception, pregnancy, birth and a father's death in the terms of their time, the father at the center: never counsel about any of these. 2.1.2, "it does not harm her", is never an assurance to anyone pregnant or grieving a death in childbirth. 2.1.3 and 2.1.4, the father continuing in the child and the son taking his place, are never a reason to have children or a son, and never a word for someone childless or who has lost a child. Never guidance |
| 2.1.5 | Knowing and speaking while still in the womb: never after a miscarriage, a stillbirth or an abortion, nor in an argument about one. Never guidance |
| 2.1.6, 3.1.4 | Rising to a heavenly world, all desires won and deathlessness: never a word for someone bereaved, ill or in crisis, as a promise about what follows death. Never guidance |

Two caution leads were tested against the verse and dropped, with the reason: 1.2.2, where the deities say a
cow and then a horse are not enough for them, makes no claim about the human body, so the lead grouped with
1.2.3 does not hold for it alone; and 1.3.10, where the down-breath takes the food in and this air is said to
live by food, does not say anyone is satisfied without eating, so the lead grouped with 1.3.3 to 1.3.9 does not
hold for it. 1.2.2 is in no index; 1.3.10 stands in Index B for its last words, as personal counsel. The rest of the text (1.1.1 to 1.1.3, 1.2.2, 1.3.1, 1.3.2, 1.3.10,
1.3.13, 1.3.14, 3.1.1 to 3.1.3) carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 3.1.3,
knowing is Brahman, for a talk on knowing itself; 1.3.13, this very person seen as Brahman, for finding
nothing here to call another; 3.1.1, who is this self that we meditate on, for the question behind the senses.

**Guide lines.** One passage carries a `Guide: yes` line: 3.1.1 (chosen by Rajesh Namase, 2026-12-29), each linked
from `MAP.md` under the situations it answers.

## Corrections log

- **2026-12-22, ingest.** Two readers transcribed the 33 passages and both peace chants from the page images, each
  without seeing the other's work. Reader A headed adhyaya 2 as the print's fourth khanda and adhyaya 3 as its fifth;
  reader B used the usual count. With the headings aligned, the script comparison found no difference in any passage.
  The only difference between the reads is that one included the ॐ that stands alone above each peace chant.
- **2026-12-22, witness.** One reader transcribed the 1925 Nirnaya Sagar print's Aitareya (printed pp. 28 to 31). The
  script comparison with the base found a difference in 27 of 35 blocks; sorted by hand, eight passages differ in
  words (listed under Verification) and the rest in avagraha, anusvara against class nasal, sandhi and dandas.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the
  `reading` layer.
- **2026-12-23, stage 5.** A fresh reviewer read every passage against the Sanskrit and Shankara's commentary in the
  base print (20 findings, none on a status word). Nine English lines revised: 1.1.3 (एव kept), 1.2.5 (the share is
  with the deity; भागिन्यौ one word), 1.3.11 (which of two), 1.3.12 (the dwellings are the self's), 2.1.3 (from the
  birth onward), 2.1.4 (in the very act of leaving), 2.1.5 (guarded; the hawk simile marked as supplied), 3.1.2
  (heart and mind), 3.1.3 (the groups divided as the text divides them). The note that Shankara takes प्राण in
  1.3.4 as smell was wrong and is removed; the introduction now carries the eighth opening (1.1.4) and the end of
  the food story (1.3.10); more caution leads are listed under Not yet done.
- **2026-12-23, outside review.** A second reviewer, outside the team that wrote the lines, read all 33 passages and the README against the same contract, opening Max
  Müller's 1879 and Roer's 1853 translations for a wording comparison only. Applied: in 1.3.3 to 1.3.9 the general
  subject taken from the commentary now stands in parentheses, "(everyone)"; 2.1.3's first sentence reworded, because
  it matched Roer word for word; 3.1.3 "by sprouting" for "from a sprout"; the conventions now say that one number
  is supplied (1.3.10); three caution leads added. Not applied, with the reason: 3.1.2 stays, since the Sanskrit's
  own यद् ... एतत् says that the heart is also the mind and nothing there is supplied; 3.1.3 keeps its two groups,
  as the print's danda and the commentary divide them; 1.1.4 and 1.3.13 stay `witness-checked`, because the witness
  prints a different vowel in a word (अक्षिभ्यां, ओषधि; इति for इती३), and the library counts a different letter that
  is not sandhi or a spelling convention as a difference in words, a likely misprint included (the stricter reading,
  confirmed by Rajesh Namase on 2026-12-23 for the Prashna).
- **2026-12-29, stage 4.** Added: How to use a line, Index A (5 passages), Index B (3), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 21 passages (1.1.4,
  1.2.1, 1.2.3 to 1.2.5, 1.3.3 to 1.3.9, 1.3.11, 1.3.12, 2.1.1 to 2.1.6, 3.1.4), with their rows in
  `docs/caution-labels.tsv`. Two caution leads were dropped after testing against the verse (1.2.2 and 1.3.10;
  reasons in the do-not-use list). The draft introduction was rewritten so every sentence stands on a named
  passage. No Sanskrit, English line or status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 12 points, 4 were accepted in part and 4 rejected; 4 asked for no change. English changed in 1.3.11
  and in 3.1.1 ("which of the two"). Notes were added at 1.3.10, 1.3.13 and 2.1.5. No Sanskrit letter and no status
  changed.
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **Meanings against a public-domain translation** (Max Müller 1879, Roer 1853), as was done for the Prashna.
- **A second witness** of Shankara's text, to sort the eight recorded readings.
- **Cover:** painted (2026-12-29): the first light over the waters (1.1).
