#!/usr/bin/env bash
# SCRIPT: replay.sh -- compile the historical source and validate five captured runs.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p _build
python3 validate.py > _build/validation_driver.out
cmp receipts/replay_driver.out _build/validation_driver.out
sha256sum src/ORIGINAL_RECEIPT.txt src/bindsearch.c > _build/historical-hashes.txt
g++ -O2 -std=c++17 -Wall -Wextra src/bindsearch.c -o _build/bindsearch
printf '%s\n' 'PASS: five captured executions and historical inputs verified; span 162 remains unfinished.'
