# Atharvashikha Upanishad: the whole text

The *Atharvashikha Upanishad*: 20 numbered passages of prose in three khandas of ten, five and five, in one file,
[`atharvashikha.md`](atharvashikha.md):

| Khanda | Passages | Print-checked | Witness-checked |
|---|---|---|---|
| 1 | 10 | 2 | 8 |
| 2 | 5 | 3 | 2 |
| 3 | 5 | 2 | 3 |

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-27 from page images read on 2026-12-24, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1925 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is
confirmed (Rajesh Namase, 2027-01-02).
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes and
caution lines) done 2026-12-29; no MAP row is added, and MAP candidates are listed below. Stage 5 (a fresh-context
review) done 2026-12-27. The introduction below is approved after cross review (see the Corrections log). The text is
registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text अथर्वशिखोपनिषत्, so that is the registry's Devanagari title. The 1925 Nirnaya
Sagar print adds ॥ २४ ॥, its number in that book, and closes the text इत्यथर्वशिखोपनिषत्समाप्ता. The base print closes
only its last khanda (इति तृतीयः खण्डः) and has no line that names the whole; the closing line of its commentary has a
longer spelling, अथर्वणशिखोपनिषद्विवरणं, and counts the text as the 23rd of the 108. The text names itself अथर्वशिखा
in 3.5. The Atharvashiras, which stands next to it in both books, is another Upanishad.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (approved after cross review; Rajesh Namase, 2026-12-29)

> The Atharvashikha Upanishad is a short prose text on the syllable Om and on how to meditate with it (1.1 to 3.5).
> Three sages, Paippalada, Angiras and Sanatkumara, ask the sage Atharvan which meditation is to be used at the
> beginning, what that meditation is, who the one is who meditates, and who is to be meditated on (1.1). Om, he answers,
> is the meditation, and this syllable is the highest Brahman, the highest reality (1.2). It has three measures, the
> sounds a, u and m, and a half measure at its end; each is matched with a world, a Veda (one of the four oldest sacred
> collections), gods and a fire (1.3 to 1.6), and with colors and a deity (1.7). The text then explains the names of the
> syllable by words of like sound (1.10 to 2.5). It carries one across all sufferings and fears, he says, so it is the
> syllable that carries across (2.1); the gods enter into it, so it is Vishnu (2.2); and it makes all things grow great,
> so it is Brahman (2.3). That it carries one across all sufferings and fears is not true as a promise: a syllable does
> not end suffering, and someone in pain or fear needs help from people as well.
>
> The last part ties the measures to states of the mind: waking, dream, deep sleep and a fourth (3.1). It says that one
> who knows becomes Brahman oneself (3.2); that is the text's belief, we do not promise it, and it gives no person a
> god's power or rank. Then the text answers the last questions: the meditation is Vishnu, the one who meditates is Rudra, and
> the one to be meditated on is Ishana, the Lord (3.3); Rudra and Ishana are names of Shiva. The passage speaks of
> setting the breath and the senses firmly in the mind, and that is no method to try from this page. The text says that
> Shiva alone is to be meditated on, all else being given up, and that one who holds him still for one moment or longer
> gains the whole fruit of a hundred and seventy-four rites (3.4). That is praise, and it is not true as a measure of
> what meditation gives. That Shiva alone is to be meditated on is this text's view, and we rank no one's worship by it;
> "all else being given up" is no advice to leave family, work or treatment. The close says twice that a "twice-born"
> person who studies the text is fully freed from dwelling in the womb, which means from being born again (3.5). The
> word means a man of the three upper castes, so the promise leaves out everyone else; we do not share that limit, and
> we do not promise the result.

## Numbering

