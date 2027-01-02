# Chandogya Upanishad: the whole text

The *Chandogya Upanishad*: eight adhyayas, 154 khandas, 629 passages, all stored, one file per adhyaya:

| Adhyaya | File | Khandas | Passages | Print-checked | Witness-checked |
|---|---|---|---|---|---|
| 1 | [`chandogya-1.md`](chandogya-1.md) | 13 | 104 | 78 | 26 |
| 2 | [`chandogya-2.md`](chandogya-2.md) | 24 | 82 | 67 | 15 |
| 3 | [`chandogya-3.md`](chandogya-3.md) | 19 | 95 | 71 | 24 |
| 4 | [`chandogya-4.md`](chandogya-4.md) | 17 | 78 | 51 | 27 |
| 5 | [`chandogya-5.md`](chandogya-5.md) | 24 | 88 | 66 | 22 |
| 6 | [`chandogya-6.md`](chandogya-6.md) | 16 | 69 | 54 | 15 |
| 7 | [`chandogya-7.md`](chandogya-7.md) | 26 | 51 | 39 | 12 |
| 8 | [`chandogya-8.md`](chandogya-8.md) | 15 | 62 | 49 | 13 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the Vani Vilas print of Shankara's text,
the print already chosen for the Katha, Mundaka, Prashna and Mandukya (Rajesh Namase, 2026-12-03); that the same
choice holds for the Chandogya was inferred from that decision and is now
confirmed (Rajesh Namase, 2027-01-02). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English, drafted adhyaya by adhyaya (see Meanings below). Stage 5 (a
fresh-context review, one reviewer to an adhyaya, then one pass across the eight for terms) was done on 2026-12-23 and
its fixes are in the files. Stage 4 (indexes and caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below.
The introduction below is approved after cross review (see the
Corrections log).
The text is registered in `docs/texts.json` and released to the
public site on 2027-01-02.

**Name.** The 1925 Nirnaya Sagar print heads the text छान्दोग्योपनिषत् ॥ ९ ॥ (the ninth Upanishad in its book) and
closes it इति छान्दोग्योपनिषत्संपूर्णा ॥ ९ ॥, so the registry's Devanagari title is छान्दोग्योपनिषत्. The base print,
an edition of the commentary, heads its half title छान्दोग्योपनिषद्भाष्यम्.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line. Twelve short excerpts of this Upanishad were already in the Vedic selection
(`scriptures/vedic/`); they stay there with their own numbers and English, and this copy does not replace them.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> Eight chapters, called adhyayas, make up the Chandogya. The first two dwell on the sung chant: a Saman is
> sung upon a verse of the Rigveda (1.6.1), and the Udgitha is one of its parts (2.2.1). The later ones turn
> more to the self and to Brahman, from which all is born, into which it dissolves and in which it breathes
> (3.14.1).
>
> The first adhyaya opens with meditation on the syllable Om as the Udgitha, for it is with Om that one sings
> aloud (1.1.1). When the gods and the demons fight (1.2.1), breath in the nostrils, speech, sight, hearing
> and mind are pierced with evil (1.2.2 to 1.2.6), but the chief breath, which protects the others (1.2.9), is
> not (1.2.7). The sun and the chief breath are each meditated on as the Udgitha (1.3.1, 1.5.3), and Om is the
> deathless, fearless sound that the gods, afraid of death, entered (1.4.2, 1.4.4). A golden person is seen
> within the sun (1.6.6), and a person is seen within the eye (1.7.5). Three men skilled in the Udgitha talk,
> and the chant is traced back to space (1.8.1, 1.9.1). Ushasti, in utter want, eats beans that a rich man was
> eating but will not take the drink left over with them (1.10.1 to 1.10.4), and then tells the priests the
> deities of their chants (1.11.5, 1.11.7, 1.11.9). Dogs gather and sing for food (1.12.2, 1.12.5), and the
> adhyaya ends with the syllables that fill out the chant (1.13.1).
>
> The second adhyaya teaches meditation on the whole Saman, and begins by calling it good (2.1.1). It finds
> the chant's five parts in the worlds, rain, waters, seasons, animals and breaths (2.2.1, 2.3.1, 2.4.1,
> 2.5.1, 2.6.1, 2.7.1), then its seven parts in speech and in the sun's day (2.8.1, 2.9.1), and counts their
> syllables to a place beyond the sun (2.10.5). Ten named chants follow, each with its reward and its vow
> (2.11.2, 2.20.2), and then the Saman woven into everything (2.21.1). The last sections turn to ways of
> singing (2.22.1), to the three branches of dharma, which are sacrifice, study and giving, then discipline,
> then the student's life in the teacher's house (2.23.1), to the sound Om (2.23.3), and to the world that the
> sacrificer hopes to reach when life is over (2.24.5, 2.24.6).
>
> The third adhyaya opens with the sun as the honey of the gods (3.1.1), gathered as the essence of the Vedas
> (3.5.4). Five groups of gods live on it (3.6.1, 3.10.1), and for one who knows this the sun neither rises
> nor sets (3.11.3). The Gayatri, a meter of twenty-four syllables, is all that has come to be (3.12.1,
> 3.16.1), and the light beyond the sky is the same as the light within a person (3.13.7). Shandilya teaches
> that all this is Brahman, and that this self within the heart is Brahman (3.14.1, 3.14.4). A prayer that one
> may not weep for a son follows (3.15.2, 3.15.3), then a person's life as a sacrifice, with death as its
> closing bath (3.16.1, 3.17.5). Mind, space and the sun are each meditated on as Brahman (3.18.1, 3.19.4).
>
> The fourth adhyaya teaches through stories. Janashruti, who gave with faith and had much food cooked
> (4.1.1), overhears swans speak of Raikva, the man with the cart (4.1.3, 4.1.5), and goes to him with gifts,
> the second time with his own daughter among them (4.2.1, 4.2.4). Raikva teaches that air gathers in fire,
> sun, moon and water, and that breath gathers in speech, sight, hearing and mind (4.3.1 to 4.3.3). Satyakama
> tells his teacher that he does not know his family line; the teacher answers that only a Brahmin could speak
> so, and accepts him because he did not depart from the truth (4.4.4, 4.4.5). A bull, fire, a swan and a
> diver bird tell him the four quarters of Brahman (4.5.2, 4.6.3, 4.7.3, 4.8.3), and his teacher confirms it
> (4.9.3). His own student Upakosala is taught by the fires (4.10.4, 4.11.1), then learns of the person in the
> eye (4.15.1). The close concerns the sacrifice, which runs on two tracks, mind and speech, and comes to harm
> when only one is made ready (4.16.1, 4.16.3), and the Brahma priest, who keeps silent during the recitation
> and whose knowledge mends the harm (4.16.4, 4.17.8).
>
> The fifth adhyaya opens with the breaths disputing which of them is best (5.1.6). Speech, sight, hearing and
> mind each leave the body for a year, but when breath begins to go the others cannot stay (5.1.8 to 5.1.12).
> A rite for greatness follows (5.2.4, 5.2.8). Shvetaketu cannot answer a king's five questions (5.3.2 to
> 5.3.5), so his father goes to learn (5.3.6). The king teaches five fires, from heaven to woman, through
> which water comes to be called a person (5.4.1, 5.8.1, 5.9.1), then the two paths after death and the return
> to birth (5.10.1, 5.10.3, 5.10.5). He ties the next birth to conduct, ranks births by caste and sets a
> Chandala's beside a dog's and a pig's (5.10.7); the text says this, and this library does not teach it.
> Last, five great householders and Uddalaka go to King Ashvapati to learn of the Vaishvanara self, whose head
> is the sky and whose feet are the earth (5.11.1, 5.11.4, 5.12.1, 5.12.2, 5.18.2). He tells them that each
> has meditated on it as if it were separate (5.18.1), and that eating with this knowledge is itself the fire
> offering (5.19.1, 5.24.2).
>
> The sixth adhyaya opens with Uddalaka Aruni and his son Shvetaketu, who came home at twenty-four, having
> studied all the Vedas, proud of mind and stiff (6.1.2). The father asks about the teaching by which the
> unheard becomes heard (6.1.3). In the beginning there was being alone, one only, without a second (6.2.1);
> from it came heat, from heat water, and from water food (6.2.3, 6.2.4). These three make up fire, sun and
> moon (6.4.1 to 6.4.3) and, once eaten and drunk, the body, the mind, the breath and speech (6.5.1 to 6.5.4):
> an old account, and wrong about the body. In the story the son goes fifteen days without food, cannot recall
> the Vedas, and recalls them once he eats, which his father takes to show that mind is made of food (6.7.1 to
> 6.7.6). It proves no such thing, and a fast like that is dangerous. Then come sleep (6.8.1), honey (6.9.1),
> rivers (6.10.1), a tree (6.11.1), a banyan seed (6.12.1), salt in water (6.13.1), a traveler brought with
> eyes bound (6.14.1), a person who is ill and no longer knows their relatives (6.15.1, 6.15.2) and a trial by
> a heated axe, which is said not to burn the truthful (6.16.1, 6.16.2), though such a trial proves nothing.
> Nine times the father ends by naming the self of all this and saying: you are that, Shvetaketu (first in
> 6.8.7).
>
> The seventh adhyaya opens with Narada, who has learned a long list of sciences and comes to Sanatkumara in
> sorrow because he does not know the self (7.1.1 to 7.1.3). He is told that what he has learned is name
> (7.1.4), and is led up a ladder, each step greater than the last: speech, mind, resolve, awareness,
> contemplation, understanding, strength, food, water, heat, space, memory, hope and breath (7.2.1 to 7.15.1).
> Then truth is sought through understanding, thinking, faith, standing firm, action and happiness (7.16.1 to
> 7.22.1), and happiness is found only in the vast (7.23.1). The vast is where a person sees no other thing
> (7.24.1); it is everywhere, and it is taught as "I" and as the self (7.25.1, 7.25.2). From the self all
> comes (7.26.1), and when remembrance is gained all knots are untied (7.26.2).
>
> The eighth adhyaya opens with the small space in the heart, as great as the space outside, where the self
> is, free of old age and death (8.1.1, 8.1.3, 8.1.5). True desires lie there covered by untruth, like buried
> gold walked over again and again (8.3.1, 8.3.2). The self is a causeway holding the worlds (8.4.1), found
> through the student's life of chastity (8.5.1, 8.5.4). Channels are said to join the heart to the sun
> (8.6.1, 8.6.2), an old picture that is wrong about the body. Then Indra comes from the gods and Virochana
> from the demons to learn of the self from Prajapati (8.7.2). Virochana, shown his own well-dressed likeness
> in a dish of water, goes away with his heart at peace but without having found the self, and Prajapati says
> that those who hold to what he then teaches will be defeated (8.8.2 to 8.8.4). Indra returns until, after
> one hundred and one years, he hears of the bodiless self (8.11.3, 8.12.1). Two passages spoken as "I" and a
> rule of life close the book (8.13.1, 8.14.1, 8.15.1).

## Numbering

Adhyaya, khanda and passage (`Chandogya 6.8.7`), as the base print divides the text: adhyaya 1 has 13 khandas and 104
passages; adhyaya 2 has 24 khandas and 82 passages; adhyaya 3 has 19 khandas and 95 passages; adhyaya 4 has 17 khandas
and 78 passages; adhyaya 5 has 24 khandas and 88 passages; adhyaya 6 has 16 khandas and 69 passages; adhyaya 7 has 26
khandas and 51 passages; adhyaya 8 has 15 khandas and 62 passages. The passage numbers restart in each khanda. Where
the print sets no number after a passage (a bare double danda), or a wrong one, the passage is numbered by its place
and its Check line says so. The 1925 Nirnaya Sagar print calls the eight parts prapathakas in its closing lines and
divides a few khandas differently (it has 631 passages); where its number for a passage differs, the Check line gives
it.

## Edition and conventions

- **Base:** the passages of the Chandogya in the Vani Vilas print of Shankara's commentary (below), printed in large
  type among the commentary: adhyayas 1 to 3 in volume 6 (printed pp. 10 to 199), adhyayas 4 to 8 in volume 7 (printed
  pp. 203 to 551). Only the Upanishad's text is taken; the commentary is not stored.
- **The scans.** Read from archive.org `dli.ernet.496572` (volume 6) and `dli.ernet.496573` (volume 7). The title
  pages read THE WORKS OF SRI SANKARACHARYA, VOLUME 6 (and 7), SRI VANI VILAS PRESS, SRIRANGAM; neither scan shows a
  year on its title leaves, and the archive.org records give none. The set was printed in 1910, the year on the title
  pages of its other volumes used in this library. Another scan cataloged as this text, archive.org
  `in.ernet.dli.2015.424458`, is a 1983 revised reprint in copyright and was not used.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers for
  each adhyaya working separately, neither opening the other's transcription, the repository or an e-text. Compared by
  script, the two reads match on every letter and mark in 624 of the 629 passages. In five they differed by one mark,
  and each was settled on the page image and then on a second scan of the same print (archive.org `wg1061` for volume
  6, `wg1062` for volume 7): a cast of त्र that looks like त्न (1.6.4, read त्र); the conjunct of क्षत्त्रविद्या
  (7.1.2, 7.1.4, 7.7.1, read त्त्र, another sign than the single त्र of नक्षत्रविद्या in the same line); and a dot
  over होद्वा (8.6.5) that the second scan does not have. These five keep the status their witness gives them, and
  each Check line says what the readers differed on.
- **A third reading, letters only** (2027-01-02). Eight fresh readers, one to an adhyaya, copied all 629 passages
  again from the enlarged page images, told to write the misprints too, and a script compared every letter with the
  stored text. Every passage was read, and no letter changed. Where the reading differed from the stored text, another
  fresh reader looked at the page again without being told which reading is stored; of the 25 places of one sign (त्र,
  below) that reader saw 14 and the reviewer of this change the other 11. Besides the signs in the next entry, what
  was looked at and stays as it was: a स without its tail, which looks like म, in 4.2.5, in 8.9.2 and in वयांसि of
  7.8.1, where the second scan (`wg1062`, leaves n23, n332 and n247) shows the tail; a speck over लोक in 7.14.1, which
  the second scan (leaf n259) does not have; the strip over च्छरीरा in 8.12.3, stored with black and white exchanged,
  which the second scan (leaf n351) has undamaged; and a blot or speck taken as no anusvara from its shape, size and
  place, over दित्य in 3.13.1, over तत in 3.16.2 and over द्दाल in 3.11.4. The dots over 4.12.1 and 8.6.5 were seen
  again and are settled on the second scan, as told in this list. विद्वांꣳश्च in 4.8.4 and सर्वांꣳश्च in 8.7.2 have
  both signs, as said under Vedic nasal sign.
- **Signs of this type.** The print has two forms of त्र, and the second looks like त्न in the scan (the second
  गायत्री of 3.12.1, मन्त्रा in 7.26.1); beside a sure त्न (प्रत्नस्य in 3.17.7, स्तनयित्नु in 8.12.2) it is another
  sign. In विद्वाँल्लोकेषु (2.2.3) and in लोके after स्मि or ष्मि (1.9.3, 1.9.4, 4.5.3, 4.6.4, 4.7.4, 4.8.4) the moon
  and dot stand over ल्लो in the print; they are written on the letter before it.
- **One mark removed (4.12.1).** Both readers keyed हैनंमन्वाहार्य from a dot over न in the first scan. The second
  scan of the same print has no dot there, the witness has none, and the word is एनम्; the dot is taken as a mark on
  the first copy and हैनमन्वाहार्य is stored. This is the only place where the stored text departs from what both
  readers keyed.
- **Damage in the scans.** In 29 places a letter is damaged in the first scan (lost strokes, a strip stored with black
  and white swapped) or the print's reading is unexpected. All 29 were looked up in the second scans on 2026-12-23: 24
  show what both readers keyed, four are the places above where the readers differed, and one is 4.12.1. Where the
  print itself has an unexpected reading it is kept and its Check line says so: no य after स in 2.11.2, no तृप्यति and
  no इति in 5.23.2, आगच्छमाह in 6.10.2, and a nasal sign printed without its tail in 3.16.5.
- **Edition lines.** The text's first edition in the registry is volume 6, which holds adhyayas 1 to 3. Every passage
  of adhyayas 4 to 8 carries the line `Edition: vani-vilas-sankara-works-7-1910`, so each passage is credited to the
  volume it was copied from.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the print's throughout,
  including its slips (see Meanings).
- **Vedic nasal sign:** the print writes ꣳ throughout; it is written ं, the library's rule, and each Check line names
  the words that carry the sign in the print. Where the print carries the sign over to the head of a new line, it is
  moved back to its letter. Where the print sets both an anusvara and ꣳ (विद्वांꣳश्च in 4.8.4, सर्वांꣳश्च in 8.7.2) one
  ं is stored.
- **Chant figures:** the figures ३ and २ after a prolonged vowel (ओ३म्, हा३उ) are the print's and are kept.
- **Spelling, sandhi and word division follow the print**, including the places where it leaves two words unjoined at
  a pause (उपासीत ओमिति in 1.1.1). Differences of that kind in the witness are not listed; a Check line names every
  reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** Shankara's commentary, the headings and closing lines of the khandas and adhyayas, and the peace
  chant आप्यायन्तु ममाङ्गानि, which the base print sets in large type on a leaf of its own after the text and the
  witness prints before and after it. Both readers of adhyaya 8 transcribed the chant; the two reads match.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *Works of Sri Sankaracharya* vols. 6 and 7 (Taittiriya and Chandogya with Shankara's commentary), Vani Vilas Press, Srirangam, 1910 (editions `vani-vilas-sankara-works-6-1910` and `vani-vilas-sankara-works-7-1910`), the Chandogya passages read from the page images of archive.org `dli.ernet.496572` (leaves n176 to n363) and `dli.ernet.496573` (leaves n12 to n358) | Public domain (published 1910); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925 (edition `nirnaya-sagar-108-upanishads-1925`), archive.org `Ishadi108Upanishads1925INirnaySagarPress`, the Chandogya on printed pp. 31 to 74 (leaf = printed page plus 12), page images read once on 2026-12-23, every differing reading then checked again on the page | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 475 (both reads match letter for letter, or differed by one mark settled on two scans of the print, and the witness does not differ in words) |
| witness-checked | 154 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division or danda in the witness does not lower a status, and neither
does a doubled consonant that is spelling only (भिन्द्धि and भिन्धि, उपास्स्व and उपास्व) or a figure after a
prolonged vowel. A different letter in a word does: a vowel of another length, ष for श in a name, ब for व, a visarga
lost where no sandhi drops it, a letter missing or added. Such a reading is counted as a difference in words even
where it is likely a slip of the witness, the stricter reading of the rule, as in the Prashna. The comparison was made
by script over each whole adhyaya; what it set aside as sandhi or spelling was read through by hand (40 places). Many
of the witness's differing readings are plain slips of its small type (तत्त्वममि for तत्त्वमसि in 6.16.3); they are
recorded all the same.

**Adhyaya 1, witness-checked:** 1.1.3, 1.1.5, 1.1.8, 1.2.3, 1.2.6, 1.2.7, 1.2.10, 1.2.11, 1.2.13, 1.3.5, 1.3.6, 1.3.7,
1.4.3, 1.5.2, 1.5.4, 1.5.5, 1.6.8, 1.7.7, 1.8.3, 1.8.5, 1.8.7, 1.9.3, 1.10.4, 1.11.2, 1.12.5, 1.13.2.

**Adhyaya 2, witness-checked:** 2.1.1, 2.1.2, 2.2.1, 2.9.4, 2.10.6, 2.11.2, 2.12.2, 2.13.1, 2.16.2, 2.19.2, 2.22.5,
2.24.4, 2.24.8, 2.24.13, 2.24.16.

**Adhyaya 3, witness-checked:** 3.1.1, 3.1.2, 3.2.2, 3.3.3, 3.6.3, 3.7.4, 3.9.3, 3.10.3, 3.10.4, 3.11.3, 3.12.9,
3.13.3, 3.14.1, 3.15.1, 3.15.7, 3.16.5, 3.16.6, 3.17.2, 3.17.3, 3.17.5, 3.18.2, 3.18.6, 3.19.2, 3.19.3.

**Adhyaya 4, witness-checked:** 4.1.1, 4.1.2, 4.1.3, 4.1.4, 4.1.5, 4.1.6, 4.1.7, 4.1.8, 4.2.2, 4.2.5, 4.4.1, 4.4.2,
4.4.5, 4.8.2, 4.9.2, 4.9.3, 4.10.2, 4.13.2, 4.14.1, 4.14.2, 4.15.1, 4.15.5, 4.16.2, 4.16.3, 4.16.4, 4.17.4, 4.17.5.

**Adhyaya 5, witness-checked:** 5.1.1, 5.1.15, 5.2.7, 5.2.8, 5.3.1, 5.3.2, 5.3.4, 5.3.5, 5.3.6, 5.5.1, 5.10.7, 5.11.1,
5.11.2, 5.11.4, 5.13.2, 5.17.2, 5.18.1, 5.18.2, 5.19.2, 5.22.2, 5.23.2, 5.24.1.

**Adhyaya 6, witness-checked:** 6.1.1, 6.2.3, 6.3.1, 6.3.4, 6.4.7, 6.7.3, 6.7.5, 6.7.6, 6.10.1, 6.10.2, 6.13.1,
6.13.2, 6.15.1, 6.16.2, 6.16.3.

**Adhyaya 7, witness-checked:** 7.1.1, 7.1.4, 7.2.1, 7.3.1, 7.4.1, 7.4.2, 7.4.3, 7.5.3, 7.6.1, 7.9.1, 7.10.2, 7.26.2.

**Adhyaya 8, witness-checked:** 8.1.4, 8.2.8, 8.3.3, 8.5.1, 8.5.3, 8.7.4, 8.8.3, 8.10.3, 8.11.1, 8.11.2, 8.12.3,
8.13.1, 8.14.1.

Only one witness has been read. A second witness of Shankara's text (the Anandashrama print) would show which of these
are readings of another recension and which are slips of the 1925 print.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), drafted from the Sanskrit on 2026-12-23, one
translator to an adhyaya, each working from the transcription and, for hard places, from Shankara's commentary as
printed in the base print. No translation was opened while writing. On 2026-12-27 the lines of adhyayas 1 to 4 were
compared by script with F. Max Muller's translation (Sacred Books of the East 1, 1879, public domain), and a few that
shared a distinctive phrase or a long run of words with it were reworded; short plain sentences and formulas that the
Sanskrit fixes were left. Adhyayas 5 to 8 were compared in the same way on the same day.

Conventions, shared with the library's other Upanishads: आत्मन् is "self" and the self is "it"; ब्रह्म is "Brahman";
प्राण is "breath" (मुख्यः प्राणः "the chief breath"); पुरुष is "person"; देवता is "deity" and देव "god"; अमृत is
"deathless". For the chant: उद्गीथ is "the Udgitha", साम "the Saman", ऋच् "the Rig verse", यजुस् "the Yajus formula",
and the parts of a Saman keep their names (hinkara, prastava, udgitha, pratihara, upadrava, nidhana). Chant syllables
are written as sounds and not translated. Words in parentheses are supplied. Because eight translators worked side by
side, a few terms are not yet the same in every adhyaya (तेजस् is "heat" in adhyaya 6 and "brilliance" or "brightness"
where it is a gift beside glory; भगवः is "sir"); the stage 5 review made them one, and where a word still differs
between two adhyayas the term list or the passage's note gives the reason.

### Adhyaya 1

Terms fixed in this adhyaya: अक्षर "syllable" (the syllable Om, and the syllables of the word Udgitha); उद्गायति
"sings aloud" (the verb behind Udgitha and Udgatri; kept apart from गायति, "sings"; in 1.10.10, 1.11.6 and 1.11.7
"sing the Udgitha", to match the verbs of the other two priests); आगायति, आगाता, आगान "wins by singing" (the prefix
gives the sense of gaining something through the song); रस "essence" (one word for the whole chain of 1.1.2 and the
name in 1.2.10); काम "desire" (kept apart from आशिस्, "wish" (1.3.8)); आपयिता; समर्धयिता "one who brings desires to
attainment; one who brings desires to fulfillment" (two different verbs, kept apart); समृद्धि, समृध्यते "fulfillment,
be fulfilled" (one word in 1.1.8, 1.3.8 and 1.3.12); उपव्याख्यान "further explanation" (refrain of 1.1.1, 1.1.10 and
1.4.1); उपनिषद् "hidden teaching" (a common noun in 1.1.10 and 1.13.4); त्रयी विद्या "the threefold knowledge" (the
three Vedas; keeps विद्या as "knowledge"); पाप्मन्, पाप "evil" (what the demons pierce with, and what the golden
person rises above); अध्यात्मम् / अधिदैवतम् "with regard to the self / with regard to the gods" (a fixed pair that
opens and closes sections; the same words in adhyayas 3 and 4); स्वर "sound" (one word in 1.3.2, 1.4.3 to 1.4.5 and
1.8.4; written svara only in 1.13.2, where it is itself a chant syllable); प्रणव "the pranava" (kept as a name, since
khanda 1.5 sets it beside the Udgitha); अन्तरिक्ष "the space between" (kept apart from आकाश, "space" (1.9.1); the
Aitareya lines use the same words); द्यौः "the sky" (kept apart from स्वर्ग, "heaven"; स्वर्ग लोक is "the world of
heaven", as in 2.22.2, 3.13.6 and 8.3.3); वायु "air" (kept apart from प्राण, "breath"; as in the Aitareya); गेष्ण
"joint" (Shankara's reading in 1.6.8 and 1.7.5); गति "what a thing goes back to" (the repeated question of khandas 1.8
and 1.9); प्रतिष्ठा, अप्रतिष्ठित "foundation, without foundation" (1.8.6 and 1.8.7 turn on the same word); परोवरीयस्
"ever higher and better" (the refrain of 1.9.2 to 1.9.4); छन्दस् "meter" (1.3.10 and 1.4.2); स्तोम "hymn form" (the
arrangement of verses in a chant of praise); स्तु "sing praise" (kept apart from गायति, "sings"); स्तोभ "chant
syllable" (1.13.3); आर्त्विज्य "priestly office" (1.10.6 and 1.11.2 to 1.11.3); होतृ "the Hotri priest" (formed like
the names of the other priests); उच्छिष्ट "leftovers" (food or drink left from another's meal; the same word in
5.24.4); भगवत् "sir" (respectful address among teachers, priests and the king, and by the dogs); अन्नवान् अन्नादः
"rich in food and an eater of food" (formula of 1.3.7 and 1.13.4); आत्मन् "self" (the self is "it"); ब्रह्म "Brahman"
(1.7.5, where Shankara takes it as the three Vedas); प्राण, अपान, व्यान "breath, down-breath, through-breath" (मुख्यः
प्राणः is "the chief breath"); पुरुष "person" (1.1.2, 1.6.6 and 1.7.5); देवता, देव "deity, god" (two words, kept
apart); अमृत "deathless" (1.4.4 and 1.4.5); लोक "world" (one word throughout); उपास् "meditate on" (one word
throughout); विद् "know" (also in the request and answer of 1.8.7 and 1.8.8; the forms that mean "find" (1.2.9,
1.11.2) are from the other root); विज्ञा "discern" (only in 1.2.9, of smells; "understand" in the other adhyayas);
संकल्पते "resolves on" (1.2.6; "resolve" as in adhyayas 3, 7 and 8); ऋग्वेद, यजुर्वेद, सामवेद "Rigveda, Yajurveda,
Samaveda" (one word each; ऋच्, यजुस् and सामन् are "the Rig verse", "the Yajus formula" and "the Saman"); वाच्
"speech" ("words" for the plural in 1.3.6 and for what the two men say in 1.8.2; written vac in 1.13.2, where it is a
chant syllable); प्रजा "creatures; offspring" (two senses: the creatures the sun sings for (1.3.1) and a line of
descendants (1.9.3)); ईश् "rule" ("has the power to" in 1.7.9, where it is said of winning desires by singing); एवं
विद्वान्, य एवं वेद "knowing this, who knows this" (एवम् after a pronoun is not given a word of its own; "in this way"
stays where एवम् says how a named thing is known (1.3.7, 1.13.4); the same in every adhyaya); अन्वायत्त "attached to"
(1.10.9 to 1.11.9; as in 2.9.2 to 2.9.8 and 3.16.1 to 3.16.5); आप्नोति "attains" (of worlds and desires (1.7.7,
1.7.8), as in adhyayas 7 and 8; in 1.4.4 "comes to the end of", of a verse); अपहतपाप्मन् "free of evil" (1.2.9; as in
8.1.5, 8.4.1 and 8.7.1); विश्वेदेवाः "the All-Gods" (1.13.2; as in 2.24); अप्रमत्त "with care" (1.3.12; as in 2.22.2).

- **1.1.1:** उद्गायति, "sings aloud", is the verb behind the word Udgitha. "(is this)" is supplied: the Sanskrit has
  only तस्योपव्याख्यानम्.
- **1.1.2:** रस is "essence", literally sap or juice.
- **1.1.3:** परार्ध्यः follows Shankara: fit for the highest place (पर अर्ध). "The eighth" counts the series of 1.1.2
  from the earth to the Udgitha.
- **1.1.4:** The question word is doubled in the Sanskrit (कतमा कतमा); Shankara takes the doubling as a mark of
  earnest regard.
