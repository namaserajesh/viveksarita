# Atmabodha Upanishad: the whole text

The *Atmabodha Upanishad*: 39 numbered passages in two khandas: eight in the first, prose with one verse, and 31 verses in the second, the last with a prose close, all stored in one file, [`atmabodha.md`](atmabodha.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-23, on the instruction to add every Upanishad to the
reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is the 1921 Adyar print; that choice is ours,
made for this text on 2026-12-23 (see Edition and conventions), and is
confirmed (Rajesh Namase, 2026-12-29). Stage 3 (meanings) done
2026-12-23: every passage has our one-line English (see Meanings below). Stage 4 (indexes and caution lines) done 2026-12-29: Index A (3 passages), Index B (2), the do-not-use list and 31 caution lines, with MAP candidates listed below and no MAP rows yet. Stage 5 (a fresh-context review) done 2026-12-24. The introduction below is approved after cross review (see the
Corrections log). The text is registered
in `docs/texts.json` and released to the
public site on 2026-12-29.

**Name.** The base print heads the text आत्मबोधोपनिषत्, and that is the registry's Devanagari title. The text calls
itself आत्मप्रबोधोपनिषद् in its last passage (2.31), and the commentary's closing line has that name too,
आत्मप्रबोधोपनिषद्विवरणं, and counts the text as the 42nd. The 1925 print heads it आत्मप्रबोधोपनिषत् ॥ ४४ ॥ (its number
in that book) and closes it इत्यात्मप्रबोधोपनिषत्समाप्ता, while its contents list has आत्मबोधोपनिषत्. Atmabodha and
Atmaprabodha are two names of this one text.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The first section teaches the syllable Om, called the pranava, and the mantra: Om, homage to Narayana. One who
> meditates on it goes to Vaikuntha, Vishnu's heaven (1.1). The section speaks of the city of Brahman, the lotus,
> bright as a lamp (1.2), names Vishnu and the one Narayana who stands in all beings (1.3, 1.4), and says that one who
> sees difference here goes from death to death (1.5). Knowing is Brahman (1.6), and by the knowing self someone rose
> up from this world and became deathless (1.7). The section ends with a prayer for honor in a true, unharmed world,
> and names the deathless state (1.8). The second section speaks in the first person, in the voice of one who knows
> the self as Brahman. Ten verses say what that self is: nondual, the witness, without parts, bliss (2.1 to 2.10).
> Then come reasons and images. The world still appears, like a snake seen in a rope (2.11, 2.12). Longing for objects
> ends in the bliss of Brahman (2.16, 2.17). Caste and family, hunger and dullness belong to the gross, subtle and
> causal bodies, and not to the self (2.22 to 2.25). Even a very small awareness can destroy great ignorance (2.29).
> Whoever meditates on this Upanishad for a muhurta, 48 minutes, does not return again (2.31).

## Numbering

By khanda and passage number (`Atmabodha 2.12`). The base print (Adyar, 1921) numbers the passages of each khanda from
one, 1 to 8 and then 1 to 31. It names the khandas only in its running heads and in the lines इति प्रथमः खण्डः and इति
द्वितीयः खण्डः after the commentary; no title stands above the first line of either. 1.6, 1.7 and 1.8 are one printed
paragraph. In the second khanda the sense often runs from one number into the next, as from 2.24 into 2.25 and from
2.28 into 2.29. The 1925 Nirnaya Sagar print marks no khandas. It gives the number 1 to the whole of the opening prose
and then 1 again to the verse that is 2.1 here. Its numbers agree with the second khanda as far as 11; its 12 has
three lines (2.12 and the first line of 2.13), so from there to its 30 each of its verses begins with the second line
of the verse that has the same number here, and its closing sentence has no number.

## Edition and conventions

- **Base:** the text as printed in the 1921 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 98 to 105. It is chosen as the base because it divides the text into two khandas and numbers
  the passages of each, while the 1925 Nirnaya Sagar print marks no khandas and gives the whole opening prose one
  number.
- **The scan.** Read from archive.org `wg1243`, leaves n131 to n138 (leaf = printed page plus 33). Both readers opened
  the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-23), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter and mark of all 39 passages.