By khanda and passage (`Atharvashikha 2.5`). The base print (Adyar, 1925) starts its numbers again in each of its
three khandas, which have 10, 5 and 5 passages, and no number is missing or doubled. It sets a heading over each
khanda (प्रथमः खण्डः and so on) and a closing line after it (इति प्रथमः खण्डः and so on). The 1925 Nirnaya Sagar print
has the same three parts without a heading and gives each of them a single number, so its 1, 2 and 3 are the whole of
our first, second and third khandas; in its first part a double danda without a number stands after our 1.8. In its
third part the sentence runs on without a stop where the base print begins 3.2, 3.4 and 3.5. The opening of 2.1,
देवाश्चेति ("And the gods"), takes up the last sentence of 1.10.

## Edition and conventions

- **Base:** the text as printed in the 1925 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 10 to 19. It is chosen as the base because it heads the three khandas and numbers every
  passage in them, 20 in all, while the 1925 Nirnaya Sagar print gives each khanda one number, and because its text is
  whole and the two reads of it agree on every letter. The Nirnaya Sagar print has the simpler text in 1.8 and 3.3;
  its readings are on the Check lines.
- **The scan.** Read from archive.org `dli.ernet.496565`, leaves n27 to n36 (leaf = printed page plus 17). Both
  readers opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-24), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 20 passages.
- **A third reading, letters only** (2027-01-02). A fresh reader copied all 20 passages again, told to write the
  misprints too, and a script compared every letter with the stored text. Every passage was read. This reading was
  made from enlarged page images of a second scan of the same print, archive.org `in.ernet.dli.2015.345350` (leaf =
  printed page plus 24), not of the scan named under Base, whose server could not be reached that day. The reading
  agrees with the stored text on every letter. The mark over र्वा of सर्वांल्लोकान् in 2.5 is run together with the
  stroke beside it, and the dot is kept.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (भद्रं कर्णेभिः, closed by इति शान्तिः), the headings
  and closing lines of the three khandas (प्रथमः खण्डः, इति प्रथमः खण्डः and so on), the editor's topic headings above
  the passages (the first is आदिप्रयुक्तध्यानजिज्ञासा), the footnotes of variant readings, Upanishad Brahmayogin's
  commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on) and, from the 1925
  Nirnaya Sagar print, the verse between its heading and its chant (ओंकारार्थतया भातं and so on), the ॐ before the
  text, the peace chant before and after it (ॐ भद्रं कर्णेभिरिति शान्तिः) and its closing line
  (इत्यथर्वशिखोपनिषत्समाप्ता).
- **Places where the two prints part in sense:** in 1.8 the 1925 Nirnaya Sagar print has
  चतुष्पादश्चतुःशिरश्चतुर्थमात्रः, "of four quarters, of four heads, of the fourth measure", where the base print has
  चतुश्चतुष्पादश्चतुःशिरश्चतुश्चतुर्धा मात्रा. In 1.10 it has प्रणानयति for प्रणामयति, "makes bow down". In 2.3 the
  name explained is ब्रह्मा, the god, there and ब्रह्म here. In 2.5 it has प्रतीयाद्दिशं दिशं for प्रतीयां दिशं. In
  3.5 it has समस्ताथर्वशिखैतामधीत्य, on the study of the whole Atharvashikha, where the base print says that the
  Atharvashikha is finished (समाप्ताऽथर्वशिखा). The stored text has the words of the base print.
- **What only one print has:** both prints have every passage. The base print alone has स before ऋग्भिर् in 1.3; the
  Nirnaya Sagar print alone has स एष before ऊर्ध्वम् in 1.10 and इति after प्लुत in 1.8. In 3.3 the word मनसि stands
  in the first and second sentences there, and twice in the second sentence here.
- **Odd forms, kept as printed:** विद्युमती in 1.7, twice, with one म and no nasal, in both prints; मात्रा मात्राः
  with the singular verb जयति in 3.2, in both prints; करणैः मनसि in 3.3, with the visarga left standing; प्रतीयां दिशं
  in 2.5; and the special nasal sign in इत्योꣳ in 3.5, in both prints. In सर्वांल्लोकान् in 2.5 the print has a plain
  dot.
