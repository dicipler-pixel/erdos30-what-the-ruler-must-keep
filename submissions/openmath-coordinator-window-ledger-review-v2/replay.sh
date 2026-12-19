#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 -B windows.py > "$out/windows"
cmp receipt_windows.out "$out/windows"
echo 'PASS cutoff table and reconstructed witnesses only'
case "${1:-windows}" in
    windows) exit 0 ;;
    nohit) ;;
    *) echo 'expected windows or nohit' >&2; exit 2 ;;
esac
cd negative-controls
for name in sound_nohit sound_nohit11; do
    cc -O3 -std=c11 "$name.c" -o "$out/$name"
    rc=0
    "$out/$name" > "$out/$name.out" || rc=$?
    printf 'exit=%d\n' "$rc" >> "$out/$name.out"
    test "$rc" = 0
    cmp "$name.out" "$out/$name.out"
done