- **No mark is supplied and no letter corrected from the witness.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (वाङ् मे मनसि—इति शान्तिः), the closing lines of the
  two khandas (इति प्रथमः खण्डः and इति द्वितीयः खण्डः), the editor's topic headings, his footnotes of variant
  readings, and Upanishad Brahmayogin's commentary with its closing line.
- **Kept as printed:** तटिदाभमात्रं with ट in 1.2 (the 1925 print has ड); मा देही स्वमानमृते in 1.8 (the 1925 print
  has मां देहि स्वमानमृते); विद्यते, a singular, in 2.24; जगत् त्रयम् as two words in 2.14; and in 2.31 पुनरावर्तते
  the first time but पुनरावर्तत the second time, the regular sandhi before इत्युपनिषत्, kept although a double danda
  stands between. Both readers saw the same letters in each place.
- **A verse divided by the commentary:** in 2.31 the print sets commentary and a topic heading between the first line
  and the rest. The passage is stored whole.
- **Footnote variants of note:** in 1.8 one copy lacks the words लोके अक्षते; in 2.12 रज्जुसत्तैव or रज्जुसर्पैव for
  रज्जुसत्तेव; in 2.14 अद्वयब्रह्म or अद्वयं ब्रह्म for अद्वयानन्द (the 1925 print has अद्वयब्रह्म); in 2.29 महति
  बहुलं for महतीमविद्यां.
