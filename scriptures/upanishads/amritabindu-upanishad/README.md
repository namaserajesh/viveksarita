# Amritabindu Upanishad: the whole text

The *Amritabindu Upanishad*: 22 verses, all stored in one file, [`amritabindu.md`](amritabindu.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1925 Nirnaya Sagar print; that choice
is ours, made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings)
done 2026-12-23: every passage has our one-line English (see Meanings below). Stage 5 (a fresh-context review of the
text, the statuses and every English line) done 2026-12-23, its fixes applied the same day (see the Corrections log).
Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. The
introduction below is approved after cross review (see the
Corrections log). The text is registered in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** The base print heads the text ब्रह्मबिन्दूपनिषत् ॥ १२ ॥ (the twelfth in its book) and closes it
इत्यथर्ववेदीया ब्रह्मबिन्दूपनिषत्समाप्ता ॥ १२ ॥, while the editor's verse above it names it अमृतबिन्दूपनिषत्; the
Adyar print heads it अमृतबिन्दूपनिषत्. The library uses the name Amritabindu, and the registry's Devanagari title is
अमृतबिन्दूपनिषत्; Brahmabindu is registered as another name for it.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The text begins with the mind, pure or impure (1), and says that the mind alone is the cause of bondage and
> liberation (2). The mind is to be made free of objects and held back in the heart until it goes to the state beyond
> mind, the highest place (3 to 5). Then one attains Brahman, free of all taking sides (6). Yoga is joined with sound,
> and the supreme is brought to mind as soundless (7); whoever knows "I am that Brahman" attains Brahman (8, 9). The
> highest truth has no ceasing and no arising (10). The self is one in waking, dream and deep sleep (11), and is seen
> as one and as many, like the moon in water (12). The living being is like a jar: the jar dissolves, and the space in
> it does not (13). What is broken does not know, and the one who knows, knows always (14). When the darkness breaks,
> oneness is seen (15). From Brahman as word one reaches the supreme Brahman (16, 17), and the book, once studied, is
> given up like straw (18). Knowledge is one, as milk is of one color though the cows are of many (19). Understanding
> is hidden in every being like ghee in milk, and must be churned out with the mind (20, 21). The close speaks of that
> which is the dwelling of all beings and dwells in them, showing kindness to all: "I, Vasudeva, am that" (22).

## Numbering

By verse number (`Amritabindu 12`): the 22 numbers of the base print, which the Adyar print shares. After verses 5,
10, 15 and 22 the base print adds a second running number (१ to ४); it is not stored.

## Edition and conventions

- **Base:** the text as printed in the 1925 Nirnaya Sagar print (below), a plain text with no commentary, printed pp.
  127 and 128. It is chosen as the base because it prints the text plainly and numbers every passage, and its scan is
  the clearer of the two.
- **The scan.** Read from archive.org `Ishadi108Upanishads1925INirnaySagarPress`, leaves n139 and n140 (leaf = printed
  page plus 12). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 22 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks:** the print runs the text on from margin to margin, verse and prose alike. It is stored one
  half-verse to a line, cut at the print's own dandas; the print's line breaks and line-end hyphens are not kept.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the editor's opening verse (अमृतबिन्दूपनिषद्वेद्यं ...), the peace chant, given by its first words
  only (ॐ सह नाववत्विति शान्तिः before the text, सहेति शान्तिः after it), the second running numbers and the colophon.
- **Readings of the base kept where the witness reads otherwise:** the two prints differ in words in 16 of the 22
  verses; in a few the base looks like a slip (वन्द्यो in 10, where the witness has बद्धो; घटोपमः in 13, where it has
  नभोपमः). The stored text is the base print's throughout, and each Check line gives the other reading.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925 (edition `nirnaya-sagar-108-upanishads-1925`), this text on printed pp. 127 and 128, read from the page images of archive.org `Ishadi108Upanishads1925INirnaySagarPress` (leaves n139 and n140) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Yoga Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1920, archive.org `wg1249`, this text on printed pp. 26 to 34 (leaves n65 to n73; leaf = printed page plus 39), page images read once on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 6 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 16 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division or danda in the witness does not lower a status; a likely
misprint in either print is counted as a difference in words, the stricter reading of the rule, as in the Prashna. The
two prints give this text in recensions that differ, so most differences are readings of another recension and not
slips.

