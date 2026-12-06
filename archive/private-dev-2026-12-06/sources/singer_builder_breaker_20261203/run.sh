#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p results
BUILD=$(mktemp -d)
trap 'rm -rf "$BUILD"' EXIT
g++ -O3 -std=c++17 scripts/replay.cpp -o "$BUILD/replay"
"$BUILD/replay" 4 5 6 7 8 9 10 >results/replay.stdout 2>results/replay.stderr
"$BUILD/replay" 11 >results/replay_q2048.stdout 2>results/replay_q2048.stderr
python scripts/certify.py 16 32 64 128 256 512 1024 2048 | tee results/certify.log
python scripts/breaker.py 16 32 64 128 256 512 1024 | tee results/breaker.log
python scripts/breaker.py 2048 | tee -a results/breaker.log
python scripts/fourier.py | tee results/fourier.log
python scripts/eye9.py | tee results/eye9.log
python scripts/verify.py | tee results/verify.log
g++ -O3 -std=c++17 scripts/canonical.cpp -o "$BUILD/canonical"
"$BUILD/canonical" 4 5 6 7 8 9 10 11 2>results/canonical.log
g++ -O3 -std=c++17 scripts/indexed_exclusion.cpp -o "$BUILD/exclusion"
"$BUILD/exclusion" >results/indexed_exclusion.csv
python scripts/single_dilate.py | tee results/single_dilate.log
python scripts/verify_single.py | tee results/verify_single.log
