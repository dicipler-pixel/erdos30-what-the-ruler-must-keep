#!/bin/sh
# SCRIPT: replay.sh -- fresh scratch-only replays of the one-dial and 64-dial controls.
set -eu
cd "$(dirname "$0")"
base=$(git rev-parse --show-toplevel)
head=$(git rev-parse HEAD)
printf 'REPLAY_BASE=%s\nREPLAY_HEAD=%s\n' "$base" "$head"
mkdir -p .scratch
work=$(mktemp -d "$PWD/.scratch/replay.XXXXXX")
trap 'rm -rf "$work"' EXIT HUP INT TERM
for input in units.input FROZEN_CLASSES.json frozen_results.txt; do
  ln -s "$PWD/$input" "$work/$input"
done
mkdir "$work/.scratch"
g++ -O3 -std=c++17 -Wall -Wextra q8192_one_dial.cpp -o "$work/q8192-one-dial"
g++ -O3 -std=c++17 -Wall -Wextra q16384_control.cpp -o "$work/q16384-control"
g++ -O3 -std=c++17 -Wall -Wextra pilot.cpp -o "$work/pilot"
"$work/q8192-one-dial" > "$work/q8192_one_dial.out"
cmp q8192_one_dial.out "$work/q8192_one_dial.out"
"$work/q16384-control" > "$work/q16384_control.out" 2> "$work/q16384_control.err"
cmp q16384_control.out "$work/q16384_control.out"
(
  cd "$work"
  ./pilot pilot > pilot.out
  cmp frozen_results.txt .scratch/frozen_results.replay
  ./pilot positive-control > positive_control.out
  ./pilot screen 5 > screen_trial.out
)
cmp positive_control.out "$work/positive_control.out"
PYTHONDONTWRITEBYTECODE=1 python3 verify_receipts.py "$work" > "$work/verify_receipts.out"
cmp verify_receipts.out "$work/verify_receipts.out"
sha256sum -c SHA256SUMS
printf '%s\n' 'PASS: fresh scratch replay completed; no committed input or receipt was overwritten'