- **Footnote readings of the base print that matter:** in 1.1 three sources (अ, अ २, मु) have थर्व for थर्वा, as in
  the Nirnaya Sagar print; in 1.2 four (उ, मु, अ १, अ २) have the plural थर्वाः; in 1.5 three (अ २, क, उ) have
  रुद्रादि; in 1.10 three (अ १, अ २, क) have प्रणवः for प्रलयः; in 2.1 one (क) has भवेभ्यः for भयेभ्यः; in 2.4 the
  same one has ध्यायिभ्यः for ध्येयेभ्यः; in 2.5 one (अ) has प्रतीचीं दि, "the western direction", and one (क)
  प्रतीयादि; and in 3.4 two differ at ध्याता (धाताध्या in क, ध्याता ध्या in अ १).
- **A word space that cannot be seen:** in 2.4 footnote figures stand between स्थानेभ्यो and ध्येयेभ्यः, so the print
  does not show whether a space was meant; both readers wrote two words, and so does the stored text.
- **Worn type:** the sign े has lost most of its thin stroke in ऋग्वेदो (1.3), सामवेदो (1.5) and याऽवसानेऽस्य (1.6);
  one reader notes it, and both read े in each.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Saiva Upanishads* with the commentary of Sri Upanishad Brahmayogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1925 (edition `adyar-saiva-upanishads-1925`), this text on printed pp. 10 to 19, read from the page images of archive.org `dli.ernet.496565` (leaves n27 to n36) | Public domain (published 1925); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed pp. 158 and 159 (leaves n170 and n171; leaf = printed page plus 12), page images read twice independently on 2026-12-24 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 7 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 13 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1.1, 1.3, 1.4, 1.5, 1.6, 1.8, 1.9, 1.10, 2.3, 2.5,
3.3, 3.4, 3.5. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: पाद is "quarter"; अर्धमात्रा is "half measure"; परं ब्रह्म is "the highest Brahman";
अन्तरिक्ष is "the space between"; ऋच्, यजुस्, सामन् is "Rig verse, Yajus formula, Saman"; दैवत्या is "its deity is";
ह्रस्व, दीर्घ, प्लुत is "short, long, prolonged"; शान्त is "peaceful"; प्रलय is "dissolution"; दुःख is "suffering";
करण is "instrument"; स्वयंप्रकाश is "self-shining"; नादान्त is "the end of the resonance"; संप्रतिष्ठाप्य is "having
firmly set"; क्रतु is "rite"; सर्वेश्वर is "the Lord of all"; सिद्धिकर is "gives accomplishment"; द्विज is
"twice-born". The library's shared choices hold for आत्मन् "self", प्राण "breath", पुरुष "person". Words in
parentheses are supplied.

**Words shared with other stored texts.** The words ओमित्येतदक्षरम्, with which the answer in 1.2 begins, also open
Mandukya 1, with the same English ("Om, this syllable"), and Chandogya 1.1.1 and 1.4.1, where the English is "this
syllable, Om". The words अथ हैनं पैप्पलादो, which open 1.1, also open Sharabha 1, where Paippalada asks Brahma. The
closing words सत्यमित्युपनिषत् in 3.5 also close Atharvashiras 70, Kalagnirudra 10, Jabali 23, Rudrakshajabala 49,
Brihajjabala 8.10, Muktika 2.2.77 and Paingala 4.32, with the same English. The word गर्भवासाद्विमुक्तो, twice in 3.5,
also stands in Sharabha 39; the English is the same, "fully freed".

Notes on single lines:

- **1.1:** The verb उवाच is singular though three ask. ध्यान is "meditation" and, in the first question, that by which
  one meditates. ध्येयः is masculine, so "who".
- **1.2:** अक्षर is "syllable"; the word also means "the imperishable", and both senses are at play where it is called
  Brahman. पाद is "quarter", as in Mandukya 2; it also means "foot".