- **The scan:** in several words the thin stroke of the vowel sign े did not ink and only its slanted head is left, as
  in प्रज्ञानेत्र (1.6), एतेन (1.7), अक्षते (1.8) and लिप्यते (2.27). Both readers read े in each.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Samanya Vedanta Upanishads* with the commentary of Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1921 (edition `adyar-samanya-vedanta-upanishads-1921`), this text on printed pp. 98 to 105, read from the page images of archive.org `wg1243` (leaves n131 to n138) | Public domain (published 1921); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 260 to 262 (leaves n272 to n274; leaf = printed page plus 12), page images read twice independently on 2026-12-23 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 24 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 15 (the two reads match, and the witness differs in words, with the base kept; the reading is on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately; where their two transcriptions differed, the place was looked at
again on the page image (none in this text). The page or pages named for the witness are those of its own passage that
holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.2, 1.5, 1.6, 1.8, 2.2, 2.3, 2.7, 2.8, 2.9, 2.14,
2.24, 2.26, 2.28, 2.29, 2.31. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-23.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: प्रणव is "pranava"; नमः is "homage"; संसार is "the round of birth and death"; अच्युत is
"unfailing"; बोध, अवबोध is "awareness"; प्रज्ञा, प्रज्ञान is "knowing"; चित्, चेतन, संविद् is "consciousness"; अद्वय,
अद्वैत is "nondual, nonduality"; जगत् is "the universe"; प्रपञ्च is "the manifold world"; सन्मात्र, सत्त्वमात्र is
"sheer being"; मूर्ति / रूप is "embodiment / form"; भूमन् is "vastness (2.8)"; अहंता / अहंकार is "I-ness / the sense
of I"; साक्षिन् is "witness"; जड, जाड्य / जडत्व is "inert, inertness / dullness (2.24)"; स्थूल, लिङ्ग, कारण (देह) is
"gross, subtle, causal (body)"; वाञ्छा / आशा / काम is "craving / longing / desire"; धर्म is "trait (2.20, 2.24)";
अज्ञान, अविद्या is "ignorance". The library's shared choices hold for आत्मन् "self", ब्रह्म "Brahman", प्राण "breath",
पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** 1.2 is close to the opening of Chandogya 8.1.1 (अथ यदिदमस्मिन्ब्रह्मपुरे
दहरं पुण्डरीकं वेश्म), "Now, here in this city of Brahman is a small lotus, a dwelling"; here the city and the lotus
stand side by side in one case, so the line has "this city of Brahman, the lotus". The second half of 1.5 is word for
word the second half of Katha 2.1.10 and carries the same English. 1.6 has the words of Aitareya 3.1.3 from सर्वं
तत्प्रज्ञानेत्रं to its end, with प्रज्ञानेत्रे ("on what leads by knowing") for प्रज्ञाने ("on knowing"); the English
is the same apart from this word and "all of that" for "All this". 1.7 has the words of Aitareya 3.1.4, with अमृतः
said a second time at the end; the English keeps close to that line, with "that one" for "he" and "all that was
desired" for "all he desired". The close of 2.31, न च पुनरावर्तते said twice, is also the close of Chandogya 8.15.1
and carries the same English.

Notes on single lines:

- **1.1:** प्रणव is the sacred sound Om. The opening words stand in the accusative with no verb of their own; the line
  leaves them as a naming of Brahman. संसार is "the round of birth and death". Vaikuntha is Vishnu's heaven.
- **1.2:** The city of Brahman is the body and the lotus the heart, as 1.6 has "the lotus of the heart". तस्मात् is
  "therefore"; it could also be "from it". तटित् is another form of तडित्, "lightning"; it is counted as a difference
  because a letter differs.
- **1.3:** ब्रह्मण्य is "devoted to Brahmins", as the commentary explains it (the Brahmins are his very deity) and as
  the word is translated elsewhere in this library; "devoted to Brahman" is also possible. The son of Devaki is
  Krishna; Madhusudana, "slayer of Madhu", is a name of Vishnu and Krishna. अच्युत is "the unfailing", one who does
  not fall.
- **1.4:** The words are in the accusative or neuter with no verb; they may be the object of the meditation in 1.5.
- **1.5:** द्वैताद्वैतम् is "the dual, the nondual", set side by side; "(become)" is supplied. सीदति is to sink down
  in distress.
- **1.6:** प्रज्ञानेत्र is "led by knowing", or "that whose guide is knowing". The words are close to Aitareya 3.1.3,
  which has प्रज्ञाने, "on knowing", where this text has प्रज्ञानेत्रे, "on what leads by knowing".
- **1.7:** The words are those of Aitareya 3.1.4, and nearly those of Aitareya 2.1.6, where they are said of Vamadeva,
  named in 2.1.5. No one is named here or in 3.1.4, so सः is "that one". One manuscript has प्रज्ञाना- for प्रज्ञेना-.
- **1.8:** देही is read as "give" (देहि with its last vowel long), मा as "me" and ऋते as "true", agreeing with लोके.
  The passage recalls a Rigveda prayer to be set in the deathless, unharmed world where light is unceasing; the
  print's words differ from it and are translated as they stand. गच्छन्ति, "they go", has no subject; "(those who
  meditate so)" is supplied from the commentary. The commentary divides the prayer another way, with देही as "the
  embodied one", मा as "not" and स्वमानम् ऋते as "without self-conceit". One manuscript leaves out the second लोके
  अक्षते.
- **2.1:** अहंता is "I-ness", which has set as the sun sets. वस्तु is "the real thing". From 2.1 to 2.10 nearly every
  phrase ends in अहम्, "I am": the speaker is one who knows the self as Brahman.
- **2.2:** प्रत्यक् is "the inner self". आश्रमिता is belonging to one of the four stages of life (student,
  householder, forest dweller, renouncer). सुख is "bliss" here, as the self's own nature; in Atma 1.3, beside pain, it
  is "pleasure".
- **2.4:** रस in एकरस is "essence", the single taste. The qualities (गुण) are the three strands of nature: sattva,
  rajas and tamas.
- **2.5:** कूटस्थ, "standing like a peak", is "that stands unmoved". कलना is a making or shaping; it could also mean
  "holding".
