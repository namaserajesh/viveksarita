# Brief: stage 4 of a new Upanishad text (introduction, how to use, indexes, cautions)

You work only in `/tmp/claude-0/s/733039221461/scratchpad/new/`. Your text(s) are named in your task, folder `<slug>-upanishad/`. Read, in this order: the whole of `<slug>.md` (Sanskrit and our English), `notes.md` (terms, notes, caution leads), and as the model of everything asked here `/home/user/viveksarita/scriptures/upanishads/kalisantarana-upanishad/README.md` (and its `kalisantarana.md` for a caution line). For a longer text also look at `amritabindu-upanishad`, `jabali-upanishad` and `mahavakya`-like neighbors there. Do not write in the repo `/home/user/viveksarita`. No web, no git, no other agent. You did not write the English and you never change it, nor any Sanskrit letter or status; if a line seems wrong, tell me.

Write two files in the text's folder.

## A. `stage4.md`, with exactly these headings in this order
`## Introduction (DRAFT, not yet approved)`: one quoted block (`> ` at the head of every line), about 150 to 330 words for a short text, up to 450 for a long one.
- What the text is, who speaks to whom, then what it teaches in its own order. EVERY sentence stands on a passage and names it in parentheses: `(3)`, `(4, 5)`. Nothing from memory about the text, its age or its school.
- Explain every Sanskrit word and every idea a newcomer does not know at its first use, in a few plain words.
- Name the hard things openly, not in soft words: caste rules, leaving a wife, children or parents, contempt for the body, cruelty, secrecy, dying on purpose.
- Every promise is told as what the text says, and answered at once: "That is not true." for cures, purity, long life, wealth, knowledge, powers, and for wrongs or sins undone; "We do not promise this." for freedom and for what comes after death.
- Breath and gaze: where the text teaches breath control, holding the breath, fixing the gaze, pressing or "cutting" parts of the body or long practice, the introduction says plainly that it is not safe to try from a book: holding the breath or staring can harm, and a person learns such things, if at all, from a qualified teacher, and with a doctor's word where there is illness, pregnancy or a past of fits, fainting or psychosis.
- Giving up food, entering water or fire, the "great journey", letting the body fall: the introduction says plainly that we do not repeat this as advice, and that anyone who thinks of ending their life should talk at once to someone they trust or to a crisis line in their country.
`## How to use a line`: numbered from 0 as in the model. 0 is always the audience rule: `0. **Only where the audience shares the tradition** (Rajesh Namase, 2026-11-09). ...; in a mixed-faith thread, use the references in `../../../sayings/` instead.` Then how to pick and copy, the format with one real example in quotes, the hard lines (a line supports the point and never labels a person; which words to leave out), and for the breath and gaze texts a rule that no one is ever told to try a practice from these lines.
`## Index A: for groups (each passage witness-checked or better; meanings are ours)`: table `| Situation in a thread | Passage | Line to quote | Our meaning |`. Only lines that help and harm no one; few and good (0 is allowed, then write one sentence saying why none). The quoted Sanskrit must stand letter for letter in the passage (leave out a line-end hyphen and join), the meaning must be the matching words of our own line. Never a line that teaches a practice of breath, gaze or body, a promise, a caste rule or a giving up of home, food or life.
`## Index B: personal counsel (for one's own decisions; not for quoting at a person)`: table `| Situation | Passage | Line | Our meaning |`, same care.
`## Do not use in groups`: the opening paragraph of the model, then table `| Passages | Why |`, then one sentence naming the passages without a caution (or that every passage has one).
Then the paragraphs `**Leads tested.**`, `**MAP candidates.**` (begin: No row is added to `MAP.md` yet.) and `**Guide lines.** None is added or proposed; choosing them is for Rajesh Namase.`