- **1.3:** मात्रा is "measure". ब्रह्मा is the god Brahma, beside Vishnu in 1.4 and Rudra in 1.5. "(it is)" and
  "(meter)" are supplied.
- **1.4:** अन्तरिक्ष is "the space between" earth and heaven.
- **1.6:** अर्धमात्रा, "the half measure", is what sounds on after the letter m. संवर्तक is the fire that burns up the
  world at its end. विराज् is also the name of a meter, which fits the row in 1.3 to 1.5. एकर्षि is "the one seer", a
  name of a fire, as in Mundaka 3.2.10. भास्वती is "the shining one".
- **1.7:** महद्ब्रह्मदैवत्या can also be "its deity is the great Brahman"; Brahma is the god of this measure in 1.3,
  and the commentary takes the word so. शुभाशुभा is "both good and bad", as the library has it elsewhere; the
  commentary takes it apart from the color, which is white. वर्ण is "color" here. पुरुष is "person".
- **1.8:** The four syllables are the sounds a, u, m and the half measure. The text is uneven here: चतुश्चतुर्धा
  मात्रा is taken as "its measure is fourfold four times", while the other print has "of four quarters, of four heads,
  of the fourth measure". ह्रस्व, दीर्घ, प्लुत are the three lengths of a vowel: short, long, prolonged. स्थूल is
  "gross", what can be heard. The commentary takes the fours as the divisions of the syllable, and in its second
  reading gross, short, long and prolonged as four lengths, each finer than the one before.
- **1.9:** प्लुत is "prolonged". सकृदावर्तते is hard: आवर्तते is "turns, comes round, is repeated", and सकृत् is
  "once" or "once for all". The commentary explains: unveiled, it shines always. प्रयुक्तम् is taken with आत्मज्योतिः.
- **1.10:** The names of the syllable are explained by verbs of like sound: ओंकार from उन्नामयति, "raises"; प्रलय,
  "dissolution", from प्रलीयते; प्रणव from प्रणामयति, "makes bow down". प्रलीयते has an object and is taken as
  "dissolves (them)". The other print has प्रणानयति for प्रणामयति. "(one)" is supplied. वाच्य is "that can be named".
  The commentary takes it of the sound, which itself rises, and the "fourfold" as the names ओंकार, प्रलय, प्रणव and
  the fourth.
- **2.1:** देवाश्चेति संधत्तां takes up "the womb of all the gods and Vedas" in 1.10. संधत्तां is a singular verb with
  the plural देवाः; the commentary takes it as plural, "agree, hold this in common", and adds the Vedas from च, "and".
  तार is explained from तारण, "carrying across".
- **2.2:** विष्णु is explained from संविशन्ति, "enter into". "It" is the syllable Om, not said in the Sanskrit; so in
  2.3 to 2.5.
- **2.3:** ब्रह्म is explained from बृंहयति, "makes grow great".
- **2.4:** प्रकाश, "light", is explained from प्रकाशयति. The endings are taken with the commentary as "from": like a
  lamp, the syllable is distinct (विविक्त) from the things within that it lights, and "(standing apart)" and "(to
  them)" are supplied from it. By the bare endings it could also be "gives light to all the places within".
- **2.5:** सदोमित्यन्तः is divided सदा ओम् इति अन्तः. प्रतीयां दिशम् is an odd form, taken as "the direction that it
  faces"; the other print has प्रतीयाद्दिशं, which would give "one should know it to be like lightning; having broken
  through the direction". व्यापी is "the pervader". The commentary explains the direction as the covering called maya,
  which it breaks through as lightning breaks through cloud.
- **3.1:** तुरीय is "the fourth", the state beyond the three, as in Mandukya 7.
- **3.2:** मात्रा मात्राः प्रतिमात्रागताः is taken with the commentary: each measure is absorbed into the one after
  it, and the subject of जयति is the one who knows. स्वयंप्रकाश is "self-shining". करण, "instrument", is the senses
  and the mind, as in Paingala. This answers the first question of 1.1.
