# Skanda Upanishad: the whole text

The *Skanda Upanishad*: 15 numbered passages, verse with a prose greeting in 13 and a prose close in 15, all stored in
one file, [`skanda.md`](skanda.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1925 Nirnaya Sagar print; that choice
is ours, made for this text on 2026-12-23 (see Edition and conventions), and is not yet confirmed. Stage 3 (meanings)
done 2026-12-23: every passage has our one-line English (see Meanings below). Stage 5 (a fresh-context review of the
text, the statuses and every English line) done 2026-12-23, its fixes applied the same day (see the Corrections log).
Stage 4 (indexes, MAP rows, caution lines) is not done. The introduction below is a draft. The text is registered in
`docs/texts.json` with `released: false`.

**Name.** The base print heads the text स्कन्दोपनिषत् ॥ ५३ ॥ (the fifty-third in its book) and closes it इति
स्कन्दोपनिषत्समाप्ता, so the registry's Devanagari title is स्कन्दोपनिषत्. The Adyar print heads it the same.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> The speaker tells Mahadeva that by his compassion he is Achyuta and Shiva, a solid mass of understanding (1),
> standing as awareness alone, while all that is apart from it perishes like a dream (2, 3). The one who sees the
> conscious and the inert is Achyuta, Mahadeva, the great Hari and the supreme Brahman, and the speaker says: I am
> that Brahman (4, 5). The living being is Shiva, as paddy without its husk is rice (6); bound by the noose it is the
> living being, freed it is the one who is always Shiva (7). Shiva and Vishnu are each the heart of the other, with no
> gap between them (8 to 10). The body is the house of a god, and one should worship with the thought: I am he (10).
> Knowledge, meditation, the bath and cleanness are given inward meanings (11), and a life of alms and solitude leads
> to release (12). The text closes with a greeting, a prayer to Nrisimha (13), and the highest place of Vishnu, which
> the wise always see (14, 15).

## Numbering

By passage number (`Skanda 6`): the 15 numbers of the base print, which the Adyar print shares.

## Edition and conventions

- **Base:** the text as printed in the 1925 Nirnaya Sagar print (below), a plain text with no commentary, printed p.
  307. It is chosen as the base because it prints the text plainly and numbers every passage, and its scan is the
  clearer of the two.
- **The scan.** Read from archive.org `Ishadi108Upanishads1925INirnaySagarPress`, leaf n319 (leaf = printed page plus
  12). Both readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 15 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks:** the print runs the text on from margin to margin, verse and prose alike. It is stored one
  half-verse to a line, cut at the print's own dandas; the print's line breaks and line-end hyphens are not kept.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the editor's opening verse (यत्रासंभिन्नतां याति ...), the peace chant, given by its first words
  only (ॐ सहनाववत्विति शान्तिः) before and after the text, and the colophon.
- **A slip of the base print kept:** verse 5 prints तद्ब्रह्याहं, with ह्य for ह्म (both readers, separately, saw the
  same letter); the witness has तद्ब्रह्माहं, and our English reads the word so. Also kept as printed: शिवोस्मि
  without an avagraha (1) and धीमान्त्स (12).

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925 (edition `nirnaya-sagar-108-upanishads-1925`), this text on printed p. 307, read from the page images of archive.org `Ishadi108Upanishads1925INirnaySagarPress` (leaf n319) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921, archive.org `wg1243`, this text on printed pp. 508 to 511 (leaves n537 to n540; leaf = printed page plus 29), page images read once on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 13 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 2 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division or danda in the witness does not lower a status; a likely
misprint in either print is counted as a difference in words, the stricter reading of the rule, as in the Prashna. The
two prints give nearly the same text: in 5 the base has a slip and the witness writes परं ब्रह्म as two words, and in
15 the witness does not repeat one phrase.

**Passages where the witness differs in words, the base kept:** 5, 15. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman";
अमृत is "deathless". Terms fixed for this text: जीव is "living being"; संविद्; चित् is "awareness; consciousness, the
conscious"; विज्ञान is "understanding"; अन्तःकरण is "the inner organ"; जड is "inert"; सदाशिव is "the one who is always
Shiva"; स जीवः केवलः शिवः is "that living being is Shiva alone"; किमतः परम् is "What is beyond this?"; अन्तर; भेद is
"gap; difference"; परम; पर is "highest; supreme"; पद; धामन् is "place; abode"; कर्मन् is "action"; मुक्ति is
"release"; स्वस्ति is "well-being"; अनुशासन is "teaching"; अच्युत, हरि, केशव, नृसिंह, नारायण; महादेव, शंकर; विरिञ्चि
is "Achyuta, Hari, Keshava, Nrisimha, Narayana; Mahadeva, Shankara; Virinchi". Words in parentheses are supplied.

Notes on single lines:

- **1:** अच्युत, "the unfallen", is a name of Vishnu, and महादेव, "great god", a name of Shiva; both are kept as
  names. The speaker is not named in the numbered passages; the commentary in the Adyar print names Skanda.
- **2:** अन्तःकरण, "the inner organ", is the mind and its powers taken together. संविद् is "awareness". हरि is a name
  of Vishnu.
- **3:** जड is "inert", without consciousness. "(from it)", that is, from awareness, is supplied.
- **4:** महाहरि is "the great Hari", Vishnu. चित् is "the conscious" here, set against जड "the inert".
- **5:** The print has तद्ब्रह्याहं in the last clause; it is taken as तद्ब्रह्माहं, "I am that Brahman".
- **6:** जीव is "living being". व्रीहि is rice still in its husk, "paddy", and तण्डुल the husked grain.
- **7:** कर्मन् is "action" and पाश "noose". सदाशिव, a noun, is "the one who is always Shiva"; it is also a name of
  Shiva, Sadashiva.
- **8:** The first half has only datives ("to Shiva", "to Vishnu"); "(Homage)" is supplied.
- **9:** अन्तर is "gap", here and in passage 10, and भेद "difference". The wish has no verb; "(may there be)" is
  supplied. The print has स्वस्तिः with a case ending, where स्वस्ति is usual.
- **10:** केशव is a name of Vishnu. देवालय, "the house of a god", is the word for a temple. निर्माल्य is what is left
  of an offering, such as faded flowers, cleared away before new worship. सोऽहंभाव is the state of "I am he", given as
  "the thought". त्यजेत् is "throw away", since it is said of faded flowers; in 11 त्याग is "giving up".
- **12:** ब्रह्मामृत is "the deathless that is Brahman"; अमृत is also the drink of the gods. मुक्ति is "release";
  "liberation" is kept for मोक्ष.
- **13:** नृसिंह is the man-lion form of Vishnu; विरिञ्चि is Brahma and शंकर is Shiva. चिरायुष्योन्नमः is divided as
  चिरायुष्य, ओम्, नमः. विजानते is taken as "(people) know". इति, which closes the greeting, is carried by the full
  stop. आत्मक at the end of a compound is "whose nature is". श्रीपरमधाम्ने is taken with the commentary in the Adyar
  print as "to the one whose abode is glorious and highest", the one god in the three forms. That commentary supplies
  "sages" (मुनयः) as those who know.
- **14:** चक्षुस् is "eye"; it can also be "sight". पद is "place"; it can also be "step".
- **15:** विप्र is "the inspired", the old sense that suits the singing; the word later means a Brahmin. निर्वाण is
  kept as "nirvana".

Places the translator marked as uncertain, looked at again in the stage 5 review:

- 2: न निजं निजवद्भाति is read as "what is not one's own appears as one's own"; न could also go with the verb.
  संविन्मात्रस्थितो हरिः has no verb; "stands" carries स्थितः.
- 5: the print's तद्ब्रह्याहं is no regular word; taken as तद्ब्रह्माहं, "I am that Brahman".
- 7: बद्धस्तथा जीवः may be "bound, it is the living being" or "so the living being is bound"; the first is chosen, to
  match the second half.
- 9: यथा ... तथा joins seeing no gap to the wish for well-being; the wish is read as following from that seeing.
  स्वस्तिः is unusual in form.
- 10: one न is taken with both halves, "no gap" and "no differences". The commentary in the Adyar print joins this
  line to the wish in 9: as inner differences would not be, so between Shiva and Keshava.
- 13: चिरायुष्योन्नम इति is divided as चिरायुष्य, ओम्, नमः. विजानते may be "they know" or "for the one who knows"; the
  first is chosen, with "(people)" supplied. निजम् is read as "their own".
- 14: दिवीव चक्षुराततम् may be an eye stretched out in the sky or sight reaching across it; the first is chosen.

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 15 passages from the page images of the 1925 Nirnaya Sagar
  print, each without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1921 Adyar print was read once from its page images and compared by script: 2 passages
  differ in words (listed under Verification) and the rest only in spelling, sandhi, word division and dandas.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-23, stage 5.** A fresh-context reviewer read the README, the statuses and every English line against the
  stored Sanskrit. English lines changed: 6, 7, 12, 13, and the introduction where it speaks of 7 and 10. Statuses
  changed: none; the counts stay 13 and 2. Check lines corrected: none. Notes added or corrected: 5, 7, 10, 14, the
  opening line (15 passages, verse and prose), the sentence on how the two prints differ, and in the terms नारायण
  added and two words that do not stand in this text taken out. Caution leads added: 1 (and 4 to 5), 10, 11, 15. No Sanskrit was changed.
- **2026-12-24, one closing, one English.** 15: इत्युपनिषत् is now "This is the Upanishad.", as in the other short
  Upanishads; it was "So (ends) the Upanishad." No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  witness. English changed in 13 ("the one of the glorious highest abode", and "nature" for "self" twice). Notes
  changed at 1, 10 and 13. No Sanskrit letter and no status changed.

## Not yet done

Stage 5, the fresh-context review, was done on 2026-12-23 (see the Corrections log). Still open:

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the stage 5 review, for whoever writes that list:
  - **1 (and 4 to 5):** Never quote to someone in mania or psychosis, or who believes they are God: "I am Achyuta" and
    "I am Shiva" can feed a delusion.
  - **2:** Never quote to someone in mental illness or who is suicidal: the destruction of the inner organ can be
    heard as a call to harm the mind or oneself.
  - **3:** Never quote to someone bereaved or seriously ill: it says that everything else perishes like a dream.
  - **7:** Never quote to someone who is suicidal or who has lost a person to hanging: the image is a noose.
  - **10:** Never quote to shame someone about their body, their illness or what was done to it: "the body is the
    house of a god" honors the body.
  - **11:** Never quote to someone with obsessive thoughts about dirt or purity, and never about a woman's monthly
    cycle or a person's caste: "dirt of the mind" and "cleanness" are inward here.
  - **12:** Never quote to someone who is lonely, withdrawn, poor or not eating enough: it praises living alone and on
    alms, and speaks to renouncers.
  - **13:** Never quote to someone who is ill or dying, or to their family, as a promise of long life: it is a
    greeting.
  - **15:** Never use विप्र in a talk of caste: it is "the inspired" here, though the word later means a Brahmin.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1925 Nirnaya Sagar print as the base for
  this text is ours.
