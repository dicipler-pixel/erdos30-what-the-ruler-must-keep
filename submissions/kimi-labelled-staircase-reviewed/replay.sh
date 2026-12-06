#!/bin/sh
# SCRIPT: replay.sh -- exact fast or FULL staircase replay against the matching receipt.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
cp ./*.cpp ./*.py ./replay_search.sh ./witnesses.json _build/
if [ "${FULL:-0}" = 1 ]; then
  FULL=1 sh _build/replay_search.sh > _build/full.out
  cmp receipt_full.out _build/full.out
  echo 'PASS: full exclusion searches reproduce receipt_full.out byte-for-byte'
else
  sh _build/replay_search.sh > _build/fast.out
  cmp receipt.out _build/fast.out
  echo 'PASS: witnesses, published-node controls and fast replay reproduce receipt.out byte-for-byte'
fi
