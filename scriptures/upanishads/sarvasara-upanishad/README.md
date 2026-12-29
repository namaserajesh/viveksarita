# Sarvasara Upanishad: the whole text

The *Sarvasara Upanishad*: 21 numbered passages, 15 of prose and 6 verses, all stored in one file, [`sarvasara.md`](sarvasara.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is not yet confirmed. Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 5 (a fresh-context review) done
2026-12-23, its fixes applied the same day (see the Corrections log). Stage 4 (indexes, MAP rows, caution lines) is not
done. The introduction below is a draft. The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text सर्वसारोपनिषत् (the 1925 print adds ॥ ३५ ॥, its number in that book), so the
registry's Devanagari title is सर्वसारोपनिषत्.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> The Sarvasara asks what a set of teaching words mean (1) and explains them. Bondage is the claim that the body and
> other things are the self, and liberation is the ceasing of that claim (2); ignorance brings the claim about and
> knowledge ends it (3). The text describes waking, dream, deep sleep and the fourth (4), then the five sheaths (5). It
> explains the doer and the conditioned living being (6), the five groups and the subtle body, called the knot of the
> heart (7), the knower of the field (8), the witness (9), the unchanging one (10) and the inner ruler (11). The inward
> self is the meaning of You (12) and the highest self the meaning of That (13); beyond both is the supreme Brahman,
> whose nature is being only (14). Maya cannot be defined (15). The closing verses speak as I: not body, senses, mind
> or ego (16), always the witness (17 to 19), Brahman itself (20), for whom birth and death, hunger and thirst, grief
> and delusion, bondage and liberation have no place (21).

## Numbering

By passage number (`Sarvasara 8`): the 21 numbers of the base print (Adyar, 1921). The 1925 Nirnaya Sagar print runs
the prose on without numbers and numbers only the first five of the six closing verses, 1 to 5 (16 to 20 here); the
last verse (21 here) has no number there.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 444 to 453. It is chosen as the base because it numbers every passage, while the 1925
  Nirnaya Sagar print runs the prose on without numbers.
- **The scan.** Read from archive.org `wg1243`, leaves n475 to n484 (leaf = printed page plus 31). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 21 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु—इति शान्तिः), the editor's topic headings
  above the passages, his footnotes of variant readings, and Upanishad Brahmayogin's commentary with its closing line.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 444 to 453, read from the page images of archive.org `wg1243` (leaves n475 to n484) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 215 and 216 (leaves n227 and n228; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 11 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 10 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division or danda in the witness does not lower a status; a likely
misprint in either print is counted as a difference in words, the stricter reading of the rule, as in the Prashna. A
compound in one print and separate inflected words in the other count as a difference in words. Most differences are
small: a compound set as separate words, a single form or letter; 7, 12 and 15 differ more.

**Passages where the witness differs in words, the base kept:** 1, 4, 5, 6, 7, 11, 12, 14, 15, 16. Each reading is on
that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman";
प्राण is "breath". Terms fixed for this text: अविद्या is "ignorance"; अभिमान,
अभिमन्यते is "claim, claims"; जाग्रत्, स्वप्न, सुषुप्त, तुरीय is "waking, dream, deep sleep, the fourth"; विज्ञान is
"understanding"; करण is "instrument"; वासना is "trace"; संकल्प is "notion"; स्थूल, सूक्ष्म is "gross, subtle"; उपाधि,
औपाधिक, उपहित is "limiting condition, resting on limiting conditions, conditioned"; क्षेत्र, क्षेत्रज्ञ is "field, the
knower of the field"; लिङ्गशरीर is "the subtle body"; हृद्ग्रन्थि is "the knot of the heart"; प्रत्यगात्मन् is "the
inward self"; कर्तृ, भोक्तृ is "doer, enjoyer"; सत्य, ज्ञान, अनन्त, आनन्द is "truth, knowledge, the endless, bliss";
सत्, सत्ता is "being"; स्वरूप, स्वभाव is "own nature, nature"; रूप is "form"; अव्यक्त is "the unmanifest"; प्रकृति is
"primal nature"; अहंकार is "ego"; प्राणिन्, भूत is "creature, being"; नित्य is "lasting"; न संशयः is "there is no
doubt"; नाम (opening a definition) is "As for X:"; इत्युपनिषत् is "This is the Upanishad". Words in parentheses are
supplied.