- **2.6:** निर्वाण, "blowing out", is the peace of final freedom. सन्मात्र is "sheer being", being and nothing else.
- **2.7:** सत्त्व in सत्त्वमात्र is taken as "being", and not as the quality sattva, since 2.5 says the speaker is
  beyond the three qualities. शुभतर is a comparative; since nothing is named to compare with, it is taken as "most
  blessed".
- **2.8:** आगमान्त, "the ends of the scriptures", is the Vedanta, the Upanishads. भुवन is "world" here, a synonym of
  लोक. भूमन् is "vastness" inside the compound here, and "the vast" in Chandogya 7.23.
- **2.9:** The text does not name the three limits (अन्तत्रितय); "(of place, time and thing)" is supplied from the
  commentary. बुद्ध is "awakened", and no reference to the Buddha is needed.
- **2.10:** शोधित is "cleansed" and so "made clear by inquiry". विज्ञान is "understanding", and समरस "of one even
  taste".
- **2.11:** व्यवहार is "everyday dealing", ordinary talk and conduct. बुद्धि is "intellect".
- **2.12:** प्रपञ्च is "the manifold world", all that is spread out in variety. For रज्जुसत्तेव, "like the being of
  the rope", two manuscripts have रज्जुसत्तैव, "only the being of the rope", and one रज्जुसर्पैव, naming the
  rope-snake.
- **2.13:** "(Brahman)" is supplied from 2.12; the subject could also be the "I" of 2.14. The comparison is completed
  in 2.14: the juice is the cause of the sugar and is in all of it, as the self is in the universe. जगत् is "the
  universe".
- **2.14:** The first half completes 2.13. जगत् त्रयम् is the three worlds together. Three manuscripts have "nondual
  Brahman" for "nondual bliss".
- **2.15:** The first half stands without its other term, and goes most easily with 2.14: creatures are in the self as
  waves are in the ocean. The second half is completed in 2.16. विकारान्तः is read as an adjective of the wave.
- **2.16:** The first half completes 2.15; the second runs on into 2.17. आशा is "longing". विषय, "object", is what the
  senses enjoy.
- **2.17:** The first half completes 2.16; the second is completed in 2.18. अमृत is "nectar" here and in 2.27, where
  it is set against poison; elsewhere it is "the deathless".
- **2.18:** The first half completes 2.17; the second is completed in 2.19. The print has अहम् twice.
- **2.19:** The first half completes 2.18; the reason for the second is given in 2.20. शास्त्र is "treatise", a book
  of teaching.
- **2.20:** The first half gives the reason for 2.19; the second runs on into 2.21. धर्म is "trait" here, the way of
  acting proper to a thing.
- **2.21:** The first half completes 2.20. बुद्धि in आनन्दबुद्धि is "understanding", and "intellect" in 2.11; the
  compound could also be "the understanding of bliss". अज्ञान and अविद्या are both "ignorance".
- **2.22:** The second half runs on into 2.23. जाति is "birth", the group one is born into, that is, caste.
- **2.23:** The first half completes 2.22; the second runs on into 2.24. स्थूल is "gross", the solid, visible body.
- **2.24:** The first half completes 2.23; the second is completed in 2.25. लिङ्गदेह is "the subtle body", which
  carries breath, senses and mind; कारणदेह, "the causal body", is the seed of the other two. अलिङ्ग is literally
  "without a mark"; here it is the one without a subtle body (लिङ्गदेह).
- **2.25:** The first half completes 2.24; the comparison is completed in 2.26.
- **2.26:** The first half completes 2.25; the second is completed in 2.27. No तथा answers the यथा of 2.25, so "(so)"
  is supplied.
- **2.27:** The first half completes 2.26; the second is completed in 2.28.
- **2.28:** The first half completes 2.27; the second is completed in 2.29. प्रकाशतः is "because of light", the self's
  own shining, and "(my)" is supplied. No तथा answers the यथा of 2.27, so "(so)" is supplied too. जड is "inert",
  without consciousness.
