#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
cc -O3 -std=c11 bindsearch.c -o "$work/bindsearch"
"$work/bindsearch" 3 2 2 1000000 1 > "$work/negative"
grep -Eq '^nodes=[0-9]+ sols=0 \(k=3 Lmax=2 U=2 farLim=1\)$' "$work/negative"
"$work/bindsearch" 3 3 3 1000000 1 > "$work/positive"
grep -Fx 'SOL 0 1 3  span=3' "$work/positive"
grep -Fx 'SOL 0 2 3  span=3' "$work/positive"
grep -Eq '^nodes=[0-9]+ sols=2 \(k=3 Lmax=3 U=3 farLim=0\)$' "$work/positive"
if [ "${1-}" = --controls-only ]; then exit 0; fi
if [ "$#" -ne 0 ]; then exit 2; fi
for span in 157 158 159 160 161 162; do
  limit=47
  if [ "$span" -lt 159 ]; then limit=46; fi
  "$work/bindsearch" 12 "$span" "$limit" 1000000 1 > "$work/fresh"
  grep -E "^nodes=[0-9]+ sols=0 .*Lmax=$span " coordinator-157-162.out > "$work/expected"
  cmp "$work/expected" "$work/fresh"
  cat "$work/fresh"
done
