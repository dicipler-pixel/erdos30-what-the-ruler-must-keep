#!/bin/sh
# SCRIPT: replay_search.sh -- exact LP and integer computations for the whole package.
set -e
cd "$(dirname "$0")"
mkdir -p receipts

echo "== 1. exact LP optima, k=129, M=203..212  (float only guesses a basis)"
python3 exact_lp.py 203 204 205 206 207 208 209 210 211 212 2>/dev/null | tee receipts/exact_lp_k129.out

echo "== 2. exact LP optima on the three reviewed small orders (method validation)"
python3 exact_lp.py 17:26 17:27 17:28 33:52 33:53 33:54 65:105 65:106 65:107 2>/dev/null | tee receipts/exact_lp_small.out

echo "== 3. independent exact verifier (options, scores, counts rebuilt from scratch)"
python3 verify_dual.py | tee receipts/verify_all.out

echo "== 4. ONE uniform (mu,nu) certificate per order, covering every M below the cap"
for a in "17 27" "33 53" "65 106" "129 209"; do
  python3 verify_dual.py --uniform $a
done | tee receipts/uniform.out

echo "== 5. exact branch-and-bound: exact MAXIMUM sum at each cap"
python3 bnb.py 203 204 205 206 207 208 209 210 211 212 | tee receipts/bnb_max.out

echo "== 6. same optimum, different branching order (independent search tree)"
BNB_ORDER=first python3 bnb.py 210 | tee receipts/bnb_max_210_altorder.out

echo "== 6b. threshold boundary: each exact maximum confirmed from both sides"
python3 bnb.py 203:15855 203:15854 205:16048 205:16047 207:16278 207:16277 \
               208:16303 208:16302 209:16513 210:16539 210:16538 211:16653 \
               211:16652 212:16737 | grep -E "^M=" | tee receipts/bnb_threshold_boundary.out

echo "== 7. negative controls (every wrong input must be rejected)"
python3 controls.py | tee receipts/controls.out

echo "== done"
