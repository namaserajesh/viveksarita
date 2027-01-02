# Brief: witness lines and English (stages 2 and 3) of a new Upanishad text

You work only in `/tmp/claude-0/s/733039221461/scratchpad/new/`. Your text(s) are named in your task, folder `<slug>-upanishad/`. Do not touch the repo `/home/user/viveksarita` except to read the files named here. Use no web, no git, no e-text, no translation. Start no other agent.

In your folder:
- `<slug>.md`: the passages with their Sanskrit (settled from two blind readings of the page; never change a Sanskrit letter or a line break; if you think one is wrong, zoom in on the page and report it to me). Three things are left for you in every block: `@WPAGE@`, `@WIT@` and `@EN@`.
- `base.tsv`, `witness.tsv`: the readings as made (text, passage, leaf, letters, ` / ` at line ends), footnotes and headings included.
- `collation.txt`: where the witness's letters differ from the base. It still shows some differences that are only sandhi or spelling.

Page images are in `img/`: `b<leaf>.jpg` the Samnyasa volume (1929), `y<leaf>.jpg` the Yoga volume (1920), `w<leaf>.jpg` the 1925 Nirnaya Sagar print (printed page = leaf minus 12). `python3 -I zoom.py q_<slug>.png b36:200:900` cuts and enlarges (y and x on a page 1400 wide; also `b36:200:900:100:700`) into `out/`. Open the picture with Read. In the two Adyar volumes the large type is the Upanishad and the small type is the commentary of Upanishad Brahmayogin.

## 1. `@WPAGE@` and `@WIT@`
`@WPAGE@`: `printed p. 133` or `printed pp. 410 and 411`: the page(s) of the 1925 print that hold THIS passage; look at the page where a passage falls near a page turn.
`@WIT@`: one of
- `agrees in words.`
- `differs in words, reading भूर्लोक for भूलोक; विसृजामीति for विसृजानीति.` (first the witness's reading, then ours)
- also: `it lacks X after Y`, `it adds X before Y`, `it sets X after Y`.
Count as a difference in words: another letter in a word, a missing or added word, another ending, singular for plural, a visarga or anusvara lost or added where no sandhi explains it, a likely misprint in either print. Do not count: sandhi (joined or not, त्/द्/च्, म्/ं, ः/ो/र्/स्), ऽ, doubled consonants, ॐ/ओं, ळ/ल, spelling such as तटित्/तडित्, word division, dandas, numbers. Name whole words, as printed. Name every difference in words; if the passages are quite different, give each difference in order. Every word you quote must stand letter for letter in `witness.tsv` or in our text (a script checks this).

## 2. `@EN@`: our own English, one line per passage
Write it fresh from the Sanskrit, with the printed commentary open beside it (read it on the page images; it tells you how a hard word is construed, and you may name it in the notes, but never translate it into the line). Never use or remember a published translation.
- One line, plain US English, short sentences, close to the Sanskrit, complete: nothing left out, nothing added. Words you must supply go in parentheses. Say what the text says, hard or unwelcome things included; do not soften.
- No em or en dash, no `--`, no exclamation mark, plain English letters only (no diacritics): Brahman, Om, prana.
- People are "a person", "one", "they" where the Sanskrit does not say a man; keep a man where the text speaks of one. Use "that person" rather than "he" for यः/सः with no one named.
- The library's fixed words: ब्रह्म Brahman; आत्मन् self; पुरुष person; प्राण breath (the life breath); जीव living being; अविद्या ignorance; विद्या knowledge; माया maya; संसार round of birth and death; मोक्ष/मुक्ति liberation, मुक्त freed/liberated; ध्यान meditation; समाधि samadhi; संन्यास renunciation; परमहंस paramahamsa; दण्ड staff; शिखा hair tuft; यज्ञोपवीत sacred thread; कौपीन loincloth; कमण्डलु water pot; सच्चिदानन्द being, consciousness and bliss; सायुज्य union. Look at `grep -rn "<word>" /home/user/viveksarita/scriptures/upanishads/*/README.md` and at the Meanings parts of `kaivalya-upanishad`, `maitrayani-upanishad`, `jabali-upanishad`, `amritabindu-upanishad`, `annapurna-upanishad` for other words already fixed, and where a passage stands in another stored text too (search the Sanskrit in `/home/user/viveksarita/scriptures`), keep the same English unless the sense differs.
- Model of a finished block and of the notes: `/home/user/viveksarita/scriptures/upanishads/kalisantarana-upanishad/` (and `kaivalya-upanishad/`).

## 3. `notes.md` in the text's folder, in the same plain English, lines at most 118 characters
1. `Terms fixed for this text:` one paragraph, word is "English".
2. `**Words shared with other stored texts.**` which passages also stand elsewhere in the library (give the reference, e.g. Rigveda 1.22.20, Mundaka 3.1.5), only what you found by searching.
3. `Notes on single lines:` a list `- **3:** ...`: words supplied, how a hard word is construed and why, what the commentary says where it matters.
4. `Places marked as uncertain:` a list.
5. `Caution leads:` for every passage that could harm if quoted to the wrong person, who and why, in a short line. Read for: breath control, holding the breath, fixing the gaze, squeezing or piercing the body, numbers of months promised; giving up food, entering water or fire, the great journey, walking on till the body falls; leaving wife, children or parents; ranking people by caste or birth, words for low castes, contempt for the body or for women; promises (sins destroyed, powers, freedom) and what one might do because of them; killing said of a wrong; secrecy; hell. Leave nothing out.
6. `What only one print has:` anything worth telling.

Write as you go, so that a cut run loses nothing. At the end run `python3 check3.py <slug>` and put right what it reports. Then reply in a few lines: how many passages differ in words, doubts about a letter, doubts about the sense. Nothing else.
