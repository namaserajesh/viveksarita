# Applying a review

A fresh reviewer has read your text. Findings: the file named in your task. Apply EVERY finding, MUST and SHOULD, with the reviewer's exact wording, unless it is wrong by the Sanskrit on the page or my message says otherwise; then say so in the answers file with the reason. Never weaken a caution to shorten it.

Edit only the SOURCE files in `/tmp/claude-0/s/733039221461/scratchpad/new/<slug>-upanishad/` (the README in the worktree is generated from them; never edit it):
- `<slug>.md`: English lines, Check lines. The Sanskrit: no change, unless a finding shows a wrong letter on the page; then tell me and do not change it.
- `notes.md`: the README's Meanings section (terms, shared words, single lines, uncertain places), "What only one print has", and the caution leads.
- `stage4.md`: introduction, rules, indexes, do-not-use table, leads, MAP and Guide paragraphs.
- `cautions.tsv`: `passage<TAB>reason`, the single source of the caution lines AND of the rows in docs/caution-labels.tsv.
- `front.json` (make it if missing), for the sections the script writes: `{"foot": false}` when the base print has no footnotes of variants in this text; `"numbering"`: the whole paragraph after the citation form, if the standard one is false; `"conv"`: list of extra bullets for Edition and conventions; `"name"`, `"todo"`; and `"repl"`: list of [old, new] exact pieces of a sentence the script writes (write old as it stands in the README, with line breaks as spaces; it must occur in one paragraph only and once).
The script already does these by itself: "none is proposed" for MAP rows; "the one passage" for a text of one passage. Placeholders like @REVIEW@ are mine.

When a quoted English phrase changes, change it wherever it is quoted (introduction, cautions, table, indexes, notes). Counts that change must be right everywhere. Introduction at most 450 words.

Then run, in `.../new/`: `python3 check3.py <slug>` and `python3 check4.py <slug>` (0 problems), and a trial build in the worktree named in your task: `cd <worktree> && git checkout -q . && git clean -fdq scriptures && python3 /tmp/claude-0/s/733039221461/scratchpad/new/reg.py <slugs in the order given>`; it prints any `repl` piece that was not used exactly once. Look at the built README once, top to bottom.

Write `/tmp/claude-0/s/733039221461/scratchpad/new/rev/answers-<name>.md`: one line per finding number, applied or not and why. Short final reply: how many applied, which not and why, and anything I must decide.