- **1.1.5:** मिथुन is "couple", a joined pair.
- **1.1.6:** मिथुनौ are the two partners of a couple; the image is of sexual union. आपयतः is "brings to attainment",
  and the same verb gives आपयिता in 1.1.7.
- **1.1.8:** अनुज्ञा is "assent"; समृद्धि is "fulfillment", and समर्धयिता is made from the same root.
- **1.1.9:** The three verbs are the acts of three priests at the sacrifice: आश्रावयति the call, शंसति the recitation,
  उद्गायति the singing. The Sanskrit names no priest. त्रयीविद्या is the knowledge of the three Vedas; Shankara takes
  it here as the rites they enjoin. The last two words, महिम्ना रसेन, are left as they stand; Shankara explains the
  greatness as the breaths of the priests and the sacrificer, and the essence as the offering.
- **1.1.10:** उपनिषद् is "hidden teaching" as a common noun here and in 1.13.4. वीर्यवत्तर is "stronger", more full of
  power. "(The rite)" is supplied from Shankara (कर्म).
- **1.2.1:** "Thinking" gives the force of इति. Shankara reads the gods and the demons as the two bents of the senses
  in every body, the one lit by scripture and the other natural and dark.
- **1.2.2:** पाप्मन् is "evil" throughout.
- **1.2.3:** सत्य and अनृत are "truth" and "untruth", as in 7.2.1.
- **1.2.4:** The gerundives दर्शनीय, श्रवणीय and संकल्पनीय (1.2.4 to 1.2.6) are given alike: "what is worth" seeing,
  hearing, resolving on.
- **1.2.6:** संकल्पते is "resolves on": the mind forming its purpose; the same word as in adhyaya 7.
- **1.2.7:** "(a clod of earth)" is supplied from Shankara (लोष्टः पांसुपिण्डः); the Sanskrit names nothing that
  strikes. आखण follows him too: rock that cannot be dug or cut. मुख्य is "chief", the library's word for this breath;
  Shankara explains it here as the breath in the mouth (मुखे भवः), the sense that 1.2.9 and 1.2.12 rest on.
- **1.2.8:** "(a clod of earth)" is supplied as in 1.2.7. पाप, "evil", is here the harm wished on the knower. In the
  last sentence स एषः is taken as the knower, as Shankara takes it.
- **1.2.9:** "(the mouth)" is supplied from Shankara, who reads the open mouth of the dying as the breath's wish for
  food. He takes the one who departs as the group of other breaths; the Sanskrit names no subject. अवित्त्वा is read
  as he reads it, "not finding"; it could also be "not knowing". अपहतपाप्मन् is "free of evil", as in adhyaya 8;
  literally, with evil driven off. विजानाति is "discerns" here: it is said of smells, where "understands", its word
  elsewhere, would not fit.
- **1.2.10:** The name is explained by its sound: अङ्ग (limb) and रस (essence).
- **1.2.11:** The name is explained by its parts: बृहती (the great one, here speech) and पति (lord). तेन is "and so"
  in 1.2.11 to 1.2.13.
- **1.2.12:** The name is explained by its sound: आस्य (mouth) and अयते (goes).
- **1.2.13:** आगायति is "wins by singing", here and in 1.2.14, 1.7.9 and 1.12.2. The print spells the name with श,
  नैमिशीय.
- **1.2.14:** अध्यात्मम् is "with regard to the self", that is, to a person's own body and breaths; अधिदैवतम्, "with
  regard to the gods", is its pair in 1.3.1.
- **1.3.1:** "(the sun)" is supplied; असौ तपति, "that one gives heat", points to it.
- **1.3.2:** "(breath)" and "(sun)" are supplied from Shankara. स्वर is "sound", as in khanda 1.4. Shankara hears a
  word for going in it: the breath of one who dies goes and does not return, while the sun sets and comes back every
  day, and so is प्रत्यास्वर, "returning sound".
- **1.3.3:** प्राणिति as breathing out and अपानिति as breathing in follow Shankara.
- **1.3.5:** अतः is "besides these".
- **1.3.6:** The word उद्गीथ is divided into three sounds. Each is explained by a word it resembles: उत्तिष्ठति (rises
  up), गिरः (words), स्थितम् (stands). वाचः, the plural of the word for speech, is "words" here. उद्गीथ इति is given
  as "ud, gi, tha", here and in 1.3.7: Shankara says it marks the syllables as those of the name Udgitha, apart from
  the syllables of the part that is sung.
- **1.3.7:** अन्तरिक्ष is "the space between" (earth and sky); आकाश, in khanda 1.9, is "space". दोह is what is milked.
  The same promise closes the adhyaya in 1.13.4. एवम् is "in this way" here, since it says how the syllables are to be
  known.
- **1.3.8:** आशीःसमृद्धि: Shankara completes the phrase as "how the fulfillment of a wish comes about is now told".
  उपधावेत् is "turn to", literally run to for refuge; he explains it as holding the thing in thought. The list runs on
  to 1.3.12.
- **1.3.9:** The two phrases in parentheses are supplied from 1.3.8, as Shankara supplies the Saman.
- **1.3.10:** स्तोम, "hymn form", is the set arrangement of verses in a chant of praise.
- **1.3.12:** अभ्याशः is "soon", as Shankara reads it (क्षिप्रम्). The repetition is in the Sanskrit and closes the
  khanda. आत्मानम् is the singer's own self, which Shankara takes as the singer's own person, with name and family
  line.
- **1.4.1:** The same words as 1.1.1.
- **1.4.2:** The name is explained by its sound: छन्दस् (meter) from छादयति (covers).
- **1.4.3:** Shankara takes the verse, the chant and the formula as the rites done with them, and स्वर, "sound", as
  the syllable Om, which 1.4.4 confirms.
- **1.4.4:** ऋचमाप्नोति is "comes to the end of a Rig verse", literally obtains it. अतिस्वरति is "sounds out"; अति may
  be beyond (when the verse is done) or loudly, and Shankara does not explain it.
- **1.4.5:** प्रणौति, "sounds in praise", is the verb behind प्रणव, a name of Om in khanda 1.5. Shankara glosses it as
  "praises" (स्तौति).
- **1.5.1:** प्रणव, "the pranava", is the syllable Om as it is sounded in the rite.
- **1.5.2:** "(son)" and "(sons)" are supplied from Shankara. "This alone" is the sun taken as one. Shankara explains
  पर्यावर्तयात् as dwelling in thought on the rays and the sun as distinct.
- **1.5.4:** "(son)", "(sons)" and "(thinking)" are supplied from Shankara. भूमानम्, "a multitude", stands beside
  प्राणान्, "the breaths". The text has "I shall have" (मे) here where 1.5.2 has "you will have" (ते).
- **1.5.5:** "(Knowing)" is supplied: Shankara calls this the fruit of seeing the two as one. He takes the seat as the
  Hotri priest's own work rightly done. The closing repetition is in the Sanskrit.
- **1.6.1:** "(earth)" is supplied; इयम् is feminine, "this". The word साम is divided into सा and अम, here and to
  1.7.4.
- **1.6.2:** अन्तरिक्ष is "the space between", as in 1.3.7.
- **1.6.5:** परः कृष्णम् is "the deep black", literally black beyond measure.
- **1.6.6:** आप्रणखात् is taken with Shankara, down to and including the tips of the nails.
- **1.6.7:** कप्यास is hard. The line follows Shankara: the seat (आस) of a monkey (कपि), the part it sits on. He
  likens the lotus, very bright, to it, and the eyes to the lotus, and says that because the comparison is made at one
  remove it is not a low one. "(as bright)" is supplied from him. The name उद् is explained by उदित, "risen".
- **1.6.8:** गेष्णौ is "joints", as Shankara reads it (पर्वणी); the word may also mean singers. The words in
  parentheses are supplied from his commentary: the singer of the one named Ud is called Udgatri.
- **1.7.1:** Shankara takes प्राण here as the breath in the nose.
- **1.7.2:** आत्मन् keeps the word "self"; Shankara takes it here as the reflected image seen in the eye (छायात्मा).
  "(the image in the eye)" is supplied from him.
- **1.7.4:** अक्षि, the organ, is "eye"; चक्षुस् is "sight".
- **1.7.5:** "That one" is the golden person in the sun (1.6.6 to 1.6.8). उक्थ, "the uktha", is a recited hymn of
  praise. ब्रह्म is "Brahman"; Shankara takes it here, among the verses and chants, as the three Vedas, and the words
  in parentheses are his.
- **1.7.6:** "Below this" is below the person in the eye, matching "beyond that" in 1.6.8. The vina is a stringed
  instrument. वीणायाम् is a locative, on or with the vina.
- **1.7.7:** "Both" are the person in the eye and the person in the sun, as Shankara says; "(in the sun)" is supplied
  from him.
- **1.7.8:** "(in the eye)" is supplied, the pair of "(in the sun)" in 1.7.7. The sentence runs on into 1.7.9.
- **1.7.9:** The question is put to the one for whom the rite is done. The repetition closes the khanda.
- **1.8.2:** वाचम्, "speech" elsewhere, is "words" here, for what the two men say.
- **1.8.4:** गति, literally "going", is asked in the same words to the end of 1.9.1: "what does it go back to".
  Shankara explains it here as the ground a thing rests on (आश्रय). स्वर is "sound", as in khanda 1.4.
- **1.8.5:** "(the Saman)" is supplied from Shankara. "That world" is heaven, from which, he says, the rain comes.
- **1.8.6:** किल with वै is "surely". विपतिष्यति is "will fall off", here and in khandas 1.10 and 1.11.
- **1.8.7:** "(said Dalbhya)" is supplied from the order of the talk: he now asks and Shilaka Shalavatya answers.
  "(the Saman)" is supplied as in 1.8.5. प्रतिष्ठा, "the foundation", is this earth. वेदानि and विद्धि are from विद्,
  "know", as in 1.8.8.
- **1.8.8:** "(said Shalavatya)" is supplied from the order of the talk.
- **1.9.1:** The speaker who answers is Pravahana Jaivali. "Their" is added for English. अस्तं यन्ति is "go home", the
  words used of the setting sun.
- **1.9.2:** परोवरीयस् is "ever higher and better" each time it comes. "(life)" is supplied from 1.9.3 and 1.9.4,
  where the text names it (जीवनम्); the same words stand in 2.7.2.
- **1.9.3:** एभ्यः is hard: it is read with Shankara as "than these", the lives people commonly live. "(Udgitha)" is
  supplied from the end of the sentence.
- **1.9.4:** "(they will have)" is supplied: the first words finish what Atidhanvan said in 1.9.3. The repetition
  (लोके लोक इति) closes the khanda.
- **1.10.1:** मटची is rare: "thunderbolts" is Shankara's reading, and he adds that the crops were lost and famine
  came; others take it as hail. आटिकी follows Shankara, who explains the word as a girl who does not yet show the
  signs of womanhood; it can also be read as the wife's name, Atiki. "(still)" is supplied. इभ्य is "a rich man";
  Shankara allows a lord or an elephant rider.
- **1.10.2:** कुल्माष is "beans", a poor food; Shankara calls them bad beans.
- **1.10.3:** "(and said)" is supplied. उच्छिष्ट, "leftovers", is what is left from another's meal and touched by it,
  held to be impure.
- **1.10.4:** "(the man asked)" is supplied. कामः is read with Shankara: water can be had as he wishes. Ushasti has
  not eaten yet (he eats in 1.10.5), so अजीविष्यम् is "I would not live", as Shankara reads it.
- **1.10.5:** सुभिक्षा is "given good alms"; Shankara: she had already received food.
- **1.10.7:** वितत, "spread out", is said of a sacrifice that has begun: "under way".
- **1.10.8:** उद्गातॄन् is plural here and means the group of singing priests. The sentence runs on into 1.10.9.
- **1.10.9:** अन्वायत्ता is "attached to", as in 2.9.2 and 3.16.1: the deity on which that part of the chant depends.
- **1.11.1:** भगवन्तम् is "sir", as elsewhere. The sacrificer is the king of 1.10.6.
- **1.11.3:** "(who shall take on)" and "(he said)" are supplied: the Sanskrit has no verb in the first sentence.
  समतिसृष्टाः is "with leave given"; that the leave is Ushasti's is supplied from Shankara (मया).
- **1.11.4:** "(and said)" is supplied. The words quoted are those of 1.10.9.
- **1.11.5:** प्राणमभ्युज्जिहते is literally "rise up toward breath"; the line follows Shankara, who reads it as
  rising out of breath (प्राणादेवोद्गच्छन्ति) when the world is made, as beings enter it when the world ends.
  तथोक्तस्य मया is "once I had told you so". "This deity" stands for ताम्, here and in 1.11.7 and 1.11.9.
- **1.11.6:** The words quoted are those of 1.10.10.
- **1.11.7:** The link is by sound: उच्चैः (high) and गायन्ति (sing), beside उद् and गीथ.
- **1.11.8:** The words quoted are those of 1.10.11.
- **1.11.9:** The link is by sound: प्रतिहरमाणानि (taking to themselves) and प्रतिहार. The repetition closes the
  khanda.
- **1.12.1:** स्वाध्याय is one's own recitation of the Veda. वा is "or"; Shankara takes it as "and", one man with two
  names, since the verb is singular.
- **1.12.2:** Shankara takes the white dog as a deity or a seer who has put on that form.
- **1.12.3:** "(For them)" is supplied. वा is "or", as in 1.12.1.
- **1.12.4:** "(priests)" is supplied from Shankara. The Bahishpavamana is a chant of the soma sacrifice, sung after
  the priests walk in line. संरब्धाः is "holding on to one another"; he says each dog held another's tail in its
  mouth.
- **1.12.5:** The figures ३ and २ in the Sanskrit mark drawn-out vowels in the chant and have no meaning of their own.
  आहरत् is read as a wish, "may he fetch", as Shankara reads it. He takes all the names as names of the sun.
- **1.13.1:** कार after each is "the syllable", since "sound" is kept for स्वर. These are stobhas, syllables sung in a
  Saman to fill out the chant: हाउ, हाइ, अथ, इह and a long ई. They are written as sounds and not translated, though अथ
  (now) and इह (here) are also words.
- **1.13.2:** The sounds are a long ऊ, ए, औहोयि, हिं, स्वर, या and वाक्; the vowels of u and ya are long. That svara,
  ya and vac are stobhas here is Shankara's reading, and it makes twelve before the thirteenth of 1.13.3. विश्वेदेवाः,
  "the All-Gods", are a named group of gods, as in 2.24.1. He takes Viraj as food or as a deity.
- **1.13.3:** अनिरुक्त is "undefined", what cannot be put into words as this or that, and संचर is "shifting", its form
  not fixed; both follow Shankara. स्तोभ is "chant syllable".
- **1.13.4:** The same promise as in 1.3.7. The repetition closes the adhyaya.

Places marked as uncertain, looked at again in the stage 5 review:

- 1.1.9: महिम्ना रसेन has no stated owner or link; given as "by its greatness and by its essence", taking both with
  the syllable.
- 1.2.9: अवित्त्वा may be "not finding" or "not knowing", and the one who departs is not named; followed Shankara for
  "not finding" and for the open mouth.
- 1.3.2: स्वर and प्रत्यास्वर may play on sounding, shining or going; kept "sound" and "returning sound", with
  Shankara's sense of going in the note.
- 1.3.8: आशीःसमृद्धिः stands without a verb; given as a heading, "Now the fulfillment of wishes", as Shankara
  completes it.
- 1.4.4: आप्नोति may be "obtains" (learns) or "gets through"; given as "comes to the end of"; Shankara does not
  explain it.
- 1.5.2: पर्यावर्तयात् is "turn" with the rays as object; given as "turn to the rays", with Shankara's explanation in
  the note.
- 1.6.7: कप्यास is disputed; followed Shankara (a monkey's seat).
- 1.6.8: गेष्णौ may be "joints" or "singers"; followed Shankara (joints), also in 1.7.5.
- 1.8.4: गति may be the ground a thing rests on, its goal or its source; given as "what does it go back to", with
  Shankara's ground (आश्रय) in the note.
- 1.9.3: एभ्यः may be "for them" or "than these"; followed Shankara ("than these", common lives).
- 1.10.1: मटची (thunderbolts, or hail), आटिकी (a name, or a young girl) and इभ्य (a rich man, or an elephant rider)
  are uncertain; followed Shankara for thunderbolts, a young girl and a rich man.
- 1.11.5: प्राणमभ्युज्जिहते is literally "rise up toward breath"; followed Shankara ("rise out of breath").
- 1.12.1: वा (or) between two names with a singular verb; kept "or", with Shankara's one man of two names in the note.
- 1.13.2: अन्नं या वाग्विराट् could also be read as one clause ("food is that speech which is Viraj"); followed
  Shankara, who takes या and वाक् as two chant syllables.

### Adhyaya 2

Terms fixed in this adhyaya: हिंकार, प्रस्ताव, आदि, उद्गीथ, प्रतिहार, उपद्रव, निधन "hinkara, prastava, adi, udgitha,
pratihara, upadrava, nidhana" (Parts of a Saman, in small letters when listed as parts. The Udgitha, with a capital,
only in 2.22.1, where it is the chant as a whole); सामन् "the Saman; saman and asaman in small letters in 2.1.1 to
2.1.3" (The first khanda plays on everyday साम, kindness, against the sung Saman); सम "equal, the same, with (sama)
added" (The play on साम is lost without the Sanskrit word); साधु "good" (One word through khanda 1); धर्म "dharma"
(Kept in 2.1.4 and 2.23.1; no one English word covers both); अन्तरिक्ष "the space between" (As in the Aitareya; keeps
it apart from आकाश, space); द्यौः "the sky" (Kept apart from स्वर्ग लोक, the world of heaven); वायु "air; Vayu where
the god is addressed or owns a chant (2.22.1, 2.24.9)" (The element is air; the god keeps his name. पुरोवात, 2.3.1, is
wind); अग्नि "fire; Agni where the god is addressed or owns a chant (2.22.1, 2.24.5)" (Same rule as वायु); पशु
"animals" (The lists count goats, sheep, cows, horses and the person, so cattle is too narrow); पितरः "ancestors"
(Literally the fathers); परोवरीयः "ever higher and better" (Literally higher than the high and better than the best);
प्रोत "woven into" (The refrain of khandas 11 to 21: ten named chants, then the Saman as a whole); सर्वमायुरेति
ज्योग्जीवति महान्प्रजया पशुभिर्भवति महान्कीर्त्या "reaches the full span of life, lives long, becomes great in
offspring and animals, and great in fame" (Refrain, the same words each time (2.11.2 to 2.20.2)); तद्व्रतम् "that is
the vow" (Refrain); अन्नाद "an eater of food" (Literal; one who has food and can enjoy it); ब्रह्मवर्चस "the radiance
of sacred learning" (ब्रह्म here is the sacred word, so Brahman would mislead. ब्रह्मवर्चसी is radiant with sacred
learning (2.12.2), as in 3.13.3); त्रयी विद्या "the threefold knowledge" (The knowledge of the three Vedas); अन्वायत्त
"attached to" (Refrain of khanda 9); अपराह्ण "the late afternoon" (2.9.6 sets it after a stretch that itself follows
midday); अभितप् "brood over" (As in the Aitareya); ओंकार "the sound Om" (Kept apart from the bare Om); स्वर, ऊष्मन्,
स्पर्श "vowel, sibilant, stop" (The three classes of sounds in 2.22.3 to 2.22.5; ऊष्मन् includes h, and स्पर्श runs
from k to m); यजमान "the sacrificer" (The one for whom the rite is performed); सवन "pressing" (The three soma
pressings of the day); विश्वे देवाः "the All-Gods" (A named group of gods); राज्य, वैराज्य, स्वाराज्य, साम्राज्य
"kingship, wide kingship, self-rule, supreme kingship" (The four chanted words of 2.24.4 to 2.24.13); आत्मन् "self"
(Selves of Indra, Prajapati and Death in 2.22.3; own self in 2.10.1. Where it is only reflexive it is themselves
(2.9.4), myself (2.22.2, 2.22.5) or himself (2.23.1)); ब्रह्म "Brahman" (In 2.23.1 and 2.24.1. In ब्रह्मवर्चस it is
the sacred word, so that compound has its own entry); प्राण "breath" (Breaths in the plural for the powers of 2.7.1
and 2.11.1; प्राणी, 2.11.2, is one who comes to have breath); पुरुष "person" (2.6.1, 2.9.7 and 2.18.1); देवता "deity"
(2.20.1 and 2.20.2; kept apart from देव, god); देव "god" (2.9.5 and 2.22.2; विश्वे देवाः has its own entry); अमृतत्व
"deathlessness" (From अमृत, deathless; 2.22.2 and 2.23.1); उपास् "meditate on" (One phrase throughout); विद् "know"
(एवं विद्वान् is knowing this, and य एवं वेद who knows this. एवम् is in this way where it says how a named chant is
known, as woven into something (2.11.2 to 2.21.2)); तेजस्विन् "brilliant" (तेजस् is brilliance where it is a quality
or a gift, as in 2.14.2; it does not occur here as the element heat); लोक "world" (One word throughout; स्वर्ग लोक is
the world of heaven); भूर्भुवः स्वः "bhuh, bhuvah, svah" (The three utterances, kept as sounds, all three in the same
form (2.23.2)); आपः "waters; water in the phrases of 2.4.2" (One word: the plural where the kinds of water are counted
(2.4.1), the plain singular in die in water and rich in water); अभ्र, मेघ "cloud, rain cloud" (2.15.1 sets the two
side by side, as 5.10.6 does; मेघ is rain cloud also in 2.3.1 and 2.4.1); पर्जन्य "Parjanya" (The god of rain, named;
2.15.1 and 2.15.2, as in adhyayas 3 and 5); स्वाहा "svaha" (The cry at an offering, kept as a sound, in small
letters); उपमन्त्रयते "invites" (2.13.1; as in 5.8.1); अङ्गार "embers" (2.12.1; as in adhyayas 5 and 6).

- **2.1.1:** The khanda plays on two senses of साम: the sung Saman, and kindness or good will. The word is kept, in
  small letters, where people use it in everyday speech; असाम, its opposite, is kept as asaman.
- **2.1.2:** साम्ना and साधुना are glossed by the passage itself: with saman means in a good way. The subject of
  उपागात् is not named; the words "That person" stand for the verb's own subject, and एनम् is him. (Or:) is our
  supply.
- **2.1.3:** बत, a cry of feeling, is given as Ah in both halves. (Or:) is our supply.
- **2.1.4:** धर्माः is kept as dharmas, good qualities and right ways of living; the same word stands in 2.23.1. उप च
  नमेयुः is literally: and would bow down to (that person).
- **2.2.1:** The five parts of a sung Saman keep their Sanskrit names here and throughout: hinkara (the opening hum),
  prastava (the prelude), udgitha (the main chant), pratihara (the response), nidhana (the close). अन्तरिक्ष is the
  space between, the region between earth and sky. ऊर्ध्वेषु, going upward, goes with लोकेषु, so (worlds) is supplied.
- **2.2.2:** आवृत्तेषु, turned back, goes with लोकेषु, so (worlds) is supplied; they are counted downward.
- **2.2.3:** कल्पन्ते with the dative: they are ready and fit for that person. The commentary has both that they
  become able to serve (समर्था भवन्ति) and that they stand in place as things to be enjoyed (भोग्यत्वेन व्यवतिष्ठन्ते,
  leaf n253); the same word is used of the seasons in 2.5.2.
- **2.3.1:** पुरोवात, the wind that runs before the rain (the word can also mean the east wind). उद्गृह्णाति,
  literally it holds up, is the rain stopping.
- **2.3.2:** वर्षयति is causative: makes it rain.
- **2.4.1:** अप्सु is plural and the passage counts several kinds, so waters here for the usual water.
- **2.4.2:** अप्सुमान्: possessed of water.
- **2.5.1:** हेमन्त, the cold season, is given as winter; the passage counts five seasons.
- **2.5.2:** ऋतुमान्: possessed of the seasons.
- **2.6.1:** पशु is animals throughout, the herd that was a household's wealth. The list counts the person (पुरुष)
  among them.
- **2.6.2:** भवन्ति हास्य पशवः: literally, animals are theirs.
- **2.7.1:** परोवरीयः, higher than the high and better than the best, is given as ever higher and better. प्राणेषु, in
  the breaths, covers the powers listed: breath, speech, sight, hearing, mind.
- **2.7.2:** (Life) is supplied from Shankara's commentary, which adds जीवनम् (leaf n259); the same words stand in
  1.9.2. इति तु पञ्चविधस्य closes khandas 2 to 7.
- **2.8.1:** The syllables are the first sounds of the names. The a is the long आ of आदि; (the sound) is our supply.
  The sevenfold Saman adds two parts, the adi (the beginning) and the upadrava (the run toward the close); the
  commentary takes the adi as Om (leaf n260).
- **2.8.2:** The syllables are the first sounds of the names, as in 2.8.1.
- **2.8.3:** दोह is the milk or yield drawn from a cow; speech is pictured as the cow.
- **2.9.1:** समस्तेन is read as समः तेन, the same, therefore; the play is on सम, the same or equal, and साम. (Everyone
  thinks) is our supply for the bare इति. "It faces me" is मां प्रति; on 2.2.1 the commentary says that the sun faces
  every living being (leaf n252).
- **2.9.2:** अन्वायत्त, attached to and depending on. (Form) is supplied from the commentary's रूपम् (leaf n262) and
  is understood through 2.9.8. हिं is the lowing sound of the herd.
- **2.9.3:** प्रस्तुति, praise, echoes प्रस्ताव.
- **2.9.4:** संगववेला, a morning hour, literally the time of bringing the cows together; the commentary also offers
  the gathering of the sun's rays (leaf n263). आदाय आत्मानम्, taking their own self (as the support, says the
  commentary), echoes the आ of आदि; आत्मन् is reflexive here, so themselves.
- **2.9.6:** प्रतिहृताः, held up or held back (the commentary has upward, ऊर्ध्वम्, leaf n264), echoes प्रतिहार. The
  print joins प्रतिहृतानावपद्यन्ते; it is read as प्रतिहृताः न अवपद्यन्ते, as the commentary does (leaf n264). अपराह्ण
  is the late afternoon, here and in 2.14.1.
- **2.9.7:** उपद्रवन्ति, they run to, echoes उपद्रव. The Sanskrit sets कक्षम् and श्वभ्रम्, thicket and hole, side by
  side with no word for or, so (or) is supplied. The इति after them is not carried in the line; the commentary
  explains that they run there as to a place free of fear, भयशून्यमिति (leaf n265).
- **2.9.8:** निदधति, they lay down, echoes निधन, which means both the close of a chant and an end or death. पितरः,
  literally the fathers, is ancestors throughout. The commentary takes तान्निदधति, people lay them down, of the rite
  for ancestors, who are set down on darbha grass, or for whom rice balls are set out (leaf n265).
- **2.10.1:** The syllables counted are those of the Sanskrit names: हिंकार, प्रस्ताव. आत्मसंमित, equal in measure
  within itself or to the self; the commentary gives both, equal in its own parts or equal to the highest self (leaf
  n266), and the line takes the first. तत्समम् again plays on सम and साम.
- **2.10.2:** The verb is supplied from the commentary, which moves one syllable of प्रतिहार to आदि, making three and
  three (leaf n267).
- **2.10.3:** अक्षरम् is both syllable and a word of three syllables. The supply follows the commentary, which says
  the one left over, being an अक्षर, itself counts as three-syllabled (leaf n267).
- **2.10.4:** 3 + 3 + 2 + 4 + 3 + 4 + 3 = 22, the syllables of the seven names.
- **2.10.5:** The commentary quotes the count that makes the sun twenty-first: twelve months, five seasons, three
  worlds, and the sun (leaf n268). नाक is explained there as the place without the absence of joy, so the place of
  joy. आप्नोति is reaches here and in 2.10.6, of a count that comes as far as the sun; of worlds and desires it is
  attains (7.10.2, 8.7.1).
- **2.10.6:** आदित्यस्य जयम् is taken as victory over the sun. The Sanskrit repeats सामोपास्ते at the end to close the
  section; the repetition is carried by the last words.
- **2.11.1:** Khandas 11 to 20 each take one named Saman and say what it is woven into (प्रोत); khanda 21 takes the
  Saman as a whole. The names (Gayatra, Rathantara, Vamadevya and the rest) are kept.
- **2.11.2:** The print has स एवम् with no य, where the later khandas have स य एवम्; (who) is supplied from the
  commentary, which reads य (leaf n269). प्राणी भवति: becomes one who has breath; the commentary explains it as having
  powers that are unimpaired, अविकलकरणः (leaf n269). एवम्, in this way, says how the chant is known, as woven into the
  breaths; so in each khanda through 2.21.2. महामनाः is great in mind here, as a vow; in 6.1.2 it is proud of mind, a
  fault. The closing list of rewards recurs, in the same words, through 2.20.2.
- **2.12.1:** अभिमन्थति is the churning of fire from wood; (the fire sticks) is our supply. The passage gives the
  nidhana twice, उपशाम्यति and संशाम्यति.
- **2.12.2:** ब्रह्मवर्चसिन्, radiant with ब्रह्मवर्चस, the radiance of sacred learning, in the same words as 3.13.3;
  ब्रह्म in it is the sacred word, so Brahman would mislead. आचामेत् is the ritual sipping of water; the commentary
  takes it as eating anything (leaf n270).
