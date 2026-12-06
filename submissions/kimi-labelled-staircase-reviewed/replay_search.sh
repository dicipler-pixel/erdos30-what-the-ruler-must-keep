# SCRIPT: replay_search.sh
#!/bin/bash
# Replay for the labelled-staircase package.
#   bash replay.sh          fast replay  (~40 s): builds, verifies witnesses, re-runs
#                           every published-number validation, R2 and R3 numbers.
#   FULL=1 bash replay.sh   adds the 21 level-boundary exclusion searches (~25 min CPU)
set -u
cd "$(dirname "$0")"
g++ -O3 -std=c++17 -o labcover labcover.cpp || exit 1
g++ -O2 -std=c++17 -o golomb  golomb.cpp   || exit 1
echo "== build ok"

echo "== 1. independent verification of every extremal cover, with negative controls at L+1"
python3 verify.py witnesses.json

echo "== 2. validations against numbers published in the repository"
run(){ printf '%-26s -> ' "$*"; "$@" | grep -E '^(count|near|ncount|golomb|multi|first)' ; }
run ./labcover count 22 7      # 2a covers1..22/7gaps  : published nodes 249887, found 0
run ./labcover count 19 6      # 2b covers1..19/6gaps  : published nodes 14298,  found 0
run ./labcover count 14 5      # 2c covers1..14/5gaps  : published nodes 2057,   found 0
run ./labcover count 22 8      # 2d covers1..22/8gaps  : covers22.txt has 34
run ./labcover ncount 22 7 1   # 2e 7-gap vectors covering 21 of 22 : run-solid census 34
run ./labcover count 18 6      # 2f covers1..18/6gaps  : 4
run ./labcover count 21 7      # 2g covers1..21/7gaps  : 2 (mirror pair)
run ./labcover count 10 4      # 2h covers1..10/4gaps  : 0
run ./golomb 7 22              # 2i no 7-mark Golomb ruler of span <= 22
run ./golomb 7 25              # 2j G(7)=25
run ./golomb 8 29              # 2k no 8-mark Golomb ruler of span <= 29 (G(8)=34)
run ./golomb 10 46             # 2l no 10-mark Golomb ruler of span <= 46 (G(10)=55)
run ./golomb 10 48             # 2m no 10-mark Golomb ruler of span <= 48
run ./golomb 10 55             # 2n G(10)=55
run ./golomb 11 56             # 2o no 11-mark Golomb ruler of span <= 56 (G(11)=72)

echo "== 3. Law 2: the only partitions that can reach Lam(h)+1"
python3 partition_capacity.py

echo "== 4. R2 ceiling and R3 panel"
python3 floor_panel.py
python3 ceiling.py

if [ "${FULL:-0}" = "1" ]; then
  echo "== 5. FULL: level boundaries (exact values and extremal covers)"
  run ./labcover count 28 8      # 6 extremal covers of 1..28 by 8 gaps
  run ./labcover count 29 8      # 0  : Lam(8)=28
  run ./labcover multi 29 8      # 0  : all run splits
  run ./labcover count 37 9      # 2  : extremal covers of 1..37
  run ./labcover count 38 9      # 0  : Lam(9)=37
  run ./labcover count 45 10     # 2  : extremal covers of 1..45
  run ./labcover count 46 10     # 0  : Lam(10)=45
  run ./labcover near 48 10 1    # 0  : (10,1) split at L=48
  run ./labcover first 47 11     # witness : Lam(11)>=47
  run ./labcover count 48 11 40000000000  # 0 : Lam(11)=47 (5798278203 nodes; default cap too small)
  echo "== 6. FULL: census of covers"
  for L in 23 24 25 26 27; do run ./labcover count $L 8; done
  for L in 29 30 31 32 33 34 35 36; do run ./labcover count $L 9; done
  run ./labcover count 38 10
fi
echo "== done"
