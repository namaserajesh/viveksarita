# Taittiriya Upanishad: the whole text

The *Taittiriya Upanishad*: three vallis, 31 anuvakas, all stored, one file per valli:

| Valli | File | Anuvakas |
|---|---|---|
| 1 Shiksha | [`taittiriya-1.md`](taittiriya-1.md) | 12 |
| 2 Brahmananda | [`taittiriya-2.md`](taittiriya-2.md) | 9 |
| 3 Bhrigu | [`taittiriya-3.md`](taittiriya-3.md) | 10 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-14, on the decisions recorded on GitHub issue #114
(the overnight run). Stage 3 (meanings) done 2026-12-14. Registered in `docs/texts.json` with
`released: false`, in the `reading` layer: no indexes, guide lines, introduction or cover yet. Passages already in
the Vedic selection (1.11.1, 1.11.2 and the peace chant) stay there; stage 3 reuses their approved English word for
word where the verse is the same.

**Name.** The base print's title leaf was not read for this change, so the registry carries no Devanagari title
(`sa: null`) until a print that names it is read.

## Numbering

Valli and anuvaka (`Taittiriya 2.1`), in the division of Shankara's prints: the अन्नाद्धै verse opens Brahmananda
anuvaka 2 and विज्ञानं यज्ञं opens anuvaka 5, which differs from many modern translations. Quote the Sanskrit with
the number.

## Edition and conventions

- **Base:** Anandashrama Sanskrit Series 12, Poona, 1889, ed. Vaman Shastri Islampurkar (edition
  `anandashram-taittiriya-1889`, already registered), mantra text on printed pp. 1 to 98 among Shankara's commentary.
  Only the mantra text is taken.
- **Two reads.** Every anuvaka was read from the page images twice and compared with the witness below, read once.
  The two reads were independent on 2026-12-14 except for 2.5 from आत्माऽऽनन्दमयः onward and 2.6 to 2.9, where
  reader A had no read at ingest; those parts were read a second time from the page images on 2026-12-22, agreeing
  with the stored text in every word. Their status stays witness-checked.
- **No Vedic accent marks are printed** in the base; the candrabindu hook is kept where both reads show it. Spelling
  and word division follow the print, including शीक्षा for शिक्षा and प्रमा भाहि in 1.4, where the witness reads
  differently and the base is kept and recorded.
- Internal segment numbers are as printed; the anuvaka number is appended at the end.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | Anandashrama Sanskrit Series 12, Poona, 1889, archive.org `Anandashram_Samskrita_Granthavali_Anandashram_Sanskrit_Series` (ASS_012), printed pp. 1 to 98, page images read twice | Public domain (published 1889; already registered in `docs/editions.json`); copied from page images, never OCR |
| Witness | *Ishadi Ashtottara Shata Upanishad*, ed. Panshikar, Nirnaya Sagar Press, 1925, Taittiriya on printed pp. 19 to 28, page images read once. The scan has no title page; editor, year and press are from the archive.org record | Public domain by the library's pre-1930 rule; compared, variants recorded, never adopted over the base |

No e-text was used.

## Verification

| Status | Count |
|---|---|
| print-checked | 4 |
| witness-checked | 27 |
| single-source | 0 |
| doubtful | 0 |

Witness variants are named on each anuvaka's Check line, the base kept: for example 1.1, where the witness prefixes
ॐ and prints the peace chant twice, and 1.4 प्र मा पाहि प्र मा पद्यस्व for the base's प्रमा भाहि प्रमा पद्यस्व.

## Meanings

Each anuvaka carries our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-14 and checked
against F. Max Müller, Sacred Books of the East 15 (1884), the Taittiriyaka on printed pp. 45 to 72, and E. Roer's
1853 translation, pp. 9 to 25. No wording copied. The anuvaka division above was watched: the अन्नाद्धै verse opens
2.2 and विज्ञानं यज्ञं opens 2.5. Where a line rests on Shankara or the translations differ, the plainest defensible
sense is given; the sharpest case is 1.4, where the stored प्रमा भाहि प्रमा पद्यस्व is rendered as it stands and the
witness reading प्र मा पाहि प्र मा पद्यस्व, which Müller follows, is recorded on the Check line for a maintainer look
before release.