- **2.13.1:** ज्ञपयते follows the commentary, तोषयति, pleases (leaf n271); the word can also mean makes known. कालं
  गच्छति is passes the time, with (in union) from its मैथुनेन; पारम् is the end, its समाप्तिम्. प्रति स्त्रीम् as
  facing the woman follows the commentary. The second सह, with, has no noun of its own, so (her) is supplied. The
  other words in parentheses are ours.
- **2.13.2:** मिथुनी भवति: is one of a couple; the commentary says is never without a partner (leaf n272). कांचन is
  feminine, so any woman. The commentary limits the vow to a woman who comes to the man's own bed seeking union, and
  only as part of this meditation, and notes that other texts forbid it elsewhere.
- **2.14.2:** तेजस्विन्, full of तेजस्: brilliant, as in 3.13.1; the word also means heat.
- **2.15.1:** Parjanya is the god of rain; the name is kept here, in 3.13.4, 5.5.1 and 5.22.2. The middle lines repeat
  2.3.1. अभ्र is cloud and मेघ rain cloud, as in 5.10.6.
- **2.15.2:** विरूप, of varied form, echoes the name Vairupa.
- **2.16.2:** विराजति, shines, echoes the name Vairaja. ब्रह्मवर्चस is the radiance of sacred learning, as in 2.12.2.
- **2.17.1:** शक्वर्यः is a feminine plural, the name of a set of verses and their Saman; (verses) is our supply.
- **2.17.2:** लोकी: one who has a world.
- **2.18.1:** रेवत्यः, like शक्वर्यः in 2.17.1, is a feminine plural name; (verses) is our supply.
- **2.19.1:** लोम is the hair of the body.
- **2.19.2:** मज्ज्ञः is translated as it stands, marrow; the commentary takes it as meat, with fish included (leaf
  n278). (At all) follows its सर्वदैव.
- **2.20.2:** सलोकता, सार्ष्टिता and सायुज्य: sharing their world, sharing their prosperity (the commentary has
  समानर्द्धित्वम्, leaf n279), and being joined with them. The commentary reads the three as alternatives, one or
  another.
- **2.21.1:** त्रयी विद्या is the knowledge of the three Vedas. Gandharvas are spirits of the air; the name is kept.
  No Saman is named here: it is the Saman as a whole.
- **2.21.3:** The five sets of three are the five lines of 2.21.1. The commentary takes पञ्चधा as the five parts from
  the hinkara on, and परम् as beyond, apart from these (व्यतिरिक्तम्, leaf n281).
- **2.22.1:** विनर्दि, like the lowing of a bull, and अपध्वान्त, like the sound of cracked bell metal, follow the
  commentary, as does (so one thinks) (leaves n282 and n283). The krauncha is a wading bird, a crane or curlew; the
  name is kept. Agni and Vayu are gods who own a way of singing here, so their names are kept where fire and air would
  mislead. अनिरुक्त, undefined, is explained there as not marked off as like this or that, and निरुक्त, defined, as
  clear.
- **2.22.2:** आगायानि, let me win by singing. स्वधा is the offering made to ancestors; the word is kept, and
  (offering) is our supply. आत्मने is reflexive, so myself (the commentary has मह्यम्, leaf n283). अप्रमत्तः, not
  careless, is given as with care.
- **2.22.3:** That person is the singer; the commentary says the Udgatri priest (leaf n284). आत्मानः, selves, is
  explained there as limbs of the body. ऊष्माणः are the sibilants with h; स्पर्शाः, literally contacts, are the
  consonants from k to m, called stops here.
- **2.22.4:** प्रति पेक्ष्यति, will crush, and प्रति धक्ष्यति, will burn up, answer to प्रति वक्ष्यति, will reply, in
  2.22.3.
- **2.22.5:** इन्द्रे बलं ददानि is literally: let me put strength in Indra. लेशेन, little by little, is slowly in the
  commentary (शनकैः, leaf n285). अनभिनिहित, not pressed into one another. आत्मानम् is reflexive, so myself.
- **2.23.1:** स्कन्ध, a branch or main division; the commentary has divisions (leaf n286). धर्म is kept, as in 2.1.4.
  ब्रह्मचारिन् is the student living the student's life of chastity. आत्मानम् अवसादयन्, wearing out his own self, is
  given with the reflexive. तपस् is "discipline", as in 3.17.4 and 5.10.1; the commentary takes it here as fasts and
  penances (leaf n287).
- **2.23.2:** अभ्यतपत् is from तप्, to heat, the root of तपस्: he warmed them as a bird warms its eggs, so brooded
  over, as in the Aitareya. The three words name earth, the space between and the sky; they are kept as the sounds
  they are here. The commentary explains the verb as contemplation, a तपस् (ध्यानं तपः कृतवान्, leaf n294).
- **2.23.3:** शङ्कु, a pin or peg, is here the stalk that runs through a leaf (पर्णनाल in the commentary, leaf n295).
  ओंकार is the sound Om. The emphatic एव is given with the word "itself"; the last sentence is repeated in the
  Sanskrit.
- **2.24.1:** The sentence runs on into 2.24.2. सवन is a pressing of the soma, three in the day of the rite. विश्वे
  देवाः, a named group of gods, is the All-Gods throughout.
- **2.24.2:** यत् in 2.24.1 is taken as since, and this is its question. तम्, it, is that world; the commentary takes
  it as the means of winning that world (leaf n297). The commentary adds that the line praises the knowledge and does
  not bar one who knows only the rite.
- **2.24.3:** The subject is the sacrificer, as 2.24.5 shows. प्रातरनुवाक is the recitation that opens the day of
  pressing. The Garhapatya is the householder's fire.
- **2.24.4:** A sung line: the figures mark drawn-out vowels, हुम् and आ are sounds, and the word राज्याय is broken up
  by them (रा ... ज्यायो). For kingship follows the commentary, which writes the word whole and says the line is
  addressed to Agni (leaf n298). इति only closes the quotation.
- **2.24.5:** एतास्मि is एता अस्मि, I am one who will go (leaf n298). अग्नये is Agni, the god to whom the homage is
  spoken.
- **2.24.6:** परस्तादायुषः, beyond the span of life: the commentary says having died (leaf n298). परिघ is the bar on
  the door of the world. स्वाहा, svaha, is the cry made with an offering; it is kept as a sound, in small letters. The
  words in parentheses are ours, after the commentary's अहम्.
- **2.24.7:** The Agnidhriya is the fire of the Agnidh priest.
- **2.24.8:** As in 2.24.4, with वैराज्याय, wide kingship, in place of राज्याय.
- **2.24.9:** वायवे is Vayu, the god to whom the homage is spoken, so the name is kept where air would mislead.
- **2.24.10:** See 2.24.6.
- **2.24.11:** The Ahavaniya is the fire into which offerings are made.
- **2.24.12:** As in 2.24.4, with स्वाराज्याय, self-rule. This is the Saman of the Adityas, as 2.24.13 says.
- **2.24.13:** As in 2.24.4, with साम्राज्याय, supreme kingship. The first words, आदित्यमथ वैश्वदेवम्, have no verb;
  the words in parentheses are ours.
- **2.24.14:** विन्दत, find, is plural here, spoken to many gods.
- **2.24.15:** See 2.24.5 and 2.24.6. अपहत, push back, is plural here.
- **2.24.16:** मात्रा, the measure, the true extent. The repeated य एवं वेद closes the adhyaya.

Places marked as uncertain, looked at again in the stage 5 review:

- 2.2.3: कल्पन्ते could also be: the worlds serve or are fit for that person. Chosen: stand ready for, the same in
  2.5.2.
- 2.3.1: पुरोवात can be the east wind or the wind before the rain. Chosen: the wind that comes first.
- 2.7.2: परोवरीयो हास्य भवति has no noun. (Life) is supplied from the commentary.
- 2.9.1: समस्तेन is read as समः तेन (the same, therefore), not as the one word समस्तेन (with the whole).
- 2.9.4: आदायात्मानं is literally: taking themselves. Chosen: hold themselves up. The hour संगव is given by its
  literal sense, the gathering of the cows.
- 2.10.1: आत्मसंमित can be measured within itself, or equal to the self. Chosen: measured by its own self.
- 2.10.2: ततः इह एकम् has no verb. (Move) follows the commentary.
- 2.10.3: त्र्यक्षरं तत्समम् is very terse. Taken, after the commentary, as the word अक्षर counting as three
  syllables.
- 2.11.2: the print has no य after स, so the first clause has no relative word. (Who) is supplied after the commentary
  and the later khandas.
- 2.13.1: ज्ञपयते is makes known, or, with the commentary, pleases. Chosen: pleases (her). कालं गच्छति also follows
  the commentary, passes the time.
- 2.13.2: न कांचन परिहरेत् is translated as it stands; the commentary's narrower sense is in the note only.
- 2.19.2: मज्ज्ञः is marrow by the word, meat (and fish) by the commentary. Chosen: marrow.
- 2.21.3: ज्यायः परमन्यत् can be divided as nothing greater, nothing else beyond. Chosen, with the commentary: nothing
  else is greater than these or beyond these.
- 2.22.1: the opening is a first-person line with no speaker named; the sound names विनर्दि and अपध्वान्त rest on the
  commentary.
- 2.22.5: लेशेनानभिनिहिताः: लेशेन is slowly (commentary) or slightly. Chosen: slowly, without being run together.
- 2.24.2: तम् is the world (chosen) or, with the commentary, the means of winning it.
- 2.24.4, 2.24.8, 2.24.12, 2.24.13: the kingship words are broken up by chant sounds and printed with ज्यायो for
  ज्याय. राज्याय rests on the commentary (leaf n298); वैराज्याय, स्वाराज्याय and साम्राज्याय are restored the same
  way.
- 2.24.6, 2.24.10, 2.24.15: अत्र यजमानः परस्तादायुषः has no verb. (I) and (shall come) are supplied.

### Adhyaya 3

Terms fixed in this adhyaya: आत्मन् "self" (the self is "it"); ब्रह्म "Brahman" (ब्रह्मा in 3.11.4 is the god Brahma);
प्राण "breath"; पुरुष "person" ("Person" in the verse of 3.12.6); देव "god"; अमृत "deathless"; उपास् "meditate on";
विद् "know" (विजानाति in 3.13.8, of warmth felt by touch, is also "knows"; elsewhere विज्ञा is "understand"); लोक
"world"; आकाश "space" (अन्तरिक्ष is "the space between"); तेजस् "brilliance (3.1.3 and its repeats, 3.13.1)" (here a
quality or a gift, beside glory and strength; "heat" is kept for the element beside water and food; तेजस्वी is
"brilliant"); रस "essence; "taste" in सर्वरसः (3.14.2, 3.14.4)" (the honey drawn from each Veda, also 3.5.4; beside
"scent" it is what is tasted); यशस् "glory" (kept apart from कीर्ति); कीर्ति "fame" (3.13.4 and 3.18 name it beside
यशस्); इन्द्रिय "vigor" (in the list of 3.1.3, beside वीर्य); वीर्य "strength" (the same list); अन्नाद्य "food to eat"
(matches अन्नाद "an eater of food"); अभितप् "brood over" (as in Aitareya 1.1.4); मधुनाडी "honey channel" (the passages
of the comb); मधुकृत् "honey maker" (literal; the bees); आदेश, आदिष्ट "teaching, taught" (3.5.1, 3.18.1, 3.19.1);
गुह्य "secret" (3.5.1 and 3.5.2, of the teachings (आदेशाः); kept apart from उपनिषद् "hidden teaching"); इतिहासपुराण
"history and ancient lore" (3.4.1; the word returns in adhyaya 7); ऋग्वेद, यजुर्वेद, सामवेद "Rigveda, Yajurveda,
Samaveda" (one word each, and so Atharvaveda in the note on 3.4.1; ऋचः is "the Rig verses", यजूंषि "the Yajus
formulas", सामानि "the Samans"); आपः "waters (3.1.2 to 3.5.1 only)" (departure from "water": the refrain has the
plural ताः); स्वाराज्य "self-rule" (3.6.4 to 3.10.4); आधिपत्य "lordship" (3.6.4 to 3.10.4); भूत "that has come to be;
plural "beings"" ("being" is kept for सत्); पाद "quarter" (of Brahman, 3.12.6 and 3.18, as in 4.5 to 4.8; the word
also means "foot"); चतुष्पदा "of four feet" (3.12.5, of the meter); श्री "prosperity" (3.12.9 and 3.13.2); व्युष्टि
"luster" (3.13.4); ओजस् "might" (3.13.5); महस् "greatness" (3.13.5); दिव्, द्यौः "sky" (स्वर्ग is "heaven"); स्वः
"heaven (3.17.7); svah as an utterance (3.15)" (the verse against the sacred utterance, which stands with bhuh and
bhuvah); वायु "air; "wind" in 3.15.2" (there it is the calf born of the directions); अग्नि "fire; "Agni" in 3.6"
(there he stands beside Indra, Varuna and Soma); दिशः "directions" (as in Aitareya 1.1.4); क्रतु "purpose" (as in
Aitareya 3.1.2); संकल्प "resolve" (3.14.2, "whose resolve is true", as in 8.1.5; as in Aitareya 3.1.2); कोश "chest"
(3.15); सवन "pressing" (morning, midday and third); प्रपद् "take refuge in" (3.15); दीक्षा "rite of consecration"
(3.17.1); दक्षिणा "gift to the priests" (3.17.4); अवभृथ "closing bath" (3.17.5); अध्यात्मम् "with regard to the self"
(3.18; the same words in adhyayas 1 and 4); अधिदैवतम् "with regard to the gods" (3.18; the same words in adhyayas 1
and 4); असत् "non-being" (3.19.1, against सत् "being"; as in 6.2.1); उपनिषद् "hidden teaching" (a common noun in
3.11.3); अन्वायत्त "attached to" (3.16.1, 3.16.3, 3.16.5; as in 2.9.2 to 2.9.8); य एवं वेद, एवं विद्वान् "who knows
this, knowing this" (एवम् after a pronoun is not given a word of its own; "in this way" stays where एवम् says how a
named thing is known (3.6.3, 3.11.3, 3.13.6, 3.15.2)); पर्जन्य "Parjanya" (the god of rain, 3.13.4; as in adhyayas 2
and 5); मेघ "rain cloud" (3.19.2; as in 2.15.1 and 5.10.6); समुद्र "sea" (3.19.2; as in adhyayas 2, 4 and 6);
उपव्याख्यान "further explanation" (3.19.1; the words of 1.1.1); अभ्याशः "soon" (3.19.4; as in 1.3.12, 2.1.4 and
5.10.7).

- **3.1.1:** तिरश्चीनवंश is the beam lying crosswise from which the comb hangs. अपूप is literally a cake; "honeycomb"
  follows Shankara (मध्वपूप), who pictures it hanging from the beam of the sky. पुत्राः is literally "sons"; "brood"
  follows Shankara, who takes them as the young of the bees (भ्रमरपुत्राः) lying in the cells. He takes मरीचयः as the
  water that the sun has drawn up into its rays.
- **3.1.2:** मधुनाड्यः is "honey channels"; Shankara explains them as the holes of the comb that hold the honey.
  मधुकृतः is "honey makers", that is, the bees. Shankara takes the waters as the Soma, ghee and milk poured in the
  rite, called deathless because they serve for deathlessness and are full of juice: in the picture they stand where
  the nectar of the flower stands. आपः is "waters" here, plural, because ताः points to it; elsewhere it is "water".
  The closing words ता वा एता ऋचः are the subject of the verb in 3.1.3, so the line is left open and its last sentence
  runs on into 3.1.3.
- **3.1.3:** The line begins with its verb: the subject, "These Rig verses", stands at the end of 3.1.2. तेजस् is
  "brilliance" in this list and in 3.13.1, because it stands among gifts such as glory and strength, where "heat"
  would mislead. रसः is "essence". The same sentence recurs in 3.2.2, 3.3.2, 3.4.2 and 3.5.2.
- **3.1.4:** The subject is the essence of 3.1.3. अभितः is "around"; it can also mean "beside". The same sentence
  recurs in 3.2.3, 3.3.3 and 3.4.3 with another color.
- **3.4.1:** अथर्वाङ्गिरसः are the verses of the Atharvaveda, named after the seers Atharvan and Angiras.
  इतिहासपुराणम् is "history and ancient lore"; the pattern of the other khandas would lead one to expect the
  Atharvaveda as the flower, and the text names this instead.
- **3.4.3:** परं कृष्णम् is black in the highest degree, set against the plain कृष्णम् of 3.3.3.
- **3.5.1:** Shankara takes ब्रह्म here as the sound Om (प्रणव), because the context is of words, and the secret
  teachings (गुह्या आदेशाः) as rules and meditations to be kept hidden. The line keeps the word of the text.
- **3.5.3:** क्षोभत इव: the इव is kept as "seems to".
- **3.5.4:** एते, "these", are the five forms of the sun just described. "(essences)" is supplied from the first half
  of the passage, which has the same pattern; Shankara takes the red and the other forms as the deathless ones of the
  deathless Vedas.
- **3.6.1:** "(essence)" is supplied with अमृतम् from 3.5.4, here and through 3.10.3. The first is the red form of
  3.1.4, and the other four follow in order. अग्नि is "Agni" in 3.6, where he stands beside Indra, Varuna and Soma as
  a god; elsewhere in this adhyaya it is "fire". एव is taken with the seeing, "by just seeing", here and in the
  passages that repeat the words, with Shankara on 3.6.3 (दर्शनमात्रेण); it could also be "by seeing this very".
- **3.6.2:** Repeated word for word in 3.7.2, 3.8.2, 3.9.2 and 3.10.2. Shankara reads the entering as resting when it
  is not the time to enjoy, and the rising as becoming eager again when the time comes; the line keeps the plain
  sense.
- **3.6.3:** एवम् is "in this way" here, in 3.11.3, 3.13.6 and 3.15.2, since it says how a named thing is known.
- **3.6.4:** स्वाराज्यम् is "self-rule". पर्येता is literally "will go around"; Shankara explains it as going all
  round and then as obtaining (अधिगच्छति), and "will hold" fits the length of time named. The genitive वसूनाम् can
  mean lordship over the Vasus or the lordship that is theirs; "of" leaves both open.
- **3.7.4:** Each period in 3.7 to 3.10 is twice the one before it, with the sun rising in a new direction each time.
- **3.10.1:** ब्रह्मणा मुखेन: the form can be ब्रह्म (Brahman) or ब्रह्मा (Brahma). "Brahman" is chosen because the
  fifth essence comes from ब्रह्म in 3.5.1. The other four mouths (Agni, Indra, Varuna, Soma) are gods, which speaks
  for Brahma; the commentary has nothing on the passage.
- **3.11.1:** The subject is the sun. एकलः is "alone". Shankara takes ततः as "after that", when the time of helping
  living beings is over, and the middle as the sun's own self.
- **3.11.2:** न वै तत्र is taken as a sentence of its own, as Shankara takes it: he has the verse spoken by one who
  has come from the world of Brahman and is asked whether the sun turns day and night there too; "(so)" is supplied
  from him. मा विराधिषि ब्रह्मणा is "may I not fall away from Brahman", again with Shankara (may I not fail to reach
  Brahman).
- **3.11.3:** The subject of rises and sets is the sun. ब्रह्मोपनिषदम् is "hidden teaching of Brahman", उपनिषद् being
  a common noun here; Shankara glosses it as the secret of the Veda. सकृद्दिवा is "day once and for all"; Shankara
  says "always day".
- **3.11.4:** ब्रह्मा in the first sentence is the god Brahma; ब्रह्म in the second is Brahman, which Shankara
  explains as the knowledge of Brahman.
- **3.11.5:** The sentence runs on into 3.11.6. अन्तेवासिन् is a student who lives with the teacher. प्रणाय्य is
  "worthy", with Shankara (योग्य).
- **3.11.6:** "(earth)" is supplied from Shankara for the feminine इमाम्; he takes अद्भिः परिगृहीताम् as ringed by the
  oceans. अस्मै, "him", is the teacher. "(he should say)" is supplied for इति; Shankara reads the last words as the
  reason, repeated for respect.
- **3.12.1:** The Sanskrit plays on the name: गायति, "sings", and त्रायते, "protects", together sound out गायत्री.
  Shankara reads वाग्वा इदं सर्वं भूतम् as a statement of its own, "speech is all this that has come to be", and then
  gives the reason: speech names every being and protects it. "(all this)" is supplied from him. भूतम् is "that has
  come to be", because "being" is kept for सत्.
- **3.12.5:** Shankara gives the four feet as those of the meter, six syllables each, and the six kinds as speech,
  what has come to be, earth, body, heart and breath. चतुष्पदा is "of four feet", because these are the feet of a
  meter; पाद of Brahman is "quarter".
- **3.12.6:** The verse is a form of Rigveda 10.90.3 (reference from memory, to be checked). "It" is, for Shankara,
  Brahman under the name of the Gayatri; अस्य could also be "his", of the Person. पाद is "quarter", here and in 3.18,
  because it is said of Brahman; it is also the word for "foot", and so takes up the four feet of 3.12.5. "Person" has
  a capital because the verse names the one who is greater than all beings.
- **3.12.7:** The Sanskrit sentence runs on into 3.12.8, and 3.12.8 into 3.12.9; the colon marks the join.
- **3.12.9:** अप्रवर्ति is literally "not moving forth"; the same word describes the space and the prosperity (श्री),
  so one English word is used for both.
- **3.13.1:** देवसुषयः are "openings of the gods", the doors of the heart. तेजस् is "brilliance" here, as in 3.1.3,
  because the one who knows becomes तेजस्वी, "brilliant". प्राङ् is "eastern", and could also be "front".
- **3.13.4:** Parjanya is the god of rain; the name is kept, as in 2.15.1, 5.5.1 and 5.22.2. व्युष्टि is literally
  "shining forth", as of dawn; "luster" follows Shankara, who explains it as beauty of the body.
- **3.13.5:** महस् is "greatness", with Shankara (महत्त्वात्).
- **3.13.6:** वीर is "a hero"; it can also mean a strong son.
- **3.13.7:** विश्वतः पृष्ठेषु and सर्वतः पृष्ठेषु are literally "on the backs of all" and "on the backs of
  everything"; पृष्ठ is also a height, as in Mundaka 1.2.10, and "above" follows Shankara (उपरि). अनुत्तमेषु is "which
  have none higher".
- **3.13.8:** "It" is the light within of 3.13.7. चक्षुष्यः and श्रुतः answer दृष्टम् and श्रुतम्: the one who knows
  is good to see, and is heard of, that is, well known. विजानाति, "understands" elsewhere, is "knows" here, because
  what is known is warmth felt by touch.
- **3.14.1:** तज्जलान् is kept as a word. The words in parentheses are from Shankara, who divides it as तत् with ज
  (born), ल (dissolves) and अन् (breathes). क्रतु is "purpose", as in Aitareya 3.1.2; Shankara explains it as firm
  resolve. इतः प्रेत्य, "after going on from here", is after death.
- **3.14.2:** The passage is a string of descriptions that lead into एष म आत्मा, "this self of mine", in 3.14.3, hence
  the closing colon. सत्यसंकल्पः is "whose resolve is true", as in 8.1.5: what it resolves comes true. अभ्यात्तः is
  "reaching through", with Shankara (अभिव्याप्तः). अनादरः is "without concern", literally "without regard"; Shankara
  explains it as free of agitation (असंभ्रमः), since one who has everything has nothing to be eager for.
- **3.14.4:** अभिसंभवितास्मि is "I shall reach", and can also mean "I shall become one with". The words from यस्य
  describe the one who holds this thought with certainty and without doubt; "(does reach it)" is supplied from
  Shankara. The name is said twice in the text.
- **3.15.1:** "(treasure)" is supplied from वसुधानः later in the passage.
- **3.15.2:** The four names mean the offering ladle (जुहू), the enduring one (सहमाना), the queen (राज्ञी) and the
  prosperous one (सुभूता). वायु is "wind" here, because it is born from the directions; elsewhere it is "air".
  पुत्ररोद is weeping over a son; "(in mourning)" follows Shankara, who says it means the son does not die.
- **3.15.3:** अमुना stands where a name is to be spoken. Shankara says that the father speaks his son's name three
  times each time, and that the prayer is for the son's long life. भूः, भुवः and स्वः are the three sacred utterances
  and are kept as sounds; 3.15.5 to 3.15.7 explain them.
- **3.15.7:** The repeated तदवोचम् closes the khanda and is kept as a last sentence.
- **3.16.1:** सवन is a pressing of the Soma, three in a day. The reason plays on the name: वसवः and वासयन्ति, "make
  dwell".
- **3.16.2:** उपतपेत् is "afflict", used of illness; अगदः at the end is "free of illness". The same passage recurs in
  3.16.4 and 3.16.6 with the names changed.
- **3.16.3:** The reason plays on the name: रुद्राः and रोदयन्ति, "make weep".
- **3.16.5:** The reason plays on the name: आदित्याः and आददते, "take to themselves". The three spans make 116 years,
  the number of 3.16.7.
- **3.16.6:** आयुः is "life"; "(full)" follows Shankara, who takes it as the whole 116 years. This passage has हैव
  where 3.16.2 and 3.16.4 have ह, hence "indeed".
- **3.16.7:** "(illness)" is supplied from Shankara (हे रोग). षोडशं वर्षशतम् is a hundred years and sixteen.
- **3.17.1:** The sacrifice that is a person continues from 3.16. दीक्षाः are the hardships by which the sacrificer is
  made ready.
- **3.17.2:** उपसदैः एति is "goes with", that is, becomes like. The Upasads are the days after the consecration, when
  the sacrificer may take milk; Shankara says they bring some ease.
- **3.17.3:** जक्षति is "feasts", to set it apart from अश्नाति, "eats", in 3.17.2. स्तुतशस्त्र are the hymns chanted
  and recited at the pressing; Shankara says the likeness is that both have sound.
- **3.17.4:** दक्षिणा is the gift the sacrificer gives to the priests; here five ways of living take its place.
- **3.17.5:** सोष्यति and असोष्ट are said both of a mother giving birth and of a sacrificer pressing the Soma, and the
  passage rests on that double sense, as Shankara explains; "bring forth" tries to serve for both, and the words in
  parentheses are from him. अवभृथ is the bath that ends a sacrifice.
- **3.17.6:** उक्त्वा and उवाच both have Ghora as their subject, so the teaching is his; the names Ghora and Krishna
  are repeated in the line to keep the two apart. अपिपास एव स बभूव is taken of Krishna, with Shankara, who explains it
  as free of thirst for any other knowledge. He takes प्रतिपद्येत, "take up", as "recite". प्राणसंशितम् is "breath
  made fine" with Shankara; the words could also mean "sharpened by breath". The Sanskrit does not name the one
  addressed as "you"; Shankara takes it as the breath that is in the sun.
- **3.17.7:** Only the opening of the first verse is printed, आदित्प्रत्नस्य रेतसः; "(they see the light)" is supplied
  from Shankara, who explains the whole verse. The two verses are Rigveda 8.6.30 and a form of 1.50.10 (references
  from memory, to be checked). स्वः is "heaven"; Shankara takes it as "our own" (स्वम्), the light in our heart.
- **3.18.1:** अध्यात्मम् is "with regard to the self", the person and the body; अधिदैवतम् is "with regard to the
  gods". "(one should meditate on)" is carried over from the first half, as Shankara carries उपासीत.
- **3.18.2:** पाद of Brahman is "quarter", as in 3.12.6 and in 4.5 to 4.8; the word also means "foot".
- **3.18.3:** चतुर्थः is "the fourth" in all four passages, 3.18.3 to 3.18.6, each quarter being called so in its
  turn, that is, one of the four. तपति is "glows", and also means "gives heat".
- **3.19.1:** The words असदेवेदमग्र आसीत् return in 6.2.1, and "(world)" is supplied as there. उपव्याख्यानम् is
  "further explanation", as in 1.1.1. असत् is "non-being" and सत् "being". The text sets तत्सदासीत्, "that was being",
  straight after असदेव, and the line leaves the two side by side; Shankara says that "non-being" means the world
  before name and form were unfolded, and "being" the first stir toward them. He explains समभवत् as a sprouting.
- **3.19.2:** समेघो is printed as one word and read so: "with the rain clouds", describing नीहारः, "mist". जरायु and
  उल्ब are the outer and inner coverings of an unborn creature.
- **3.19.3:** उलूलवः are cries of joy, here "cheers"; Shankara takes the word as describing the shouts,
  "wide-sounding". प्रत्यायनम् is "returning"; Shankara takes it as the setting, or as the sun's coming back again and
  again. कामाः is "desires"; Shankara takes them as the things desired.
- **3.19.4:** अभ्याशः is "soon", with Shankara (क्षिप्रम्). घोषाः is "shouts", as in 3.19.3; good sounds of any kind
  may be meant. उप निम्रेडेरन् is "bring delight", with Shankara (उपसुखयेयुः).

Places marked as uncertain, looked at again in the stage 5 review:

- 3.1.2: the last words ता वा एता ऋचः belong to the verb in 3.1.3; the line is left open and runs on into 3.1.3.
- 3.1.2 to 3.5.1: ता अमृता आपः can be "those are the deathless waters" or "those waters are deathless"; the first was
  chosen.
- 3.5.1: ब्रह्म is "Brahman"; Shankara takes it as the sound Om.
- 3.6.1 and its repeats: एव is taken with the seeing ("by just seeing") with Shankara; it could go with एतत्, "this
  very".