- **2.29:** The first half completes 2.28; the second runs on into 2.30. The three times are past, present and future.
  Two manuscripts have महति बहुलं for महतीमविद्यां, which leaves the line without the word "ignorance".
- **2.30:** The first half completes 2.29. अहंकार is "the sense of I".
- **2.31:** "It" is taken as the pain, or all the things denied in 2.30 and here; the Sanskrit names no subject. The
  text calls itself Atmaprabodha here. A muhurta is 48 minutes, a thirtieth of a day. The second time the print has
  पुनरावर्तत, the regular sandhi of पुनरावर्तते before इत्युपनिषत्.

Places marked as uncertain:

- 1.1: the opening accusatives (ब्रह्म पुरुषं प्रणवस्वरूपं) have no verb; left as a naming of Brahman. यम् is
  masculine and is taken as the pranava.
- 1.2: no verb; तस्मात् read as "therefore", though "from it" is possible.
- 1.3: ब्रह्मण्य read with the commentary as "devoted to Brahmins"; "devoted to Brahman" is possible in the word.
- 1.4: no verb; left as a naming of Narayana. It could be the object of ध्यायन् in 1.5.
- 1.5: द्वैताद्वैतमभयं भवति is terse; read as duality become nonduality, which is without fear.
- 1.6: प्रज्ञानेत्रे प्रतिष्ठितम् read as "rests on what leads by knowing". The first words could also be a full
  sentence: "in the middle of the lotus of the heart is all that".
- 1.8: cannot be construed with certainty as it stands. मा देही स्वमानमृते read as "give me my own honor, in the true
  (world)", with देही for देहि and मा for "to me". Other divisions are possible: देही "the embodied one", or स्वमानम्
  ऋते "without self-pride". The Rigveda prayer it recalls is 9.113.7, cited from memory and not looked up. The
  commentary takes these other divisions; the line keeps the prayer, which the 1925 print supports with देहि, "give".
  The subject of गच्छन्ति is supplied from the commentary.
- 2.5: कलना read as "taking shape"; "holding" is possible.
- 2.9: अन्तत्रितय, "the three limits", is not explained by the text; the commentary names place, time and thing.
- 2.13: वर्तते has no subject; "(Brahman)" supplied from 2.12.
- 2.15: विकारान्तः तरङ्गः read as the wave with its changes down to the bubble; the first half lacks its other term,
  and is joined in sense to 2.14.
- 2.21: आनन्दबुद्धि read as "bliss and understanding"; "the understanding of bliss" is possible.
- 2.31: अज्ञानाद्भाति सत्यवत् has no subject; "it" is left open and explained in the note.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Atmabodha teaches Om, homage to Narayana and the self as nondual, and it rests on the Upanishads' own belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open [`atmabodha.md`](atmabodha.md),
   copy the Sanskrit exactly, and give the reference and our meaning in the same message. Quote only the line the row
   gives, unless the row says otherwise.