## B. `cautions.tsv`: one row per passage that needs a caution: `passage<TAB>text`
The text is what goes on the line `**Do not use in groups:** ...` of the verse file: start with `never guidance` (or `private counsel only, and only the words "..."` when it is in Index B), then a period, then to whom never to quote it and why, in plain words of our own, naming what the line says. Passages that share one reason still get a row each. Read EVERY passage for harm, not only the leads: who could be hurt by it, sick, grieving, in debt, in an abusive home, a caste low in the old order, a woman, a parent left behind, someone who hears voices, someone who thinks of dying. EVERY passage that teaches or praises breath control, holding the breath, fixing the gaze, pressing the body or a cutting of inner channels needs a caution that says it is not safe to try from a book. Every caste rule, every leaving of a family, every fast to death or walking away from life, every promise of sins undone or powers needs one.

## C. `labels.tsv`: one row per row of cautions.tsv: `passage<TAB>label; label`
The reader sees only these labels, never the reason. Choose from `LABELS` in `/home/user/viveksarita/tools/sitegen/caution.py` (the exact words), by what the reason says:
- `Not for a time when you think of dying or of hurting yourself`: when your reason names a person who thinks of ending their life, of dying, or of hurting themselves.
- `A breath or body practice: not safe to try from a book`: when the passage itself teaches holding or steering the breath, a posture, a gaze, or pressing the body. Not for a passage that only praises a state or a sound.
- the older labels (caste, women, insult, another faith, suicide ...) where they are true of the passage.
- `A hard verse` only where none of the others fits. A row can have more than one. These two new labels take the place of `A hard verse`.
Word the reason so that a label about dying is never missing where the passage could hurt such a reader.
Where a caution speaks to a person who thinks of dying or hurting themselves, it never says how a practice can kill or harm fatally (say "a person can faint and be hurt", no place and no means).
The introduction does not promise safety either, and its crisis sentence is plain: talk at once to someone they trust or to a crisis line in their country.

## Writing rules
Plain US English, short sentences, lines at most 118 characters. No em or en dash, no `--`, no exclamation mark (except inside Sanskrit or our own quoted English: there are none), plain English letters only. People are "a person", "they". Do not preach; say what the text says and what we say. No claim that the text cures or that we give medical advice. Do not write "the library's" promises; write "we".

Write as you go. At the end run `python3 /tmp/claude-0/s/733039221461/scratchpad/new/check4.py <slug>` and put right what it reports. Reply in a few lines: how many passages have a caution, how many index rows, and any English line you think is wrong, with the reason. Nothing else.

## Added after the review of Dhyanabindu
- Where a caution names a person who thinks of dying or of hurting themselves, it does not say in the same caution what a held breath, a lock or pressure does to the body (no "makes a person faint and be hurt"). Say "not safe to try from a book, least of all with an illness of the heart, lungs or eyes, with high blood pressure, in pregnancy, or after fits, fainting or psychosis", and end with "Never quote it to someone who thinks of dying or of hurting themselves."
- Every passage that teaches holding the breath names that reader and has both labels (dying, practice). The food, salt, sleep and sex rules of a practice have the practice label too. A passage that only names a wheel, a channel or a mood has no practice label.
- Name no act on the body that the text does not name ("cut", "stretch"): say "no one is to use force on the tongue".
- The introduction names the food and sex rules if the text has them; says "it says" before every claim of the text; describes locks as "locks that tighten parts of the body"; and gives no cite so wide that it helps nobody.

## Added after the review of Brahmavidya
- A caution never explains why a line could make death sound good ("can sound like a gain", "like rest", "like peace", "a way out"). Say who it is not for and what is true: "Peace can be found alive, with help", "pain can be eased, and help is there", "it is no reason to die". What only the commentary says about leaving the body is not told at all, in cautions, notes or table.
- On lines about a teacher's power say: no one owes a teacher body, goods, money, sex or silence; a person may ask, refuse, leave and tell; help from outside is right (a friend, a doctor, a helpline, the police). Never soften what the text claims for the teacher, and say that a teacher is a human being.
- The introduction does not present our own reading as the text's ("we read it as ...").