- 3.10.1 and 3.10.3: ब्रह्मणा can be Brahman or Brahma; "Brahman" was chosen, from 3.5.1.
- 3.11.2: न वै तत्र is read as its own sentence, and विराधिषि ब्रह्मणा as falling away from Brahman, both with
  Shankara.
- 3.13.7: विश्वतः पृष्ठेषु सर्वतः पृष्ठेषु is "on the heights above all, on the heights above everything", with
  Shankara; literally "on the backs of".
- 3.14.1: तज्जलान् is kept as a word, with Shankara's explanation in parentheses.
- 3.14.2 and 3.14.4: अभ्यात्तः follows Shankara; अनादरः is given in its plain sense, "without concern".
- 3.14.4: यस्य स्यादद्धा न विचिकित्सास्ति has no main clause; "(does reach it)" is supplied from Shankara.
- 3.15.3: अमुना is a placeholder for the son's name, known only from Shankara; given as "such a one".
- 3.17.5: the double sense of सोष्यति and असोष्ट cannot be carried fully; "bring forth" was chosen and the note
  explains it. पुनरुत्पादनम् is "being brought forth again".
- 3.17.6: Ghora is taken as the one who speaks the teaching and Krishna as the one who became free of thirst; this and
  the sense of प्राणसंशितम् ("breath made fine") follow Shankara.
- 3.17.7: only the opening of the first verse is printed and it cannot be construed alone; the verb and object are
  supplied from Shankara. स्वः is "heaven" against Shankara's "our own".
- 3.19.1: तत्सदासीत् directly after असदेवेदमग्र आसीत् is left as it stands: "That was being."
- 3.19.2: समेघो, printed as one word, is read as "with the rain clouds", describing the mist.
- 3.19.3: प्रत्यायनम् is "returning"; Shankara also allows "setting".
- 3.19.4: निम्रेडेरन् is a rare verb; "bring delight" follows Shankara.

### Adhyaya 4

Terms fixed in this adhyaya: वायु "air" (as in the Aitareya; also what "blows" in 4.16.1); संवर्ग, संवृङ्क्ते "the
gatherer, gathers in" (one root, one English word); अप्येति "goes into" (of fire, sun, speech and the rest passing
into air or breath); अधिदैवतम्, अध्यात्मम् "with regard to the gods, with regard to the self" (the paired headings of
a teaching; the same words in adhyayas 1 and 3); हंस "swan" (as in the library's other texts); मद्गु "diver bird" (a
water bird that dives); सोम्य "my dear" (as in the Prashna); भगवः, भगवान्, भोः "sir" (respectful address, to a teacher
and to others); भवति "lady" (respectful address to a woman (4.4.1)); आचार्य "teacher"; ब्रह्मचारिन्, अन्तेवासिन्
"student, resident student" (ब्रह्मचारिन् is one living the student's life of chastity; अन्तेवासिन् (4.10.1), one who
lives with the teacher, as in 3.11.5); गोत्र "family line"; क्षत्तृ "attendant" (the king's servant); कृत "the Krita
throw" (the winning throw at dice); आवसथ "lodging house" (4.1.1 only); निष्क "gold necklace" (an ornament of gold);
पाद "quarter" (of Brahman; the word also means foot); कला "part" (four to each quarter, sixteen in all; also "part" in
the Prashna); प्रकाशवान्, अनन्तवान्, ज्योतिष्मान्, आयतनवान् "the Shining, the Endless, the Luminous, the One with a
Dwelling" (names of the four quarters); प्रतिजज्ञे "acknowledged" (of an answer that admits something); समिध् "fuel
stick"; गार्हपत्य, अन्वाहार्यपचन, आहवनीय, दक्षिणाग्नि "the Garhapatya, Anvaharyapachana, Ahavaniya and southern fires"
(names of the sacred fires; the second and the last are the same fire); सर्वमायुरेति, ज्योग्जीवति "reaches the full
span of life, lives long" (recurring promise); पापकृत्या, पापं कर्म "evil action" (पापीयान् is "worse off" in 4.16.3,
set against श्रेयान्, "better off", in 4.16.5); विराज् "Viraj" (kept as a name); वाम "lovely thing" (in the names of
4.15.2 and 4.15.3); अभय "the fearless"; ब्रह्मा (ऋत्विज्) "the Brahma priest" (the overseeing priest, 4.16 and 4.17;
always with "priest", so that he is not taken for the god); होतृ, अध्वर्यु "the Hotri priest, the Adhvaryu priest" (on
the pattern of the Udgatri priest); ऋत्विज्, यजमान "priest, sacrificer"; वर्तनी "track" (of the sacrifice: mind and
speech); रिष्यति, विरिष्ट, संदधाति "comes to harm, harm, mends" (संदध्यात् is "join" in 4.17.7, of metals); अभ्यतपत्
"brooded over" (as in the Aitareya); रस, वीर्य "essence, strength"; भूः, भुवः, स्वः, स्वाहा "bhuh, bhuvah, svah,
svaha" (the three utterances and the offering call, kept as sounds); दिश्, आदित्य, सूर्य, विद्युत् "direction, the
sun, the sun, lightning"; आत्मन् "self" (the self is "it"; "he" only in 4.3.7, where the words describe a god;
महात्मनः is "great ones" in 4.3.6); ब्रह्म "Brahman" (ब्रह्मा, the priest, is "the Brahma priest"); प्राण "breath"
(प्राणाः, "breaths", for speech, sight, hearing and mind in 4.3.4); पुरुष "person" (अवरपुरुषाः is "descendants"
(4.11.2, 4.12.2, 4.13.2)); देवता, देव "deity, god" (two words kept apart); अमृत "the deathless" (4.15.1); उपास्
"meditate on" (of a deity, the quarters of Brahman and the fires); विद् "know" ("find" in 4.1.7 and 4.1.8, "learned"
for विदिता in 4.9.3); विज्ञा "understand" (4.10.5); अनुशास्, प्रब्रू "teach" (अप्रोच्य in 4.10.2 is "without telling",
since it takes in any word at all); आकाश, ख "space" (ख is kept as a sound in 4.10.4, with its sense in parentheses in
4.10.5); अन्तरिक्ष "the space between" (between earth and sky (4.6.3, 4.17.1), kept apart from आकाश, "space"); लोक
"world" (भुवन is also "world", in 4.3.6); ऋचः, यजूंषि, सामानि "the Rig verses, the Yajus formulas, the Samans" (4.17.2
to 4.17.6); प्रजाः "the people, creatures" ("the people" who do good in 4.1.4 and 4.1.6; "creatures" in 4.3.7, of all
that is begotten); अरे "man, my man" (varies with the speaker: "come now" between swans (4.1.3), "my good man" for
अङ्गारे (4.1.5), "my man" (4.1.7), "man" (4.1.8)); एवं विद्वान्, य एवं वेद "knowing this, who knows this" (एवम् after
a pronoun is not given a word of its own; the same in every adhyaya); अभिसंभवन्ति "go into" (4.15.5: "into" at every
step of the path, as in 5.10.1 to 5.10.4); समुद्र "sea" (4.6.3; as in adhyayas 2, 3 and 6).

- **4.1.1:** जानश्रुतिः पौत्रायणः is kept as a name; Shankara explains it as the son of Janashruta and a
  great-grandson (a son's grandson). आवसथ is "lodging house" here, a place where travelers come and stay (Shankara);
  it is "dwelling" in Aitareya 1.3.12.
- **4.1.2:** समं दिवा is "equal to the sky"; Shankara also allows "equal to the day". मा प्रधाक्षीः is a second person
  verb ("do not burn"); the line follows Shankara, who takes the light as what burns (मा दहतु). He hears in the name
  Bhallaksha a taunt about poor sight.
- **4.1.3:** सयुग्वन् is "with the cart" (Shankara: one who goes about with a cart, गन्त्री). "(The first asked:)" is
  from the commentary; the Sanskrit does not mark the change of speaker.
- **4.1.4:** कृताय is the Krita, the highest throw at dice, marked with four; the "lower throws" (अधरेयाः) are those
  marked with three, two and one, which Shankara says are contained in it. The compound कृतायविजिताय is read as he
  reads it, "to the Krita throw that has won". "(too)" gives his sense: anyone else who knows what Raikva knows is
  meant as well. "(He answered:)" is from the commentary.
- **4.1.5:** "(of me)" and the attendant as the second speaker are from the commentary, which also allows another
  sense: go and speak to Raikva for me. क्षत्तृ is "attendant", the servant who waits on the king.
- **4.1.6:** The same words as 4.1.4. Shankara says Janashruti answers here by repeating what Bhallaksha said.
- **4.1.7:** Shankara takes the place as a lonely one, such as a forest or a river bank, and "Brahmin" as one who
  knows Brahman (ब्रह्मविदः), given in parentheses in the line. नाविदम् is "I did not find", from विद् in the sense
  "find", not "know".
- **4.1.8:** पामन् is an itching disease of the skin. The figure ३ in अरा३ marks a drawn-out call; Shankara hears
  disregard in it. अविदम् is "I have found", as in 4.1.7.
- **4.2.1:** निष्क is an ornament of gold; "necklace" fits हार in 4.2.3. The sentence runs on into 4.2.2.
- **4.2.3:** हारेत्वा is read as Shankara reads it, a carriage (इत्वा) together with a necklace (हार). शूद्र is said
  to a king; Shankara reports that teachers derive it here from grief (शुच्), or take it as a rebuke for trying to get
  knowledge by wealth alone, and says it is not meant of his birth. He also reports others who say Raikva spoke in
  anger because the gift was small.
- **4.2.4:** The wife is the daughter of 4.2.3, brought to be Raikva's wife (Shankara).
- **4.2.5:** आजहार is third person in form; Shankara takes it as a polite "you have brought" (भवान्), and "these" as
  the cows. He takes मुख, "face", as the doorway by which knowledge is received, and उपोद्गृह्णन् as "knowing" it to
  be so; the line keeps the plain words. "(the villages)" and "(given)" are from the commentary: the king gave Raikva
  the villages where he lived. The teaching itself begins at 4.3.1.
- **4.3.1:** संवर्ग is "the gatherer", from the same root as संवृङ्क्ते, "gathers in" (4.3.2): that which takes other
  things up into itself.
- **4.3.3:** अध्यात्मम् is "with regard to the self", the embodied person, set against अधिदैवतम्, "with regard to the
  gods", in 4.3.2.
- **4.3.4:** The "breaths" (प्राणाः) are speech, sight, hearing and mind, named in 4.3.3.
- **4.3.5:** ब्रह्मचारिन् is "student", one living the student's life of chastity (ब्रह्मचर्य).
- **4.3.6:** The four are those gathered in: fire, sun, moon and water by air, and speech, sight, hearing and mind by
  breath (4.3.1 to 4.3.3). कः is read as a question, as some do in Shankara's report; he himself takes it as a name of
  Prajapati, called Ka. भुवन is "world" here, as लोक is elsewhere.
- **4.3.7:** ब्रह्मचारिन्नेदम् is divided as Shankara divides it, ब्रह्मचारिन् आ इदम्, "this we meditate on"; he
  reports that others divide it न इदम्, "this we do not meditate on" (they meditate on the highest Brahman). अनसूरि is
  a double negative, "not unwise". The self here is "he", not "it", because the words describe the one god of 4.3.6.
  दत्त is a plural command; "(To the servants:)" is from Shankara (भृत्यान्).
- **4.3.8:** The two fives are air with fire, sun, moon and water, and breath with speech, sight, hearing and mind
  (Shankara). The Krita throw, with the four, three, two and one it contains, also makes ten. विराज् is kept as a
  name; Shankara explains it as the meter of ten syllables, which scripture calls food.
- **4.4.1:** भवति is the respectful form of address to a woman, here his mother. गोत्र is "family line", the line a
  teacher would ask about.
- **4.4.2:** बह्वहं चरन्ती परिचारिणी is given in its plain sense, a serving woman much on the move; the text says
  nothing more about the father.
- **4.4.4:** The mother's words are repeated from 4.4.2 and are translated the same way.
- **4.4.5:** The fuel stick (समिध्) is what a new student brings to the teacher. उप नेष्ये, "I will take you as my
  student", is the word for the formal initiation (उपनयन), as in 5.11.7. Shankara's reason for the first sentence is
  that Brahmins are straightforward by nature and others are not; the text itself says only that he did not depart
  from the truth. The sentence runs on into 4.5.1.
- **4.5.1:** The figure ३ after Satyakama's name here, and in 4.6.2, 4.7.2, 4.8.2, 4.9.1 and (after Upakosala) 4.14.1,
  marks a call with the vowel drawn out.
- **4.5.2:** पाद is "quarter" (also "foot") and कला "part": four quarters of four parts each, told in turn by the
  bull, the fire, the swan and the diver bird, make sixteen.
- **4.6.1:** The speaker is the bull of 4.5.
- **4.6.4:** अनन्तवान् is "endless" both of the quarter and of the one who meditates on it.
- **4.8.1:** मद्गु is a water bird that dives.
- **4.8.3:** आयतनवान् is "having a dwelling"; आयतन is "dwelling", as in the Aitareya.
- **4.9.2:** मे कामे is read as Shankara reads it, "according to my wish".
- **4.9.3:** एतदेव is the same knowledge of the sixteen parts that the bull, the fire, the swan and the diver bird had
  told (Shankara). विदिता is "learned" here, since the knowledge comes from a teacher; विद् is "know" elsewhere. The
  stress of एव falls on "from a teacher". प्रापति is an unusual form; Shankara explains it as प्राप्नोति, "reaches".
- **4.10.1:** समावर्तयति is the teacher's formal sending home of a student whose study is complete; "(when their study
  was done)" is from Shankara. तस्य, "that man's", is the teacher's (Shankara). अन्तेवासिन् is a student who lives
  with the teacher, "resident student", as in 3.11.5.
- **4.10.2:** तप्त is "worn with discipline", from the root of तपस्. मा परिप्रवोचन् is "let them not blame you", as
  Shankara takes it. "(The teacher's)" is from the commentary; "(the student)" stands for "him" (तस्मै). प्रब्रूहि is
  "teach"; अप्रोच्य, from a verb of the same sense, is "without telling", as it takes in any word at all.
- **4.10.3:** "(of mind)" is from Shankara, who explains व्याधि here as mental pain. नानात्यय is "running in many
  directions"; the line joins it with the desires, Shankara with the sicknesses.
- **4.10.4:** क and ख are kept as sounds because the student's puzzle in 4.10.5 is about the words; there the line
  gives their senses.
- **4.10.5:** "(joy)" and "(space)" are Shankara's senses for क and ख. तदाकाशम् is read as he reads it, the space that
  belongs to breath, which he places in the heart.
- **4.11.1:** The Garhapatya is the householder's fire, the first of the three sacred fires. "(are my forms)" is from
  the commentary, here and in 4.12.1 and 4.13.1.
- **4.11.2:** The speakers are the fires. उप भुञ्जामः is "take care of", after Shankara (पालयामः). ज्योक् is "long",
  its old sense; Shankara takes it as "brightly". अवरपुरुषाः are the descendants.
- **4.12.1:** The Anvaharyapachana is the southern fire (दक्षिणाग्नि in 4.17.5). The print's हैनंमन्वाहार्य is read as
  हैनमन्वाहार्य; the sense is the same.
- **4.12.2:** The same words as 4.11.2.
- **4.13.1:** The Ahavaniya is the fire into which the offerings are made.
- **4.13.2:** The same words as 4.11.2.
- **4.14.1:** अस्मद्विद्या is the knowledge of the fires (4.11 to 4.13), and आत्मविद्या what they taught in 4.10
  (Shankara). गति is "the way", told in 4.15.5.
- **4.14.2:** नूनम् is "surely", as Shankara takes it; he joins it to a supplied "they told me". "(now)" and "(were)"
  are supplied, and "(before)" is from the commentary: the fires seemed to tremble on seeing the teacher, and the
  student hints in this way that it was they who taught him. इह, "here", points to the fires close at hand; it is also
  read in "as if hiding it", where the line leaves it out.
- **4.14.3:** "This" (इदम्) stands for what the student repeated. "(which you wish to hear)" is from the commentary,
  which takes तत् as Brahman. The teaching follows in 4.15.1.
- **4.15.1:** Shankara: if even the place is left untouched, how much more the person in it. The words of the
  teaching, "This is the self", are those of 8.7.4.
- **4.15.2:** संयद्वाम is kept as a name and explained by the passage itself: वाम, "lovely thing", and संयत्, "coming
  together".
- **4.15.3:** वामनी is "leader of lovely things". Shankara: it brings to living beings the fruits of their good
  actions.
- **4.15.4:** भामनी is "leader of light" (Shankara: भामानि नयति).
- **4.15.5:** "(those who know this)" is supplied from Shankara for the plural verb; they are dead. The Sanskrit moves
  from one person to the plural. शव्य is the rite for the dead body. "(the sun)" is supplied. अभिसंभवन्ति is "go
  into", with "into" at every step, as in 5.10.1 and 5.10.2, where the same path is told; with Brahman or its world as
  object the verb is "reach" (3.14.4, 8.13.1). आवर्त is "whirl", the round of birth and death. Shankara: this praises
  the knowledge; it does not say the rites should be left undone.
- **4.16.1:** The one that blows is the air (Shankara). The passage plays on यन्, "moving", and यज्ञ, "sacrifice".
- **4.16.2:** ब्रह्मा here is a priest, the one who watches over the whole sacrifice in silence, so "the Brahma
  priest" throughout 4.16 and 4.17. The sentence runs on into 4.16.3.
- **4.16.3:** The track made ready is speech and the one lost is mind (Shankara). यजमान is "the sacrificer", for whom
  the rite is done. अस्य, "of this", is the sacrificer's; "(sacrificer)" is from the commentary.
- **4.16.5:** "(sacrificer)" is from the commentary, as in 4.16.3.
- **4.17.1:** अभ्यतपत् is "brooded over", as in the Aitareya; it is the verb of तपस्, "discipline".
- **4.17.3:** भूः, भुवः and स्वः are the three sacred utterances and are kept as sounds.
- **4.17.4:** ऋचां यज्ञस्य विरिष्टम् is taken as the harm to the sacrifice that came through the Rig verses. "(the
  sacrifice)" is supplied from Shankara (यज्ञः), here and in 4.17.5 and 4.17.6. स्वाहा is the call made with an
  offering.
- **4.17.5:** The southern fire is the Anvaharyapachana of 4.12.1.
- **4.17.7:** लवण is "salt"; Shankara explains it as an alkali such as borax, which softens the metal. लोह is "iron";
  the word can also mean copper or metal in general, and it is "copper" in 6.1.5, where it is set beside iron.
- **4.17.8:** भेषजकृत is "made (well) by medicine"; Shankara compares a sick man treated by a skilled doctor, hence
  "(as)".
- **4.17.9:** Shankara takes the slope to the north as leading to the northern path (4.15.5). "(the rite)" is from the
  commentary: wherever the sacrifice is broken, the Brahma priest goes there to mend it.
- **4.17.10:** The first sentence completes the verse begun in 4.17.9. मानव ("of Manu", "human") is read as Shankara
  reads it, "thoughtful", from मनन or मौन. कुरून् is kept as the name of the people; Shankara explains it as "the
  doers" (कर्तॄन्) of the rite. "(as)" and "(protects her riders)" are from the commentary.

Places marked as uncertain, looked at again in the stage 5 review:

- 4.1.2: मा प्रधाक्षीः is second person; taken with Shankara as the light burning the swan. समं दिवा taken as "equal
  to the sky" (or "to the day").
- 4.1.3: कम्वर एनमेतत्सन्तम् is elliptical; read as a scornful question about Janashruti. The change of speaker is
  from the commentary.
- 4.1.4 and 4.1.6: कृतायविजिताय read as a compound in the dative, as Shankara does; the last clause (यस्तद्वेद यत्स
  वेद स मयैतदुक्तः) read as extending the praise to anyone who knows what Raikva knows.
- 4.1.5: the object of आत्थ is not stated; "(of me)" follows Shankara's first explanation.
- 4.2.3: हारेत्वा read with Shankara as necklace and carriage; the form is otherwise obscure.
- 4.2.5: आजहार (third person form) read as "you have brought"; आलापयिष्यथाः read as a conditional, "you would have
  made me speak" (Shankara glosses it with a present); यत्रास्मा उवास divided as "where he lived, (given) to him",
  after the commentary.
- 4.3.6: कः read as a question; Shankara prefers the name Ka (Prajapati).
- 4.3.7: ब्रह्मचारिन्नेदम् divided आ इदम् with Shankara ("this we meditate on"); the division न इदम् would reverse the
  sense. बभस and अनसूरि follow his glosses.
- 4.3.8: how the ten are both the Krita throw and food, and how Viraj is eater and food, is compressed; the line keeps
  the Sanskrit order and explains it only in the note.
- 4.10.3: नानात्ययाः joined with the desires by its form; Shankara joins it with the sicknesses.
- 4.10.5: तदाकाशम् read as "its space" (the space of breath) with Shankara; it could also be "that space".
- 4.14.2: अपेव निह्नुते and the hint about the fires (इमे नूनमीदृशा अन्यादृशाः) are elliptical, with no verb for the
  fires; नूनम् is read as "surely" with Shankara, "(now)" and "(were)" are supplied, and "(before)" is from the
  commentary.
- 4.17.9: यतो यत आवर्तते तत्तद्गच्छति has no stated subject; the rite and the Brahma priest are supplied from the
  commentary.
- 4.17.10: मानवः and कुरून् are obscure; "thoughtful" follows Shankara, "the Kurus" keeps the plain word against his
  "doers". The क्कु of ऋत्विक्कुरून् is damaged in the print (see the reading file).

### Adhyaya 5

Terms fixed in this adhyaya: ज्येष्ठ / श्रेष्ठ "the eldest / the best" (kept apart from वसिष्ठ, "the most excellent");
वसिष्ठ "the most excellent" (plain superlative; the commentary's senses are in the note to 5.1.2); प्रतिष्ठा
"foundation" (as in adhyayas 1, 3, 6 and 7; the verb प्रतितिष्ठति is "stand firm", as in 4.16.5); संपद् "fulfillment"
(keeps the play with "desires are fulfilled" in 5.1.4); आयतन "dwelling" (as in the Aitareya); स्वाः "one's own people"
(kin and dependents); अन "ana (breath)" (the bare root-name of breath in 5.2.1, kept so the wordplay shows); मन्थ
"mash" (the stirred drink of herbs, curds and honey in 5.2.4 to 5.2.7); संपात "the remains" (ghee left dripping from
the ladle; in 5.10.5 यावत्संपातम् is "as long as (their works) last"); स्वाहा "svaha" (the cry at an offering, kept as
a sound, in small letters); भगवन् / भगवः "sir" (address to a respected person); कुमार "young man" (Shvetaketu is grown
and has finished his studies); देवयान / पितृयाण "the way of the gods / the way of the ancestors" (5.3.2 and 5.10.2);
क्षत्र "the Kshatriyas" (the class as a whole, 5.3.7); राजन्यबन्धु "that fellow of a Kshatriya" (a slighting word,
5.3.5); पर्जन्य "Parjanya" (the god of rain, 5.5.1 and 5.22.2; as in adhyayas 2 and 3); वायु "air" (as in the
Aitareya); अभ्र / मेघ "cloud / rain cloud" (5.10.5 and 5.10.6 set the two apart, as 2.15.1 does); रेतस् "seed" (as in
the Aitareya); गर्भ "embryo" (5.8.2 and 5.9.1); योनि "womb" (5.8.1 and 5.10.7); उपस्थ "generative organ" (as the
Aitareya gives शिश्न); इष्टापूर्त "sacrifices, good works" (5.10.3); श्रद्धा तप इत्युपासते "devote themselves to faith
and discipline" (उपास् with a way of life as its object; so also 5.10.3); चरण "conduct" (5.10.7); स्थान (तृतीय) "the
third state" (5.10.8); महाशाल "great householder" (5.11.1); महाश्रोत्रिय "greatly learned in the Veda" (5.11.1);
वैश्वानर "Vaishvanara" (kept as a name: "belonging to all people"); अध्येति "knows" (holds in mind, 5.11.2 to 5.11.6);
सुतेजस् "the one of fine brilliance" (name of the sky as head of the self); विश्वरूप "of every form" (name of the sun
as its sight); पृथग्वर्त्मन् "of separate paths" (name of the air as its breath); बहुल "abundant" (name of space as
its trunk); रयि "wealth" (name of water as its bladder); संदेह "trunk" (the middle of the body); प्रादेशमात्र "the
measure of a span" (literal; see the note to 5.18.1); अन्नाद्य "food to eat" (5.19.2 to 5.23.2); तेजस् "brilliance" (a
quality or a gift here: in सुतेजस् and in the refrain of 5.19.2 to 5.23.2; "heat" where it is the element beside water
and food); अग्निहोत्र "the Agnihotra" (the daily fire offering, kept as a name); पाप्मन् "evil" (5.10.10 and 5.24.3);
आत्मन् "self" (the self is "it"); ब्रह्म "Brahman" (5.10.2 and 5.11.1); प्राण "breath" (plural "the breaths" for
speech, sight, hearing, mind and breath together); व्यान "through-breath" (5.20.1 and 5.20.2); अपान "down-breath"
(5.21.1 and 5.21.2); समान "even breath" (5.22.1 and 5.22.2); उदान "up-breath" (5.23.1 and 5.23.2); पुरुष "person"
("man" only in 5.7.1, where it is set against the woman of 5.8.1); देव "god" (in 5.2.7 the god is Savitar); उपास्
"meditate on" ("devote themselves to" in 5.10.1 and 5.10.3, and "sit around" in 5.24.5; see the notes there); विद्
"know" (अध्येति in 5.11.2 to 5.11.6 is also "knows"); ऋच् "Rig verse" (5.2.7); आकाश "space" (5.6.1, 5.10.4, 5.10.5,
5.15.1 and 5.23.2); लोक "world" (so also पुण्यलोक, "having a world of merit", 5.10.10); भूत "being" (5.10.8, 5.18.1,
5.24.2 and 5.24.5; "creatures" is प्रजाः in 5.3.2); बलि "gift" (5.14.1; "offering" is kept for आहुति and हुत);
संपादयति "settle" (5.11.2 and 5.11.3, one verb for the five and for Uddalaka); अभिसंभवन्ति "go into" (5.10.1 to
5.10.4: "into" at every step of both paths, as in 4.15.5); एवं विद्वान्, य एवं वेद "knowing this, who knows this"
(एवम् after a pronoun is not given a word of its own; "in this way" stays where एवम् says how a named thing is known
or meditated on (5.10.10, 5.12.2 to 5.18.1)); उच्छिष्ट "leftovers" (5.24.4; as in 1.10.3); अभ्याशः "soon" (5.10.7; as
in 1.3.12, 2.1.4 and 3.19.4); अधिपति, आधिपत्य "lord, lordship" (5.2.6; as in 3.6.4); समित्पाणि "with fuel in hand"
(5.11.7; as in 8.7.2).

- **5.1.2:** वसिष्ठ is taken as the plain superlative, "most excellent". The commentary explains it as the one who
  best shelters others, or the richest.
- **5.1.3:** प्रतिष्ठा "foundation" and प्रति तिष्ठति "stands firm" are one root in the Sanskrit; English needs two
  words.
- **5.1.4:** संपद् "fulfillment" and सं पद्यन्ते "are fulfilled" are one root.
- **5.1.6:** प्राणाः "the breaths" are breath, speech, sight, hearing and mind together. अहं श्रेयसि, literally "over
  (the claim) I am better".
- **5.1.7:** पापिष्ठतरम्, a superlative of "bad" with a comparative ending added, is given as "at its very worst".
- **5.1.8:** ध्यायन्तः is "thinking" here, not the उपास् that the library gives as "meditate".
- **5.1.11:** अमनसः "without mind": small children whose mind has not yet developed.
- **5.1.12:** एधि "be" stands alone; "our lord" is supplied from the commentary (भव नः स्वामी).
- **5.1.13:** यद् ... तद् is taken as an adverb, "in whatever way ... in that way", as the commentary takes it: the
  quality by which I am so named is yours.
- **5.2.1:** आ श्वभ्य आ शकुनिभ्यः: everything eaten by living beings, dogs and birds included; "food" and "that of"
  are supplied from the commentary (सर्वप्राणिनां यदन्नम्). The name अन "ana", "breathing", is the root inside प्राण
  and the other breaths, so it is kept beside its meaning.
- **5.2.2:** परिदधति, "wrap", has no object in the Sanskrit; "the breath" and "the meal" are from the commentary. The
  sipping of water before and after a meal is the clothing of the breath.
- **5.2.4:** मन्थ is a stirred drink of ground herbs, here "mash". संपात, what still drips from the ladle, is "the
  remains". स्वाहा, the word said at an offering, is kept as a sound, svaha, in small letters.
- **5.2.5:** The four names are those of speech, sight, hearing and mind in 5.1.2 to 5.1.5.
- **5.2.6:** "A little from the fire" is supplied from the commentary on प्रतिसृप्य. The commentary takes अम as a name
  of breath, and अमा as "with" (सह): the line plays on the two. अधिपति is "lord" and आधिपत्य "lordship", as in 3.6.4.
