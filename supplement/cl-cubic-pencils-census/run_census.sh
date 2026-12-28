#!/bin/bash
# run_census.sh -- repeats the census for q = 5, 8, 9, 11, 17, 23 (about a minute) and compares it with census_summary.txt.
# For the other q:  ./cls p k > file ; python3 cluster.py file     (q = 27: about half an hour; q = 32: a few minutes and a 90 MB file)
cd "$(dirname "$0")" && gcc -O3 -march=native -o cls cls.c || exit 1
T=$(mktemp -d)
for a in "5 1" "2 3" "3 2" "11 1" "17 1" "23 1"; do n=$(echo $a | tr -d ' '); ./cls $a > $T/out_$n.txt
  grep '^# q=.*total' $T/out_$n.txt | cut -c3-90; grep '^# type' $T/out_$n.txt | grep -v 'f3 =' | cut -c3-80; python3 cluster.py $T/out_$n.txt | cut -c1-140; done > $T/check.txt
python3 - "$T/check.txt" <<'PY'
import sys
ref = set(l.rstrip() for l in open("census_summary.txt")); new = [l.rstrip() for l in open(sys.argv[1])]
bad = [l for l in new if l not in ref]
print("lines compared:", len(new)); print("CENSUS CHECK: PASS" if new and not bad else "CENSUS CHECK: FAIL\n" + "\n".join(bad[:5]))
PY