Notes on single lines:

- **1:** कथम्, "how", is given as "how is there", since the answers say what each thing is and when it is so called.
  विज्ञान is "understanding", to keep it apart from ज्ञान "knowledge". "The fourth" (तुरीय) is explained in passage 4.
- **2:** आत्मेश्वरजीवः sets self, Lord and living being side by side in one word; "(appearing as)" and "(as)" are
  supplied from the commentary, in which the self becomes as it were the Lord and as it were the living being, and it
  is the living being that makes the claim. अभिमन्यते and अभिमान are "claims" and "claim": taking what is other as
  oneself or one's own.
- **3:** अविद्या is "ignorance" and विद्या "knowledge".
- **4:** The fourteen instruments (करण) are not listed in the text; they are usually counted as mind, intellect, ego
  and thought with the five senses and the five organs of action. "(deities)" and "(objects)" are supplied. भाव and
  अभाव are "presence" and "absence"; for स्वयं भावरहितं the footnote gives a variant that means "itself without
  appearing and disappearing", the wording passage 9 has.
- **5:** धर्म is "function" here, what the self does through the mind. स्वकारणाज्ञाने is read as "in ignorance, its
  own cause", because the tree in the seed is a picture of an effect resting in its cause; it could also be "in
  ignorance of its own cause". संकल्प is "notion".
- **6:** बुद्धि is "thought" here and in 15 (सत्त्वबुद्धिः), a single act of the intellect; in 10, 16 and 17 it is
  "intellect". उपहित, "conditioned", goes with उपाधि, "limiting condition". "(the self)" is supplied.
- **7:** सत्त्व is kept: it is the first of the three qualities, sattva, rajas and tamas. पुण्य is "merit" here, where
  it stands as a noun, and "good" beside "evil" in passage 6. लिङ्गशरीर, literally the "mark body", is "the subtle
  body".
- **8:** "There" is the subtle body of passage 7.
- **9:** स्वयंज्योतिः is "its own light", shining by itself.
- **10:** अवशिष्टतया is "as what remains", when all that changes is taken away; the print has this and not
  अविशिष्टतया, "without difference". The compound ब्रह्मादि leaves open Brahma or Brahman; Brahma is read, as the
  first of creatures.
- **11:** मणिगण is literally "a group of gems". "Fields" (क्षेत्र) are bodies, as in "the knower of the field".
- **12:** "The word You" is the त्वम् of the saying You are that (तत्त्वमसि). "As for" gives नाम. "Brahman is truth,
  knowledge, the endless" is a saying the text then explains word by word.
- **13:** The set of four is truth, knowledge, the endless and bliss, from passage 12. "The word That" is the तत् of
  You are that.
- **14:** केवल is "alone" and मात्र "only". सत्ता is "being".
- **15:** प्रमाण and अप्रमाण are "valid and invalid knowledge". अधिका is "something over and above". निरूप्यमाणा
  सतीतरलक्षणशून्या is read as निरूप्यमाणा सती + इतरलक्षणशून्या; "(than Brahman)" is supplied from the commentary
  (ब्रह्मातिरिक्तलक्षणशून्या). The three times are past, present and future. सत् and असत् are "existent" and
  "nonexistent" here, where they are said of a thing.
- **16:** The ten senses are the five of knowing and the five of acting.
- **17:** शुभ्र is "radiant", to keep it apart from शुद्ध, "pure", in passage 19. The Mundaka has the same words,
  अप्राणो ह्यमनाः शुभ्रो (2.1.2), where our line gives शुभ्र as "pure".