- **5.2.7:** The first three quarters are one sentence cut in pieces: we choose that food of the god Savitar, the
  best, the most sustaining of all. "Choose" is repeated in the second from the first. तुरं भगस्य धीमहि follows the
  commentary, which reads तुरं as "swiftly" and supplies स्वरूपम् "the form". अप्रसाहः "not overcome" means, in the
  commentary, not overcome by a bad dream. "In a dream" is from the next passage and the commentary. "Quarter by
  quarter" is पच्छः, of the four parts of a verse; "foot by foot" would be misread here. पश्चादग्नेः is "to the west
  of the fire", as in 4.6.1.
- **5.2.8:** The repetition marks the end of the rite, as the commentary says. समृद्धि is "success" here, of a rite;
  in adhyaya 1, of a desire, it is "fulfillment", which is संपद् in this adhyaya.
- **5.3.1:** Aruneya means grandson of Aruna; his father is Uddalaka Aruni, called Gautama below.
- **5.3.2:** अधि is "up", as the commentary takes it (ऊर्ध्वम्). The figure ३ marks a vowel drawn out in the question.
- **5.3.3:** पुरुषवचसः follows the commentary: "having the name person". The words alone could also mean "having a
  person's voice".
- **5.3.4:** ब्रवीत् stands without its augment in the print; its own commentary and the witness have अब्रवीत्. Kept
  as printed; the sense is the same.
- **5.3.5:** राजन्यबन्धु, "one who has Kshatriyas for kin", is a slighting word for the king. "So know that" is
  supplied from the commentary (तथा मां जानीहि).
- **5.3.6:** सभाग is taken as सभागे, "when (the king) was in the assembly", the commentary's first reading; its second
  is that Gautama himself came "honored".
- **5.3.7:** "Know this" is supplied from the commentary (तेन त्वं जानीहि). क्षत्र, the Kshatriya class, is "the
  Kshatriyas". प्रशासन is "rule"; the commentary takes it as the right to teach this knowledge to students.
- **5.4.1:** That world is heaven. The five fires of 5.4 to 5.8 are one comparison, each with its fuel, smoke, flame,
  embers and sparks.
- **5.4.2:** "Faith" is, for the commentary, water: the fine water of the poured offerings, called faith because faith
  goes with them. So the water of the question in 5.3.3 is there from the first offering on.
- **5.5.1:** पर्जन्य is Parjanya, the god of rain; the name is kept here and in 5.22.2, as in 2.15.1 and 3.13.4. The
  clouds themselves have their own words, अभ्र and मेघ (5.10.6).
- **5.7.1:** पुरुष is "man" here because it is set against the woman of 5.8.1.
- **5.8.1:** योनि is "womb", as in 5.10.7; here it is the passage to the womb. The union of man and woman is spoken of
  as a fire offering.
- **5.9.1:** This answers the last question of 5.3.3.
- **5.9.2:** दिष्टम् "appointed" is, in the commentary, the other world set by one's deeds; "and gone" is supplied for
  that sense.
- **5.10.1:** उपासते is "devote themselves to" here and in 5.10.3, where its object is a way of life; the commentary
  says the word means devotion here (तात्पर्यार्थः). The sentence runs on into 5.10.2. "The sun" is supplied. इत्थम्
  is "in this way". अभिसंभवन्ति is "go into", as in 4.15.5; with Brahman or its world as object the verb is "reach"
  (3.14.4, 8.13.1).
- **5.10.3:** इष्टापूर्त is the pair "sacrifices" and "good works" for the public, such as wells and gardens. "The
  sun" is supplied. उपासते is "devote themselves to", as in 5.10.1.
- **5.10.4:** The commentary takes this of the people who have reached the moon, and says that the gods do not eat
  them in mouthfuls (न हि ते कबलोत्क्षेपेण देवैर्भक्ष्यन्ते): "food" means what serves the gods, and these people live
  there happily with them.
- **5.10.5:** यावत्संपातम्, "until the running out", follows the commentary: until the works that earned it are used
  up. The sentence runs on into 5.10.6. The Sanskrit changes from "they" to one. The way back has another verb,
  निवर्तन्ते, "return", and so "to" in place of "into".
- **5.10.6:** अभ्र is "cloud" and मेघ "rain cloud". तद्भूय एव भवति is given by its plain words; the commentary
  explains it as taking the form of the one who pours out the seed. "The one who returns" is supplied: it is the one on
  the way back from the moon, as the commentary says.
- **5.10.7:** अभ्याशो ह यत् is "soon indeed", with the commentary (क्षिप्रमेव), as in 2.1.4 and 3.19.4. योनि is
  "womb", that is, birth.
- **5.10.8:** "Those who go" is supplied from the commentary. This answers the question of 5.3.3 about that world.
- **5.10.9:** Lying in the teacher's bed means adultery with the teacher's wife.
- **5.10.10:** "Those (who fall)", तैः, are the sinners of 5.10.9, as the commentary says (महापातकिभिः). पुण्यलोकः is
  "having a world of merit", as in 2.23.1. एवम् is "in this way" with the five fires, since it says how they are
  known.
- **5.11.1:** महाशाल, "having a great house", is "great householder".
- **5.11.2:** वैश्वानर, "belonging to all people", is kept as Vaishvanara. अध्येति is "knows", "holds in mind". "On a
  teacher" is supplied from the commentary (आत्मन उपदेष्टारम्).
- **5.11.3:** संपादयांचकार is the verb of 5.11.2, "settled"; "on a course" is supplied for the sense. The plain future
  is "I shall not tell them quite everything"; "cannot" follows the commentary (वक्तुं नोत्सहे).
- **5.11.5:** स्वैरी and स्वैरिणी, man and woman who go as they please, are "loose man" and "loose woman".
- **5.11.7:** The king speaks in the morning (5.11.5), and the future प्रतिवक्तास्मि is one used of a later day, so
  प्रातः is "tomorrow morning"; the commentary has them come back on the next day (अपरेद्युः). Fuel in the hand is the
  sign of one who asks to be a student. उपनीय is the formal taking of a student.
- **5.12.1:** Aupamanyava is Prachinashala of 5.11.1. सुतेजस् is "of fine brilliance": तेजस् is a quality here, as the
  commentary explains it (शोभनं तेजो यस्य). सुत, प्रसुत and आसुत are the pressings of soma at different rites; "soma"
  is from the commentary.
- **5.12.2:** प्रियम् "what is dear": in the commentary, children, grandchildren and the like. एवम् is "in this way"
  with the meditation, here and in the parallel passages through 5.18.1.
- **5.13.1:** विश्वरूप is "of every form" both times.
- **5.13.2:** दासीनिष्कः is taken with the commentary as a necklace together with female slaves. "To you" is from the
  commentary.
- **5.14.1:** पृथक् "separately", that is, from many sides, echoes the name "of separate paths". बलयः is "gifts": in
  the commentary, clothes, food and the like.
- **5.15.2:** संदेह is the middle of the body, "the trunk".
- **5.17.1:** प्रतिष्ठा "foundation" and प्रतिष्ठितः "well founded" are one root.
- **5.18.1:** प्रादेशमात्रम् is given by its plain sense, "the measure of a span"; the commentary explains it as
  measured by its regions, from the sky as its head to the earth as its feet. अभिविमानम् follows the commentary: known
  as "I", as one's inmost self; "in oneself" is supplied from it.
- **5.18.2:** The names are those of 5.12 to 5.17. पृथग्वर्त्मात्मा is "whose nature is separate paths", given by the
  same words as in 5.14.1. The three fires are the householder's, the southern and the offering fire of the Vedic
  rite.
- **5.19.1:** The offering is a mouthful of one's own meal: khandas 19 to 23 treat eating as the Agnihotra, the daily
  fire offering.
- **5.19.2:** तेजस् is "brilliance" in this refrain (5.19.2 to 5.23.2), where it is a gift and the commentary explains
  it as the glow of the body; it is "heat" where it is the element beside water and food.
- **5.23.2:** The print has no तृप्यति here, unlike the four parallel passages; "that person is satisfied" is supplied
  from them.
- **5.24.4:** अस्य, "that person's", could be the giver or the Chandala. The line follows the commentary: the food is
  offered in the Vaishvanara who dwells in the Chandala's body (चण्डालदेहस्थे वैश्वानरे).
- **5.24.5:** उपासते has its first sense here, "sit around", to match पर्युपासते; elsewhere it is "meditate on".

Places marked as uncertain, looked at again in the stage 5 review:

- 5.1.2: वसिष्ठ could be "richest" or "best at sheltering" (both in the commentary); chose "the most excellent".
- 5.1.13: यदहं वसिष्ठोऽस्मि त्वं तद्वसिष्ठोऽसि; the force of यद् and तद् is loose. Followed the commentary: "in
  whatever way I am ..., in that way you are ...". The same in 5.1.14.
- 5.2.6: अमा हि ते; followed the commentary (अमा = with).
- 5.2.7: तुरं भगस्य धीमहि has no plain object. Followed the commentary, which reads तुरं as an adverb and supplies
  "the form". By the grammar alone it could be "may we gain the swift (gift) of Bhaga". कंसं चमसं वा: "washing out"
  could also come after the drinking.
- 5.3.3 and 5.9.1: पुरुषवचसः could be "having a person's voice"; followed the commentary, "called a person".
- 5.3.5: the two यथा clauses have no main clause; "so know that" supplied from the commentary. The same shape in
  5.3.7.
- 5.3.6: सभाग is सभागे (the king in the assembly) or सभागः (Gautama, honored); chose the first, the commentary's first
  reading.
- 5.3.7: प्रशासनम् is plain "rule"; the commentary reads it as the right to teach this knowledge.
- 5.9.2: प्रेतं दिष्टम्; followed the commentary, gone to the appointed world.
- 5.10.6: दुर्निष्प्रपतरम् is irregular (the commentary supposes a lost त); "very hard to get out". तद्भूय एव भवति is
  given by its plain words, "becomes that one over again"; the commentary explains it as taking the form of the one
  who pours out the seed.
- 5.10.7: अभ्याशो ह यत्; followed the commentary, "soon". It could also be "the prospect is that".
- 5.10.8: the first sentence lacks a verb of going; "those who go" supplied from the commentary.
- 5.11.2, 5.11.4, 5.11.6: संप्रति is given as "at present"; the commentary takes it as "rightly" (सम्यक्) in all three
  passages; the plain sense is kept.
- 5.13.2: दासीनिष्कः; followed the commentary, a necklace together with female slaves.
- 5.18.1: प्रादेशमात्रम् and अभिविमानम् are both disputed; the first is given literally, the second with the
  commentary.
- 5.23.2: the print lacks तृप्यति after तृप्तिं; the verb is supplied in parentheses.
- 5.24.4: आत्मनि वैश्वानरे could also be the self of the one who gives (अस्य); followed the commentary, the
  Vaishvanara who dwells in the Chandala's body (चण्डालदेहस्थे वैश्वानरे).

### Adhyaya 6

Terms fixed in this adhyaya: सोम्य "my dear" (the father's form of address, the same everywhere); भगवः, भगवान्, भोः
"sir" (polite address by the son; भगवन्तः in 6.1.7 is "revered ones", since it is said of absent teachers); विज्ञा
"understand" (kept apart from विद् and ज्ञा, "know", so that 6.1.3, the request विज्ञापयतु and the close विजज्ञौ show
the same verb); आदेश "teaching" (what is taught by a teacher; as in adhyayas 3 and 7); वाचारम्भणं विकारो नामधेयम् "the
change rests on speech, it is a name" (one formula in 6.1.4 to 6.1.6 and 6.4.1 to 6.4.4; follows the commentary's
वागालम्बनम्); असत् "non-being" (the opposite of सत्, "being"; as in 3.19.1); ऐक्षत "thought" (as in the Aitareya); भूत
"beings" (living things; always plural here, where सत् is the singular "being"); प्रजाः "creatures" (kept apart from
भूत; इमाः सर्वाः प्रजाः is "all these creatures" in 8.3.2 also); जीव आत्मन्, जीव "living self, the living (self)" (one
term for 6.3 and 6.11); नामरूप, रूप "name and form, form" (रूप is "form" in 6.4 too, where it is a color); त्रिवृत्
"threefold" (6.3, 6.4 and 6.8.6); अणिमन् "fineness" (one word for what rises in 6.6, what the seed holds in 6.12.2 and
the refrain); धातु "portion" (6.5, kept apart from कला); कला "part" (6.7, the sixteen parts of a person); संपद्
"merge" (deep sleep, death, and the end of 6.14.2 all use this verb); आयतन "resting place" (6.8.2, 6.8.4 and 6.8.6,
after the tied bird that finds no place to settle; "dwelling" in adhyayas 4 and 5); प्रतिष्ठा "foundation" (6.8.4 and
6.8.6; as in adhyayas 1, 3, 5 and 7); शुङ्ग, मूल "sprout, root" (6.8.3 to 6.8.6); परा देवता "the highest deity" (6.8.6
and 6.15); अङ्ग "come" (a coaxing word, 6.12.1, 6.13.1 and 6.13.2); निभालयसे "perceive" (6.12.2 and 6.13.2); अनृत
"untruth, untrue" (against सत्य in khanda 16); अभिसंध "intent on" (6.16.1 and 6.16.2); आत्मन् "self" (the self is
"it"; in 6.16.1 and 6.16.2 आत्मानम् is the plain reflexive, "themselves"); प्राण "breath" (the same word throughout,
6.5 to 6.8 and 6.15); पुरुष "person" ("people" only in पुरुषनाय, "leader of people" (6.8.3, 6.8.5)); देवता "deity"
(heat, water and food are the three deities; "that deity" in 6.3 is being); तेजस् "heat" (the element beside water and
food, everywhere in this adhyaya; never a quality here); विद्, ज्ञा "know" (विद्धि in 6.11.3 is "know" too; only न
विवेद in 6.13.1 is "did not find", since he is feeling for the salt); ऋचः "the Rig verses" (6.7.2, beside यजूंषि, "the
Yajus formulas", and सामानि, "the Samans"; the same three in adhyayas 3 and 4); इव "as it were, seemed" ("as it were"
in 6.1.1 and 6.12.1; "seemed" in 6.4.6 and 6.4.7, where it goes with अभूत्, "was"); तत एव "by that very fact" (the
same words in the pair 6.16.1 and 6.16.2); अङ्गार "ember" (6.7.3 and 6.7.5; as in adhyayas 2 and 5); महाशाल,
महाश्रोत्रिय "great householder, greatly learned in the Veda" (6.4.5; as in 5.11.1); समुद्र "sea" (6.10.1; as in
adhyayas 2, 3 and 4).

- **6.1.1:** आरुणेय is kept as a name; the commentary explains it as the grandson of Aruna. अननूच्य is "without having
  recited"; the commentary glosses it as "without studying" (अनधीत्य), and "of the Veda" is supplied. ब्रह्मबन्धु is
  one who, as the commentary says, calls Brahmins his kin and does not himself live as a Brahmin.
- **6.1.2:** "To a teacher" and "home" are supplied from the commentary (आचार्यम्, गृहम्). महामनाः is literally
  "great-minded"; the commentary takes it here as one who thinks no one his equal. In 2.11.2, as a vow, it is "great
  in mind". The father's words follow in 6.1.3.
- **6.1.3:** आदेश is "teaching", as in 3.19.1 and 7.25.1; the commentary explains it as what can be learned only from
  scripture and a teacher, or that by which the highest Brahman is taught.
- **6.1.4:** वाचारम्भणं विकारो नामधेयम्: विकार is "the change", the thing made out of the clay. वाचारम्भणम् is
  literally a taking hold by speech; we follow the commentary's वागालम्बनम्, "resting on speech". The formula returns
  in 6.1.5, 6.1.6 and 6.4.1 to 6.4.4.
- **6.1.5:** लोह is the red metal, copper, set beside the black metal (iron) of the next passage; the commentary takes
  लोहमणि as a lump of gold. मणि, usually a jewel or bead, is "piece".
- **6.1.6:** कृष्णायस is literally "black metal", iron. The commentary says the nail cutter stands for a lump of iron.
- **6.1.7:** भगवन्तः, said of his teachers, is "revered ones"; the same word said to the father is "sir".
- **6.2.1:** सत् is "being" and असत् "non-being". इदम् is "this"; "world" is supplied. What "some say", असदेवेदमग्र
  आसीत्, is in 3.19.1 also.
- **6.2.2:** तु in सत्त्वेव is carried by "rather".
- **6.2.3:** "It" is being. प्रजायेय is "let me be born forth", that is, come out in many forms. शोचति is "grieves";
  the commentary glosses it संतप्यते, "is heated, is in anguish". The water is, we take it, tears and sweat.
- **6.2.4:** आपः is plural in Sanskrit, so water says "us". अन्नाद्य is "food to eat".
- **6.3.1:** भूत is "beings", living things such as birds, animals and plants, as the commentary says; it is a
  different word from सत्, "being". उद्भिज्ज is what breaks up out of the ground.
- **6.3.2:** "That deity" is being; the three deities are heat, water and food. जीव आत्मन् is "living self", in 6.11
  too.
- **6.3.3:** The doubled त्रिवृतं त्रिवृतम् with एकैकाम् is "each single one threefold".
- **6.4.1:** रूप is "form", as in "name and form"; here it is the color a thing shows. अपागात् is "has gone away".
- **6.4.5:** "Three forms" is supplied from the commentary. It also allows "from these examples", fire and the rest.
  The commentary takes नः as "in our family": no one among us will call anything unheard. We keep the plain "to us".
  The great householders are described in the words of 5.11.1.
- **6.4.7:** यद्वविज्ञातम् is यत् उ अविज्ञातम्, "what was not understood".
- **6.5.1:** धातु is "portion", to keep it apart from कला, "part", in khanda 7.
- **6.5.3:** "Heat, when eaten" (तेजोऽशितम्): the commentary explains it as oil, ghee and the like.
- **6.5.4:** विज्ञापयतु is "make (me) understand", from the same verb as "understood" in 6.1.3. The request and the
  answer return in the same words through khanda 15.
- **6.6.1:** अणिमन् is "fineness", and it is the word of the refrain from 6.8.7 on. सर्पिस् is usually melted butter,
  "ghee" in 4.15.1; here it is what churning brings up.
- **6.6.4:** For heat as something eaten, see 6.5.3.
- **6.6.5:** The same words as 6.5.4.
- **6.7.1:** The print sets नपिबतः as one word, "of one who does not drink", and its commentary explains it so.
  Divided न पिबतः, the line would say that the breath of one who drinks will not be cut off; the advice is the same.
- **6.7.2:** न मा प्रतिभान्ति is "they do not appear to me"; the commentary says he does not see them in his mind.
- **6.7.3:** "Fire" is supplied from the commentary (अग्नेः). ततोऽपि is "even than that"; "size" and "a little" are
  supplied from the commentary, which explains "that" as the size of the ember and has "not even a little more"
  (ईषदपि). अनुभवसि is "grasp". मे is "from me", as in 6.8.1; the commentary has "having heard my words" (श्रुत्वा च मे
  मम वाचम्).
- **6.7.4:** प्रतिपेदे is "he had it, he knew it".
- **6.7.5:** The same words as 6.7.3, turned to the opposite case. "Fire" and "size" are supplied from the commentary,
  as there.
- **6.7.6:** "Built up" is the same verb (उपसमाधा) as the grass on the ember in 6.7.5. The great fire's "built up" is
  another word, अभ्याहित. प्राज्वाली is an unusual form; the commentary explains its long final vowel as Vedic usage,
  in the sense "was made to blaze", and records another reading, प्राज्वालीत्, "blazed up". The last words are said
  twice in the Sanskrit, as at the end of the adhyaya (6.16.3).
- **6.8.1:** स्वप्नान्त is "the heart of sleep"; the commentary explains it as the middle of dream, that is, deep
  sleep, or as the true nature of sleep. The text explains स्वपिति, "sleeps", by sound, from स्व, "one's own", and
  अपीत, "gone into". संपद् is "merge" throughout.
- **6.8.2:** बन्धन is the tie, and so the place of the tie; प्राणबन्धन is "tied to breath". आयतन, "dwelling" in
  adhyayas 4 and 5, is "resting place" here, since a tied bird looks for a place to settle; 6.8.4 and 6.8.6 take up
  the same word. The commentary takes "the mind" here as the living self that has entered it, and "breath" as being,
  the highest deity, so that the example goes on with the sleep of 6.8.1.
- **6.8.3:** अशनाया means "hunger"; the text explains it by sound as the one that leads (नाय) the food (अशन). "Body"
  is supplied from the commentary (शरीरम्).
- **6.8.4:** आयतन is "resting place", as in 6.8.2. प्रजाः is "creatures".
- **6.8.5:** उदन्या means "thirst"; the text explains it as the one that leads the water (उदन्). The verb आचष्टे is
  singular here, "one calls". "Body" is supplied from the commentary, as in 6.8.3.
- **6.8.6:** "Said already" points to 6.4.7 and khanda 5. प्रयतः is "when departing", that is, dying. The highest
  deity is being.
- **6.8.7:** स य एषोऽणिमा ऐतदात्म्यमिदं सर्वम्: अणिमन् is "fineness", the word used for what rises from churned curds
  in 6.6.1; ऐतदात्म्यम् is "having that as its self". तत्त्वमसि is "you are that". The same words return in 6.9.4,
  6.10.3, 6.11.3, 6.12.3, 6.13.3, 6.14.3 and 6.15.3, and without the first clause and the request in 6.16.3.
- **6.9.1:** नानात्यय, "of different courses", follows the commentary's नानादिक्क, "in different directions". The
  sentence goes on in 6.9.2. रस is "juice" here, its first sense; in most of the text it is "essence".
- **6.9.2:** "Juices" is supplied from the commentary (रसाः). The commentary says this merging is in deep sleep, in
  death and at the dissolution of the world.
- **6.9.3:** तदाभवन्ति is read तत् आभवन्ति, "that they become"; "again" is from the commentary (पुनराभवन्ति): they
  become it when they come back from being. The same words stand in 6.10.2.
- **6.9.4:** The refrain, as in 6.8.7.
- **6.10.1:** "From the sea": the commentary explains that clouds draw the water up from the sea and it falls again as
  rain. The sentence goes on in 6.10.2.
- **6.10.2:** The print has आगच्छमाह, which cannot be construed; it is translated as आगच्छामहे, "we come", the form in
  the print's own commentary.
- **6.10.3:** The refrain, as in 6.8.7.
- **6.11.1:** "Sap" is supplied from the commentary (रसः). अनुप्रभूत is "pervaded", as the commentary explains it.
- **6.11.2:** जीव is "the living (self)", the जीव आत्मन् of 6.11.1.
- **6.11.3:** "Body" is supplied. The refrain is as in 6.8.7.
- **6.12.1:** The speakers are supplied. अङ्ग, a coaxing word, is "come". अण्व्यः, "fine", is from the same root as
  अणिमन्, "fineness". इव is "as it were", as in 6.1.1.
- **6.12.2:** अणिमन् is "fineness", as in the refrain.
- **6.12.3:** The refrain, as in 6.8.7.
- **6.13.1:** न विवेद is "he did not find it" or "did not know it"; we keep "find", since he is feeling for the salt
  in the water. The sentence goes on in 6.13.2.
- **6.13.2:** The speakers are supplied. यथा विलीनमेव is read with the end of 6.13.1; the commentary joins it to the
  father's next words. "At the top" and "at the bottom" are the commentary's senses of the two अन्त, "edge" (उपरि,
  अधोदेशात्). The commentary also gives "It is there always" (तच्छश्वत्संवर्तते), said of the salt, to the son.
- **6.13.3:** The refrain, as in 6.8.7.
- **6.14.1:** प्रध्मायीत is "would cry out", as the commentary explains it. अधराङ् is literally "downward", the south.
  The commentary makes the last words the cry itself. The sentence goes on in 6.14.2.
- **6.14.2:** The verbs विमोक्ष्ये and संपत्स्ये are in the first person, and we keep them; the commentary reads them
  as the third person, "will not be freed" and "will merge", and takes the freeing as the fall of the body. The first
  verb is future in the Sanskrit; "not yet freed" gives its sense.
- **6.14.3:** The refrain, as in 6.8.7.
- **6.15.1:** उपतापिन् is one burning with illness. The order of merging is that of 6.8.6. उत, "also", only links this
  example to the ones before it and is not carried.
- **6.15.3:** The refrain, as in 6.8.7.
- **6.16.1:** हस्तगृहीत is "held by the hand"; the commentary has "with hands bound". अनृत is "untrue" and "untruth",
  against सत्य in 6.16.2. आत्मानम् is the plain reflexive, "themselves". उत, "also", only links this example to the
  ones before it and is not carried.
- **6.16.2:** मुच्यते, "are set free", is from the same verb as "freed" in 6.14.2.
- **6.16.3:** "So it is here" is supplied to close the comparison. The refrain is as in 6.8.7, without "that which is
  this fineness" and without the request. The close is as in 6.7.6.

Places marked as uncertain, looked at again in the stage 5 review:

- 6.1.4: वाचारम्भणम् can be construed in more than one way (a taking hold by speech, a beginning in speech); we follow
  the commentary's वागालम्बनम्, "rests on speech", here and in the same formula at 6.1.5, 6.1.6 and 6.4.1 to 6.4.4.
- 6.1.5: लोह is copper by the older use of the word; the commentary has gold. We chose copper.
- 6.2.1: सज्जायत (सत् जायत) stands without the past-tense augment; translated as past, "was born".
- 6.4.5: नः may be "to us" or, with the commentary, "in our family"; we chose "to us".
- 6.7.1: नपिबतः as one word (print and commentary) or न पिबतः; we follow the print and commentary, "of one who does
  not drink".
- 6.8.1: स्वप्नान्त may be the middle, the end or the true nature of sleep; we chose "the heart of sleep", after the
  commentary's two explanations.
- 6.9.1: नानात्यय is rare; "that stand in different directions" follows the commentary.
- 6.10.2: the printed आगच्छमाह cannot be construed; translated as आगच्छामहे, "we come", the form in the print's own
  commentary (leaf n197, page image seen).
- 6.13.2: यथा विलीनमेव is joined to 6.13.1 ("since it was dissolved"); the commentary joins it to the father's words.
  तच्छश्वत्संवर्तते is given to the son, with the commentary; it could also be the narrator's.
- 6.14.2: the first-person विमोक्ष्ये and संपत्स्ये are kept; the commentary reads them as third person.

### Adhyaya 7