- **3.3:** मनसि, "in the mind", stands twice in the second sentence; the other print has it once there and once in the
  first sentence. नादान्त is "the end of the resonance", where the sound of Om dies away. ईशान is kept as the name of
  the god. The three sentences answer the last three questions of 1.1: the meditation, the one who meditates, the one
  to be meditated on. The commentary construes मनसि once in the second sentence, and in the third sets the breath in
  the mind and the mind in the end of the resonance.
- **3.4:** The passage is loosely joined, and the line follows the commentary. ध्रुवम्, "the constant one", is the
  object of स्तब्ध्वा, "having held still", and the space is that of one's own heart. चतुःसप्तत्या is added to the
  hundred. अधिकं क्षणमेकम् is "for one moment (or) longer": the commentary has a longer moment, one moment or half a
  moment. ओंकारगतिः is nominative, so it is no object of "gains"; "(becomes known)" is supplied from the commentary.
  The other print has the accusative, which makes the way a second thing gained. ओंकारो वेद is "one who knows the
  syllable Om", who gains that fruit; पर ईशः is "the highest Lord", and वा is not carried; the commentary reads that
  one who knows the syllable Om is the highest Lord, or Shiva alone, the one to be meditated on. न is taken with the
  one who meditates (ध्याता); the commentary takes it with the senses and elements, which are not the cause, and
  ध्याता as the highest Lord. शिवंकर is "the maker of what is gracious", with a play on the name Shiva.
- **3.5:** द्विज, "twice-born", is one of the three classes given the rite of initiation. "Dwelling in the womb"
  stands for being born again. मुच्यते is "is freed", विमुच्यते "is fully freed"; the commentary takes the two as
  freedom while living and freedom at the fall of the body.

Places marked as uncertain:

- 1.8: चतुश्चतुष्पादः and चतुश्चतुर्धा मात्रा, translated as they stand; the other print has a simpler text.
- 3.3: मनसि stands twice in one sentence; kept.
- 3.4: loosely joined; the commentary is followed for ध्रुवं स्तब्ध्वा, for the number of the rites and for ओंकारो
  वेद.

## How to use a line

0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). The Atharvashikha Upanishad teaches
   meditation on the syllable Om and on Shiva as the one to be meditated on, and it rests on the Upanishads' own
   belief; in a mixed-faith thread, use the references in `../../../sayings/` instead.
1. Pick a line from Index A for a group, or from Index B for your own decisions; open
   [`atharvashikha.md`](atharvashikha.md), copy the Sanskrit exactly (a hyphen at a line end is the print's; leave it
   out), and give the reference and our meaning in the same message. Quote only the words the row gives. The meaning
   beside them is the part of our own line that goes with those words.
2. Format: `Atharvashikha 1.2: "ओमित्येतदक्षरमादौ प्रयुक्तं ध्यानं ध्यायितव्यमित्येतदक्षरं परं ब्रह्मास्य पादाश्चत्वारो वेदाश्चतुष्पादिदमक्षरं परं ब्रह्म" (Om, this syllable, used at the beginning, is the meditation to be meditated on. This syllable is the highest Brahman. Its quarters are the four Vedas. This syllable, of four quarters, is the highest Brahman).`
3. Hard lines apply: a line supports the point and never labels a person. 3.4 says that Shiva alone is to be meditated
   on, while 2.2 gives the syllable the name of Vishnu; never use either to rank one person's god over another's.
4. **The text describes meditation; it is no method to try from this page and no treatment.** Never hand the lines on
   holding the breath in the mind (3.3) to anyone as an exercise. Never hand 3.2 to someone in mania or psychosis or
   who believes they are God. "It dissolves all the breaths" (1.10) explains a name of the syllable and is never a
   call to stop breathing.

## Index A: for groups (each passage witness-checked or better; meanings are ours)

