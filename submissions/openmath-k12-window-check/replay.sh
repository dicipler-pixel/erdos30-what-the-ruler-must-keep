#!/bin/sh
# SCRIPT: replay.sh -- regenerate both receipts of the window check and compare them.
# Temp files are written outside the packet so the folder stays exactly the manifest.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python3 window_check.py > "$tmp/receipt" 2>&1
diff -u receipt.out "$tmp/receipt"
python3 window_check.py --control > "$tmp/control" 2>&1
diff -u control.out "$tmp/control"
printf '%s\n' 'PASS: window arithmetic and both controls reproduce'