Terms fixed in this adhyaya: भगवः, भगवान् (address) "sir" (A respectful address to a teacher, one plain word in every
passage; "the blessed" only before the name in 7.26.2); नामन् "name" (First step of the ladder); संकल्प, संकल्पयते
"resolve, resolves" (One word for noun and verb, so that the chain in 7.4.2 is heard); मनस्यति "intends" (The verb
made from मनस् (mind), kept apart from मनुते, "thinks"); चित्त, चेतयते "awareness, becomes aware" (Kept apart from
mind, thinking and understanding; it fits अचित्त, "without awareness", in 7.5.2); ध्यान, ध्यायति "contemplation,
contemplates" ("Meditate on" is taken by उपास्); विज्ञान, विजानाति "understanding, understands" (Kept apart from ज्ञान
"knowledge" and विद्या "knowledge"; "recognizes" once, in 7.13.1, and the causative विज्ञापयति is "makes known" in
7.2.1); बल "strength" (Step of the ladder); स्मर "memory" (Step of the ladder); स्मृति "remembrance" (Kept apart from
स्मर (7.26.2)); आशा "hope" (Step of the ladder); X वाव Y भूयः "X indeed is greater than Y" (The step formula, the same
each time; 7.15.1 has वै for वाव); यावत् X गतं तत्रास्य यथाकामचारो भवति "as far as X reaches, that person moves as
they wish" (The refrain of reward, the same each time); कामचार, अकामचार "freedom to move as they wish, no freedom to
move as they wish" (The pair in 7.25.2, in the words adhyaya 8 uses; काम by itself is "desire" (7.10.2, 7.14.2));
मन्त्र "mantra" (Kept as the common English word); कर्माणि "works" (The rites, as things done); एकायन "one meeting
place (7.4.2, 7.5.2); the one path (in the lists)" (In the lists it is the title of a science); प्रतिष्ठित, प्रतिष्ठा
"founded, foundation" (The same from 7.4.2 to 7.24.2, and in the other adhyayas); बोद्धा "one who grasps" (Kept apart
from विज्ञाता, "one who understands"); अतिवदति, अतिवादिन् "goes beyond in speech, one who goes beyond in speech" (The
commentary: speaks beyond all from name to hope); विजिज्ञास् "seek to understand" (The wish form of "understand",
7.16.1 to 7.23.1; the same words in adhyaya 8); मति, मनुते "thinking, thinks" (Noun and verb kept together); निष्ठा,
निस्तिष्ठति "standing firm, stands firm" (Noun and verb kept together); कृति, करोति "action, acts" (Noun and verb kept
together); सुख "happiness" (Kept apart from आनन्द, "joy"); भूमन् "the vast" (Of the same family as भूयः "greater";
opposed to अल्प "the small"); महिमन् "greatness" (7.24.1 and 7.24.2); स्वराज्, अन्यराजन् "self-ruled, ruled by others"
(A pair in 7.25.2); सत्त्व "inner being" (After the commentary (अन्तःकरण), 7.26.2); आहार "what is taken in" (Leaves
room for food and for the commentary's wider sense, 7.26.2); आकीटपतङ्गपिपीलकम् "down to worms, winged insects and
ants" (The same in 7.2.1, 7.7.1, 7.8.1 and 7.10.1); अधर्म "adharma" (The opposite of dharma); अमुं लोकम् "that
(world)" (Set against this world: "this world and that one", as in 5.1.3 and 8.8.4); आत्मन् "self" (The self is "it",
in every passage); ब्रह्म "Brahman" (Kept as a name, in every passage); प्राण "breath" (The step of the ladder; the
plural is "the breaths" (7.4.2, 7.10.1)); देव "god" (देवजन, a class of beings in the lists of sciences, is "the divine
people", and दैव there is "from the gods"); अमृत "the deathless" (7.24.1, set against मर्त्य, "mortal"); उपास्
"meditate on" (The same in every step); तेजस् "heat" (The element beside water and food (7.2.1, 7.4.2, 7.7.1, 7.11.1,
7.11.2, 7.26.1)); तेजस्विन्, तेजस्वत् "brilliant" (A quality of the person and of the worlds, 7.11.2 only; see the
note there); ऋग्वेद, यजुर्वेद, सामवेद, आथर्वण "Rigveda, Yajurveda, Samaveda, Atharvaveda" (One word each, the same in
all four lists); विद् "know" (Kept apart from विज्ञा, "understand"); वायु "air" (The element, beside space); आकाश
"space" (The element and the step of the ladder); अन्तरिक्ष "the space between" (Between earth and sky; kept apart
from आकाश); लोक "world" (The same in every passage); आप्नोति "attains" (The same in 7.10.2 and 7.26.2, and in adhyaya
8; अभिसिध्यति is "gains"); आदेश "teaching" (7.25.1 and 7.25.2; as in adhyayas 3 and 6); रस "taste" (7.7.1, beside
food; as in 3.14.2); तदेष श्लोकः "On this there is this verse:" (7.26.2; the same wherever a verse is quoted).

- **7.1.1:** भगवः, a respectful address, is "sir" throughout the adhyaya. The names in parentheses stand where the
  Sanskrit has only the verb or "he" (सः). The passage ends on "he said"; his answer is 7.1.2.
- **7.1.2:** The names of several of these sciences are obscure, and the words in parentheses follow the commentary
  printed under the passage. It takes वेदानां वेदम् as grammar, पित्र्यम् as the rites for the ancestors, राशिम् as
  arithmetic, दैवम् as the knowledge of portents, निधिम् as the science of treasures, वाकोवाक्यम् as logic, एकायनम् as
  the science of conduct, देवविद्याम् as the explanation of Vedic words, ब्रह्मविद्याम् as the sciences that serve the
  Veda, since ब्रह्मन् is here the three Vedas (so not the knowledge of Brahman that Narada lacks), क्षत्त्रविद्याम्
  as archery, and देवजनविद्याम् as perfumery, dance, song, music and crafts. अध्येमि is a present tense, "I know, I
  have by heart" (the commentary: स्मरामि), as in 5.11.2; it answers "what you (already) know" in 7.1.1. आथर्वणम्,
  "that of the Atharvans", is the Atharvaveda, here and in the other three lists.
- **7.1.4:** The list is that of 7.1.2, here in the nominative, where पित्र्यो राशिः and दैवो निधिः can also be read
  as one item each (the reckoning for the ancestors, the treasure of the gods). The commentary's division into four is
  kept in all four lists.
- **7.1.5:** This refrain closes each step from name to hope and is translated the same way each time. गतम् is "as far
  as it reaches" (the commentary: its range), and यथाकामचारः is "moves as they wish". The Sanskrit names no speaker;
  the names in parentheses follow the sense.
- **7.2.1:** The print has no नक्षत्रविद्याम् (the knowledge of the stars) in this list, though it stands in 7.1.2,
  7.1.4 and 7.7.1, so the English leaves it out too. हृदयज्ञम् is literally "heart-knowing"; the commentary glosses it
  as "dear to the heart". अधर्म is kept as "adharma", what goes against dharma. विज्ञापयति, "makes known", is the
  causative of the verb translated "understands" elsewhere.
- **7.3.1:** अनुभवति, "experiences", is said of the fist and of the mind alike, so "holds" serves both. मनस्यति, the
  verb made from मनस् (mind), is "intends" here and in 7.4.1 and 7.5.1. कर्माणि is "works", the rites that the mantras
  go with. The aksha nut is the one used for dice.
- **7.4.1:** संकल्प is "resolve", the settling of what is to be done, and its verb is "resolves".
- **7.4.2:** एकायन, "the one place they go to", is "one meeting place" here and in 7.5.2; in the lists of sciences the
  same word is a title, "the one path". The dative संक्लृप्त्यै is read as "because of", as the commentary reads it
  (संकल्पनिमित्तम्). The verb also means "to be made fit, to come about", which the commentary gives for rain and for
  what follows; one English word is kept so that the chain is heard.
- **7.4.3:** संक्लृप्तान् is "resolved", from the same verb as संकल्प. In each pair the first word describes the
  worlds and the second the person who gains them (ध्रुवान् ध्रुवः).
- **7.5.1:** चित्त is "awareness", the wakeful attention that takes a thing in, to keep it apart from मनस् (mind), मति
  (thinking) and विज्ञान (understanding). The commentary adds the power to judge what past and future things are for.
  Its verb चेतयते is "becomes aware".
- **7.5.2:** नायमस्ति is literally "this one is not": present, yet counted as absent, as the commentary explains.
  एषाम् ("of these") means resolve and the rest.
- **7.5.3:** The print has चितान्, "gathered, piled up", which the commentary explains as stored with the qualities of
  the wise. The Sanskrit plays on चित्त (awareness), which English cannot carry.
- **7.6.1:** ध्यान is "contemplation" because उपास् is already "meditate on". The print has one verb for पर्वता
  देवमनुष्याः (the mountains, gods and human beings). देवमनुष्याः is "gods and human beings"; the commentary also
  allows "godlike human beings". ध्यानापादांशाः is "having a share in what contemplation brings", after the commentary
  (आपाद is the gaining of its fruit). प्रभवः are "those who have power (over others)", as it explains the word
  (अन्यान्प्रति प्रभवन्ति): teachers, kings, lords and the like.
- **7.7.1:** रस, elsewhere "essence", is "taste" here, as in 3.14.2, because it stands beside food (अन्नं च रसं च).
- **7.7.2:** विज्ञान is "understanding" and ज्ञान "knowledge"; the commentary takes the first as knowledge of what the
  sacred books mean and the second as skill in other matters. Both words describe the same worlds.
- **7.8.1:** "To the teacher" is from the commentary, which takes the serving and the coming near as a student's; it
  explains strength as the power that food gives to mind and body. बोद्धा is "one who grasps", to keep it apart from
  विज्ञाता, "one who understands". The Sanskrit repeats भवति ("becomes") with each word.
- **7.9.1:** अन्नस्यायै is an unusual form; "when food comes" follows the commentary, which explains the word as the
  person to whom food comes (अन्नस्यायी, from आय, coming). अथवा is taken as marking the other case: the person may
  die, or live but without these powers.
- **7.9.2:** अन्नवतः and पानवतः, "having food" and "having drink", describe the same worlds.
- **7.10.1:** प्राणाः is "the breaths", as everywhere; the commentary explains them here as living beings (प्राणिनः).
  आपः is plural in Sanskrit and "water" in English. मूर्ताः is "has taken shape", as the commentary explains.
- **7.11.1:** तदेतत् ("this") has no verb of its own; that it means the heat again is from the commentary, which also
  takes what heat first shows (तत्) as heat itself. अभितपति is "heats through" here, said of heat itself; of a maker
  and the thing made, the same verb is "brood over" (2.23.2, 3.1.3, 4.17.1).
- **7.11.2:** तेजस्वी and तेजस्वतः, "having तेजस्", are "brilliant": the word here is a quality of the person and of
  the worlds, while तेजस् itself, the element beside water and food, stays "heat". The Sanskrit has one word for both,
  so the reward echoes what is meditated on.
- **7.12.1:** प्रतिशृणोति is "hears in return", as the commentary explains it: one hears what the other has said; in
  the stories of adhyaya 4 the same verb is "answered". आकाशमभिजायते, "is born toward space", the commentary explains
  by a sprout, which grows up toward space.
- **7.12.2:** उरुगायवतः is "with wide room to move", as the commentary explains it.
- **7.13.1:** नैव ... कंचन is "not ... anyone"; the commentary supplies "sound" (शब्दम्): they would hear no sound at
  all. विजानाति, elsewhere "understands", is "recognizes" with sons and animals, as the commentary explains ("these
  are my sons").
- **7.14.1:** The subject of all the verbs is स्मरः (memory); the commentary explains it as the person who remembers.
  आशा is "hope"; the commentary explains it as longing for what one does not yet have.
- **7.14.2:** आशिषः is "wishes", as in 1.3.8.
- **7.15.1:** The commentary explains that nothing stands outside breath: what moves, what is given and the one it is
  given to are all breath.
- **7.15.2:** किंचित् is "something", the thing said, and भृशमिव is "rather harsh"; the commentary explains it as
  something unfitting, such as a rude form of address.
- **7.15.3:** The passage describes a cremation. समासम् and व्यतिषंदहेत् are "heap together" and "turn over and burn
  up", after the commentary (समस्य, व्यत्यस्य संदहेत्).
- **7.15.4:** अतिवादिन् is "one who goes beyond in speech": the commentary explains it as one whose speech passes
  beyond everything from name to hope. Elsewhere the word can be a reproach, for one who talks too much or too
  proudly, and so there is something to deny.
- **7.16.1:** विजिज्ञासितव्यम् and विजिज्ञासे, from "to understand" in the form that means wanting to, are "should
  seek to understand" and "seek to understand" in every step from here to 7.23.1. The particles तु एव are carried by
  "But it is ... that".
- **7.18.1:** मति is "thinking", the noun of मनुते, "thinks".
- **7.19.1:** श्रद्धा is "faith", trust in what is taught.
- **7.20.1:** निष्ठा is "standing firm", the noun of निस्तिष्ठति, "stands firm".
- **7.21.1:** कृति is "action", the noun of करोति, "acts"; the commentary explains it as restraint of the senses and
  gathering the mind to one point.
- **7.22.1:** सुखं लभते is literally "gains happiness"; the commentary explains that a person acts when they think
  there is a happiness for them to gain. नासुखं लब्ध्वा, literally "not on gaining what is not happiness", is given as
  "without gaining happiness", to match नाकृत्वा, "without acting", in 7.21.1.
- **7.23.1:** भूमन् is "the vast", a noun of the same family as भूयः, "greater", the word that marks each step from
  7.1.5 on. Its opposite अल्पम् is "the small".
- **7.24.1:** The commentary explains the last words: if you ask for some foundation, it is its own greatness; if you
  ask for the highest truth, it is founded on nothing at all.
- **7.24.2:** The Sanskrit is very short: नाहमेवं ब्रवीमि ब्रवीमीति होवाच, "I do not speak so; I speak, he said". The
  commentary joins "for one thing is founded on another" to the way of speaking he rejects, and takes "I speak" as
  leading into 7.25.1 (किंत्वेवं ब्रवीमि, "but in this way I speak"); the words in parentheses follow it, with "in
  another way" for its "in this way". आयतनानि, "dwellings" elsewhere, is "houses" here, in a list of possessions.
- **7.25.1:** अहंकारादेश is "the teaching of it as I", the vast taught through the word "I". पश्चात् and पुरस्तात् are
  "to the west" and "to the east" because south and north follow; they also mean "behind" and "in front".
- **7.25.2:** मिथुन is a couple, so आत्ममिथुनः is "paired with the self": the happiness of a pair, with no second
  person needed, as the commentary explains. स्वराज् is "self-ruled", set against अन्यराजानः, "ruled by others".
  कामचारः is "freedom to move as they wish" and अकामचारः its denial, which holds for every world.
- **7.26.1:** The list runs back down the ladder from breath to name, and then adds the mantras and the works (see
  7.4.1). आविर्भावतिरोभावौ, "appearing and disappearing", also has no step of its own.
- **7.26.2:** आहार is "what is taken in", most simply food; the commentary explains it as what the senses take in,
  kept free of attraction, aversion and delusion. सत्त्व is "inner being", after the commentary (अन्तःकरण). स्मृति is
  "remembrance", to keep it apart from स्मर, "memory", in 7.13. "To him" is Narada, as the commentary says, and the
  one called Skanda is Sanatkumara. भगवान् is "the blessed" here because it is a title before a name; as an address it
  is "sir". The print spells the name सनात्कुमारः here and सनत्कुमारम् in 7.1.1. The repetition marks the end of the
  adhyaya.

Places marked as uncertain, looked at again in the stage 5 review:

- 7.1.2: the names of several sciences are obscure; the commentary under the passage was followed for the words in
  parentheses, and its reading of पित्र्यम्, राशिम्, दैवम्, निधिम् as four items was kept, though the genders in 7.1.4
  (पित्र्यो राशिः, दैवो निधिः) would allow two.
- 7.2.1: the print lacks नक्षत्रविद्याम् in this list (seen on the page image); the English leaves it out, so this
  list is one item shorter than in 7.1.2, 7.1.4 and 7.7.1.
- 7.4.2: संक्लृप्त्यै (dative) is read as "because of", with the commentary; "for the resolve of" is also possible.
  The verb shifts toward "is made fit" from rain onward; "resolves" was kept throughout.
- 7.5.2: यदयं वेद is joined to what comes before it ("not there, whatever this one knows"); it can also open the next
  clause ("if this one knew").
- 7.6.1: the print has a single ध्यायन्तीव for the mountains and for gods and human beings; "and so do" is supplied.
  ध्यानापादांशाः follows the commentary.
- 7.9.1: अन्नस्यायै is irregular; "when food comes" follows the commentary, which reads it as the person to whom food
  comes (अन्नस्यायी) and also records the reading अन्नस्यायाः.
- 7.11.1: तदेतत् has no verb with it; "this (heat again)" follows the commentary.
- 7.12.1: आकाशमभिजायते is given literally, "toward space one is born", with the commentary's sprout in the note.
- 7.14.1: memory is the grammatical subject of recites, does and wishes; translated as it stands.
- 7.15.3: समासं व्यतिषंदहेत् follows the commentary's gloss.
- 7.24.2: ब्रवीमि ब्रवीमीति होवाच is elliptical; the commentary's construction was followed, with the supplied words
  in parentheses.
- 7.26.2: the counts (शतं च दश चैकश्च सहस्राणि च विंशतिः) are given as they stand, "a hundred and ten and one, and
  twenty thousand"; आहार and सत्त्व can be taken in more than one way (see the note).

### Adhyaya 8

Terms fixed in this adhyaya: दहर "small" (the small lotus and the small space (8.1.1, 8.1.2)); अन्वेष्टव्य /
विजिज्ञासितव्य "should be searched for / one should seek to understand" (fixed pair (8.1.1, 8.1.2, 8.7.1, 8.7.3);
विज्ञा is "understand", and the wish form is "seek to understand", as in adhyaya 7); समाहित "gathered" (what is held
in the space of the heart (8.1.3 to 8.1.5)); अपहतपाप्मा ... सत्यसंकल्पः "free of evil, free of old age, free of death,
free of sorrow, free of hunger, free of thirst, whose desires are true and whose resolve is true" (the formula of the
self, the same in 8.1.5, 8.7.1 and 8.7.3); पाप्मन्, पाप "evil" (one word for both); काम / संकल्प "desire / resolve"
(काम is also the thing desired; संकल्प is "resolve" throughout); कामचार "freedom to move as they wish" (8.1.6, 8.4.3,
8.5.4; adhyaya 7 uses the same word); पितरः "fathers" (8.2.1 only; the list goes on to mothers, brothers and sisters;
"ancestors" elsewhere); महीयते, महय्य "is exalted, to be exalted" (one root, one word (khanda 2, 8.8.4, 8.10.1));
संपन्न "endowed with" (khanda 2 and 8.6.3; "merged" in 6.8.1, where it stands with being); अनृत "untruth" (against
सत्य, "truth"); प्रजाः "people; creatures; offspring" ("people" in 8.1.5, who follow orders and live on their land;
"all these creatures" in 8.3.2, as in 6.9.2; Manu's "offspring" in 8.15.1, as in 3.11.4); संप्रसाद / संप्रसन्न "the
calm one / wholly calm" (one root, kept visible); अभिनिष्पद्यते "comes forth" (8.3.4, 8.4.2, 8.12.2, 8.12.3); एष
आत्मेति होवाचैतदमृतमभयमेतद्ब्रह्मेति "This is the self, he said. This is the deathless, the fearless; this is
Brahman." (refrain, the same in 8.3.4, 8.7.4, 8.8.3, 8.10.1, 8.11.1); सेतु "causeway" (a bank that both holds back and
can be crossed); नाडी "channel" (8.6.1 to 8.6.6); भगवः "sir" (address to the teacher; भगवतः in 8.7.3 is carried by it
too); उपनिषद् "hidden teaching" (a common noun, 8.8.4 and 8.8.5; one English word for it in all eight adhyayas); स्राम
"lame" (the dictionary sense; Shankara: one-eyed, or with running eyes or nose); भय "danger" (what Indra sees;
"fearless" for अभय); भोग्य "to be enjoyed" (Indra's refrain: I see nothing to be enjoyed in this); एवमेवैष मघवन् ...
वसापराणि "It is just so, Maghavan, he said. But this very (self) I will explain to you further. Live (here) another
thirty-two years." (Prajapati's refrain, 8.9.3, 8.10.4, 8.11.3 with five years and "none other than this"); आत्त
"held" (8.12.1, 8.12.6); प्रिय / अप्रिय "the pleasant / the unpleasant" (8.10.2, 8.12.1); प्रपद्ये, प्रपदन "I enter,
entry" (8.6.5, 8.13.1, 8.14.1; "take refuge in" in the prayer of 3.15); अनुविद् "find" (the self or the world of
Brahman, throughout); आप्नोति, अवाप्नोति "attains" (worlds and desires, 8.7.1 to 8.8.4, 8.12.6; as in adhyaya 7);
आत्मन् "self" (the self is "it"; "your self" in 8.8.1 lets "oneself" be heard too); ब्रह्म "Brahman" (ब्रह्मा in
8.15.1 is Brahma); प्राण "breath" (8.12.3); पुरुष "person" (8.7.4, 8.12.3, 8.12.4); देव "god" (दैव is "divine" in
8.12.5); अमृत "deathless" (अमृतत्व is "deathlessness" in 8.6.6); उपास् "meditate on" (8.12.6); तेजस् "heat" (8.6.3
only; the sun's light and heat in the channels); विद् / विज्ञा "know / understand" (विजानाति is "knows" only of a
dream (8.6.3, 8.11.1)); वायु "air" (8.1.3, 8.12.2); आकाश "space" (8.1.1 to 8.1.3, 8.12.2, 8.12.4, 8.14.1); लोक "world"
(throughout); अभिसंभू / अभिसंपद् "reach" (8.13.1, 8.15.1; one word for both, as in 3.14.4; of the steps of the path
after death (4.15.5, 5.10.1) अभिसंभू is "go into"); स्वर्ग लोक "the world of heaven" (8.3.3 and 8.3.5; as in adhyayas
1, 2 and 3); समित्पाणि "with fuel in hand" (8.7.2, 8.9.2, 8.10.3 and 8.11.2; as in 5.11.7); आचार्यकुल "the teacher's
house" (8.15.1; as in adhyayas 2 and 4); उपतापिन् "ill" (8.4.2; as in 6.15.1).

- **8.1.1:** ब्रह्मपुर, "the city of Brahman", is the body, and the small lotus is the heart, as 8.1.3 and 8.1.4 show.
  दहर is "small". विजिज्ञासितव्यम् is "should seek to understand", as in 7.16.1.
- **8.1.2:** The Sanskrit has only "if they should say to him" and "he should say"; the students and the teacher are
  supplied from Shankara's commentary on this passage. The answer is 8.1.3.
- **8.1.3:** अस्य, "of this one", is taken as the person who has the body: what is theirs here and what is not (for
  Shankara, what is lost or is still to come). "(around us)" is supplied to tell the two spaces apart.
- **8.1.4:** एतत् is the city of Brahman, the body.
- **8.1.5:** "(body)" is supplied, as Shankara supplies it; "(space)", for एतत्, is his too (अन्तराकाश). The passage
  gives only the first half of a comparison (यथा ह्येवेह, "just as here"); its second half is not stated, and 8.1.6
  opens a new comparison. अन्त is "region" here and in 8.2.10.
- **8.1.6:** पुण्य is "merit". कामचार is "freedom to move as they wish", in 8.4.3 and 8.5.4 also.
- **8.2.1:** पितरः is "fathers" here, against "ancestors" elsewhere, because the list goes on to mothers, brothers and
  sisters. The "person" is the one who has found the self (8.1.6). महीयते is "is exalted", the same verb as महीयमानः
  in 8.10.1 and महय्य in 8.8.4.
- **8.2.8:** वादित्र is the playing of instruments, instrumental music.
- **8.2.10:** अन्त is "region", as in 8.1.5.
- **8.3.1:** अनृत is "untruth"; अस्य is taken as "of one's own", one's own people. "(again)" is Shankara's (पुनः).
- **8.3.2:** अत्र, "there (within)", is the space in the heart, as Shankara takes it. The daily going is deep sleep
  (compare 8.6.3). इमाः सर्वाः प्रजाः is "all these creatures", as in 6.9.2, which speaks of the same deep sleep.
  प्रत्यूढाः is "drawn away", after his हृताः and बहिरपकृष्टाः.
- **8.3.3:** A play on sound: हृदि अयम्, "in the heart, this one", gives हृदयम्, "heart".
- **8.3.4:** संप्रसाद is "the calm one", the self at rest in deep sleep; the same root gives संप्रसन्न, "wholly calm",
  in 8.6.3 and 8.11.1. "He" is the teacher of 8.1.2. The refrain returns in 8.7.4, 8.8.3, 8.10.1 and 8.11.1.
- **8.3.5:** The syllables are those of सत्यम्, "truth" (8.3.4); the print joins them as सतीयम्. "Its" is supplied by
  the sense. यम् is explained by यच्छति, "holds".
- **8.4.1:** सेतु is a raised bank of earth that both holds water back and can be walked across; "causeway" keeps both
  senses. असंभेदाय follows Shankara's अविदारणाय, "so that they are not torn apart"; it may also mean "so that they do
  not run together".
- **8.4.2:** उपतापिन् is one in pain or illness. नक्तम्, usually "by night", is "night" here, as Shankara takes it
  (रात्रिरपि). अभिनिष्पद्यते, "comes forth", is the verb of 8.3.4.
- **8.5.1:** Khanda 5 explains the names of rites by plays on sound that English can seldom carry. Here यज्ञ,
  "sacrifice", is heard in यो ज्ञाता, "one who is a knower"; and इष्ट, "offering", in इष्ट्वा, "having made offering".
  Shankara gives इष्ट्वा as "having worshiped" (पूजयित्वा) and, as a second choice, "having sought" (एषणा).
  ब्रह्मचर्य is "chastity" for short: the student's life of chastity.
- **8.5.2:** सत्त्रायण, a long Soma session, is heard as सत्, "being", and त्राण, "protection". सत आत्मनस्त्राणम् is
  read with Shankara as protection of the self from (that is, given by) being; it could also be "protection of the
  self that is". मौन, "silence", is heard in मनुते, "thinks"; "(on it)" follows Shankara's ध्यायति.
- **8.5.3:** अनाशकायन, "the course of fasting", is heard as न नश्यति, "does not perish"; अरण्यायन, "the life in the
  forest", as the two seas अर and ण्य. The sky is third counting from the earth and the space between, as Shankara
  counts. Names: ऐरं मदीयम् is, in his gloss, filled with the cream of food and bringing gladness; सोमसवन pours out
  Soma; अपराजिता is "the unconquered". "(hall)" is his मण्डप, and he takes ब्रह्मणः here as Hiranyagarbha. The
  commentary explains a second तत् ("there") before अरश्च, as the witness reads; the base text prints one.
- **8.6.1:** नाडी is "channel"; अणिमन् is "a fineness", a fine essence.
- **8.6.2:** सृप्त is "slipped into", here and in 8.6.3. आतत, "stretches out", of the road, and प्रतायन्ते, "stretch
  out", of the rays, are from one root.
- **8.6.3:** समस्त is "wholly gathered in". विजानाति is "knows" here and in 8.11.1, against "understands" elsewhere,
  because what the sleeper lacks is any awareness of a dream. तेजस् is "heat": it is the light and heat of the sun in
  the channels, and no personal gift. संपन्न is "endowed with" here (Shankara: pervaded by), against "merged" in
  6.8.1, because it stands with the sun's heat. The opening words return in 8.11.1.
- **8.6.4:** अबलिमन् is "weakness", the failing of strength before death.
- **8.6.5:** स ओमिति वा होद्वा मीयते is obscure. Shankara gives it to the one who knows, who meditates on the self
  with Om; "(One who knows, thinking)" is from him (विद्वान्, ध्यायन्). वा ... वा, "either ... or", is not carried in
  the line; Shankara takes it as: upward if one knows, sideways if not. The first scan shows a dot over द्वा, which
  one of our readers keyed as an anusvara; a second scan of the same print has no dot, and the commentary reads उद्वा,
  so होद्वा is stored and translated.
- **8.6.6:** मूर्धन् is "the crown of the head".
- **8.7.1:** The formula is that of 8.1.5 and returns in 8.7.3; the last sentence returns in 8.12.6.
- **8.7.2:** Fuel in hand (समित्पाणि) is how a student comes to a teacher.
- **8.7.3:** भगवतः, the respectful "your", is carried by "sir", which also renders भगवः from 8.7.4 on.
- **8.7.4:** "(They asked:)" is supplied; the Sanskrit marks the change of speaker only by "sir" (भगवः).
  सर्वेष्वन्तेषु is "within all of these"; अन्त is "region" in 8.1.5 and 8.2.10.
- **8.8.1:** आत्मन् is both "self" and "oneself", and the whole story turns on that; "your self" is printed as two
  words to let both be heard.
- **8.8.3:** "These two" are the reflections in the water.
- **8.8.4:** उपनिषद् is "hidden teaching" here and in 8.8.5. In Virochana's mouth आत्मन् means the body, as Shankara
  says; the line keeps "self", since the mistake lies in that word.
- **8.8.5:** आसुरः is masculine and names the person, "of the demons", as Shankara takes it. भिक्षा is "alms";
  Shankara explains it here as scents, garlands, food and the like.
- **8.9.1:** "This (self)" is the reflection taken for the self. स्राम is "lame", the dictionary sense; Shankara
  explains it as one-eyed, or as one whose eyes or nose always run. परिवृक्ण is "maimed", with a hand or foot cut off
  in his gloss. भय, "fear", is "danger" here: what there is to fear. भोग्य is "to be enjoyed".
- **8.9.2:** Maghavan, "the bountiful one", is Indra.
- **8.9.3:** The refrain returns in 8.10.4 and, changed, in 8.11.3. What Prajapati said follows in 8.10.1.
- **8.10.1:** The danger itself comes in 8.10.2. स्राम is "lame", as in 8.9.1.
- **8.10.2:** विच्छादयन्ति is "chase", with Shankara (विद्रावयन्ति). The Sanskrit has एव, not इव, with "kill"; the
  first "(as it were)" follows Shankara, who takes एव there in the sense of इव.
- **8.10.4:** The first half repeats 8.10.2; see the note there.
- **8.11.1:** विजानाति is "knows" in "knows no dream", as in 8.6.3. संप्रति is "at that time"; Shankara also gives
  "rightly" (सम्यक्). विनाशमेवापीतः is "gone into sheer destruction"; he softens एव to "as if destroyed", but the line
  keeps Indra's own words.
- **8.11.2:** See the note on 8.11.1.
- **8.11.3:** अन्यत्र, usually "elsewhere", is with एतस्मात् "other than this", as Shankara takes it (अन्यं कंचन).
  Three times thirty-two years and five more make one hundred and one.
- **8.12.1:** आत्त is "held", also in 8.12.6. प्रिय and अप्रिय are "the pleasant" and "the unpleasant".
- **8.12.2:** The comparison (यथा) is completed in 8.12.3.
- **8.12.3:** The wording of 8.3.4 returns. जक्षत् is "laughing" or "eating"; Shankara gives both. उपजन is hard: "born
  beside it" follows his second gloss (born close to the self); his first is "born of the union of woman and man".
  प्रयोग्य is a horse or ox and आचरण a chariot or cart, as he explains them.
- **8.12.4:** "(of the eye)" follows Shankara, who takes आकाश here as the opening marked by the dark pupil. श्रोत्र is
  "hearing", so श्रवण is "listening" here. "That" (सः) is the self already spoken of, as Shankara takes it.
- **8.12.5:** "These desires" are the things desired. य एते ब्रह्मलोके, "those that are in the world of Brahman", is
  taken with the desires, as Shankara takes it.
- **8.12.6:** The closing sentence is that of 8.7.1. The doubled ending marks the close of the story.
- **8.13.1:** A mantra for recitation. Shankara takes "the dark" (श्याम) as the Brahman in the heart, too deep to see
  into, and "the dappled" (शबल) as the world of Brahman with its many desires. Rahu is the demon who swallows the moon
  in an eclipse. कृतात्मन् is "a self made complete", set against अकृत, "unmade". अभिसंभवामि is "I reach", as in
  3.14.4. प्रपद्ये is "I enter" here and in 8.14.1, where one goes from one thing into another; in the prayer of 3.15
  it is "I take refuge in".
- **8.14.1:** निर्वहिता, "one who carries through", is "what brings about", after Shankara (निर्वोढा, व्याकर्ता).
  यदन्तरा is "that within which"; it could also be "that which is between" the two. विशाम् is "of the people", the
  people beside Brahmins and kings. अनुप्रापत्सि is "I have reached"; Shankara takes it as a wish to reach. The last
  sentence is a prayer in veiled words: Shankara takes it of the female organ, which he says destroys the strength and
  knowledge of those who resort to it, and glosses the first अदत्क as "toothless", the second as "devouring", श्येत as
  red like a ripe jujube, and लिन्दु as slimy or slippery (पिच्छल); the line has "slippery". "(place)" is supplied.
- **8.15.1:** One long Sanskrit sentence, divided here. ब्रह्मा is Brahma. The first sentence is that of 3.11.4. कुल
  with the teacher is "house", as in 2.23.1 and 4.5.1. "(others)" is, for Shankara, sons and students. अन्यत्र
  तीर्थेभ्यः is "except where sacred rule allows", his gloss of तीर्थ (शास्त्रानुज्ञाविषय); others, he adds, take it
  otherwise.

Places marked as uncertain, looked at again in the stage 5 review:

- 8.1.5: the comparison (यथा ह्येवेह) has no second half in the text; translated as a comparison that stands alone.
- 8.3.4: "he said" has no named speaker; taken as the teacher of 8.1.2.
- 8.4.1: असंभेदाय is "so that they do not break apart"; "so that they do not run together" is also possible.
- 8.5.1: इष्ट्वा is given as "having made offering", which keeps the play on इष्ट, "offering"; Shankara gives "having
  worshiped" (पूजयित्वा) and, as a second choice, "having sought" (एषणा).
- 8.5.2: सत आत्मनस्त्राणम् read with Shankara as protection of the self from (given by) being; "of the self that is"
  is also possible.
- 8.5.3: ऐरं मदीयं, two words in this print, is kept as a name, Airam Madiyam, with Shankara's gloss in the note.
- 8.6.5: स ओमिति वा होद्वा मीयते is obscure, and वा ... वा, "either ... or", is not carried in the line. The two
  readers differ on a dot (A होद्वा, B होद्वां); a second scan of the same print has no dot, and the commentary (leaf
  n311) reads उद्वा ऊर्ध्वं वा, so होद्वा was translated, of the one who knows, with Shankara: "(One who knows,
  thinking) Om, does indeed go up".
