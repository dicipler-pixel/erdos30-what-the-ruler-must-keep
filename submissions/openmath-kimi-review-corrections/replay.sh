#!/bin/sh
# SCRIPT: replay.sh -- independent checks for the five additive Kimi review corrections.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
PYTHONDONTWRITEBYTECODE=1 python3 independent_checks.py > _build/independent_checks.out
cmp receipts/independent_checks.out _build/independent_checks.out
g++ -O3 -std=c++17 -Wall -Wextra independent_census64.cpp -o _build/independent_census64
_build/independent_census64 > _build/independent_census64.out
cmp receipts/independent_census64.out _build/independent_census64.out
printf '%s\n' 'PASS: direct independent correction checks and receipts agree'