2. Format: `Atmabodha 1.6: "प्रज्ञानं ब्रह्म" (Knowing is Brahman).`
3. Hard lines apply: a line supports the point and never labels a person. Passage 1.5 says that one who sees difference goes "from death to death"; never point it at someone who disagrees or follows another path.
4. **From 2.1 to 2.31 the voice is mostly "I", and it means the one self.** Never hand any of those passages to someone in mania or psychosis or who believes they are God, and never use them to deny a loss, drop a duty or excuse a wrong. Never hand a passage on death, heaven, pain or no return to someone who is grieving, ill or in crisis as if it were a promise or a cure. The passages that read worst that way are in the do-not-use list below.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| One Narayana standing in all beings (a group that shares the tradition) | **1.4** | सर्वभूतस्थमेकं नारायणं कारणपुरुषमकारणं परं ब्रह्मोम् | The one Narayana who stands in all beings, the person who is the cause and is without a cause, the supreme Brahman, Om. The whole passage. It names Narayana, so rule 0 above covers who should hear it; never quote it to rank one god over another |
| A talk on knowing and Brahman | **1.6** | प्रज्ञानं ब्रह्म | In the middle of the lotus of the heart, all of that is led by knowing and rests on what leads by knowing. The world is led by knowing; knowing is its support. Knowing is Brahman. Quote these words only; the rest of the passage speaks of the lotus of the heart and of the world led by knowing. Never aim "knowing" at a person as a measure of their worth |
| A small beginning in learning, in a talk on study | **2.29** | स्वल्पोऽपि बोधो महतीमविद्यां नाशयेत्तथा | so even a very small awareness can destroy great ignorance. As in the three times the snake is not in the rope, so in me ... Quote the first half only; the second half begins the snake and rope image that runs into 2.30. Never aim "great ignorance" at a person or at another path |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| An image for meditation: a gleam like lightning, bright as a lamp | **1.2** | अथ यदिदं ब्रह्मपुरं पुण्डरीकं तस्मात्तटिदाभमात्रं दीपवत्प्रकाशम् | Now, as for this city of Brahman, the lotus: it is therefore just a gleam like lightning, bright as a lamp. The whole passage. The city of Brahman is the body and the lotus the heart (see the note on 1.2); it is an image, never health advice |
| Discouraged at how little I understand so far | **2.28** | स्वल्पाऽपि दीपकणिका बहुलं नाशयेत्तमः | (so) I, being other than the inert, do not touch the faults of the inert, because of (my) light. Even a very small speck of a lamp can destroy much darkness; ... Quote the second half only; the first half says "I do not touch the faults of the inert", said of the one self. The text does not say how long the darkness takes to go |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here.

| Passages | Why |
|---|---|
| 1.1 | Release and Vaikuntha promised for a mantra: to someone ill, dying or grieving, a promise or a cure. Never guidance |
| 1.3 | Vishnu devoted to Brahmins, said four times: ranks people by caste and birth. Never guidance |
| 1.5 | Not sinking in meditation, and "from death to death" for seeing difference: denies grief or low spirits, and threatens anyone who disagrees. Never guidance |
| 1.7, 1.8 | Winning all that was desired in a heavenly world, honor in an unharmed world, the deathless state: promises about death to someone grieving, dying or thinking of ending their life. Never guidance |
| 2.1 to 2.10 | Ten verses of "I am", said of the one self: to someone in mania or psychosis, or who believes they are God, they can feed the delusion. 2.2 also sweeps away command and prohibition, which is never leave to drop duties or ignore the law, and 2.3 says the self does not age, which is not the body. Never guidance |
| 2.13 | "The universe is not": to someone who feels unreal or cut off from the world, it can deepen the feeling. Never guidance |
| 2.14 | All living creatures imagined in an "I" that pervades the universe: to someone who feels unreal, worthless or cut off, it can deepen the feeling, and it can feed a delusion of being God. Never guidance |
| 2.16 | Poverty used as the unwanted thing in an image of craving: makes light of poverty and debt. Never guidance |
| 2.17 | Poison given up on seeing nectar: the image itself can harm someone thinking of harming themselves. Never guidance |
| 2.18, 2.19 | The pot perishes, the body perishes, the witness does not; no bondage, liberation, treatise or teacher: denies a death that is grieved, and is never leave to drop a duty. Never guidance |
| 2.20 | "Let the mind be struck by desires", said of one who does not take the mind for the self: heard as leave to act on every desire, or as a word on mental distress. Never guidance |
| 2.21 | No pain for one full of bliss: denies the pain of someone ill, grieving or depressed. Never guidance |
| 2.22 to 2.24 | Being a Brahmin, family, beauty and birth, then hunger, blindness and deafness, set down as belonging to the bodies and not the self: wounds anyone shamed over caste, family or looks, brushes aside blindness, deafness and hunger, and 2.22 is never leave to drop a duty. Never guidance |
| 2.25 | "They are not mine, for I am eternal": the same risk as 2.1 to 2.10, and it brushes aside illness. Never guidance |
| 2.26 | Blocked sight and darkness as images of delusion: wounds someone blind or depressed. Never guidance |
| 2.27 | "There is no Brahman" laid to ignorance: a taunt at someone who does not believe. Never guidance |
| 2.30 | The universe from the sense of I to the body is not, in the self: deepens feeling unreal or cut off from the body. "There is no untruth in me" is never an excuse for a lie. Never guidance |
| 2.31 | No pain in the self, and no return for a short meditation: denies pain and promises about death. Never guidance |

