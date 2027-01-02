# Garuda Purana Niti-sara: chapters 108 and 112

The *Garuda Purana Niti-sara* (नीतिसारः, the name as the chapter's own colophon gives it in
बृहस्पतिप्रोक्तनीतिसारनिरूपणम्): chapter 108, 29 verses, in
[`chapter-108.md`](chapter-108.md), and chapter 112, 25 verses, in
[`chapter-112.md`](chapter-112.md). Chapters 109 to 111 and 113 to 115 are not stored yet. Chapter
108 was the trial chapter for the Puranas conduct chapters (GitHub issue #234, batch C1) and was
accepted letter for letter; chapter 112 is the first chapter of the next batch and is itself a trial:
no other new Garuda chapter opens until it is accepted.

**Build status.** Chapter 108: stages 1 and 2 (ingest and check) done 2026-12-29 from page images.
Stage 3 (meanings) done 2027-01-02: every verse has our one-line English, read by a fresh reviewer the
same day (see Meanings below). Of stage 4 the caution lines are done and the indexes are not; the
introduction below is a draft, waiting for approval, and it covers chapter 108 only. Chapter 112:
stages 1 and 2 done 2027-01-02 from page images, with caution lines; no English yet, and stage 3 waits
until stages 1 and 2 are merged. The text is registered in `docs/texts.json` with `released: false`, in
the `reading` layer, so no verse is offered as guidance and none carries a `Guide:` line.

**What the chapter is.** Suta speaks (सूत उवाच before verse 1, in both prints; the speaker line is
not stored as a verse). Verse 1 promises the Niti-sara; verse 10 says Brihaspati spoke it to
Surendra (Indra). The colophon names the chapter बृहस्पतिप्रोक्तनीतिसारनिरूपणम्, "the setting out
of the Niti-sara spoken by Brihaspati", chapter 108 of the Achara kanda of the first part of the
Purva khanda. The verses judge company, time, friends and servants, and then wives, good and bad,
in the terms of their time (108.18 to 108.24 and 108.27). Those verses carry caution lines, and the text is unreleased.

## Introduction (draft, waiting for approval)

> This is one chapter of the Garuda Purana, a Sanskrit book of sacred tradition. It calls itself the Niti-sara, "the
> essence of right conduct", good for kings and others (108.1). Brihaspati, the teacher of the gods, is said to have
> spoken it to Indra, their lord, who became all-knowing by it (108.10). It also says that it gives long life and
> heaven; we do not promise that (108.1).
>
> Much of it is about company: keep to the good, the learned and those who are not greedy, and leave the wicked
> (108.2, 108.4, 108.12, 108.26). It warns against slander, mockery, another's goods, another man's wife and living in
> another's house (108.13). A stranger who does good is kin, it says, and kin who does harm is a stranger (108.14).
> Time, in its words, ripens all beings and destroys them, and cannot be escaped (108.7). The last verse asks who can
> stay steady with a snake in the house, an illness whose treatment has been given up, and a body that passes through
> its ages (108.29).
>
> Other verses are hard, and none of them is advice from us (108.4 to 108.6, 108.11, 108.16 to 108.25, 108.27,
> 108.28). One gives war with a friend its time (108.6). One tells the reader to keep far from a shudra, a member of
> the class set to serve, for knowing how to read and write (108.5). One has brahmins, the priestly class, worshiped
> along with the gods, and says that the horse sacrifice destroys great sins; no rite undoes a wrong (108.11). One
> counts as a son only a son who lives, which can wound a bereaved parent (108.16). One calls a life without virtue
> and dharma, what is right, fruitless; we say that of no one's life (108.17).
>
> Supporting a wicked woman is said to bring a learned man to grief (108.4). A wife is praised for pleasing speech,
> devotion, desire in her season, and eating, speaking and asking little (108.16, 108.18 to 108.21, 108.24). A
> quarrelsome or unfaithful wife is called old age, and a wicked one death itself (108.22, 108.23, 108.25). One verse
> likens a woman to a snake and a tiger, holds her dark color and her cleverness against her, and says not to approach
> her (108.27). Another says that prostitutes never love (108.28). Two verses have a meaning that is not settled
> (108.3, 108.28).

## Numbering

By chapter and verse (`Garuda Niti-sara 108.1`): the base print's chapter number and its verse
numbers, with no number missing or doubled in either stored chapter (108: 1 to 29; 112: 1 to 25). The
witness numbers chapter 108 the same but has 28 verses there, because it does not have the base
print's verse 28; its verse 28 is the base print's 29. In chapter 112 the witness has the same 25
verses with the same numbers. Quote the Sanskrit with the number.

## Edition and conventions

- **Base:** the Garuda Mahapurana printed at Mumbai by Kshemaraja, son of Shrikrishnadasa, at the
  Shri Venkateshwar Steam Press. The title page carries no year; the closing colophon (leaf n544)
  gives Samvat 1963 and Shaka 1828, which fall in 1906 to 1907 CE. Chapter 108 is on the back
  of folio 69 and the front of folio 70, leaves 157 and 158 of the scan (archive.org `garudamahapurana1906`; leaf here is the scan leaf
  as numbered in the batch A1 and B1 reports). Anusvara and visarga dots are clear on both leaves.
- **Witness:** the Garudapuranam edited and published by Jivananda Vidyasagara Bhattacharya,
  Calcutta, Sarasvati Press, 1890 (archive.org
  `kakp_garuda-purana-jibananda-vidyasagara-1890-jivananda-vidyasagar-calcutta`), chapter 108 on
  printed pp. 266 to 268, leaves n285 to n287, read once and compared verse by verse. Its
  colophon reads इति गारुडे महापुराणे नीतिसारे अष्टाधिकशततमोऽध्यायः.
- **Two reads, one agent.** The base leaves were read twice separately on 2026-12-29, in two
  separate transcription files, by the same agent. They are not independent readers, so no verse
  is `print-checked`; the highest status here is `witness-checked`. A reviewer then read the leaves afresh from
  enlarged images and found wrong letters in ten verses (108.2, 108.3, 108.8, 108.10, 108.19, 108.21, 108.23,
  108.27, 108.28 and 108.29) and unmarked changes of spelling or word division in nine more. All are corrected
  to the page.
- **No word is changed on judgment.** The stored text is the base print's, odd forms and doubled consonants
  (भार्य्या, कार्य्यं, जागर्त्ति) included, except three slips of type, each named on its Check line: 108.21
  भवेद्भाय्या, and 108.27 फणभृंद्भीषणा and विराक्त. Every reading where the witness differs in words is on that
  verse's Check line, with the base kept. A difference of spelling, sandhi, word division or danda alone is not listed.
- **Marks and line breaks.** The base print runs the verses on and sets a double danda at each half verse; the
  verses are stored one half verse to a line, the half verse ending with a single danda and the verse with ॥ N ॥
  in Devanagari digits, as the library writes them. Verse 27 is in a long meter and is stored in four lines;
  verses 28 and 29 are in an 11-syllable meter and are stored in two. The bracketed words give the first line of
  108.28 a count of 27 syllables, recorded in `tools/known.py`. The first line of 108.27 counts 20 syllables
  against 21 in its other three lines, as the base print sets it; that count is recorded in `tools/known.py`,
  not corrected. The parentheses and the question mark the base print sets in 108.28 are kept as printed.
- **Not stored:** the speaker line सूत उवाच, the chapter colophon, the margin headings, and the base print's
  footnotes. Two footnotes bear on this chapter and are named on the Check line of 108.19: हितास्नाता and भाषिणी
  as other readings. The other footnotes on the two pages belong to chapters 107 and 109.
- **Chapter 112, base and witness.** Base: folios 72 and 73, leaves 163 and 164 of the same Khemraj
  scan; anusvara and visarga dots are clear on both leaves. Witness: the same Jivananda print of 1890,
  chapter 112 on printed pp. 279 to 281, leaves n298 to n300, read once and compared verse by verse.
  Its colophon reads इति गारुडे महापुराणे नीतिसारे द्वादशाधिकशततमोऽध्यायः. The base colophon
  prints द्वादशोत्तरकशततमोऽध्यायः and बृहस्पत्युक्त without the final vowel sign; the colophon is
  not stored.
- **Chapter 112, two reads, one agent.** The base leaves were read twice separately on 2027-01-02, in
  two separate transcription files, by the same agent, from enlarged page images, letter by letter,
  misprints included. The two reads were compared by script: 6 of the 25 verses differed (112.3,
  112.5, 112.16, 112.22, 112.24 and 112.25), every difference a ligature read two ways, and each such
  verse's Check line says what the page showed and how the stored form reads it. They are not
  independent readers, so no verse is `print-checked`; the highest status in chapter 112 is
  `witness-checked`, and 112.18 and 112.23 are `doubtful`.
- **Chapter 112, no word changed on judgment.** The stored text is the base print's, odd forms and
  doubled consonants (शौर्य्यवीर्य्य, परिहर्त्तव्यो, कुर्य्यान्, भृत्यकार्य्यतः) included. No slip of type
  is claimed in chapter 112: where a printed word cannot be construed (112.18 मृदुमन्दवावया, 112.23
  मूर्खान्नियोजयेद्वस्तु, and the list word 112.3 कलेन against the witness's कुलेन), the printed
  letters are kept, the witness reading is named on the Check line, and the doubt is marked. Those
  three, 112.3, 112.18 and 112.23, are the three least sure passages in the chapter. Every reading
  where the witness differs in words is on that verse's Check line, with the base kept.
- **Chanakya parallels.** For chapter 108 no pre-1930 Chanakya print was opened, so no parallel is
  named there. For chapter 112 the stored Chanakya Niti was searched by words: one parallel was found,
  112.3 with Chanakya Niti 5.2 (first half word for word, second half different), and it is named on
  that verse's Check line with the Garuda words kept. No other parallel was found that way, and no
  pre-1930 Chanakya print was opened.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | Garuda Mahapurana, Shri Venkateshwar Steam Press, Mumbai, Kshemaraja son of Shrikrishnadasa; colophon Samvat 1963, Shaka 1828 (1906 to 1907 CE), leaf n544; chapter 108 on folios 69 and 70, leaves 157 and 158, and chapter 112 on folios 72 and 73, leaves 163 and 164; archive.org `garudamahapurana1906` (edition `khemraj-garuda-purana-1906`) | Public domain by the library's pre-1930 rule; the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | Garudapuranam, ed. Jivananda Vidyasagara Bhattacharya, Sarasvati Press, Calcutta, 1890; chapter 108 on printed pp. 266 to 268, leaves n285 to n287; archive.org `kakp_garuda-purana-jibananda-vidyasagara-1890-jivananda-vidyasagar-calcutta` | Public domain by the library's pre-1930 rule; compared verse by verse, its readings recorded on the Check lines and never adopted |

No e-text was used for the text, and no text layer was used; the chapter was found from the
contents and the chapter headings on the page images.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (the two base reads are by one agent, not independent readers) |
| witness-checked | 28 |
| single-source | 0 |
| doubtful | 1 (108.28: the witness does not have the verse, and the base print sets a parenthetical passage and a question mark in it, so its wording is unsettled) |

**Verses where the witness differs in words, the base kept:** 108.3, 108.8, 108.9, 108.13, 108.19,
108.20, 108.21, 108.23, 108.27 and 108.29, and 108.28, which the witness does not
have. Each reading is on that verse's Check line. At 108.3 the witness reading दुष्टस्य चैव is the
one the sense expects, against the base print's अदुष्टस्य तु; the base is kept, as the reviewer
recommended, with its note on the Check line.

Chapter 112, 25 verses:

| Status | Count |
|---|---|
| print-checked | 0 (the two base reads are by one agent, not independent readers) |
| witness-checked | 23 |
| single-source | 0 |
| doubtful | 2 (112.18: the base print's मृदुमन्दवावया cannot be construed, against the witness's मृदुमन्दवाक्या; 112.23: the ligature in मूर्खान्नियोजयेद्वस्तु is unclear, against the witness's मूर्खान्नियोजयेद् यस्तु) |

**Chapter 112 verses where the witness differs in words, the base kept:** 112.2, 112.3, 112.13,
112.16, 112.18, 112.19, 112.20, 112.23 and 112.25. Each reading is on that verse's Check line. 11 of
the 25 verses carry a caution line (112.12, 112.14 to 112.18, 112.20 to 112.23 and 112.25).

## Meanings

Each verse carries one line of our own plain English (`EN (ours)`), written from the Sanskrit on 2027-01-02. No
translation was opened while writing. A fresh reader wrote out a meaning of every verse from the Sanskrit before seeing
the lines, and the corrections are in. Six verses are shared with our Chanakya Niti in whole or in part and keep that
English where the words are the same: 108.4 (Chanakya 1.4), 108.7 (6.7), 108.15 (2.4, two quarters), 108.18 (4.13, one
quarter), 108.25 (1.5) and 108.26 (14.20); these matches are between our stored texts, not between prints.

Notes on single verses:

- **108.1:** नीति is right conduct and also policy. अर्थशास्त्र is taken as the class of treatises on statecraft; it
  can also be the title of one book, the Arthashastra. आयुः is life or lifespan; as something given, long life.
- **108.2:** सिद्धि is success; it can also be accomplishment or perfection in a religious sense. The second half has
  no noun of its own; सङ्ग, company, is supplied from the first.
- **108.3:** The base print reads अदुष्टस्य, "of one who is not wicked". One verb, वर्जयेत्, governs all four things,
  so the plain grammar tells the reader to avoid the sight of a person who is not wicked. The 1890 witness reads
  दुष्टस्य चैव, "and of a wicked one", which is the sense the list expects; the base is kept and the doubt is marked
  in the line. To supply a verb ("but seek the sight of one who is not wicked") would break the list, which goes on in
  the second half under the same verb. क्षुद्रसंवाद can also be "petty talk", and दर्शन "meeting".
- **108.4:** Chanakya Niti 1.4 with one word changed: दुष्टानां, the wicked, where Chanakya has दुःखितैः, the
  miserable. The rest of the English is that verse's. स्त्री is woman; with भरण, support, a wife may be meant.
- **108.5:** अक्षर is a letter or syllable, so अक्षरसंयुक्त is one who can read and write; it can also be "joined with
  the sacred syllable", that is, with Vedic learning. Either way the verse shuns a shudra for having learning. बालिश
  can also be "childish". The four words name the four classes: brahmins, warriors, traders and farmers, and the class
  set to serve.
- **108.6:** कालेन, "by time", and काले, "in time", are both taken as "in its time". कालेन रिपुणा could also be read
  together, "with time, an enemy, (make) alliance". कार्य्यकारण can be "the reason for the task" or "effect and
  cause". कालं क्षिपति is "lets time go by", that is, bides his time until the moment for the one or the other.
- **108.7:** Word for word Chanakya Niti 6.7, whose English is kept. In it "all" (twice) and "others" are supplied.
  दुरतिक्रम is strictly "hard to get past", and पचति can also be "cooks".
- **108.8:** The first half names no subject; time is supplied from 108.7 and from the second half. वीर्य is vigor and
  also semen: with that sense, and with the witness readings चरते and वर्द्धते, the half verse would be about
  conception ("at times semen moves, and in time it grows in the womb"). संहरेत् is an optative, "would destroy" or
  "will destroy".
- **108.9:** The two compounds of the second half are terse. संग्रह is "gathering, sum", so the first may be time
  counted in large sums. सूक्ष्मचारान्तर is taken as "another movement, a subtle one"; it can also be "the interval of
  a subtle movement".
- **108.10:** The Daityas are the demons who fight the gods. आप्नुयात् is an optative after a past verb, so "could
  win" or "would win"; हत्वा is "having killed". दिवम् is heaven or the sky.
- **108.11:** राजर्षिब्राह्मण can also be split in three: kings, sages and brahmins. महापातक, great sin, is the term
  for the gravest class of sins. महापातकनाशनम् is neuter, so it does not agree with the word अश्वमेध itself; it goes
  with the act of sacrificing (यष्टव्यम्), which stands nearest, or with the worship (पूजनम्), or with both.
- **108.12:** उत्तम is "best, highest"; the verse does not say best in what, and a reader could take it as rank.
- **108.13:** One verb, कुर्वीत, "do", with न, governs all five things; "have anything to do with" is used to cover
  them in one English phrase. परार्थ can also be "another's affairs". परिहास is joking or jesting as well as mockery;
  the witness reads परिहासं परस्त्रिया, "joking with another man's wife". परस्त्री is "another's woman", in use the
  wife of another man.
- **108.14:** हितवान् is "having what is good", taken as "who does good"; it can also be "who wishes one well".
- **108.15:** The father and friend clauses are word for word those of Chanakya Niti 2.4 and keep its English ("for
  them" is left off, since no sons are named here). जीव्यते is "one lives"; it can also mean "one makes a living".
- **108.16:** प्रियं ब्रूते is strictly "says what is pleasant"; "speaks kindly" is the library's English for such
  words. जीवति is "lives", as in 108.17; "makes his living" is possible but less direct.
- **108.17:** The first half has the words of Chanakya Niti 14.13 in another order. गुणाः is plural and जीवति
  singular, so the one who lives is सः, "he", both times, and यस्य is "who has". The second half has other words in
  Chanakya (जीवितं निष्प्रयोजनम्, has no purpose).
- **108.18:** Built like Chanakya Niti 4.13, and the last quarter, सा भार्या या पतिव्रता, is that verse's second
  quarter with its English.
- **108.19:** The sentence runs on through 108.20 to 108.21. नित्य stands apart from स्नाता without an ending and is
  read with it, "always bathed". भुक्ता is by form "eaten", here "one who has eaten"; भाषी is a masculine form used of
  a woman. The witness and the base print's own footnotes have हिता स्नाता, "kind, bathed", and भाषिणी. मङ्गल can be
  auspicious marks, ornaments or rites.
- **108.20:** The sentence runs on from 108.19 to 108.21; "(A wife who is)" is repeated so that the line can be read
  alone. ऋतु is the fertile time after a woman's period. पतिप्रिया can also be "to whom her husband is dear".
- **108.21:** The end of the sentence begun in 108.19. The lord of the gods is Indra (108.10). "(A wife)" is repeated
  so that the line can be read alone.
- **108.22:** विरूपाक्षी is "with misshapen eyes", ugly or squinting. स्या is odd: it can be an old pronoun, "she", or
  stand for स्यात्, "may be"; the witness prints वादास्या as one word, "in whose mouth is one answer after another".
  The sense is the same each way. कश्मल is foul or dirty.
- **108.23:** श्रितान्यञ्च is divided श्रिता अन्यम् च. अन्यम् is masculine, so "another man"; श्रिता can also be
  "relying on". The witness reads श्रितान्यत्र, "has gone elsewhere".
- **108.24:** The last quarter has the pattern of 108.22 and 108.23, where the thing named is denied its own name.
  गुणज्ञा is one who can tell and value merit, perhaps her husband's.
- **108.25:** Word for word Chanakya Niti 1.5, whose English is kept.
- **108.26:** Chanakya Niti 14.20 but for the last word: अनित्यताम्, "impermanence", here, where Chanakya has
  अनित्यतः. Three quarters keep that verse's English; the last quarter differs because the word does.
- **108.27:** The first line is read व्यालीकण्ठप्रदेशा हि अपि च; the base prints it joined and one syllable short.
  सेव्या is "to be approached, served or courted". कराला is "gaping" or "dreadful". विदग्धा is "clever", a word of
  praise elsewhere, here counted among her faults; it can also be "artful", and by its root "burnt". परपुर is
  another's town or another's house. कृष्णा is "dark" or "black", said of her color. The Sanskrit does not say whether
  one woman has all these marks or each is a separate case.
- **108.28:** The print's words (सीतापहौ ह्यतपयैव)?, with its own brackets and question mark, cannot be construed.
  हैमे after them is "in what is of snow" or "in what is of gold"; a word for heat before it would make a fourth
  impossible thing, heat in snow, but none can be read with certainty. सुतोके is taken as सु + तोक, "a good child";
  why attachment there should need fate is not clear, so that word is uncertain too. वेश्यासु रागः is taken as love
  felt by prostitutes, because in each pair the place named is where the thing would arise; it can also be "love for
  prostitutes should never be".
- **108.29:** चिकित्साविनिवर्त्तित is taken as an illness that treatment has given up, which suits the list of
  dangers; by form it can as well be an illness "turned back by treatment", that is, cured. अन्वित is "joined with";
  "passes through" fills it out. विनिवर्त्तित is "turned back". काल is time and also death. धृति is steadiness,
  firmness or calm. असौ adds "that one" and is left out of the English.

## Do not use in groups

20 of the 29 verses carry a caution line, in the verse file:

| Verse | Why |
|---|---|
| 108.1 | religion-specific: it promises long life and heaven from the teaching; we do not promise that. |
| 108.3 | its meaning is unsettled: as the base print has it, the line says to avoid the sight of one who is not wicked; the 1890 print says "who is wicked". |
| 108.4 | misogyny. |
| 108.5 | caste; insult to a group (it tells the reader to shun a shudra for being able to read and write). |
| 108.6 | private counsel only: in a dispute it reads as leave to turn on a friend when the time suits. |
| 108.10 | religion-specific (gods and demons). |
| 108.11 | caste; religion-specific: brahmins are to be worshiped along with the gods, and a rite that kills a horse is said to destroy great sins; no rite undoes a wrong. |
| 108.16 | wounds a bereaved parent (it counts as a son only one who lives); misogyny (it counts as a wife only one whose speech pleases). |
| 108.17 | calls the life of one without virtue and dharma fruitless: to someone in despair or shame it can read as a verdict that their life is worth nothing. |
| 108.18 | misogyny. |
| 108.19 | misogyny (it praises a wife for eating little and speaking little); never to a woman or girl about how much she eats. |
| 108.20 | misogyny; sexual content. |
| 108.21 | misogyny (the praise rests on the list in 108.19 and 108.20). |
| 108.22 | misogyny; insult (it mocks a woman's eyes and calls her old age). |
| 108.23 | misogyny; an accusation of unfaithfulness. |
| 108.24 | misogyny (a wife is dear for following and for asking little). |
| 108.25 | misogyny. |
| 108.27 | misogyny; insult (it likens a woman to a snake and a tiger, and holds her dark color, her looks, her cleverness and a confused mind against her). |
| 108.28 | misogyny; insult to a group (it says prostitutes never love); part of the verse cannot be read. |
| 108.29 | speaks of an illness that treatment has given up and of time closing in: never to someone ill, dying, caring for them or bereaved. |

108.2, 108.7 to 108.9, 108.12 to 108.15 and 108.26 carry none.

## Corrections log

- **2026-12-29, ingest.** The 29 verses were transcribed from the page images of folios 69 and 70 (leaves
  157 and 158) twice, in two separate files, by the same agent, and the two transcriptions were
  compared by script. Because one agent made both reads, they do not count as independent reads.
- **2026-12-29, witness.** The Jivananda print of 1890, printed pp. 266 to 268, was read once and
  compared verse by verse: 10 verses differ in words, one verse (108.28) is absent there, and the
  rest agree in words. No Sanskrit letter was changed from the witness.
- **2026-12-29, review.** A reviewer read the base leaves afresh from enlarged images and the witness
  leaves in full, and found wrong letters in ten verses (108.2, 108.3, 108.8, 108.10, 108.19, 108.21,
  108.23, 108.27, 108.28 and 108.29) and unmarked changes of spelling or word division in nine more
  (108.5, 108.6, 108.7, 108.11, 108.16, 108.18, 108.22, 108.24 and 108.25). All are corrected to the
  page, doubled consonants included, except the three slips of type named above. Two Check lines
  reported a witness reading that is not on the page (108.1 and 108.10); those and the other Check
  line corrections are made, and 10 verses, not 12, differ from the witness in words. At 108.3 the
  base reading अदुष्टस्य तु and its note are kept, as the reviewer recommended. No verse rises to
  `print-checked`: the builder's reads and the reviewer's differ in ten verses.
- **2026-12-29, correction of the batch B1 report.** The B1 row for this chapter gave folio 70 and
  a sample verse नीतिसारं प्रवक्ष्यामि बृहस्पतिमुखोद्गतम् । शृणु शक्र महाबाहो धर्मार्थकाममोक्षदम् ॥ १ ॥.
  The page (folio 69, leaf 157) reads सूत उवाच ॥ नीतिसारं प्रवक्ष्यामि अर्थशास्त्रादिसंश्रितम् ।
  राजादिभ्यो हितं पुण्यमायुःस्वर्गादिदायकम् ॥ १ ॥, and that is what is stored. The B1 sample
  verse was wrong, and its folio was incomplete: the chapter begins on folio 69 and ends on folio 70.
- **2026-12-29, registration.** The text was registered as unreleased in the `reading` layer, with
  the Khemraj print as its base edition. No meanings, indexes or caution lines were written.
- **2027-01-02, meanings, cautions and a draft introduction.** One English line for each of the 29 verses, 20 caution
  lines and the introduction were written from the Sanskrit and then read by a fresh reviewer: 10 English lines, 4
  cautions and the introduction were corrected. No Sanskrit and no status changed.
- **2027-01-02, chapter 112 ingest.** The 25 verses were transcribed from the page images of folios 72
  and 73 (leaves 163 and 164) twice, in two separate files, by the same agent, and the two
  transcriptions were compared by script: 6 verses differed, every one a ligature read two ways
  (112.3, 112.5, 112.16, 112.22, 112.24 and 112.25). Because one agent made both reads, they do not
  count as independent reads, and no verse is `print-checked`.
- **2027-01-02, chapter 112 witness.** The Jivananda print of 1890, printed pp. 279 to 281, was read
  once and compared verse by verse: 9 verses differ in words and the rest agree in words. No Sanskrit
  letter was changed from the witness. 11 caution lines were written and their labels added to
  `docs/caution-labels.tsv` from the labels already in use; the two labels in pull request #282 are
  not in `main` yet and were not used. No English was written.

## Not yet done

- **Meanings against a pre-1930 translation.**
- **Stage 4, the rest:** Index A, Index B, how to use a line, and MAP rows. No verse of this text should be quoted in a
  group before that.
- **Introduction:** the draft above waits for approval.
- **Chapter 112, stage 3** (meanings), which waits until stages 1 and 2 are merged, and its indexes.
- **Chapters 109 to 111 and 113 to 115** of the Niti-sara, in the order 110, 111, 109, 113, 114, 115,
  which wait until chapter 112 is accepted.
- **Chanakya parallels**, from a pre-1930 print opened for the purpose.
- **A further independent read** of leaves 157 and 158 that agrees with the corrected text, which alone could
  raise verses to `print-checked`; the reviewer's read differed from the builder's in ten verses, so
  it does not. 108.3 keeps the base reading with its note, and 108.28 stays `doubtful`. The same
  holds for chapter 112: a fresh independent read of leaves 163 and 164, above all of 112.3, 112.18
  and 112.23.