Translation notes (moved here from the 3.10 line on 2026-12-15, updated for the restored endings):

- **1.1 and 1.12:** शं is rendered "be kind", literally "be well, be for our welfare"; Müller has "be propitious", Roer "grant us welfare". ऋतम् and सत्यम् are "what is right" and "what is true", following Müller; both can also be read as names of Brahman. The stored 1.1 has no हरिः before the chant, where Müller prints "Harih, Om"; the line follows the stored text.
- **1.2:** the stored text spells शीक्षा for शिक्षा. बलम् is "effort" and साम "evenness", following Müller; Roer's text layer for this anuvaka was not separable, and the six terms are technical words of the pronunciation science, so the line keeps them plain rather than exact.
- **1.3:** सँहिता is "joining" and सन्धानम् "what joins them", kept literal; Müller has "union" and "that union takes place through". In the last pair the join and what joins are both speech and tongue, as stored; Müller renders the joiner as speech again, which the stored words do not say. ब्रह्मवर्चसम् is "the light of sacred learning" here and throughout.
- **1.4:** the subject of the first verse, छन्दसामृषभः, is not named; Müller and Roer take it as Om, and the line
  leaves it unnamed as the Sanskrit does. समेन्द्रो मेधया स्पृणोतु, "may that Indra fill me with wisdom", is loose;
  the verb is rare. कुर्वाणाऽचीरमात्मनः follows the stored reading, and the sense is Shankara's: अचीरम् is "quickly"
  (अचिरं क्षिप्रमेव), आत्मनः is "for me, for my own self" (आत्मनो मम), the one who brings is prosperity (श्री), and
  ततः is "then", once wisdom has been given; woolly is "with goats and sheep". The witness reads कुर्वाणा चीरमात्मनः.
  भग is "blessed one" (भगवन्), and प्रतिवेशः a house close by where weariness is taken away. The stored close प्रमा
  भाहि प्रमा पद्यस्व is rendered "shine on me; give yourself to me" as the words stand; the witness reads प्र मा पाहि
  प्र मा पद्यस्व, "protect me, come to me", which Müller follows. Worth a maintainer look before release.
- **1.5:** the utterances are kept as bhu, bhuvas, suvas, mahas; the stored text itself varies between सुव and सुवर् forms. महीयन्ते is "are made great", following the stored sense; Müller "are increased".
- **1.6:** सेन्द्रयोनिः, "the womb of Indra", is kept literal; what the uvula passage means rests on Shankara, and
  both translations keep the image. सत्यात्म प्राणारामं मन आनन्दम् is rendered as three phrases about Brahman; the
  grammar allows other groupings. स्वाराज्यम् is "self rule". केशान्तः is the root of the hair (केशानामन्तो मूलम्), at
  the crown. The one who stands firm in fire and the rest is, in Shankara, the one who knows (विद्वान्). मनसस्पतिम् is
  an accusative, so that person "reaches the lord of mind", Brahman, and is not said to become it.
- **1.7:** आत्मा in the world list is "self"; Müller has "the universal Self (virat)", Roer "the soul". पाङ्क्तम् is kept as "fivefold" without the further senses the commentators give it.
- **1.8:** अनुकृतिः is "assent", following Müller; the word means "imitation, following", and the next sentence is its
  explanation: ओश्रावय is the call to the priest to make the gods hear, and the verbs are causative. प्रसौति is "gives
  his leave", as Shankara explains it (अनुजानाति). ओँ शोमिति is kept as sounds, as stored.