**Passages where the witness differs in words, the base kept:** 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 15, 16, 18, 20, 21,
22. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman".
Terms fixed for this text: मुक्ति is "release"; मोक्ष is "liberation"; विषय is "object"; निरुध् is "hold back";
विज्ञान is "understanding"; जीव is "living being"; भूते भूते is "in being after being"; पर; परम is "supreme; highest";
पद is "place"; भाव; अभाव is "state, being; non-being"; निष्कल is "without parts"; निर्विकल्प is "without
distinctions"; अक्षर is "syllable; imperishable"; शब्द; स्वर is "word; sound"; शब्दब्रह्म is "Brahman as word"; माया
is "maya"; ग्रन्थ is "book"; संपद्यते is "attain"; स्मृतम्; इष्यते is "is held; is accepted". Words in parentheses are
supplied.

Notes on single lines:

- **1:** कामसंकल्प is read as "whose resolves are desires"; it can also be "having desire and resolve".
- **2:** विषय is "object", what the senses and the mind reach for. मोक्ष is "liberation" and मुक्ति "release".
  स्मृतम्, "remembered", is "held". The Sanskrit has only the datives "to bondage" and "to release"; the verb is
  supplied.
- **3:** इष्यते is "is accepted", here and in passage 7.
- **4:** उन्मनीभाव is "the state beyond mind". पद is "place".
- **5:** "It" is the mind of passage 4. ग्रन्थविस्तर, "the spreading out of books", means more and more pages.
- **6:** चिन्त्य, "what can be thought", is "within thought", and अचिन्त्य "beyond thought". "(It is)" is supplied and
  points to Brahman, named in the second half. संपद्यते is "one attains", as in passage 8.
- **7:** स्वर is "sound" and शब्द (15 to 17) "word"; the text does not say which sound is meant. भाव is "state" and
  then "being", and भावयेत् "should bring to mind": the Sanskrit plays on one root, which English cannot do in one
  word.
- **8:** निर्विकल्प is "without distinctions": with no this or that made up about it. संपद्यते is "attains"; it can
  also be "becomes". ध्रुवम् is "surely"; it could also describe Brahman, "unchanging".
- **9:** The passage has no main verb; "(Brahman)" and "(one attains it)" are supplied from passage 8. हेतु and
  दृष्टान्त are the reason and the example used in an argument. शिवम् is "Shiva", though the neuter form can also be
  the plain word "kindly, auspicious".
- **10:** निरोध is "ceasing" here, since it stands against उत्पत्ति "arising"; in passages 4 and 5 the same root is
  "held back". The print has वन्द्यो, "one to be revered", and the line follows it.
- **11:** स्थान is "state": the three just named.
- **13:** The print has घटोपमः, "like the jar", and the line follows it: the living being passes away and, as the
  comparison goes, the space does not. जीव is "living being".
- **14:** The broken thing is neuter (तद्भग्नम्) and the knower masculine (सः); they are taken as two. The text names
  neither; the self of passages 11 and 12 is the likely knower. "(the knower)" is supplied.
- **15:** "It" is the living being of passage 13; the Sanskrit has only a masculine ending. शब्दमाया is "the maya of
  words". पुष्कर, "the lotus", is not explained; the heart of passages 4 and 5 is likely.
- **16:** अक्षर is both "syllable" and "imperishable", and the passage plays on the two: first the spoken syllable,
  then what does not fade when the syllable does. "(there is)" is supplied, since यद् ("that which") has no verb of
  its own. क्षीण is "faded"; in passage 5 the same root is "come to its end".
- **17:** शब्दब्रह्म is "Brahman as word", the sacred word itself.
- **18:** ज्ञानविज्ञानतत्त्वतः, "according to the truth of knowledge and understanding", is taken with the studying.
- **19:** लिङ्गिन् is one who bears a mark; the text does not say which, and the outward signs of different orders or
  schools are likely. The subject of पश्यते is not named. पश्यते is a middle form with the active sense, "sees"; the
  passive would be दृश्यते, as in passage 12. The commentary in the Adyar print takes the marks as what varies, and
  knowledge as one through them all.
