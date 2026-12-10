#!/usr/bin/env bash
# One chapter, end to end: align, cut, check every clip, repair flagged starts, cut and check those again.
# Usage: tools/recitation/chapter.sh <NN> <work-dir> [--start-sec S --end-sec E]
#   <work-dir> holds chNN.ogg, chNN.pauses and tx3/chNN.json (transcribe.py output); clips go to clips/chNN/.
#   For chapter 16 the recording is the full run (full-s.*) and the chapter's stretch is given with --start-sec/--end-sec.
# Leaves chNN.tsv (final spans) and chNN.verify (final check, one line per verse) in <work-dir>.
set -euo pipefail
n=${1:?chapter number, two digits}; D=${2:?work dir}; shift 2
here=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$here/../.." && pwd)
md="$repo/scriptures/gita/bhagavad-gita/chapter-$n.md"
src=ch$n; split=(); [ "$#" -gt 0 ] && { src=full-s; split=(--split); }   # the full run is recited fast: no group repeat
python3 -I "$here/align.py" "$md" "$D/tx3/$src.json" --silences "$D/$src.pauses" "${split[@]}" "$@" > "$D/ch$n.tsv"
python3 -I "$here/cut.py" "$D/ch$n.tsv" "$D/$src.ogg" "$D/clips/ch$n" >/dev/null
python3 -I "$here/verify.py" "$md" "$D/clips/ch$n" > "$D/ch$n.verify"
if grep -qv 'ok$' "$D/ch$n.verify"; then
  python3 -I "$here/repair.py" "$md" "$D/ch$n.tsv" "$D/ch$n.verify" "$D/$src.ogg" --silences "$D/$src.pauses" \
    > "$D/ch$n.fixed.tsv" 2> "$D/ch$n.repair.log"
  awk -F'\t' '$5 == "repaired"' "$D/ch$n.fixed.tsv" > "$D/ch$n.redo.tsv"
  # a repaired start also moves the previous verse's end: cut both
  python3 -I - "$D/ch$n.fixed.tsv" "$D/ch$n.redo.tsv" <<'EOF'
import sys
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8') if l.strip()]
idx = {r[0]: k for k, r in enumerate(rows)}
want = set()
for line in open(sys.argv[2], encoding='utf-8'):
    k = idx[line.split('\t')[0]]
    want.update({k, k - 1} if k else {k})
open(sys.argv[2], 'w', encoding='utf-8').write(''.join('\t'.join(rows[k]) + '\n' for k in sorted(want)))
EOF
  if [ -s "$D/ch$n.redo.tsv" ]; then
    python3 -I "$here/cut.py" "$D/ch$n.redo.tsv" "$D/$src.ogg" "$D/clips/ch$n" >/dev/null
    refs=(); while IFS=$'\t' read -r ref _; do refs+=("$ref"); done < "$D/ch$n.redo.tsv"
    python3 -I "$here/verify.py" "$md" "$D/clips/ch$n" "${refs[@]}" > "$D/ch$n.reverify"
    python3 -I - "$D/ch$n.verify" "$D/ch$n.reverify" <<'EOF'
import sys
new = {l.split('\t')[0]: l for l in open(sys.argv[2], encoding='utf-8')}
out = [new.get(l.split('\t')[0], l) for l in open(sys.argv[1], encoding='utf-8')]
open(sys.argv[1], 'w', encoding='utf-8').write(''.join(out))
EOF
  fi
  cp "$D/ch$n.fixed.tsv" "$D/ch$n.tsv"
fi
echo "ch$n: $(grep -c 'ok$' "$D/ch$n.verify")/$(wc -l < "$D/ch$n.verify" | tr -d ' ') ok"
