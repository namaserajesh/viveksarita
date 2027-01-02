# Three helpers, one text

Each helper does its chapters only and writes ONLY these files of its own (never `tejobindu.md`, `notes.md`, or another helper's files):
- `part<K>.tsv`: one line per passage, with tabs: `3.12<TAB>printed p. 228<TAB>agrees in words.<TAB>the English line`. The second field is what BRIEF3 calls @WPAGE@, the third @WIT@, the fourth @EN@ (the line alone, without "EN (ours):").
- `notes<K>.md`: the six points of BRIEF3 section 3 for its chapters.
The script `python3 check_tejo.py <K>` (in this folder) checks the share: every passage there once, quoted words in `witness.tsv` or our text, no dash, no exclamation mark, plain letters. Run it at the end and put right what it reports.

Shares: K=1: chapters 1, 2 and 3 (168 passages). K=2: chapters 4 and 5 (186). K=3: chapter 6 (111).