- **1.9:** the stored text has twelve pairs, including शमश्च; Roer's text layer drops the calm pair, Müller has all
  twelve. ऋतम् is "right conduct" here, against "what is right" in 1.1, as the list is of duties. मानुषम्, प्रजा,
  प्रजनः and प्रजातिः overlap; the line keeps "human duty, children, begetting, offspring" and the overlap is the
  text's. "(Alone)" with truth and austerity is Shankara's; the Sanskrit has एव only with study and teaching.
- **1.10:** रेरिवा is "the mover", as Shankara explains it (प्रेरयिता, the one who moves the tree of the world from
  within). वाजिनीव is "as in the sun" and स्वमृतम् "the good immortal", also his reading. अमृतोक्षितः is "immortal,
  undecaying", the first of his two readings; the other is "sprinkled with the immortal". Roer reads the root as
  purified, and Müller notes the verse is probably corrupt and the commentator's reading fanciful. द्रविणँ सवर्चसम्,
  "shining treasure", is loose.
- **1.11:** reuse noted at the top. The fresh sentences: तेषां त्वयाऽऽसनेन प्रश्वसितव्यम् follows the stored text
  without the witness's न, so "give brahmins better than us a seat and let them breathe easy"; the witness reads "you
  should not breathe easy on a seat before them", and Müller "they should be comforted by thee by giving them a seat".
  युक्ता आयुक्ताः is "who are devoted and act at no one else's bidding", as Shankara explains the two words
  (अभियुक्ताः कर्मणि वृत्ते वा, and अपरप्रयुक्ताः, printed p. 29); both translations take them as appointed or not
  appointed. अभ्याख्यातेषु is "people who have been spoken against", as Müller takes it.
- **2.1:** सत्यं ज्ञानमनन्तं ब्रह्म is "Brahman is truth, knowledge, without end"; whether the three words define
  Brahman or describe it is the old dispute, and the line keeps them plain. पुच्छं प्रतिष्ठा is "the tail that
  supports" in every sheath; Müller notes प्रतिष्ठा may be a later addition and the image may be a bird's. पुरुषः is
  "the person" throughout. सह is "at once" and ब्रह्मणा "(being one) with Brahman", as Shankara explains them; the
  print sets its danda after सह.
- **2.2:** सर्वौषधम् is "the cure of all", following the stored sense; Müller "panacea", Roer "the healing herb of all". अद्यतेऽत्ति च भूतानि keeps the word play on अन्नम् only in sense, not in sound.
- **2.3:** आदेशः is "the teaching"; Müller "the doctrine (i.e. the Brahmana)", Roer "the instruction". अथर्वाङ्गिरसः kept as names.
- **2.4:** महः, "the great", as the tail of the understanding self; Müller adds "(intellect?)" and the line does not.
- **2.5:** the restored ending gives the closing "on this too there is a verse", as in the other sheaths. विज्ञानम् is
  "understanding" here and in valli 3; Roer has "knowledge".
- **2.6:** the two questions are kept as questions; the stored text gives no direct answer, and the creation account
  that follows is the answer. सच्च त्यच्च is "the formed and the formless", following Roer's sense; Müller keeps "sat
  and tyat" with glosses. सत्यमभवत् is read as Shankara reads it: Brahman, the True, became all this, the true and the
  untrue of everyday dealings included. "(As if)" is his too (असत्सम एव). विज्ञानम् and अविज्ञानम् are what is
  conscious and what is not. The pluta marks in गच्छती३ and समश्नुता ३ उ are not rendered.
- **2.7:** रसः is "essence"; Müller "flavour", Roer "taste". उदरमन्तरं कुरुते is "makes even a small gap", following
  the commentator's reading as Müller reports it; literally it is "makes a belly, a difference", and Müller calls the
  explanation very doubtful. तत्त्वेव भयम् is "that very (Brahman) is fear", and विदुषोऽमन्वानस्य "to one who knows
  and does not reflect", following the stored reading and Shankara (printed p. 71): one who knows God as other than
  oneself, and does not reflect that they are one; Müller reads मन्वानस्य in his text and notes the commentator's
  अमन्वानस्य.