- **20:** विज्ञान is "understanding", as in passage 18.
- **21:** नेत्र is both "eye" and the cord that turns a churning stick; after the churning of passage 20 it is taken
  as the cord. चरेद्वह्निम् is "should work the fire", the fire that churning brings.
- **22:** सर्वभूताधिवासम् can be the dwelling of all beings or what dwells in all beings; the second half gives the
  other side.

Places the translator marked as uncertain, looked at again in the stage 5 review:

- 6: पक्षपातविनिर्मुक्तम् is taken with ब्रह्म, as Brahman free of taking sides; it could also describe the mind or
  the person who attains Brahman. The subject of the first half is not named.
- 7: अस्वरेण भावेन भावो नाभाव इष्यते is terse; read as "through the soundless state being is accepted, not non-being".
  भावेन could also be "by bringing to mind".
- 9: no main verb; completed from passage 8.
- 10: the print's वन्द्यो ("one to be revered") is translated as it stands, though the sense could expect बद्धो ("one
  bound"). शासनम् is "command"; "teaching" is also possible.
- 13: the print's घटोपमः ("like the jar") is translated as it stands, though the comparison would lead one to expect
  the living being to be like the space.
- 14: तद्भग्नं न च जानाति may be "that broken thing does not know" or "it does not know that as broken"; the first is
  chosen, with सः as a second, knowing one.
- 16: यस्मिन्क्षीणे यदक्षरम् has no verb; read as what remains imperishable when the spoken syllable has faded.
- 19: the subject of पश्यते is not named, and लिङ्गिनः ("those who bear the marks") is left general.
- 21: नेत्र may be "eye" or "cord"; "cord" chosen because of passage 20. चरेद्वह्निमतः परम् is hard as printed: चरेत्
  with वह्निम् is read as "work the fire", and अतः परम् as "then".

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Amritabindu is a teaching on
   the mind, Brahman and release, and it rests on the Upanishads' own belief about bondage, liberation and birth
   again; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`amritabindu.md`](amritabindu.md), copy the Sanskrit exactly, and give the reference and our meaning in the same
   message. Quote only the line the row gives, unless the row says otherwise.
2. Format: `Amritabindu 12: "एकधा बहुधा चैव दृश्यते जलचन्द्रवत्" (it is seen as one and as many, like the moon in
   water).`
3. Hard lines apply: a line supports the point and never labels a person. Two passages speak in the first person of
   the one self (8 and 22, and 21 in the same words); never hand any of them to someone in mania or psychosis or who
   believes they are God, and never use them to deny a loss or excuse a wrong.
4. Never hand a passage on the mind coming to its end, no release, no birth again, or the jar that dissolves (2, 4,
   5, 10, 11, 13 and 14) to someone with an illness of the mind, suicidal, bereaved, dying or in crisis as if their
   pain did not matter. Those passages are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| A talk that has hardened into taking sides | **6** | पक्षपातविनिर्मुक्तं ब्रह्म संपद्यते तदा | (It is) not within thought and not beyond thought; it is beyond thought and within thought too. Then one attains Brahman, free of all taking sides. Quote the second half only; the first half says it is not within thought and not beyond thought, and beyond thought and within thought too. It is Brahman that is called free of taking sides; never use it to call a person partisan. |
