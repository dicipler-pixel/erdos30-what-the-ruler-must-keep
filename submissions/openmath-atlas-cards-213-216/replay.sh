#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
json=atlas_cards_v5_additions_2026-12-08.json
python3 -B make_cards_2026-12-08.py "$out/$json" > "$out/schema"
cmp "$json" "$out/$json"
cmp receipt_schema.out "$out/schema"
python3 -B check_links.py > "$out/links"
cmp receipt_links.out "$out/links"
python3 -B controls.py > "$out/controls"
cmp receipt_controls.out "$out/controls"
echo "PASS four cards, eight title references and eighteen rejections"
