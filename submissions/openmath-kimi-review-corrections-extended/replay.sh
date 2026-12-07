#!/bin/sh
# SCRIPT: replay.sh -- exact independent checks of the extended corrections.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
PYTHONDONTWRITEBYTECODE=1 python3 verify_address_census.py > _build/address_census.out
cmp receipts/address_census.out _build/address_census.out
PYTHONDONTWRITEBYTECODE=1 python3 verify_corrections.py > _build/corrections.out
cmp receipts/corrections.out _build/corrections.out
printf '%s\n' 'PASS: fresh independent outputs are byte-identical to all committed receipts'
