#!/bin/sh
# SCRIPT: SPLIT_SPAN_K13_02
#
# The thirteen-mark row of the least-span table, kept out of run.sh because it
# takes roughly twelve minutes against run.sh's five. Everything else is the same
# program; this just runs the two searches that settle L(13).
#
#   sh run_k13.sh > k13.out 2>&1
#   diff -u receipt_k13.out k13.out
#
# L(13) = 106 is also the thirteenth term of OEIS A003022 (offset 2, so a(13) = 106),
# which is an independent source for the same value.
#
# What changed from SPLIT_SPAN_K13_01: the witness below is now checked by the
# program rather than asserted. The old text printed it under the words "checked
# independently" and no line of the script tested the claim; `least_span --check`
# verifies it from the command line and this script fails if it is not a ruler.

set -e
cd "$(dirname "$0")"

g++ -O3 -std=c++17 least_span.cpp -o least_span 2>/dev/null

echo "SPLIT_SPAN_K13_02"
echo "=============================================================================="
echo
echo "L(13): no ruler at span 105 or below, one at 106"
echo
./least_span 13 105
./least_span 13 106
echo
echo "the witness, checked by least_span --check rather than asserted:"
echo "  0 2 5 25 37 43 59 70 85 89 98 99 106"
./least_span --check 13 106 0 2 5 25 37 43 59 70 85 89 98 99 106
echo
echo "=============================================================================="
echo "RESULT: PASS"
echo "L(13) = 106. The lower half is an exhaustive negative over 5,759,734,473"
echo "search nodes; the upper half is the ruler above, and --check confirms 13 marks,"
echo "78 differences, all distinct. This agrees with a(13) = 106 in OEIS A003022,"
echo "which was not consulted when the search ran."
