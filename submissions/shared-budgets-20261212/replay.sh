#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c SHA256SUMS
(cd hotel && python3 verify.py > "$tmp/hotel" && diff -u receipt.txt "$tmp/hotel")
(cd windows && python3 Erdos30.py > "$tmp/windows" && diff -u receipt.txt "$tmp/windows")
(cd singer && python3 CompareCuts.py > "$tmp/singer" && python3 Verify.py >> "$tmp/singer" && diff -u receipt.txt "$tmp/singer")
(
 cd atlas
 python3 tight.py > "$tmp/atlas"
 node hotel.cjs >> "$tmp/atlas"
 g++ -O3 -std=c++17 ruler_hall.cpp -o "$tmp/hall"
 "$tmp/hall" 57 1 1 12 >> "$tmp/atlas"
 diff -u results.txt "$tmp/atlas"
 node face.cjs > "$tmp/face"
 diff -u face.log "$tmp/face"
 python3 ruler_faces.py "$tmp/chambers.json"
 cmp chambers.json "$tmp/chambers.json"
)
python3 check_modes.py
echo 'PASS: all checkpoint receipts and chamber data agree'