- **18:** प्रकृति is "primal nature", as in the Niralamba.
- **19:** स्थाणु, a post or pillar, is "still". सदानन्द is read as सदा + आनन्द, "ever blissful"; it could also be सत्
  + आनन्द, "being and bliss".
- **20:** The Vedantas are the Upanishads. व्योमन् is "sky", to keep it apart from आकाश "space".
- **21:** कुतः is literally "from where". चेतस् is "the thinking mind", to keep it apart from मनस् "mind".

Places the translator marked as uncertain, all read again at the stage 5 review:

- 2: आत्मेश्वरजीवः is an unusual compound; read with the commentary as the self appearing as the Lord and as the
  living being.
- 4: स्वयं भावरहितं: भाव may be "presence", "coming into being" or "state". Chosen: "itself without (such) presence",
  to match भावाभाव just before it.
- 5: संसक्तं is neuter and does not agree with the self or the sheath; taken with the self. स्वकारणाज्ञाने may be "in
  ignorance, its own cause" (chosen) or "in ignorance of its own cause".
- 6: the first sentence may define the doer asked about in passage 1 ("when it is the ground within of these thoughts,
  it is the doer"); translated as the words stand.
- 6: प्राप्तशरीरसंयोगमप्राप्तशरीरसंयोगमिव कुर्वाणः is obscure; translated word for word.
- 7: पञ्चवर्गाणां धर्मीभूतात्मज्ञानादृते may join "become the bearer" to the self (chosen, as the compound stands) or
  to the limiting condition.
- 11: कूटस्थोपहितभेदानाम् may be "the differing conditioned forms of the unchanging one" (chosen) or "the unchanging
  one and the other conditioned kinds".
- 15: सतीतरलक्षणशून्या may be सती + इतर, "empty of any mark other (than Brahman)" when examined (chosen, with the
  commentary), or "empty of the marks of the existent and of its opposite". स्वयमधिका is obscure; given as "itself
  something over and above". The last sentence has loose syntax and is divided by sense.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 21 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 10 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-23, stage 5 review.** A fresh-context review read every passage, and its fixes were applied the same day.
  English lines changed: 4 and 13. Statuses changed: none (11 print-checked, 10 witness-checked). Stored Sanskrit:
  unchanged. Check lines corrected: 9 to 16 for the page of the 1925 print (9 runs from p. 215 to p. 216, and 10 to 16
  stand on p. 216; all had p. 215); 5 for its last reading and 12 for wording. Notes added or changed: 6, 17 and the
  uncertain list on 6, with the Numbering section, the term list, the Verification paragraph and the introduction's
  sentence on passages 6 to 11. Caution lead added: 20.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 2 (the self appears as the Lord and as the living being), 15 and 18. Notes changed at
  2 and 15. No Sanskrit letter and no status changed.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the stage 5 review, for whoever writes that list:
  - **2:** Never quote to someone who is ill, disabled or in pain, as if their trouble came from holding on to the
    body.
  - **6:** Never quote to someone who is ill, disabled or bereaved, as if their body or their suffering were the
    result of evil action.
  - **15:** Never quote to call someone simple or untaught, and never to someone in grief or despair as if their world
    were nothing.
  - **16:** Never quote to someone who is ill, in pain, or at risk of harming themselves, or who feels cut off from
    their own body: it could deepen that feeling.
  - **17:** Never quote to someone dying, struggling for breath or in mourning: "without breath" can be heard as
    speaking of death.
  - **18:** Never quote to excuse a harm someone has done, as if no one had done it.
  - **20:** Never quote to someone who feels cut off from their own body or identity: "I am not form, I am not name, I
    am not action" could deepen that distress; and never to excuse a harm someone has done.
  - **21:** Never quote to someone dying, bereaved, hungry, depressed or in pain, or to a woman who has lost a child:
    it says birth, death, hunger and grief are not one's own, and could sound as if their suffering were denied.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1921 Adyar print as the base for this text
  is ours.
