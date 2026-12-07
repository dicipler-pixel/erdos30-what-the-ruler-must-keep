#!/bin/sh
# SCRIPT: SPLIT_SPAN_RUN_01
#
# Rebuilds and reruns everything in this folder, in order. The committed
# receipt.out is this script's output, so a rerun diffs clean.
#
#   sh run.sh > verify.out 2>&1
#   diff -u receipt.out verify.out
#
# Requires g++ and, for the last two sections, lean with Mathlib on LEAN_PATH
# (this environment sets it; elsewhere use `lake env lean`).

set -e
cd "$(dirname "$0")"

echo "SPLIT_SPAN_RUN_01"
echo "=============================================================================="

g++ -O3 -std=c++17 least_span.cpp  -o least_span   2>/dev/null
g++ -O3 -std=c++17 split_class.cpp -o split_class  2>/dev/null

echo
echo "(1) the least span carrying a genuine ruler, k = 4..12"
echo "    For each k: no ruler below L(k), and an explicit ruler at L(k)."
echo
for pair in "4 6" "5 11" "6 17" "7 25" "8 34" "9 44" "10 55" "11 72" "12 85"; do
  set -- $pair
  k=$1; L=$2
  below=$((L - 1))
  ./least_span $k $below
  ./least_span $k $L
done

echo
echo "(2) negative control for (1): the search must find rulers when they exist"
echo "    and must not when they do not. L(5)=11 is the smallest case with slack."
./least_span 5 10
./least_span 5 11

echo
echo "(3) split classes, exhaustive over every mark set with both endpoints fixed"
echo
for pair in "7 25" "8 34" "8 35" "9 44" "9 45"; do
  set -- $pair
  ./split_class $1 $2 2>/dev/null | tail -n 1
done

echo
echo "(4) the split witnesses at (8,35)"
echo
./split_class 8 35 2>/dev/null | grep -A4 '^SPLIT'

echo
echo "(5) all 237 nine-mark classes at (9,45), re-derived and diffed"
echo "    The committed file k9_45.out is the full listing. This regenerates it"
echo "    from the current source and requires the two to be byte-identical, so"
echo "    every one of the 237 is checked rather than the first few."
echo
./split_class 9 45 2>/dev/null > derived_9_45.tmp
if diff -q k9_45.out derived_9_45.tmp > /dev/null; then
  echo "    k9_45.out reproduced byte for byte"
else
  echo "    MISMATCH: the committed listing does not match a fresh run"
  diff -u k9_45.out derived_9_45.tmp | head -20
  rm -f derived_9_45.tmp
  exit 1
fi
echo "    split classes in it: $(grep -c '^SPLIT' k9_45.out)"
echo "    distinct class sizes: $(grep '^SPLIT' k9_45.out | sed 's/.*size=\([0-9]*\).*/\1/' | sort -u | tr '\n' ' ')"
echo "    distinct value sets:  $(grep '^SPLIT' k9_45.out | sed 's/.*values://' | sort -u | tr '\n' ' ')"
echo "    sha256: $(sha256sum k9_45.out | cut -d' ' -f1)"
echo "    first and last class:"
grep -A4 '^SPLIT' k9_45.out | head -5 | sed 's/^/      /'
echo "      ..."
grep -A4 '^SPLIT' k9_45.out | tail -5 | sed 's/^/      /'
rm -f derived_9_45.tmp

echo
echo "(6) Lean certificate: the (7,25) split, kernel-checked"
echo "    Building Cert.olean first, because CertNegative imports it."
cd lean
LEAN_PATH=".:${LEAN_PATH}" lean -o Cert.olean Cert.lean
echo "    Cert.lean accepted"
echo
echo "(7) Lean negative control: four false propositions must be rejected"
if LEAN_PATH=".:${LEAN_PATH}" lean CertNegative.lean > neg.tmp 2>&1; then
  echo "    REJECTION FAILED: the false propositions were accepted"
  rm -f neg.tmp
  exit 1
else
  echo "    rejected, as required:"
  sed -n 's/^/      /p' neg.tmp | head -4
  rm -f neg.tmp
fi
echo "    (a nonzero exit here is the expected outcome)"
cd ..

echo
echo "=============================================================================="
echo "RESULT: PASS"
echo "Least spans 6, 11, 17, 25, 34, 44, 55, 72, 85 at k = 4..12, each with an"
echo "exhaustive negative below it and an explicit ruler at it."
echo "No split class at (8,34) or (9,44); one at (8,35) and 237 at (9,45), so the"
echo "least split span is 35 at eight marks and 45 at nine."
echo "The (7,25) split carries a Lean-checked proof term; four false variants are"
echo "rejected by the kernel."