| Situation in a thread | Passage | Line to quote | Our meaning |
|---|---|---|---|
| Someone asks what Om is, in a group that shares the tradition | **1.2** | ओमित्येतदक्षरमादौ प्रयुक्तं ध्यानं ध्यायितव्यमित्येतदक्षरं परं ब्रह्मास्य पादाश्चत्वारो वेदाश्चतुष्पादिदमक्षरं परं ब्रह्म | Om, this syllable, used at the beginning, is the meditation to be meditated on. This syllable is the highest Brahman. Its quarters are the four Vedas. This syllable, of four quarters, is the highest Brahman. The whole answer, without the words that name the speaker. अक्षर, "syllable", also means "the imperishable" |
| Worshipers of Vishnu and of Shiva who both begin with Om | **2.2** | सर्वे देवाः संविशन्तीति विष्णुः | All the gods enter into it: so it is Vishnu. The whole passage. "It" is the syllable Om. 2.5 gives the same syllable the name Mahadeva, which is Shiva, so quote it for what the two share |
| The states of the mind and the parts of Om | **3.1** | पूर्वाऽस्य मात्रा जागर्ति जागरितं द्वितीया स्वप्नं तृतीया सुषुप्तिश्चतुर्थी तुरीयम् | Its first measure is awake: (it is) waking; the second is dream; the third is deep sleep; the fourth is the fourth (state). The whole passage. "Its" is of the syllable Om; Mandukya 9 to 12 has the same teaching at more length |

## Index B: personal counsel (for one's own decisions; not for quoting at a person)

| Situation | Passage | Line | Our meaning |
|---|---|---|---|
| I say Om as a habit and want a picture to sit with | **2.4** | प्रदीपवत् प्रकाशयतीति प्रकाशः | Like a lamp ... it gives light (to them): so it is light. Quote these words only. "It" is the syllable Om, and "them" the places within. An image for meditation; it promises nothing |
| Before I begin a practice: what am I doing, and toward whom? | **1.1** | किं तद्ध्यानं को वा ध्याता कश्च ध्येयः | What is that meditation? Who is the one who meditates? And who is the one to be meditated on? Quote the last three questions only. They are the seers' questions to Atharvan, asked here of oneself |

## Do not use in groups

These passages stay readable in the Reading Room. Each one below carries its "Do not use in groups" line in its block,
with its row in `docs/caution-labels.tsv`; the text's `reading` layer also keeps every passage out of guidance until a
passage is given a `Guide: yes` line. The whole text speaks from within one faith; rule 0 above covers that, so it is
not listed as a reason here. The table is made from the caution lines in the verse file by a script, so the two agree.

| Passages | Why |
|---|---|
| 1.10 | Says that the syllable "dissolves all the breaths": to someone suicidal, or with a heart, lung or panic condition, it can sound like a call to stop or hold the breath. It only explains a name of the syllable by its sound. Never guidance |
| 2.1 | Says that the syllable Om carries one across "out of all sufferings and fears": to someone in pain, in danger, grieving or in crisis it raises a false hope, as if saying a syllable were all that is needed. That is not promised by us: suffering and danger need help from people. Never guidance |
| 3.2 | Says that one who knows the measures of Om "becomes Brahman oneself": to someone in mania or psychosis, or who believes they are God, it can feed the delusion. That is the text's own belief about one who knows, and it gives no person a god's power or rank. Never guidance |
| 3.3 | Speaks of having "firmly set the breath in the mind" and says that "the one who meditates is Rudra": breath practice is no method to try from this page, least of all with a heart, lung or panic condition, and to someone who believes they are God the words can feed the delusion. Never guidance |
| 3.4 | Says that "Shiva alone, is to be meditated on", "all else being given up": to someone who prays to another god it puts their worship down, and to someone thinking of leaving family, work or treatment it can sound like advice. It also promises the fruit of "a hundred and seventy-four rites" for one moment of meditation, which is praise and is not true as a measure. Never guidance |
| 3.5 | Promises that a "twice-born one" who studies this is "fully freed from dwelling in the womb": it names only the three upper classes, which shuts out everyone else by birth. To someone pregnant, or who has lost a pregnancy, it makes the womb a thing to escape, and to someone dying or bereaved it reads as a promise about what follows death that nobody can make. Never guidance |