| One self seen as many, in a group that shares the tradition | **12** | एक एव हि भूतात्मा भूते भूते व्यवस्थितः । एकधा बहुधा चैव दृश्यते जलचन्द्रवत् | One alone, indeed, is the self of beings, settled in being after being. It is seen as one and as many, like the moon in water. The whole passage. The moon in water is its image for one seen as many; never use it to deny the differences people live with. |
| Study that begins with words, and what lies beyond them | **17** | द्वे विद्ये वेदितव्ये तु शब्दब्रह्म परं च यत् । शब्दब्रह्मणि निष्णातः परं ब्रह्माधिगच्छति | But two knowledges are to be known: Brahman as word, and that which is supreme. One well versed in Brahman as word reaches the supreme Brahman. The whole passage. It names two knowledges to be known; never use it to rank one person's study over another's. |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Noticing desire at work in my own resolves | **1** | अशुद्धं कामसंकल्पं शुद्धं कामविवर्जितम् | Om. The mind is indeed declared to be of two kinds, the pure and the impure. The impure is the one whose resolves are desires; the pure is free of desire. Quote the second half only. Pure and impure are said here of the mind and its resolves, never as labels for a person. |
| Words covering, and a darkness breaking, in my own reading | **15** | भिन्ने तमसि चैकत्वमेकमेवानुपश्यति | As long as it is covered by the maya of words, so long it stays in the lotus. And when the darkness is broken, it sees oneness, the one alone. Quote the second half only; the first half speaks of being covered by the maya of words and staying in the lotus. |
| Keeping up a practice, as churning what is hidden | **20** | सततं मन्थयितव्यं मनसा मन्थानभूतेन | Like ghee hidden in milk, understanding dwells in being after being. It must always be churned with the mind, which is the churning stick. Quote the second half only; the first half is ghee hidden in milk, and understanding dwelling in being after being. The text does not say how long the churning takes, and it never means that a practice clears a wrong done to someone. |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 2 | The mind alone as the cause of bondage and liberation: never to someone with depression, anxiety or any illness of the mind, or trapped or mistreated by others, as if their own mind were to blame. Never guidance |
| 4, 5 | The mind held back in the heart, going beyond mind and coming to its end there: never to someone in mental illness, in crisis, suicidal or in mental distress, where it can be heard as losing, ending or being called to end oneself. Never guidance |
| 10 | "No one to be revered and no command" and "no release", said of the highest truth: never to someone in despair or a hard recovery, and never to set aside parents, teachers, law or duty. Never guidance |
| 11 | "No birth again", said of one beyond waking, dream and deep sleep: never to someone bereaved, dying or suicidal, as a promise about a death. Never guidance |
| 13, 14 | The living being as a jar that dissolves, and what has shapes broken again and again: never to someone newly bereaved, facing death or seriously ill. Never guidance |
| 18 | The book given up like straw after study: never to a student who wants to drop their studies, and never to belittle books or scripture. Never guidance |
| 19 | Those who bear the marks compared to cows of many colors: never about people of another faith or order. Never guidance |
| 8, 21, 22 | "I am that Brahman" and "I, Vasudeva, am that": never to someone in mania or psychosis, or who believes they are God. Never guidance |

No caution lead was dropped: each lead from the translator and the review was tested against its passage and held. The rest of the
text (1, 3, 6, 7, 9, 12, 15, 16, 17, 20) carries no caution.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above: 12, the moon
in water, for one self seen as many; 6, free of all taking sides, for a talk that has hardened; 17, two knowledges,
for study that begins with words.

**Guide lines.** Three passages carry a `Guide: yes` line: 1, 12 and 20 (chosen by Rajesh Namase, 2026-12-29), each linked
from `MAP.md` under the situations it answers.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 22 passages from the page images of the 1925 Nirnaya Sagar
  print, each without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1920 Adyar print was read once from its page images and compared by script: 16 passages
  differ in words (listed under Verification) and the rest only in spelling, sandhi, word division and dandas.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-23, stage 5.** A fresh-context reviewer read the README, the statuses and every English line against the
  stored Sanskrit. English lines changed: 14, 16, 18, 22, and the introduction where it speaks of 13, 14 and 22.
  Statuses changed: none; the counts stay 6 and 16. Check lines corrected: 9 (wording only), 14 (the passage stands on
  printed pp. 127 and 128) and 22 (the place of the missing च now shown). Looked at again on the page images: the base
  for 14 and the witness for 22. Notes added or corrected: 8, 14, 16, and in the terms मोक्ष added and three words
  that do not stand in this text taken out. Caution leads added: 10, 18, 19, 22. No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  witness. English changed in 6 (one attains Brahman). Notes changed at 6 and 19. No Sanskrit letter and no status
  changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (3), the do-not-use list, MAP
  candidates in this README with no MAP row added, and a caution line in the block of 12 passages (2, 4, 5, 8, 10, 11,
  13, 14, 18, 19, 21, 22), with their rows in `docs/caution-labels.tsv`. No caution lead was dropped after testing against
  the passage. The draft introduction was checked sentence by sentence, and every sentence stands on a named passage.
  In `docs/texts.json` the unit is set to `parts`, since the text is held in one file. No Sanskrit, English line or
  status was changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

Stage 5, the fresh-context review, was done on 2026-12-23 (see the Corrections log). Still open:


- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover:** painted (2026-12-29): one moon seen in many waters (12).
