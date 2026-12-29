# Kalisantarana Upanishad: the whole text

The *Kalisantarana Upanishad*: 3 numbered passages, prose with the sixteen names and one verse in 2, in one file,
[`kalisantarana.md`](kalisantarana.md).

**Build status.** Stages 1 and 2 (ingest and check) done 2026-12-29 from page images read on 2026-12-27, on the
instruction to add every Upanishad to the reading section (Rajesh Namase, 2026-12-22, GitHub issue #114). The base is
the 1923 Adyar print; that choice is ours, made for this text (see Edition and conventions), and is not yet confirmed.
Stage 3 (meanings) done 2026-12-27: every passage has our one-line English (see Meanings below). Stage 4 (indexes, MAP
rows, caution lines) is not done. Stage 5 (a fresh-context review) done 2026-12-29. The introduction below is a draft.
The text is registered in `docs/texts.json` with `released: false`.

**Name.** Both prints head the text कलिसंतरणोपनिषत्, "the crossing over of the Kali age", and that is the registry's
Devanagari title, which the English title follows. The base print spells it कलिसन्तरण in its table of contents and its
commentary. The 1925 Nirnaya Sagar print adds ॥ १०७ ॥, its number in that book, and closes the text इति
श्रीकलिसंतरणोपनिषत्समाप्ता. The base print has no closing line that names the text; its commentary counts it as the
103rd of the 108.

**Layer.** Registered in the `reading` layer, so no passage is offered as guidance until a passage is chosen for the
Guide with a `Guide: yes` line.

## Introduction (DRAFT, not yet approved)

> At the end of the Dvapara age Narada asks Brahma how to cross over the Kali age, and is told that uttering the name
> of Narayana is enough (1). Asked which name, Brahma gives the sixteen names of Hari, Rama and Krishna, which destroy
> the stains of the age and the covering of the living being, so that Brahman shines like the sun when the clouds are
> gone (2). Asked for the rule, he says that there is none: a Brahmin may recite it always, clean or unclean. The text
> then names four gains, the sins crossed over by thirty-five million repetitions, and freedom at once (3).

## Numbering

By passage number (`Kalisantarana 2`). The base print (Adyar, 1923) numbers its three passages 1 to 3. The 1925
Nirnaya Sagar print has the number 1 twice, inside our 2, after the sixteen names and after the verse that follows
them, and no other number.

## Edition and conventions

- **Base:** the text as printed in the 1923 Adyar print (below), the Upanishad's text set in larger type above the
  commentary, printed pp. 16, 18 and 19. It is chosen as the base because it numbers its three passages, has the
  commentary, and in 3 has one sentence that the 1925 Nirnaya Sagar print lacks. Apart from that, and from the words
  हरिः ॐ that open the 1925 print, the two differ only in the word इति, in 1 and in 2.
- **The scan.** Read from archive.org `wg1248`, leaves n41, n43 and n44 (leaf = printed page plus 25). Both readers
  opened the title page first.
- **Two reads.** Every passage was read from the page images twice, independently (2026-12-27), by two readers working
  separately, neither opening the other's transcription, the repository or an e-text. Compared by script, the two
  reads match on every letter of all 3 passages.
- **No mark is supplied and no letter corrected.** The stored text is the base print's throughout.
- **Spelling, sandhi and word division follow the print.** Differences of that kind in the witness are not listed; a
  Check line names every reading that differs in words.
- **Line breaks** follow the print. A hyphen at a line end is the print's.
- **Marks:** each passage ends ॥ N ॥ in Devanagari digits, as the library writes them; the print's dandas inside a
  passage are kept.
- **Not stored:** the peace chant, given by its first words only (सह नाववतु), the editor's topic headings above the
  passages (the first is भगवन्नामस्मरणमात्रेण कलिसंतरणम्), his footnotes of variant readings, and Upanishad
  Brahmayogin's commentary with its closing line (इति श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे and so on); and, from
  the 1925 Nirnaya Sagar print, the verse between its heading and its chant (यद्दिव्यनाम स्मरतां and so on), the chant
  before and after the text (ॐ सह नाववत्विति शान्तिः), the words हरिः ॐ before the text, हरिः ॐ तत्सत् at the end and
  its closing line (इति श्रीकलिसंतरणोपनिषत्समाप्ता).
- **Order of the names:** both prints begin with the line हरे राम, and the line हरे कृष्ण comes second. The order with
  हरे कृष्ण first is in neither print.
- **What only one print has:** the sentence वृषलीगमनात् पूतो भवति in 3 is only in the base print; the 1925 print has
  इति before षोडशकलाऽऽवृतस्य in 2.
- **One word in two forms, kept as printed:** षोडशकं in 2 and षोडशीकस्य in 3, both for the set of sixteen names.

## Sources and rights

| Part | Source | Rights and use |
|---|---|---|
| Base text | *The Vaishnava-Upanishads* with the commentary of Sri Upanishad-Brahma-Yogin, ed. A. Mahadeva Sastri, Adyar Library, Madras, 1923 (edition `adyar-vaishnava-upanishads-1923`), this text on printed pp. 16, 18 and 19, read from the page images of archive.org `wg1248` (leaves n41, n43 and n44) | Public domain (published 1923); the Sanskrit is copied from the page images, never from OCR or an e-text |
| Witness | *Ishadyashtottarashatopanishadah* (the 108 Upanishads in one volume), ed. Vasudev Laxman Shastri Panshikar, third edition, Nirnaya Sagar Press, Bombay, 1925, archive.org `Ishadi108Upanishads1925INirnaySagarPress`, this text on printed p. 546 (leaf n558; leaf = printed page plus 12), page images read twice independently on 2026-12-27 | Public domain by the library's pre-1930 rule; compared, its readings recorded and never adopted |

No e-text was used for the text, and none was opened by the readers.

## Verification

| Status | Count |
|---|---|
| print-checked | 0 (both reads match letter for letter, and the witness does not differ in words) |
| witness-checked | 3 (the witness differs in words, with the base kept and the reading on the Check line) |
| single-source | 0 |
| doubtful | 0 |

A difference of spelling, sandhi, avagraha, word division, danda or question mark in the witness does not lower a
status; a different letter in a word does, a likely misprint in either print included (the stricter reading of the
rule, as in the Prashna), and so does a compound in one print against separate inflected words in the other. Both
readers of the witness transcribed it separately. Their two transcriptions agree on every letter of this text but for
ब and व, which that print does not keep apart in every place. The page or pages named for the witness are those of its
own passage that holds the words, so two neighboring passages here can name the same page turn.

**Passages where the witness differs in words, the base kept:** 1, 2, 3. Each reading is on that passage's Check line.

## Meanings

Each passage carries one line of our own plain English (`EN (ours)`), written fresh from the Sanskrit on 2026-12-27.
No translation was opened while writing, and the lines have not yet been compared with a public-domain translation;
that comparison is listed under Not yet done.

Terms fixed for this text: निर्धूतकलि is "one who has shaken off the Kali age"; कल्मष is "stain"; षोडशक, षोडशीक is
"set of sixteen"; आवरण is "covering"; कला is "part"; सलोकता, समीपता, सरूपता is "sharing (the Lord's) world, nearness,
sharing (his) form"; वीरहत्या is "the killing of a hero"; शुचिता is "cleanness". The library's shared choices hold for
ब्रह्म "Brahman", पुरुष "person". Words in parentheses are supplied.

**Words shared with other stored texts.** The four gains of 3 are those of Muktika 1.1.17 to 1.1.25, in other forms of
the words. The sin of killing a hero is named with the same verb, तरति, in Brihajjabala 8.4.

Notes on single lines:

- **1:** "(and asked)" is supplied; the commentary says that Brahma was so asked by Narada. गां is "the earth". गोप्यं
  is "to be kept hidden": the commentary says from one without devotion. कलिसंसार is the round of birth and death as
  it is in the Kali age; the commentary counts the great sins, and reaching for another's goods or wife, among its
  marks. आदिपुरुष is "the first person".
- **2:** Hiranyagarbha is Brahma. The sixteen names are left as they are chanted: हरे, राम and कृष्ण are calls, to
  Hari, Rama and Krishna (the commentary takes हरे as the call to Hari). The sixteen parts are, in the commentary,
  those that run from breath to name; the list is in Prashna 6.4. आवरणविनाशनम् is a noun, "the destroying of the
  covering"; the commentary takes the set of sixteen names as its subject, and so does the line.
- **3:** सार्धत्रिकोटीः is three and a half crores, thirty-five million. The commentary gives this count to those who
  are not qualified; one who is remembers the name always, or once, with its meaning in mind. The four gains are
  worded as in Muktika 1.1.17 to 1.1.25, with "(the Lord's)" and "(his)" supplied; the commentary calls them the
  fourfold liberation. षोडशीकस्य is the set of sixteen names of passage 2, there षोडशकं; the footnote gives षोडशि and
  षोडश from manuscripts. वृषली is "a low-caste woman", as in Brihadaranyaka 6.4.13. The commentary limits these
  sixteen names to the twice-born, because they stand in the Veda, and says that women and Shudras may use the names
  given outside it; it also cites a verse that people of all classes should remember the name always. The text itself
  says ब्राह्मणः and nothing on this.

Places marked as uncertain:

- 3: वृषलीगमन. वृषली can also mean other women whom a man was forbidden to approach; the library's word "low-caste
  woman" was kept.
- 3: सर्वधर्मपरित्याग is "giving up all duties"; धर्म is not kept as a name here because the sin meant is leaving
  one's duties undone.

## Corrections log

- **2026-12-27, ingest.** Two readers transcribed the 3 passages from the page images of the 1923 Adyar print, each
  without seeing the other's work. The script comparison found no difference in any passage.
- **2026-12-27, witness.** The 1925 Nirnaya Sagar print was read twice independently from its page images on
  2026-12-27 and compared by script: 3 passages differ in words (listed under Verification) and the rest only in
  spelling, sandhi, word division and dandas.
- **2026-12-27, meanings.** English lines written.
- **2026-12-29, registration.** The files were built and read through once, and the text registered as unreleased in
  the `reading` layer.
- **2026-12-29, fresh review.** Reviewers who had not worked on the text read every passage, the statuses and the
  commentary printed with the base text. No line of English changed. The introduction now says that the free rule of 3
  is given for a Brahmin, the note on 3 says for whom the commentary gives the count, and the caution lead was
  widened.

## Not yet done

- **Stage 4:** Index A, Index B, the do-not-use list, MAP rows and caution lines. Caution leads from the translator
  and the fresh review, for whoever writes that list:
  - **1:** Never quote to someone struggling with addiction, abuse or illness as if saying a name were all that is
    needed.
  - **2:** Never quote to a follower of another path, or to someone whose own practice differs, to say that this is
    the only or the highest way.
  - **3:** Never quote to a woman, to anyone called low-caste, or to anyone told that a chant is closed to them: the
    passage speaks of a Brahmin and counts union with a low-caste woman as a sin. Never quote to someone weighed down
    by guilt, or to someone they have wronged, as a promise that repeating a chant wipes the deed out: killing and
    theft are named here. Never quote to someone who has left a family, a debt or a duty, or to those they left, as a
    promise that a chant settles it.
- **Meanings against a public-domain translation**, as was done for the Prashna.
- **Confirm the base print** (Rajesh Namase to decide): the choice of the 1923 Adyar print as the base for this text
  is ours.