The rest of the text (1.2, 1.4, 1.6, 2.11, 2.12, 2.15, 2.28, 2.29) carries no caution line. Of these, 2.11, 2.12 and 2.15 are in no index: 2.15 runs on into the passage after it, and 2.11 and 2.12 speak in the first person of knowing the self as nondual while the world still appears.

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

**MAP candidates.** No rows are added to `MAP.md` yet. Candidates for a later change, from the indexes above:

- Knowing the self: Atmabodha 1.6 (Index A), Atmabodha 1.2 (Index B).
- A small beginning in learning or practice: Atmabodha 2.29 (Index A), Atmabodha 2.28 (Index B).
- One in all beings, for a group that shares the tradition: Atmabodha 1.4 (Index A).

## Corrections log

- **2026-12-23, ingest.** Two readers transcribed the 39 passages from the page images of the 1921 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-23, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images and compared
  by script: 15 passages differ in words (listed under Verification) and the rest only in spelling, sandhi, word
  division and dandas. The two transcriptions of the witness agree on every letter of this text.
- **2026-12-23, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-24, fresh review.** A reviewer who had not seen the drafting read every passage and this file against the
  Sanskrit. English lines changed: 1.5, 1.6, 1.7, 2.8, 2.11, 2.17, 2.24, 2.26, 2.28, 2.31, and the introduction. Notes
  changed: 1.2, 1.7, 2.2, 2.7, 2.8, 2.23, 2.26, 2.28, 2.29, 2.31. Caution leads added: 2.1, 2.4, 2.5, 2.6, 2.7, 2.8,
  2.9, 2.10, 2.20. Statuses changed: none; the counts stay 24 and 15. Check line corrected: 1.8 (a difference of
  sandhi taken out). The terms list and the sentences on words shared with other stored texts were brought up to date.
  No Sanskrit was changed.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 1.3 (ब्रह्मण्य is "devoted to Brahmins"), 1.8, 2.1 and 2.9 (the three limits are of
  place, time and thing). Notes changed at 1.3, 1.8, 2.9, 2.13 and 2.24, and a caution lead was added for 1.3. No
  Sanskrit letter and no status changed.

- **2026-12-29, stage 4.** Added: How to use a line, Index A (3 passages), Index B (2), the do-not-use list, MAP candidates (no MAP rows), and a caution line in the block of 31 passages, with their rows in `docs/caution-labels.tsv`. Every caution lead under Not yet done was tested against its passage; no lead was dropped. The introduction stays a draft, waiting for approval. In `docs/texts.json` the unit is now `parts`, since the text is held in one file. No Sanskrit, English line or status was changed, and no `Guide: yes` line, release or cover was added.
- **2026-12-29, review of stage 4.** A second reader read every passage against the introduction, the indexes and the
  caution lines; its corrections are applied. No Sanskrit, English line or status changed. The introduction is approved
  after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed by a second reader and then approved).
- **2026-12-29, base print and release.** Rajesh Namase, 2026-12-29, confirmed the base print. Released to
  the public site with twelve other Upanishads.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under MAP candidates.

- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Cover**: none painted; the shelf shows the drawn cover (`cover: null`).