- **2.8:** आशिष्ठः is "swift" here, in the list of the young person's qualities; the word can mean most desirous or best fed, and both translations take it as swift or well disciplined. श्रोत्रियस्य चाकामहतस्य is shortened after its first full rendering to "and for such a learned person"; the Sanskrit repeats the full phrase at every step. आजानजानां देवानाम् and कर्मदेवानाम् are "gods born as gods" and "gods who reach godhood by deeds", following the commentators as Müller reports them. उपसंक्रामति is "passes to", of the five selves.
- **2.9:** एते आत्मानँ स्पृणुते is "takes both of these as the self and strengthens it", as Shankara explains it
  (printed p. 83): "these" are the good not done and the evil done, both seen as the highest self. The construction is
  not clear, as Müller notes.
- **3.1 to 3.5:** the restored endings complete the austerity refrain of each anuvaka, and the English ends there,
  as in 3.1; what Bhrigu knows next opens the next anuvaka and is not repeated at the end of the one before. हरिः ॐँ opens 3.1 as stored; the witness has no हरिः ॐँ there. तपः is "austerity" throughout; Shankara takes it as reflection in 2.6, and the same word is kept there for consistency.
- **3.6:** परमे व्योमन् is "in the highest space", as in 2.1; Müller adds "(in the heart)". भार्गवी वारुणी विद्या is,
  in Shankara, the knowledge that Bhrigu came to know and Varuna taught. अन्नवानन्नादः is "has food and eats food"
  here and in 3.7 to 3.9.
- **3.7 to 3.9:** अन्नादम् is "eats food" of body, light and space alike, kept literal. "Stands on" and "stands firm"
  are the same verb in the Sanskrit (प्रतिष्ठित, प्रतितिष्ठति). The restored endings of 3.8 and 3.9 complete the
  closing refrain as printed.
- **3.10:** reuse of the 3.10.1 excerpt sentence noted at the top. अराध्यस्मा follows the stored reading in sense
  ("food is ready for this guest"); the witness reads आराध्यस्मा. मुखतो, मध्यतो and अन्ततो are "first, in the middle,
  at the end", of the giving and the winning. क्षेमः and योगक्षेमः are "security" and "getting and keeping". य एवं वेद
  closes the sentence on giving food, and Brahman is what is worshiped as security and the rest, as Shankara divides
  it; समाज्ञाः are the ways of knowing or worshiping it, his ज्ञानान्युपासनानि. मानवान् is "able to think"
  (मननसमर्थः). ब्रह्मणः परिमरः is "the dying that goes around Brahman", as in Kaushitaki 2.12: in Shankara it is air,
  or space, into which lightning, rain, moon, sun and fire die. The chant's pluta marks (हा३वु and the rest) are not
  rendered, and सुवर्न ज्योतीः follows the stored reading, "shining like the sun"; the witness reads सुवर्णज्योतिः,
  "golden light", which Müller follows. मदन्तमाश्मि is rendered "I, food, eat the one who eats food" as stored; the
  witness reads मदन्तमद्मि.

## Corrections log

- **Ingest, two reads (2026-12-14):** reader A and reader B read the anuvakas from the page images of the base, each
  without seeing the other's work, except that A had no read for 2.5 from आत्माऽऽनन्दमयः onward or for 2.6 to 2.9,
  which rested on B alone at ingest (see the second read of 2026-12-22 below). Each anuvaka was then compared with
  the witness, read once. The two reads match
  letter for letter on 12 anuvakas, differ only at a mark or in spacing on 15, and differ at a letter on 4; each
  difference, and how it was settled, is on that anuvaka's Check line (counts taken from the Check lines in the review
  of 2026-12-15).
- **No reading was changed from the witness.** Every witness difference is recorded on its Check line with the base
  kept. Review of 2026-12-15 (Rajesh Namase): 1.4 प्रमा भाहि stays as printed, since भाहि is a sound form (imperative
  of भा, "shine": "shine forth to me"); the witness's प्र मा पाहि is a variant, not a correction.