- 8.9.1, 8.9.2, 8.10.1 to 8.10.4: स्राम is "lame" from the dictionary, against Shankara's "one-eyed" or "with running
  eyes or nose".
- 8.10.2, 8.10.4: घ्नन्ति त्वेव has एव, not इव; "(as it were)" there is supplied from Shankara. विच्छादयन्ति is
  "chase" with him.
- 8.11.1, 8.11.2: संप्रति is "at that time"; Shankara also gives "rightly".
- 8.12.3: उपजनम् is "born beside it", Shankara's second gloss; जक्षत् is "laughing", though "eating" is as good.
- 8.12.4: आकाशम् is taken with Shankara as the opening of the eye.
- 8.13.1: श्याम and शबल are left as plain colors; their sense is known only from the commentary.
- 8.14.1: the closing prayer (श्येतम्, अदत्कम् twice, लिन्दु) is construed from Shankara's glosses; without them
  अदत्कम् would be "toothless" both times.
- 8.15.1: अन्यत्र तीर्थेभ्यः follows Shankara's gloss of तीर्थ.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Chandogya is a teaching
   on Om, the chant, the self and Brahman, and it rests on the Upanishads' own belief about sacrifice, rebirth
   and worlds after death; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open the adhyaya file, copy
   the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the
   row gives, unless the row says otherwise.
2. Format: `Chandogya 6.2.1: "सदेव सोम्येदमग्र आसीदेकमेवाद्वितीयम्" (in the beginning, my dear, this was being alone, one only, without a second).`
3. Hard lines apply: a line supports the point and never labels a person. Much of this text is in the
   do-not-use list below, among it the births ranked by caste and a Chandala birth set beside a dog's and a
   pig's (5.10.7), the passages on death and what follows it (5.10.1 to 5.10.8), the fast of fifteen days
   (6.7.1, 6.7.2), which is a story and no instruction, and the trial by a heated axe (6.16.1, 6.16.2), which
   proves nothing about guilt.
4. Never hand a passage on death, rebirth or a world after death to someone who is grieving, ill or in crisis
   as if their pain did not matter, and never use "you are that" (6.8.7) or "I alone am all this" (7.25.1) to
   rank one person's knowing over another's, or to feed anyone's sense of being above others. Never hand either
   line to someone in mania or psychosis, or who believes they are God.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| The light beyond the sky and the light within a person | **3.13.7** | अथ यदतः परो दिवो ज्योतिर्दीप्यते विश्वतः पृष्ठेषु सर्वतः पृष्ठेष्वनुत्तमेषूत्तमेषु लोकेष्विदं वाव तद्यदिदमस्मिन्नन्तः पुरुषे ज्योतिः | Now the light that shines beyond this sky, on the heights above all, on the heights above everything, in the highest worlds, which have none higher, is the same as this light here within a person. The whole passage |
| What a life can offer: giving, doing no harm, speaking the truth | **3.17.4** | अथ यत्तपो दानमार्जवमहिंसा सत्यवचनमिति ता अस्य दक्षिणाः | Now discipline, giving, uprightness, doing no harm and speaking the truth: these are that person's gifts to the priests. The whole passage; it stands in a teaching that compares a life to a sacrifice, where priests are given gifts |
| Air gathering in fire, sun and moon | **4.3.1** | वायुर्वाव संवर्गो यदा वा अग्निरुद्वायति वायुमेवाप्येति | Air indeed is the gatherer. When a fire goes out, it goes into air alone. When the sun sets, it goes into air alone. When the moon sets, it goes into air alone. Quote these words only; Raikva says them in the story of Janashruti, and the sun and the moon follow in the same passage. It is an old picture of the world and no science |
| The teaching by which the unheard becomes heard | **6.1.3** | तमादेशमप्राक्ष्यः येनाश्रुतं श्रुतं भवत्यमतं मतमविज्ञातं विज्ञातमिति | Shvetaketu, my dear, now that you are so proud of mind, thinking yourself learned, and stiff, did you also ask for that teaching by which the unheard becomes heard, the unthought becomes thought, and what is not understood becomes understood? Quote these words only; the father calls his son proud and stiff just before them, and that is never a word to put down a student |
| In the beginning, being alone, one only | **6.2.1** | सदेव सोम्येदमग्र आसीदेकमेवाद्वितीयम् | In the beginning, my dear, this (world) was being alone, one only, without a second. About this some say: In the beginning this (world) was non-being alone, one only, without a second; from that non-being, being was born. Quote the first sentence only; the passage goes on to give the other saying, that in the beginning this was non-being alone |
| The small space in the heart, to be searched for | **8.1.1** | दहरोऽस्मिन्नन्तराकाशस्तस्मिन्यदन्तस्तदन्वेष्टव्यं तद्वाव विजिज्ञासितव्यमिति | Now, here in this city of Brahman is a small lotus, a dwelling, and within it a small space. What is within that should be searched for; that, truly, one should seek to understand. Quote these words only; the city of Brahman and the small lotus come just before them |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| Meditation on the whole, not a part | **2.1.1** | समस्तस्य खलु साम्न उपासनं साधु | Meditation on the whole Saman is good indeed. Whatever is good, people call it saman; whatever is not good, they call it asaman. Quote these words only, for oneself; they open the second adhyaya's teaching on the sung Saman |
| What I cannot find, dissolved like salt in water | **6.13.2** | तं होवाचात्र वाव किल सत्सोम्य न निभालयसेऽत्रैव किलेति | (The father said:) Come, sip from the edge of it (at the top). How is it? (The son:) Salt. (The father:) Sip from the middle. How is it? (The son:) Salt. (The father:) Sip from the (other) edge (at the bottom). How is it? (The son:) Salt. (The father:) Throw it away, and then come to me. He did so, (and said:) It is there always. (The father) said to him: Being is indeed here, my dear, and you do not perceive it; it is indeed right here. Quote the father's last words only, for oneself; the salt was put in water the night before (6.13.1) and could not be found by feeling for it |
| Breaking a seed and finding nothing I can see | **6.12.1** | किमत्र पश्यसीति न किंचन भगव इति | (The father said:) Bring a banyan fruit from here. (The son:) Here it is, sir. (The father:) Break it. (The son:) It is broken, sir. (The father:) What do you see in it? (The son:) These seeds, sir, fine ones, as it were. (The father:) Come, break one of them. (The son:) It is broken, sir. (The father:) What do you see in it? (The son:) Nothing at all, sir. Quote the last question and answer only, for oneself; the father goes on to say that from this fineness the great banyan stands (6.12.2) |
| Coming to a teacher with what I already know | **7.1.1** | यद्वेत्थ तेन मोपसीद ततस्त ऊर्ध्वं वक्ष्यामीति | Teach me, sir: with these words Narada came to Sanatkumara (as a student). (Sanatkumara) said to him: Come to me with what you (already) know; then I will tell you what is beyond that. Quote Sanatkumara's words only, for oneself; Narada then tells the long list of what he has learned (7.1.2) |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its
block, with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of
guidance until a passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0
above covers that, so it is not listed as a reason here. The reasons began as the caution leads
that stood under "Not yet done", each tested against its passage; no lead was dropped, some were reworded, and
more passages were added in review.

