#!/bin/sh
# SCRIPT: replay.sh -- literal checks and exhaustive addressed-certificate decisions.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
PYTHONDONTWRITEBYTECODE=1 python3 verify_addresses.py > _build/literal_addresses.out
cmp receipts/literal_addresses.out _build/literal_addresses.out
PYTHONDONTWRITEBYTECODE=1 python3 check_start_mutation.py > _build/start_mutation.out
cmp receipts/start_mutation.out _build/start_mutation.out
g++ -O2 -std=c++17 -Wall -Wextra cover_search2.cpp -o _build/cover_search2
g++ -O2 -std=c++17 -Wall -Wextra bls2.cpp -o _build/bls2
_build/cover_search2 data/data_q32.txt 12 > _build/exclusion_q32.txt 2> _build/exclusion_q32_nodes.txt
cmp receipts/exclusion_q32.txt _build/exclusion_q32.txt
cmp receipts/exclusion_q32_nodes.txt _build/exclusion_q32_nodes.txt
_build/bls2 data/data_q64.txt 13 > _build/exclusion_q64.txt 2> _build/exclusion_q64_nodes.txt
cmp receipts/exclusion_q64_nodes.txt _build/exclusion_q64_nodes.txt
cmp receipts/exclusion_q64.txt _build/exclusion_q64.txt
_build/bls2 data/data_q32.txt 13 > _build/witness_q32.txt 2> _build/witness_q32_nodes.txt
cmp receipts/witness_q32.txt _build/witness_q32.txt
cmp receipts/witness_q32_nodes.txt _build/witness_q32_nodes.txt
printf '%s\n' 'PASS: literal certificate checks and all exhaustive search receipts match'
