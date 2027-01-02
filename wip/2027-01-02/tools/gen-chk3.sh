# the same eight checks as chk2.sh, the independent ones at the same time; $1 = label
T=$(mktemp -d /tmp/claude-0/s/733039221461/scratchpad/gen/t.XXXX)
(python3 -I -B tools/check_index.py 2>&1 | grep 'problem(s)$'|tail -1 >$T/1) &
(python3 -I -B tools/check_meter.py 2>&1 | grep 'flagged$'|tail -1 >$T/2; python3 -I -B tools/build_layout.py --check 2>&1 | tail -1 >$T/4) &
(python3 -I -B tools/build_graph.py --check 2>&1 | tail -1 >$T/3) &
(python3 -I -B tools/build_site.py 2>&1 | tail -1 >$T/5; python3 -I -B tools/check_site.py --strict 2>&1 | tail -1 >$T/6; node tools/check_ask.mjs | grep 'problem(s)'|tail -1 >$T/7; node --test service/test/*.test.mjs | grep -E '^# (pass|fail)'|tr '\n' ' ' >$T/8) &
wait
i=1; for n in "check_index:  " "check_meter:  " "build_graph:  " "build_layout: " "build_site:   " "check_site:   " "check_ask:    " "node --test:  "; do echo "$n $(cat $T/$i)"; i=$((i+1)); done
rm -r $T