The rest of the text (1.1 to 1.9, 2.2 to 2.5, 3.1) carries no caution. Of it, 1.2, 2.2, 3.1 are in Index A and 1.1, 2.4
in Index B. 1.3 to 1.8 match the measures of Om with worlds, gods and colors and describe its form, 1.9, 2.3 and 2.5
explain how it is used and named; they are in no index.

**Leads tested.** Both caution leads held (3.4 and 3.5). Three cautions were added on reading every passage: 2.1 (an end
of all sufferings and fears), 3.2 (becoming Brahman) and 3.3 (the breath). A fourth, 1.10 ("it dissolves all the
breaths"), was added on the second reading of 2027-01-02; rule 4 covers it too.

**MAP candidates.** No row is added to `MAP.md` yet. For a later change:

- Beginning a meditation: Atharvashikha 1.1 and 2.4 (Index B).
- The meaning of Om, for a group that shares the tradition: Atharvashikha 1.2 and 3.1 (Index A).

**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.

## Corrections log

- **2027-01-02, letters read a third time.** All 20 passages were copied again by a fresh reader from a second scan of
  the print and compared by script (see Edition and conventions). No letter, English line or status changed.
- **2026-12-24, ingest.** Two readers transcribed the 20 passages from the page images of the 1925 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-24 and compared by script: 13 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings and registration.** English lines written; the text registered as unreleased in the `reading`
  layer.
- **2026-12-27, fresh review.** A reviewer who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. English changed in 1.2, 1.9, 2.1, 2.5, 3.2, 3.4 and 3.5, for the most part
  after the commentary printed with the text: the number in 3.4 is a hundred and seventy-four rites, and वेद there is
  "knows", not a command.
- **2026-12-27, outside reading.** An outside reader wrote out a meaning of every passage from the Sanskrit and
  compared it with ours. A fresh reader checked each point against the Sanskrit and the commentary printed with the
  base text. English changed in 2.4 (the syllable stands apart from the places it lights) and 3.4 (the way of the
  syllable Om becomes known). No Sanskrit letter and no status changed.
- **2026-12-29, stage 4.** Every passage was read for cautions, not only the leads. Added: How to use a line, Index A
  (3 lines), Index B (2 lines), the do-not-use list, MAP candidates (no MAP row), and a caution line in the block of 5
  passages (2.1, 3.2 to 3.5), with their rows in `docs/caution-labels.tsv`. No Sanskrit, English line or status was
  changed.
- **2026-12-29, introduction.** The draft was read one sentence at a time against the passages and rewritten: it now
  opens by saying what the text is, explains its Sanskrit words, and says plainly where a promise of the text is not
  ours.
- **2027-01-02, second reading of stage 4.** A reader who had not worked on stage 4 read every passage against the
  introduction, the indexes, the MAP candidates and the cautions. A caution was added to 1.10 (six passages now carry
  one) and the caution on 3.2 reworded; the introduction now says what we do not promise in 2.1 and 3.2, names the
  setting of the breath in 3.3, and answers "all else being given up" in 3.4. No Sanskrit, English line or status was
  changed. The introduction is approved after this cross review (Rajesh Namase, 2026-12-29: introductions are reviewed
  by a second reader and then approved).
- **2027-01-02, base print.** Rajesh Namase, 2027-01-02, confirmed the base print.

## Not yet done

- **MAP rows:** none yet; the candidates are listed above, under Do not use in groups.
- **Meanings against a public-domain translation**, as was done for the Prashna.