- **Endings restored (2026-12-15):** the review found the last printed line of most anuvakas missing. Two fresh
  independent reads of every anuvaka ending from the base scan agreed in substance on all 31: 9 anuvakas had lost
  real mantra words (2.5, 2.6, 2.7, 3.2, 3.3, 3.4, 3.5, 3.8, 3.9) and 22 had lost only the colophon; 13 small
  disagreements between the reads (6 of letter or mark, 7 of danda spacing) were settled by a third look at the page
  image. The valli 2 and 3 colophons, printed in the large type, are now stored; the valli 1 bracketed pratika
  colophons are recorded on each Check line, not stored, as in the Katha and Kena. Also fixed: 1.10 stored
  `॥ १९ ॥` for the print's `॥ १० ॥`, 1.11 एवमुचैतदुपास्यम् joined as printed, and 2.5 तद्- with its halant.

- **Second read and small fixes (2026-12-22):** the review of the endings found that 2.5 from आत्माऽऽनन्दमयः onward
  and 2.6 to 2.9 had rested on reader B alone at ingest, while the Check lines and this README claimed two
  independent reads for every anuvaka. Those parts were read a second time from the base page images on 2026-12-22:
  the 2.5 remainder on printed pp. 58 to 59, and the mantra chunks of 2.6 to 2.9 on printed pp. 60 to 84, with the
  commentary only pages in between scanned for a mantra chunk. The second read agrees with the stored text in every
  word, danda spacing only, so no Sanskrit word was changed on its evidence and the status counts are unchanged.
  Two fixes came with it: a transcriber note that stood in the 2.7 Sanskrit after रसँ ह्येवायं लब्ध्वाऽऽनन्दी भवति,
  which is not in the print on printed pp. 69 to 70, was removed; and the English of 3.2 to 3.5 now ends as 3.1
  does, at "He practiced austerity; having practiced austerity.", since the Sanskrit ends स तपस्तप्त्वा and what
  Bhrigu knows next opens the next anuvaka.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. Of 21 points, 19 were accepted in part and 2 rejected. The sense changed in 1.4, 1.6 (the lord of mind is
  reached), 1.8, 1.9, 2.6 (the True became all this), 2.7 (Brahman itself is the fear for one who does not reflect),
  2.8 (a supposed case, where the line had a wish) and 3.10 (where the sentence ends). Three notes that went against
  their line or the commentary were corrected (1.11, 2.9, 3.10). English changed in other passages in wording, and
  caution leads were added. No Sanskrit letter and no status changed.

## Not yet done

- **Indexes and cautions (stage 4), and the fresh-context review (stage 5).** Caution leads, for whoever writes that
  list:
  - **1.4:** A teacher's prayer for students and wealth. Never quote it as a promise that reciting it brings either.
  - **1.9 and 1.11:** Duties set for a student of that time, giving, seats for Brahmins and continuing the family line
    among them. Never quote them to press anyone to marry, have children, give money or obey a parent who harms them.
  - **2.6:** "Becomes (as if) not being" is said of knowing Brahman. Never quote it to someone who does not believe,
    or who feels they do not exist or do not matter.
  - **2.7:** Never quote to tell a frightened or anxious person that their fear comes from not knowing God.
  - **2.8:** The ranking of bliss, which begins with the young, strong and rich, is not a measure of anyone's life.
  - **2.9:** Said of one who knows Brahman. Never quote it to tell someone that a wrong they did does not matter, or
    to quiet a person who was wronged.
  - **3.7 to 3.9:** Vows about food. Never quote them to someone with an eating disorder, or to anyone who must refuse
    a food for their health.
  - **3.10:** "Turn away no one" is never a reason to let an unsafe person into a home. The dying of rivals is never a
    wish or a prayer against a person.
- **Introduction, cover and release.**
