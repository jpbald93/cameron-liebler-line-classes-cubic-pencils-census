#!/bin/bash
# Full reproduction of the census outputs from a fresh unpack of cl-cubic-pencils-census.zip
# usage: bash run_full_census.sh <unpack_dir_containing_cl-cubic-pencils-census>
set -u
W=$1
cd "$W/cl-cubic-pencils-census" || exit 1
echo "host $(hostname) date $(date -u +%FT%TZ)"
sha256sum -c SHA256SUMS > sha_check.log 2>&1; echo "SHA256SUMS rc=$? ok=$(grep -c ': OK' sha_check.log)/$(wc -l < sha_check.log)"
gcc -O3 -march=native -o cls cls.c || exit 1
mkdir -p new
for spec in "5 1 12345" "2 3 12345" "3 2 12345" "11 1 12345" "17 1 12345" "23 1 12345" "3 3 12345" "29 1 12345" "2 5 123" "2 5 45" "41 1 12345" "47 1 12345" "53 1 12345" "59 1 12345"; do
  set -- $spec; p=$1; k=$2; ty=$3; n="${p}${k}"
  ( s=$(date +%s); ./cls $p $k $ty > new/out_${n}_${ty}.txt 2> new/err_${n}_${ty}.txt; rc=$?; e=$(date +%s); echo "$n $ty rc=$rc secs=$((e-s))" >> new/rc.txt ) &
done
wait
sort new/rc.txt
echo "== sha256 of regenerated outputs =="
sha256sum new/out_*.txt | sed 's# new/##'
echo "== compare with shipped =="
for pair in "5 1 12345 out_51.txt" "2 3 12345 out_23.txt" "3 2 12345 out_32.txt" "11 1 12345 out_111.txt" "17 1 12345 out_171.txt" "23 1 12345 out_231.txt" "3 3 12345 out_33.txt" "29 1 12345 out_291.txt" "2 5 123 out_25_types123.txt" "41 1 12345 out_411.txt" "47 1 12345 out_471.txt" "53 1 12345 out_531.txt" "59 1 12345 out_591.txt"; do
  set -- $pair; n="$1$2"; ty=$3; ref=$4
  if cmp -s new/out_${n}_${ty}.txt outputs/$ref; then echo "IDENTICAL $ref"; else echo "DIFFER $ref"; fi
done
echo DONE
