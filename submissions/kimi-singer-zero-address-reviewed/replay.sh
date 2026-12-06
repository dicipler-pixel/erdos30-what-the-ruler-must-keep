#!/bin/sh
# SCRIPT: replay.sh -- census, means and exact all-planar/orbit controls.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
{
  echo '# python3 singer.py  (construction + planarity)'
  python3 singer.py
} > _build/singer.out
cmp receipts/singer.out _build/singer.out
g++ -O2 -std=c++17 -o _build/census census.c
_build/census 12 > _build/census_m12.json
g++ -O2 -std=c++17 -o _build/forces forces.c
_build/forces 11 > _build/forces_full_11.json
cmp receipts/forces_full_11.json _build/forces_full_11.json
python3 verify_results.py
python3 verify_lemma_scope.py > _build/lemma_scope.out
cmp review/lemma_uniqueness_scope.out _build/lemma_scope.out
python3 verify_negative_witnesses.py > _build/negative_witnesses.out
cmp review/negative_witnesses.out _build/negative_witnesses.out
python3 all_planar.py 16 32 > _build/all_planar.out
cmp review/controls/all_planar.out _build/all_planar.out
python3 all_planar_orbit.py 16 32 > _build/orbit.out
cmp review/controls/orbit.out _build/orbit.out
echo 'PASS: q=4096 census, q=2048 means and all-planar/orbit controls'