| Passages | Why |
|---|---|
| 1.1.6 | Never quote to someone hurt in a marriage or by sexual harm, or as a word about anyone's relationship: the line uses the union of a couple as an image for a syllable and promises nothing about real partners. Never guidance |
| 1.1.7 | Never quote to someone whose hopes have failed, as if knowing or chanting better would have brought what they wanted: it is a promise attached to a meditation. Never guidance |
| 1.1.8 | Never quote to someone whose hopes have failed: it is a promise attached to a meditation. Never quote as a word about consent between people. Never guidance |
| 1.1.10 | Never quote to belittle someone's simple or untaught worship, or to tell someone their prayer failed for want of knowledge or faith. Never guidance |
| 1.2.2 | Never quote to someone who has lost the sense of smell or has a breathing illness: the breath "pierced with evil" is part of the story and no account of an illness. Never guidance |
| 1.2.3 | Never quote to someone who has a speech difficulty or is being doubted: speech "pierced with evil" is part of the story and no judgment on a speaker. Never guidance |
| 1.2.4 | Never quote to someone who is blind, losing sight or in treatment for the eyes: sight "pierced with evil" is part of the story and no account of an illness. Never guidance |
| 1.2.5 | Never quote to someone who is deaf, losing hearing or hearing voices: hearing "pierced with evil" is part of the story and no account of an illness. Never guidance |
| 1.2.6 | Never quote to someone with a mental illness, or troubled by unwanted thoughts: the mind "pierced with evil" by demons is part of the story and never an account of an illness. Never guidance |
| 1.2.8 | Never quote as a threat or a curse against an opponent, and never to someone who has been harmed, as if one who knew the right thing would have been safe. Never guidance |
| 1.2.9 | Never quote to someone who is dying, or to anyone who has sat at a deathbed or is grieving: the line describes the open mouth at death. Never guidance |
| 1.2.14 | Never quote to someone whose hopes have failed, as if better practice would have brought what they wanted: it is a promise attached to a meditation. Never guidance |
| 1.3.1 | Never quote to someone living with an anxiety illness or depression as a promise that knowing this will drive it away. Never guidance |
| 1.3.3, 1.3.4 | Never quote as breathing advice, least of all to someone with a lung or heart illness, a breathing difficulty or panic. Never guidance |
| 1.3.5 | Never quote as advice to hold the breath in effort, least of all to someone with a heart or lung illness, raised blood pressure or a pregnancy. Never guidance |
| 1.3.7 | Never quote to someone who is hungry or poor, and never to someone with an eating disorder: it promises food for a meditation. Never guidance |
| 1.3.8 | Never quote to someone whose hopes or prayers have failed: it opens a rite with a promised reward. Never guidance |
| 1.3.12 | Never quote to someone whose prayer was not answered, as if carelessness were the cause: it is a rite with a promised reward. Never guidance |
| 1.4.2 | Never quote to someone who is dying, bereaved or afraid of death: it tells of gods who are afraid of death and cover themselves against it. Never guidance |
| 1.4.3 | Never quote to someone who is dying, bereaved or afraid of death: the image is of death seeing the gods as one sees a fish in water. Never guidance |
| 1.4.4 | Never quote as a word for someone bereaved, gravely ill or in crisis: it promises deathlessness and freedom from fear. Never guidance |
| 1.4.5 | Never quote as a word for someone bereaved, gravely ill or in crisis, and never where it could make death look like a gain: it promises deathlessness. Never guidance |
| 1.5.2, 1.5.4 | Never quote to someone childless, trying for a child, who has lost a child, or who has one child or only daughters: the line ties the number of sons to a meditation. Never guidance |
| 1.6.5 | Never quote in talk about skin color or looks: the white and the black here are colors of the sun. Never guidance |
| 1.6.6 | Never quote in talk about skin color or looks: the white and the black here are colors of the sun, and the gold is the person seen within it. Never guidance |
| 1.6.7 | Never quote as a word about anyone's eyes, face or color: the comparison can sound like mockery. Never guidance |
| 1.7.4 | Never quote to someone losing sight or in treatment for the eyes, or in talk about eye or skin color: the white and the black here only liken the eye to the verse and the chant. Never guidance |
| 1.7.6 | Never quote to an artist or anyone else who is struggling for money, as if a right song would have made them rich. Never guidance |
| 1.7.7 | Never quote as a word for someone bereaved, gravely ill or in crisis: it promises heavenly worlds. Never guidance |
| 1.7.8 | Never quote to someone whose hopes or prayers have failed: it is a rite with a promised reward. Never guidance |
| 1.7.9 | Never quote to someone whose hopes or prayers have failed, and never to support anyone who sells rites as a sure way to a wish: it is a rite with a promised reward. Never guidance |
| 1.8.2 | Never quote in talk about caste or about who should speak first: two men are asked to speak first and are called Brahmins, which belongs to the story. Never guidance |
| 1.8.6, 1.8.8 | Never quote as a threat, and never to someone who has been hurt in the head or who fears a curse: the line speaks of a head falling off for a wrong claim. Never guidance |
| 1.9.1 | Never quote as a comfort to someone bereaved: "go home into space" speaks of all beings and says nothing about one person's death. Never guidance |
| 1.9.2 | Never quote as a word for someone bereaved, gravely ill or in crisis: it promises higher worlds. Never guidance |
| 1.9.3 | Never quote to someone childless or who has lost a child, and never to someone whose life is hard, as if their family had failed to know something: the line ties a better life to a line of descendants. Never guidance |
| 1.9.4 | Never quote as a word for someone bereaved, gravely ill or in crisis: it makes a promise about the next world. Never guidance |
| 1.10.1 | Never quote to someone living through hunger, a failed harvest or the loss of a home, as a lesson in how to bear it. The line, with the commentary, takes the wife as a young girl: never in any talk of marriage, and never where it would excuse child marriage. Never guidance |
| 1.10.2 | Never quote to someone who has to ask for food, as a lesson in how to bear it. Never guidance |
| 1.10.3 | Never quote in talk about caste or about whose food or water is clean, and never to someone who has been refused or shamed over food or drink. Never guidance |
| 1.10.4 | Never quote in talk about caste or about whose food is clean, never to someone with an eating disorder, and never to shame someone for what they ate or did in need. Never guidance |
| 1.10.5 | Never quote as a model of how a wife should eat after her husband or live on what he leaves. Never guidance |
| 1.10.6 | Never quote to someone who is hungry or out of work, as advice. Never guidance |
| 1.10.9, 1.10.10, 1.10.11, 1.11.4, 1.11.6, 1.11.7, 1.11.8 | Never quote as a threat, and never to someone who has been hurt in the head, who fears a curse, or who worries about having made a mistake in worship: the line speaks of a head falling off for singing without knowledge. Never guidance |
| 1.11.5 | Never quote as a threat, and never to someone who has been hurt in the head, who fears a curse, or who worries about having made a mistake in worship: the line speaks of a head falling off for singing without knowledge. Never quote as a comfort to someone bereaved: it speaks of all beings and says nothing about one person's death. Never guidance |
| 1.11.9 | Never quote as a threat, and never to someone who has been hurt in the head, who fears a curse, or who worries about having made a mistake in worship: the line speaks of a head falling off for singing without knowledge. Never quote to someone with an eating disorder or in hunger. Never guidance |
| 1.12.2 | Never quote to mock someone who asks for food, and never as an insult that likens people, priests or singers to dogs. Never quote to someone in hunger or with an eating disorder: the dogs say that they are truly hungry. Never guidance |
| 1.12.4 | Never quote as an insult that likens priests or worshipers to dogs. Never guidance |
| 1.12.5 | Never quote to someone with an eating disorder or in hunger. Never guidance |
| 1.13.4 | Never quote to someone who is hungry or poor, and never to someone with an eating disorder: it promises food for a teaching. Never guidance |
| 2.3.2 | Never quote to a farmer or anyone facing drought or flood: it promises rain from a meditation, and could read as blame or false hope. Never guidance |
| 2.4.2 | Never quote to anyone who has lost someone to drowning or a flood, or as advice about safety in water: it promises that the one who meditates does not die in water. Never guidance |
| 2.6.1, 2.18.1 | Never quote as a word about any person or group: the list counts the person among the animals. Never guidance |
| 2.8.3 | Never quote to anyone who is hungry, poor or struggling with eating: it promises plenty of food from a meditation. Never guidance |
| 2.9.6 | Never quote to anyone who is pregnant or has lost a pregnancy: it says embryos are held up and do not fall, which is untrue as a promise and cruel after a miscarriage. Never guidance |
| 2.9.8 | Never quote to the newly bereaved: it ties the dead and their being laid down to a part of a chant. Never guidance |
| 2.10.1 | Never quote to the dying, the seriously ill or the bereaved: it speaks of a meditation that goes beyond death. Never guidance |
| 2.10.5 | Never quote to the bereaved, the dying or anyone thinking of ending their life: it speaks of a place free of sorrow beyond the sun. Never guidance |
| 2.10.6 | Never quote to the dying, the seriously ill or the bereaved: it promises, from a meditation that goes beyond death, a victory beyond the sun. Never guidance |
| 2.11.2, 2.12.2, 2.16.2, 2.17.2, 2.18.2 | Never quote to anyone who is ill, childless or grieving a child or an early death: it promises a full life and offspring to the one who knows the chant. Never guidance |
| 2.13.1 | Never quote as guidance to anyone: it describes sexual union as a rite, wholly from the man's side. Never guidance |
| 2.13.2 | Never quote to anyone, and above all not on sex, consent, marriage, fidelity or infertility: it promises offspring from every union and says no woman is to be turned away. Never guidance |
| 2.14.2 | Never quote to anyone who is ill, childless or grieving a child or an early death: it promises a full life and offspring to the one who knows the chant. Never quote to someone suffering from heat or drought: the vow forbids speaking ill of the burning sun. Never guidance |
| 2.15.2 | Never quote to anyone who is ill, childless or grieving a child or an early death: it promises a full life and offspring to the one who knows the chant. Never quote to someone suffering from a flood: the vow forbids speaking ill of the rain. Never guidance |
| 2.19.2 | Never quote to anyone with a disability, an injury or an illness, or who is childless or bereaved: it promises whole and straight limbs, long life and offspring to the one who knows the chant. Never quote as diet advice, or to someone with an eating disorder: it forbids a food for a year or for good. Never guidance |
| 2.20.2 | Never quote in any talk of caste: the vow singles out Brahmins as beyond criticism. Never quote to anyone ill, childless or bereaved: it promises a full life, offspring and the world of the deities. Never guidance |
| 2.21.2 | Never quote to anyone in a manic, grandiose or detached state: it says that the one who knows becomes everything. Never guidance |
| 2.21.4 | Never quote to anyone in a manic, grandiose or detached state: I am everything, with the world bringing gifts, is a meditation at the end of a long teaching and no estimate of oneself. Never guidance |
| 2.22.2 | Never quote to the bereaved as a promise: it speaks of winning heaven for someone by singing. Never guidance |
| 2.22.3 | Never quote to anyone who stammers or has another speech difficulty: it has someone faulted for how the sounds are said. Never guidance |
| 2.22.4 | Never quote to anyone under threat or in a quarrel, or as an answer to criticism: it threatens the critic with being crushed and burned. Never guidance |
| 2.22.5 | Never quote to anyone who stammers or has another speech difficulty, or who is dying or bereaved: it ties saying sounds rightly to keeping away from Death. Never guidance |
| 2.23.1 | Never quote to a student or worker who is exhausted or being mistreated: it praises wearing oneself out in a teacher's house. Never quote to the bereaved or dying as a promise of merit or deathlessness. Never guidance |
| 2.24.2 | Never quote to belittle someone's simple or untaught worship, or to say that a rite failed for want of knowledge: the commentary itself says that one who knows only the rite is not barred. Never guidance |
| 2.24.5, 2.24.9 | Never quote to the dying, the bereaved or anyone thinking of ending their life: it speaks of going to a world after this life, through a rite. Never guidance |
| 2.24.6, 2.24.10, 2.24.15 | Never quote to the dying, the bereaved or anyone thinking of ending their life: it speaks of a world to be reached after this life, through a rite. Never guidance |
| 3.6.1, 3.7.1, 3.8.1, 3.9.1, 3.10.1 | Never quote to someone with an eating disorder, or who is fasting to the point of harm or going hungry: it says the gods neither eat nor drink. Never guidance |
| 3.11.4 | Never quote to a daughter, a younger child or anyone refused teaching, as a reason they may not learn: it tells of the teaching handed by a father to his eldest son. Never guidance |
| 3.11.5 | Never quote to a daughter, a younger child or anyone refused teaching, as a reason they may not learn: the passage keeps the teaching to an eldest son or a resident student. Never guidance |
| 3.11.6 | Never quote to someone who has asked to be taught and been refused, or who feels shut out of sacred learning: it says to tell no one else. Never guidance |
| 3.13.6 | Never quote to someone who is childless, has lost a child or has only daughters, nor to the dying or the bereaved: it promises a hero born in the family and heaven to the one who knows. Never guidance |
| 3.13.8 | Never quote to someone who has ringing in the ears or a fever, who is deaf or losing hearing, or who is anxious about the body, as a sign of anything: the passage reads the body's warmth and the sound in closed ears as signs of the inner light. Never guidance |
| 3.14.1 | Never quote to the dying, the bereaved, someone in despair or anyone thinking of ending their life: it says that what a person becomes after death follows the purpose held in life, and can be heard as a judgment on the dead. Never guidance |
| 3.14.4 | Never quote to anyone thinking of ending their life, nor to the dying or the bereaved unless they hold this faith themselves: it speaks of what is reached after death and praises having no doubt. Never guidance |
| 3.15.2 | Never quote to anyone who has lost a child or whose child is ill: it says that the one who knows this does not weep for a dead son, and can be heard as blame. Never guidance |
| 3.15.3 | Never quote to a parent whose child is ill or has died, as a protection that works or should have worked: it is a prayer for a son's long life. Never guidance |
| 3.16.1 | Never quote to someone grieving a person who died young, or who is ill: with 3.16.3 and 3.16.5 it counts a full life as 116 years. Never guidance |
| 3.16.2, 3.16.4, 3.16.6 | Never quote to anyone who is ill or caring for the ill, nor as a treatment: it promises recovery to one who says the words, and saying words cures no illness. It can also hurt the family of someone who died young. Never guidance |
| 3.16.3 | Never quote to the bereaved: it says that the breaths make everyone weep. Never guidance |
| 3.16.5 | Never quote to someone grieving a person who died young, or who is ill: with 3.16.1 and 3.16.3 it counts a full life as 116 years. Never guidance |
| 3.16.7 | Never quote to anyone who is ill, dying or bereaved: it defies illness and promises 116 years to the one who knows, which no knowledge can give. Never guidance |
| 3.17.1 | Never quote to anyone who is going hungry, who has an eating disorder, or who is depressed or grieving: it calls hunger, thirst and joylessness a consecration. Never guidance |
| 3.17.3 | Never quote to a child, nor to anyone who has been harmed or pressured sexually: it speaks of a sexual matter. Never guidance |
| 3.17.5 | Never quote to anyone who is dying, bereaved or thinking of ending their life, nor to anyone who has lost a pregnancy: it speaks of birth and calls death the closing bath. Never guidance |
| 3.17.6 | Never quote to anyone thinking of ending their life, nor to the dying or their family unless they ask for it: it gives words for the final hour. Never guidance |
| 3.19.1 | Never quote to someone who is pregnant or has lost a pregnancy: it pictures the world as an egg that breaks open. Never guidance |
| 3.19.2 | Never quote to someone who is pregnant or has lost a pregnancy: it pictures the world as the broken egg and membranes of a birth. Never guidance |
| 4.1.7 | Never quote to or about anyone by caste: read alone it seems to rank people by birth, while Shankara takes "Brahmin" here as one who knows Brahman. Never guidance |
| 4.1.8 | Never quote to someone with a skin disease, or about them: the detail belongs to Raikva's story and could read as mockery. Never guidance |
| 4.2.3 | Never quote to or about anyone by caste: a man is called Shudra as a rebuke. Never quote on marriage or to a woman or girl: a daughter is brought along with cows as a gift. Never guidance |
| 4.2.4 | Never quote on marriage or to a woman or girl: a daughter is offered as a wife in a list of gifts. Never guidance |
| 4.2.5 | Never quote to or about anyone by caste, and never to a woman or girl or on marriage: a man is called Shudra, and a girl given as a gift is said to have won the teaching by her face. Never guidance |
| 4.3.5 | Never quote to someone who is hungry or has been refused help, or to excuse a refusal: a student begging food is given nothing. Never guidance |
| 4.3.6 | Never quote to someone who is hungry or has been refused help, or to excuse a refusal: it is the answer of a student who begged food and was given nothing. Never guidance |
| 4.3.8 | Never quote to someone who is hungry or poor, or to someone with an eating disorder: it promises food as the fruit of knowing. Never guidance |
| 4.4.1, 4.4.2, 4.4.4 | Never quote to someone unsure of their parentage, born outside marriage, adopted or raised by a single mother, nor to such a mother: read alone it points at birth, where the story itself honors the truth told (4.4.5). Never guidance |
| 4.4.5 | Never quote the first sentence to or about anyone by caste: it ties truthfulness to being a Brahmin. The words "You did not depart from the truth" are safe on their own. Never guidance |
| 4.8.4 | Never quote to someone who has lost a home or has none: it promises a dwelling as the fruit of a meditation. Never guidance |
| 4.9.3 | Never quote to belittle someone who learned alone, or to press anyone to stay with a teacher: it praises what is learned from a teacher. Never guidance |
| 4.10.2 | Never quote to excuse a teacher or employer who wears someone out or ignores them: a worn-out student is left untaught without a word. Never guidance |
| 4.10.3 | Never quote to someone who is ill, depressed, grieving or struggling with food: a student in distress refuses to eat, and it could read as approval. Never guidance |
| 4.11.2, 4.12.2, 4.13.2 | Never quote to someone ill or dying, to the bereaved, or to anyone who is childless or has lost a child: it promises long life and unbroken descendants as the fruit of a meditation. Never guidance |
| 4.14.3 | Never quote the lotus leaf line to excuse a wrong, or to someone harmed by one: it speaks of a person who knows Brahman and gives no license to do evil. Never guidance |
| 4.15.1 | Never quote to someone with an eye illness or injury, or as advice on treating the eyes: pouring ghee or water into the eye is an illustration. Never guidance |
| 4.15.5 | Never quote to the dying, or to the bereaved about their dead: it speaks of funeral rites as making no difference, and promises the path only to those who know. Never guidance |
| 4.16.3 | Never quote to someone who has lost a leg or walks with difficulty, nor to someone whose prayer or rite was followed by a loss: it compares a failed rite to a one-footed walker and blames the harm on a fault in the rite. Never guidance |
| 4.16.5 | Never quote to someone who cannot walk, nor as a promise that a rite will bring gain. Never guidance |
| 4.17.8 | Never quote to someone ill, or in place of treatment: the healing is of a rite, and medicine is only the comparison. Never guidance |
| 5.1.3 | Never quote to someone who is blind or losing their sight: it calls sight the foundation on which one stands firm. Never guidance |
| 5.1.4 | Never quote to someone whose hopes have failed, as a promise that desires will be granted or as a sign that they lacked knowledge. Nor to someone who is deaf or losing their hearing: it calls hearing itself fulfillment. Never guidance |
| 5.1.7 | Never quote to someone who is dying, bereaved or ashamed of their body: it speaks of how a body looks when life leaves it. Never guidance |
| 5.1.8 | Never quote to or about a person who cannot speak: it uses the disability as an illustration, in the terms of its time. Never guidance |
| 5.1.9 | Never quote to or about a person who is blind or losing their sight: it uses the disability as an illustration, in the terms of its time. Never guidance |
| 5.1.10 | Never quote to or about a person who is deaf or losing their hearing: it uses the disability as an illustration, in the terms of its time. Never guidance |
| 5.1.11 | Never quote to or about a person with dementia, a mental illness or an intellectual disability, or to a child: it speaks of living without a mind. Never guidance |
| 5.1.12 | Never quote to someone who is dying or newly bereaved: it pleads with the breath not to leave the body. Never guidance |
| 5.2.1 | Never quote as advice on what to eat, or to someone with an eating disorder, an allergy or a dietary vow: it is about breath, and it says that nothing is not food. Never guidance |
| 5.2.2 | Never quote to a person in poverty as a promise that clothing will come. Never guidance |
| 5.2.3 | Never quote to someone who is ill or childless as a promise of recovery or fertility: the dry stump is a figure of praise for the teaching. Never guidance |
| 5.2.4, 5.2.5, 5.2.6 | Never quote as a method to gain rank, power or success, and never as instructions to prepare or drink anything: it is an old rite with a promised reward. Never guidance |
| 5.2.7 | Never quote as a method to gain success or to read dreams, or as a statement about women: it is an old rite with a promised reward, in which a woman seen in a dream is an omen. Never guidance |
| 5.2.8 | Never quote as dream reading or as a statement about women: a woman appears here only as an omen in an old rite with a promised reward. Never guidance |
| 5.3.2 | Never quote to someone newly bereaved who asks where the dead have gone. Never guidance |
| 5.3.4 | Never quote to a student who has failed or been shamed for not knowing: a king asks here how one who does not know could claim to have been taught. Never guidance |
| 5.3.5 | Never quote about anyone's birth or community: the son's phrase for the king is a slur on his standing, spoken in anger. Never guidance |
| 5.3.7 | Never quote to rank one caste above another or to argue who may rule or learn: it is a king's claim about his own class. Never guidance |
| 5.7.2 | Never quote to someone facing infertility, and never as an account of the body: it is an image from sacrifice. Never guidance |
| 5.8.1 | Never quote to a woman about her body, in any sexual setting, to a minor, or to anyone who has suffered sexual harm: it describes sexual union and a woman's body as parts of a sacrifice. Never guidance |
| 5.8.2 | Never quote to anyone trying to conceive, pregnant, or grieving a miscarriage or a stillbirth, and never as an account of conception: it is an image from sacrifice. Never guidance |
| 5.9.1 | Never quote to anyone who is pregnant, or who has lost a pregnancy or a child, and never as medical information about how long a pregnancy lasts. Never guidance |
| 5.9.2 | Never quote to the bereaved or the dying, or about someone's early death: it says that life lasts its span and describes the body being carried to the fire. Never guidance |
| 5.10.1, 5.10.2, 5.10.3, 5.10.5 | Never quote to the bereaved or the dying as an account of where a particular person has gone. Never guidance |
| 5.10.4 | Never quote to the bereaved or the dying as an account of where a particular person has gone. It says that the gods eat them. Never guidance |
| 5.10.6 | Never quote to the bereaved, to anyone trying to conceive, or as an account of where a child comes from: that a life comes down in rain and passes through food into seed is an old belief, and it is wrong about the body. Never guidance |
| 5.10.7 | Never quote to or about anyone regarding caste, birth, poverty, disability or misfortune. It ranks births by caste, sets a Chandala birth beside a dog's and a pig's, and blames birth on past conduct. It is recorded as the text states it, and the library does not teach it. Never guidance |
| 5.10.8 | Never quote to the bereaved, to someone in despair or thinking of suicide, or about anyone's birth: it speaks of lives that are only being born and dying, and it holds the command: die. Never guidance |
| 5.10.9 | Never quote to someone living with addiction, to their family, or to anyone shunned for the company they keep: it condemns them as fallen. It also weighs a killing by the caste of the one killed. Never quote to someone harmed by a teacher's sexual conduct, whom the words about the teacher's bed could wound. Never guidance |
| 5.10.10 | Never quote as an excuse for wrongdoing or as a promise that knowledge cancels harm done to others. Never guidance |
| 5.11.5 | Never quote to or about a woman regarding her conduct, or to someone living with addiction, in poverty or without schooling: it is a king's boast that his country has no such people. Never guidance |
| 5.12.2 | Never quote to someone with an illness or injury of the head, or as a threat to anyone who believes or prays differently: it says a part of the body would have failed. Nor to the childless, whom its promise of what is dear could hurt. Never guidance |
| 5.13.2 | Never quote as approval of owning people: female slaves are counted here among a man's wealth. Never quote to someone with blindness or failing sight, or as a threat to anyone who believes or prays differently: it says a part of the body would have failed. Nor to the childless, whom its promise of what is dear could hurt. Never guidance |
| 5.14.2 | Never quote to someone with a breathing illness, or who is dying or bereaved, or as a threat to anyone who believes or prays differently: it says a part of the body would have failed. Nor to the childless, whom its promise of what is dear could hurt. Never guidance |
| 5.15.1 | Never quote to the childless or the poor: it treats children and wealth as the reward of a meditation. Never guidance |
| 5.15.2 | Never quote to someone with a serious illness or injury of the body, or as a threat to anyone who believes or prays differently: it says a part of the body would have failed. Nor to the childless, whom its promise of what is dear could hurt. Never guidance |
| 5.16.1 | Never quote to the poor or the sick as if their state showed a lack of devotion. Never guidance |
| 5.16.2 | Never quote to someone with an illness of the bladder or kidneys, or as a threat to anyone who believes or prays differently: it says a part of the body would have failed. Nor to the childless, whom its promise of what is dear could hurt. Never guidance |
| 5.17.1 | Never quote to the childless: it treats children as the reward of a meditation. Never guidance |
| 5.17.2 | Never quote to someone with a disability or illness of the legs or feet, or as a threat to anyone who believes or prays differently: it says a part of the body would have failed. Nor to the childless, whom its promise of what is dear could hurt. Never guidance |
| 5.18.1 | Never quote to belittle another person's belief or worship as partial: it is a king's correction of six people who had come to ask him. Never guidance |
| 5.19.2, 5.20.2, 5.21.2, 5.22.2, 5.23.2 | Never quote to someone who is hungry, childless or poor as a promise of offspring, animals or food. Never guidance |
| 5.24.1 | Never quote to belittle anyone's worship. Never guidance |
| 5.24.3 | Never quote as an excuse for wrongdoing or as a promise that a rite cancels harm done to others. Never guidance |
| 5.24.4 | Never quote to or about anyone regarding caste, or as approval of giving leftovers to people held to be low: its point is that such a gift is an offering, but it takes the ranking of its time for granted. Never guidance |
| 5.24.5 | Never quote to a parent who cannot feed their children, to a hungry child, or to someone who has lost their mother. Never guidance |
| 6.1.1 | Never quote to anyone about their caste, family or lack of schooling: it measures a person by birth and study. Never guidance |
| 6.1.2 | Never quote to put down a student or a young person home from study: the text calls Shvetaketu proud and stiff. Never guidance |
| 6.2.3 | Never quote to a grieving person: it explains tears as water that comes from heat. Never guidance |
| 6.2.4 | Never quote to someone who has lost a crop or a home to flood or drought. Never guidance |
| 6.5.1, 6.5.2, 6.5.3, 6.6.3, 6.6.4 | Never quote to anyone about illness, diet or the body: it is an old account of digestion, it is wrong about the body, and it gives no medical advice. Never guidance |
| 6.5.4, 6.6.2, 6.6.5 | Never quote to someone with a mental illness or an eating disorder as an explanation of their state: that food becomes the mind is an old account, and it is wrong about the body. Never guidance |
| 6.7.1, 6.7.2 | Never quote to anyone who is fasting, ill, elderly, pregnant or living with an eating disorder: fifteen days without food is dangerous, and this is a story and no instruction. Never guidance |
| 6.7.3 | Never quote to anyone who is fasting, or whose memory is failing. Never guidance |
| 6.7.4 | Never quote to anyone who is fasting, or whose memory is failing: it can sound as if a meal would bring the memory back. Never guidance |
| 6.7.5 | Never quote together with the story of the fast to anyone who is fasting, ill, elderly, pregnant or living with an eating disorder: fifteen days without food is dangerous (see 6.7.1). Never guidance |
| 6.7.6 | Never quote to anyone who is fasting, living with an eating disorder or a mental illness, or whose memory is failing: it explains the mind by food, an old account that is wrong about the body. Never guidance |
| 6.8.1 | Never quote to someone who has lost a person in their sleep, or to someone with trouble sleeping. Never guidance |
| 6.8.3 | Never quote to someone who is going hungry. Never guidance |
| 6.8.5 | Never quote to someone who lacks clean water, or who is not allowed to drink because of illness. Never guidance |
| 6.8.6 | Never quote to someone who is dying or newly bereaved, or to their family: it lists what stops at death. Never guidance |
| 6.8.7, 6.9.4, 6.10.3, 6.12.3, 6.13.3, 6.14.3, 6.15.3 | Never quote "you are that" to someone in mania or psychosis, or who believes they are God, and never to rank one person above another: "that" is the self of all this, and the words set no one apart. Never guidance |
| 6.9.2 | Never quote to a newly bereaved person as comfort or as fact about the dead: the commentary applies this merging to sleep, to death and to the end of the world. Never guidance |
| 6.9.3, 6.10.2 | Never quote to a bereaved person, or about any person as an insult: it speaks of creatures returning as animals and insects. Never guidance |
| 6.11.1 | Never quote to a victim of violence, or to someone who has been injured: the tree is struck and is said to stand rejoicing. Never guidance |
| 6.11.2 | Never quote to someone who has lost a limb or its use, or who is dying, or to their family. Never guidance |
| 6.11.3 | Never quote to someone dying, newly bereaved or thinking of ending their life: it can sound as if the death of the body does not matter. Never quote "you are that" to someone in mania or psychosis, or who believes they are God. Never guidance |
| 6.12.2 | Never quote "Have faith" to close a question or to press someone who doubts: here it follows an experiment the son has just made. Never guidance |
| 6.14.1 | Never quote to someone who has been abducted, trafficked or abandoned, or about a blind person. Never guidance |
| 6.14.2 | Never quote to someone thinking of ending their life, or to someone dying: the last sentence is explained as release when the body falls. Never guidance |
| 6.15.1, 6.15.2 | Never quote to someone who is dying, to their family, or to someone caring for a person who no longer knows them. Never guidance |
| 6.16.1, 6.16.2 | Never quote to or about anyone accused of a crime, a victim of violence or torture, or someone with burns: it describes a trial by a heated axe, and being burned or not burned proves nothing about guilt: telling the truth does not keep a hand from burning. Never guidance |
| 6.16.3 | Never quote the first clause to or about anyone accused of a crime; see 6.16.1. Never quote "you are that" to someone in mania or psychosis, or who believes they are God. Never guidance |
| 7.1.3 | Never quote to someone in grief as a reproach, as if their sorrow showed that they do not know the self; Narada says it of himself. Never guidance |
| 7.2.1 | Never quote to a person who cannot speak, or to the family of one, as if nothing could be known without speech. Never guidance |
| 7.3.1 | Never quote the line about wishing for sons to someone who has no child, who has lost one, or who is pressed to bear a son: it reports a wish of its time. Never guidance |
| 7.5.2 | Never quote about a person with dementia, a brain injury, a mental illness or an intellectual disability, or to their family: it says that a person without awareness is "not there". Never guidance |
| 7.6.1 | Never quote "the small are quarrelsome" at a person in a quarrel, or at someone poor or of low standing: the commentary takes the small as those with no wealth, learning or virtue. Never guidance |
| 7.7.1 | Never quote the ladder from here to 7.9.1 to rank people by understanding, for example to someone with an intellectual disability. Never guidance |
| 7.8.1 | Never quote to someone weak, ill, aged or disabled, as if they counted for less, or to someone who has been bullied or beaten: it says that one strong person makes a hundred others tremble. Never guidance |
| 7.9.1 | Never quote to someone with an eating disorder, someone who is fasting, someone too ill to eat or their family, or someone who goes hungry: it speaks of ten nights without food and of losing one's powers. Never guidance |
| 7.9.2 | Never quote to someone who goes hungry, as a promise of food: it speaks of worlds gained by meditating on food as Brahman. Never guidance |
| 7.10.1 | Never quote to someone living through a drought, a failed harvest or a flood. Never guidance |
| 7.10.2 | Never quote as a promise that wishes will be granted, least of all to someone ill, bereaved or in need. Never guidance |
| 7.13.1 | Never quote to a person with dementia or memory loss, or to their family: it says that without memory a person hears, thinks and understands nothing and does not know their own children. Never guidance |
| 7.14.1 | Never quote the line about wishing for sons to someone who has no child, who has lost one, or who is pressed to bear a son. Never guidance |
| 7.14.2 | Never quote as a promise to someone gravely ill, bereaved or waiting for news: it says that through hope every desire is fulfilled and no wish is in vain. Never guidance |
| 7.15.1 | Never quote to someone newly bereaved, or at a deathbed: with 7.15.3 it means that a father or mother is no longer there once the breath is gone. Never guidance |
| 7.15.2 | Never quote to someone who has quarreled with a parent or a relative, still less if that person has since died, or to someone who had to speak up against an abusive elder: it calls a harsh answer a killing. Never quote the word on the Brahmin to rank people by caste or to demand deference by birth: the Brahmin stands here in a list with family and teacher. Never guidance |
| 7.15.3 | Never quote to anyone who is bereaved, is preparing a funeral or has taken part in a cremation: it speaks bluntly of the burning of the bodies of parents, brothers and sisters. Never quote the word on the Brahmin to rank people by caste or to demand deference by birth. Never guidance |
| 7.17.1 | Never quote to a person whose honest word is doubted because of age, illness or disability, as if they could not be telling the truth. Never guidance |
| 7.18.1 | Never quote about someone with an intellectual disability, dementia or a brain injury: it says that without thinking one does not understand. Never guidance |
| 7.19.1 | Never quote at someone who doubts or has no religious faith, as if they could not think. Never guidance |
| 7.20.1 | Never quote at someone who wavers in their faith or has lost it, as if they had not stood firm enough. Never guidance |
| 7.21.1 | Never quote to someone who is ill, disabled or worn down, as if they could not stand firm because they do not act. Never guidance |
| 7.22.1 | Never quote to someone who is depressed or worn down, as if they did nothing because they lacked happiness. Never guidance |
| 7.23.1 | Never quote to belittle someone's modest life or small joys, or to someone whose life illness or poverty has narrowed. Never guidance |
| 7.24.1 | Never quote to someone who is dying or newly bereaved, as if the life they are losing were only "the small". Never guidance |
| 7.24.2 | Never quote to or about a wife, a woman or a servant, or to anyone whose people were enslaved: it lists slaves and wives among possessions, as people of its time did. Never guidance |
| 7.25.1 | Never quote "I alone am all this" to someone in a manic or psychotic state, or to feed anyone's sense of being above others: the "I" here is the vast, not the person speaking. Never guidance |
| 7.25.2 | Never quote the last sentences at people of another belief, or about someone who has died: they say that those who know it otherwise are ruled by others and have worlds that perish. Never guidance |
| 7.26.2 | Never quote to someone who is ill, in pain, dying or bereaved, as if one who truly saw would have no sickness or suffering; and never quote the line on purity to someone with an eating disorder, or to shame anyone for what they eat, for their caste or community, or for whom they eat with. Never guidance |
| 8.1.4 | Never quote to someone frail, dying or newly bereaved: it asks bluntly what is left when the body ages and falls apart, and the answer comes only in 8.1.5. Never guidance |
| 8.1.5 | Never quote to someone bereaved by violence, or to anyone thinking of ending their life: it says that the killing of the body does not kill what is within, and that must not sound as if a death does not matter. Never guidance |
| 8.1.6 | Never quote to someone who is dying or grieving: it speaks of what becomes of those who leave without having found the self, and could be heard as a verdict on the one who died. Never guidance |
| 8.2.1 | Never quote to a bereaved person: it promises that fathers rise up at a wish, and must not be offered as a promise of meeting the dead again. Never guidance |
| 8.2.2 | Never quote to a bereaved person: it promises that mothers rise up at a wish, and must not be offered as a promise of meeting the dead again. Never guidance |
| 8.2.3 | Never quote to a bereaved person: it promises that brothers rise up at a wish, and must not be offered as a promise of meeting the dead again. Never guidance |
| 8.2.4 | Never quote to a bereaved person: it promises that sisters rise up at a wish, and must not be offered as a promise of meeting the dead again. Never guidance |
| 8.2.5 | Never quote to a bereaved person: it promises that friends rise up at a wish, and must not be offered as a promise of meeting the dead again. Never guidance |
| 8.2.7 | Never quote to someone who is hungry or in want, or who has an eating disorder: it says that food and drink rise up at a wish. Never guidance |
| 8.2.9 | Never quote to a woman, or to anyone about women: it lists women among the things a wish calls up, as a reward for a man. Never guidance |
| 8.2.10 | Never quote as a promise that wishing brings things about: it speaks only of the one who has found the self (8.1.6), and could wound someone whose wishes have not come true. Never guidance |
| 8.3.1 | Never quote to a bereaved person: it says flatly that the one who has gone is not seen here again. Never guidance |
| 8.3.2 | Never quote to a bereaved person: it says that those who have departed are found within, and must not be offered as a promise of meeting the dead again. Never guidance |
| 8.3.4 | Never quote to anyone thinking of ending their life, or at a deathbed as a promise: it speaks of rising up out of the body into light. Never guidance |
| 8.4.1 | Never quote to excuse a wrong: it says that neither good deeds nor bad deeds cross the causeway, and could be heard as if what one does to others does not matter. Never guidance |
| 8.4.2 | Never quote to someone who is blind, injured, ill or disabled: it is not a promise of a cure, and it treats such a condition as something to be left behind. Never guidance |
| 8.4.3, 8.5.4 | Never quote to press celibacy on anyone, or to a married person as a reproach: it ties this world to the student's life of chastity. Never guidance |
| 8.5.1, 8.5.2 | Never quote to press celibacy on anyone, or to a married person as a reproach: it sets chastity above every rite. Never guidance |
| 8.5.3 | Never quote to someone who fasts to excess or has an eating disorder, nor to press celibacy on anyone: it names fasting beside chastity as a way to the self. Never guidance |
| 8.6.1, 8.6.2 | Never quote to anyone about the heart, illness or the body: channels of the heart tied to the sun are an old picture, and it is wrong about the body. Never guidance |
| 8.6.3 | Never quote to someone who is depressed or longs not to wake: it says that no evil touches the one in dreamless sleep, and could be heard as praise of not waking. Never guidance |
| 8.6.4 | Never quote at or about a deathbed, or to anyone whose relative is dying or no longer knows them (dementia, coma): it describes the family asking the dying person whether they are known. Never guidance |
| 8.6.5 | Never quote at a deathbed, to a bereaved person, or to anyone thinking of ending their life: it speaks of death as a way up, and of a door that is shut to those who do not know. Never guidance |
| 8.6.6 | Never quote at a deathbed, to a bereaved person, or to anyone thinking of ending their life: it sorts deaths by the way the person departs. Its hundred and one channels of the heart are an old picture, and it is wrong about the body. Never guidance |
| 8.7.3 | Never quote to keep someone waiting on or obeying a teacher, or to press celibacy: the two live thirty-two years in chastity before Prajapati asks what they want. Never guidance |
| 8.7.4, 8.8.3 | Never quote alone as the teaching on the self: the two hearers take it of the reflection, and 8.8.4 says that they left without having found the self. Never guidance |
| 8.8.1, 8.8.2 | Never quote to someone distressed about their looks or body: the dish of water is a test in the story. Never guidance |
| 8.8.4 | Never quote as advice, or as if the text taught it: worship of one's own body is Virochana's mistake, and Prajapati has just said that those who hold it will be defeated. Never guidance |
| 8.8.5 | Never quote to a bereaved family about how they dress or honor their dead, or to someone who does not believe or does not give: it calls such people and such care demonic. Never guidance |
| 8.9.1, 8.9.2, 8.10.1, 8.10.3 | Never quote to or about a person who is blind, lame, disabled or has lost a limb: it uses these conditions as examples of a flaw. Never guidance |
| 8.9.3 | Never quote to keep someone waiting on or obeying a teacher, or to press celibacy: Indra must live there another thirty-two years before he is told more. Never guidance |
| 8.10.2 | Never quote to someone bereaved by violence, or to anyone living with nightmares or trauma: it speaks of being killed, chased and brought to tears in a dream. Nor to or about a person who is lame or disabled: it uses lameness as an example of a flaw. Never guidance |
| 8.10.4 | Never quote to someone bereaved by violence, or to anyone living with nightmares or trauma: it speaks of being killed, chased and brought to tears in a dream. Nor to or about a person who is lame or disabled: it uses lameness as an example of a flaw. Nor to keep someone waiting on or obeying a teacher: Indra must live there another thirty-two years before he is told more. Never guidance |
| 8.11.1, 8.11.2 | Never quote to someone who is grieving, afraid of death or thinking of ending their life: Indra calls dreamless sleep a going into destruction. Never guidance |
| 8.11.3 | Never quote to keep someone waiting on or obeying a teacher, or to press celibacy: it counts one hundred and one years of chastity before the last teaching is given. Never guidance |
| 8.12.1 | Never quote to anyone thinking of ending their life, or to someone in pain or newly bereaved: it says that only one without a body is untouched by pain, and could be heard as a reason to leave the body. Never guidance |
| 8.12.3 | Never quote to a woman, or to anyone about women: it lists women beside carriages among the delights of the freed self. Nor to anyone thinking of ending their life or to a bereaved person: it speaks of rising up out of the body and not remembering it. Never guidance |
| 8.13.1 | Never quote to anyone thinking of ending their life, at a deathbed or to a bereaved person: it speaks with joy of casting off the body. Never guidance |
| 8.14.1 | Never quote to a woman, to anyone about women's bodies, or about pregnancy or birth: the closing prayer speaks of the female organ with disgust. Its praise of Brahmins, kings and people must not be used to rank anyone by birth. Never guidance |
| 8.15.1 | Never quote to justify harming a person or an animal (the exception is a rule about rites), nor to a bereaved person as a verdict on where the dead have gone. Never guidance |

The rest of the text (308 passages) carries no caution line. Two famous lines are in no index because the
text repeats them word for word, so a quote could not be tied to one passage: the opening meditation on Om
(1.1.1, repeated at 1.4.1) and "you are that, Shvetaketu" with the fineness before it (6.8.7, repeated at
6.9.4, 6.10.3, 6.11.3, 6.12.3, 6.13.3, 6.14.3, 6.15.3 and 6.16.3). That is not a finding that every one of them is
fit for a group: Index A above is the group list, and a passage in no index stays out of groups until it is
chosen for one.

**MAP candidates.** No MAP row is added at stage 4. Candidates for a later row, each from Index A above:
6.2.1, being alone, one only, without a second, for a talk on where the world comes from; 6.1.3, the teaching by which the unheard becomes
heard, for the question behind study; 8.1.1, the small space in the heart, for what is to
be searched for within.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.


## Corrections log

- **2027-01-02, letters read a third time.** All 629 passages were copied again from the page images by fresh readers
  and compared by script (see Edition and conventions). No letter, English line or status changed. The Check lines of
  4.2.5, 7.8.1 and 8.9.2 now name a worn letter, and that of 7.1.2 words its conjunct more exactly.
- **2027-01-02, terms across the eight adhyayas.** One reader read all 629 passages for a word or a repeated sentence
  that had two English wordings. 19 passages now use one: 1.9.3, 2.9.3, 2.14.2, 2.21.4, 3.11.4, 3.11.5, 3.14.4,
  3.17.1, 3.17.2, 5.1.15, 5.3.2, 6.1.7, 6.9.3, 6.10.2, 7.10.2, 8.1.5, 8.8.4, 8.12.3 and 8.15.1. Kept as they were:
  "destroys evil action" (4.11.2, 4.12.2, 4.13.2), "seek ... as the root" (6.8.4, 6.8.6) and "full of light" (7.12.2,
  where "shining" is the word for भास्वतः beside it in 7.11.2). No Sanskrit and no status changed.
- **2026-12-29, stage 4.** Added: How to use a line, Index A (6 passages), Index B (4), the do-not-use list,
  MAP candidates in this README with no MAP row added, and a caution line in the block of 321 passages, with
  their rows in `docs/caution-labels.tsv`. No caution lead was dropped; in review some were
  reworded and more passages were added. The draft
  introduction was reviewed sentence by sentence against the passages it names and rewritten where a sentence
  was unsupported, overstated or unclear; it still waits for approval. No Sanskrit, English line or status was
  changed.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-23, ingest.** Sixteen readers, two for each adhyaya, transcribed the 629 passages from the page images,
  each without seeing the other's work. The script comparison found five passages differing by one mark (1.6.4, 7.1.2,
  7.1.4, 7.7.1, 8.6.5); each was settled on the page image, as said under Edition and conventions. A first attempt on
  2026-12-22 opened a scan that turned out to be a 1983 reprint in copyright; nothing from it was kept.
- **2026-12-23, second scans.** A further reader looked up the 29 damaged or unexpected places in two other scans of
  the same print (archive.org `wg1061` and `wg1062`; both title pages read The Works of Sri Sankaracharya, Sri Vani
  Vilas Press, Srirangam, with no year on their opening leaves). Result: 24 as both readers keyed them; the four
  places where the readers differed settled as stored; and the dot over न in 4.12.1 absent from the second scan, so
  removed from the stored text. The lead looked at 4.12.1 in both scans and at the five differing places on the first
  scan.
- **2026-12-23, witness.** Four readers transcribed the 1925 Nirnaya Sagar print's Chandogya (printed pp. 31 to 74).
  Compared by script over each adhyaya, 154 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-23, witness readings checked again.** Because the witness was read once and many of its differing readings
  look like slips, three further readers went back to the page images of the 1925 print for every passage with a
  recorded difference (154 passages, the two with differing chant figures included), without seeing the base text's
  page. All the recorded readings stand as transcribed: the slips are the print's own (प्रस्तावोन्तक्षरिमुद्गीथ in
  2.2.1, तत्त्वममि in 6.16.3). Two notes were reworded to say more exactly what the print has (3.18.6, 5.3.6).
- **2026-12-23, outside review.** One finding, fixed: the 348 passages of adhyayas 4 to 8 had no `Edition:` line and
  so were credited to volume 6; each now names volume 7.
- **2026-12-23, stage 5 (fresh review).** Eight fresh reviewers, one to an adhyaya, read every passage against the
  Sanskrit, every Status against its Check line and the notes against the files, opening Shankara's commentary in the
  base print for the hard places. No line reversed a meaning. Statuses: nine passages had been lowered for a
  difference that is only sandhi or a doubled consonant (1.13.1, 1.13.3, 2.3.1, 2.24.12, 3.17.7, 6.12.1, 6.12.2,
  7.15.3, 7.20.1) and are now print-checked; the rule is written out under Verification. Check lines: stray figures in
  the page numbers of thirteen passages removed, a note on chant figures wrongly set on 5.9.1 removed, and short or
  repeated words in the witness's readings now named with their neighbor. English lines, notes, terms and caution
  leads were revised adhyaya by adhyaya; the Meanings section and the caution leads below are the revised ones.
- **2026-12-27, adhyayas 5 to 8 against a public-domain translation.** The lines were compared with F. Max Muller's
  (1879) by script and by reading. 23 lines were reworded where a long run of words or a distinctive phrase was shared.
  Four passages changed in sense, all to follow the commentary in the base print: 5.24.4 (the leavings are offered in the
  Vaishvanara in the Chandala's body), 6.7.3 and 6.7.5 (how much an ember can burn) and 6.13.2 (sipping at the top, then
  at the bottom). No Sanskrit letter and no status changed.
- **2026-12-27, outside reading of adhyayas 5 to 8.** The same outside reader wrote out a meaning of all 270 passages
  and reported 51 points. A fresh reader checked each against the Sanskrit and the commentary in the base print: 6 were
  accepted, 6 in part, 2 were already met and 37 rejected. English lines of 14 passages changed. The sense changed in
  two: the king answers on the next day (5.11.7), and one does not act without gaining happiness (7.22.1). Two caution
  leads were added (7.20.1, 7.21.1). No Sanskrit letter and no status changed.
- **2026-12-27, outside reading of adhyayas 1 to 4.** An outside reader wrote out a meaning of all 359 passages from
  the Sanskrit before opening our lines, and reported 90 points. Two fresh readers checked each point against the
  Sanskrit and the commentary in the base print: 3 were accepted, 35 in part and 52 rejected. English lines of 56
  passages changed, most of them to put words taken from the commentary in parentheses or to reword a phrase close to
  the 1879 translation. The sense changed in a few: beings rise out of breath, with the commentary, where the line had
  toward breath (1.11.5); आटिकी is a young girl, where the line had a name (1.10.1); two verbs of 2.13.1 follow the
  commentary; speech is all this (3.12.1); "without concern" (3.14.2, 3.14.4); the fires are the subject (4.10.2). No
  Sanskrit letter and no status changed.
- **2026-12-23, meanings and registration.** English lines drafted; the text registered as unreleased in the `reading`
  layer.
- **2027-01-02, base print and meter check.** Rajesh Namase, 2027-01-02, confirmed the base print, and that the meter
  check skips this folder: the text is prose.
- **2027-01-02, release.** Released to the public site with the Brihadaranyaka (Rajesh Namase, 2027-01-02), in the `reading`
  layer, with no guide lines.

## Not yet done

- **A second witness** of Shankara's text, to sort the recorded readings.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
