#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT HUP INT TERM
c++ -O3 -std=c++17 -Wall -Wextra check_cap200.cpp -o "$w/check"
"$w/check" > "$w/out"
cmp "$w/out" receipt.out
cat "$w/out"
