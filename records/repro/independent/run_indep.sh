#!/bin/bash
# Runs the independent census re-implementation on all thirteen q and the full-quadratic validation.
set -u
cd "$(dirname "$0")"
gcc -O3 -march=native -o indep_cls indep_cls.c || exit 1
for spec in "5 1" "2 3" "3 2" "11 1" "17 1" "23 1" "29 1" "3 3" "2 5"; do
  set -- $spec; n="$1$2"
  echo "== q=$n =="
  ./indep_cls $1 $2 > indep_q${n}.log 2>&1
  echo "rc=$? $(grep -c INDEP_CLASS indep_q${n}.log) class lines"
done
for spec in "5 1" "2 3" "11 1"; do
  set -- $spec; n="$1$2"
  ./indep_cls $1 $2 fullquad > indep_fullquad_q${n}.log 2>&1
  echo "fullquad $n rc=$?"
done
echo ALLDONE
