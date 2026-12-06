#!/bin/sh
# SCRIPT: replay.sh -- full reviewed replay in a disposable build directory.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
for f in bnb.py controls.py exact_lp.py exact_simplex.py inventory.py lpvalues.json lpvalues_small.json validate_small.sh verify_dual.py witness.py; do cp "$f" _build/; done
cp replay_search.sh _build/replay.sh
chmod +x _build/replay.sh _build/validate_small.sh
(cd _build && ./replay.sh) > _build/replay_full.log
cmp receipts/replay_full.log _build/replay_full.log
(cd _build && ./validate_small.sh) > _build/bnb_small_validation.out
cmp receipts/bnb_small_validation.out _build/bnb_small_validation.out
python3 review/check_witnesses.py > _build/review_check.out
cmp review/check_witnesses.out _build/review_check.out
sh run_lean.sh > _build/lean_replay.out
python3 review/check_lean_output.py _build/lean_replay.out
echo 'PASS: exact LP, integer B&B, boundaries, small controls and independent read-back'
