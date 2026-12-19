#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
case "${1:-offline}" in
    offline) python3 -B check_inventory.py > "$out/record"; cmp receipt.out "$out/record" ;;
    history) python3 -B check_inventory.py --history > "$out/record"; cmp history.out "$out/record" ;;
    *) exit 2 ;;
esac
cat "$out/record"
