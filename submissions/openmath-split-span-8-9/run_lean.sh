#!/bin/sh
# SCRIPT: SPLIT_SPAN_LEAN_01
#
# The Lean half of this folder, kept out of run.sh so that the C++ census still
# replays on a machine with no Lean. Nothing here can pass by failing to start: a
# missing toolchain, a toolchain other than the pin in lean-toolchain, a Mathlib
# that will not import, a missing Cert.olean, a crash, an accepted falsehood and a
# rejection for the wrong reason all fail the run.
#
#   sh run_lean.sh > verify_lean.out 2>&1
#   diff -u receipt_lean.out verify_lean.out
#
# Configuration: see README.md, "The Lean configuration". Section 1 checks the
# running toolchain against lean-toolchain and fails on a mismatch, so a receipt
# produced under a different Lean cannot be mistaken for this one.

set -e
cd "$(dirname "$0")"
cd lean

TMP=run_lean_tmp
rm -rf "$TMP"
mkdir -p "$TMP"

echo "SPLIT_SPAN_LEAN_01"
echo "=============================================================================="
echo
echo "(1) the pinned toolchain, and Mathlib"
echo
if ! command -v lean > /dev/null 2>&1; then
  echo "    FAIL: no lean on PATH. Install the toolchain in lean-toolchain, or run"
  echo "    this script under 'lake env' in a project that provides Mathlib."
  rm -rf "$TMP"
  exit 1
fi
if [ ! -f lean-toolchain ]; then
  echo "    FAIL: lean/lean-toolchain is missing, so no version is pinned"
  rm -rf "$TMP"
  exit 1
fi
PIN=$(sed -n 's/.*:v//p' lean-toolchain)
HAVE=$(lean --version | sed -n 's/^Lean (version \([0-9][0-9.]*\),.*/\1/p')
echo "    lean-toolchain pins v${PIN}"
echo "    lean --version reports v${HAVE}"
if [ "$PIN" != "$HAVE" ]; then
  echo "    FAIL: the replay is not running the pinned toolchain"
  rm -rf "$TMP"
  exit 1
fi
echo "    they agree"
printf 'import Mathlib\n' > "$TMP/mathlib_check.lean"
if ! lean "$TMP/mathlib_check.lean" > "$TMP/mathlib_check.log" 2>&1; then
  echo "    FAIL: Mathlib is not importable. Cert.lean imports it."
  sed -n '1,10p' "$TMP/mathlib_check.log" | sed 's/^/      /'
  rm -rf "$TMP"
  exit 1
fi
echo "    Mathlib imports"
echo
echo "(2) the certificate: Cert.lean"
echo "    Building Cert.olean first, because every file below imports it."
echo
LEAN_PATH=".:${LEAN_PATH}" lean -o Cert.olean Cert.lean
echo "    Cert.lean accepted, Cert.olean built"
echo
echo "(3) seven paired controls, one file each"
echo "    Each file states one TRUE proposition followed by one FALSE one. The true"
echo "    one must be accepted; the false one must be rejected, and its diagnostic"
echo "    must name that proposition. The file must produce exactly one error. So an"
echo "    accepted falsehood, a missing import, a missing Cert.olean, a crash and a"
echo "    rejection for any other reason all fail, and no failure can hide behind"
echo "    another: each case is its own run."
echo
n=0
while [ "$n" -lt 7 ]; do
  n=$((n + 1))
  case "$n" in
    1) expect='Tactic `native_decide` evaluated that the proposition mstar 7 25 [0, 3, 7, 10, 15, 16, 25] = some 1 is false'
       what='m* of the span-25 witness in the wrong direction' ;;
    2) expect='Tactic `native_decide` evaluated that the proposition mstar 7 25 [0, 3, 9, 10, 13, 18, 25] = some 2 is false'
       what='m* of the other span-25 witness in the wrong direction' ;;
    3) expect='Tactic `native_decide` evaluated that the proposition delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 3, 9, 10, 13, 18, 26] is false'
       what='a near-miss homometry claim, the last mark moved to 26' ;;
    4) expect='Tactic `native_decide` evaluated that the proposition isRuler [0, 3, 7, 10, 15, 16, 25] = true is false'
       what='calling a confirmed non-ruler a ruler' ;;
    5) expect='Tactic `native_decide` evaluated that the proposition mstar 7 25 [0, 1, 4, 10, 18, 23, 25] = some 1 is false'
       what='a genuine ruler has m* = none' ;;
    6) expect='Tactic `native_decide` evaluated that the proposition (rulers 7 24).length = 1 is false'
       what='the least-ruler-span mutation: span 24 has no ruler' ;;
    7) expect='Tactic `native_decide` evaluated that the proposition mstar 6 22 [0, 2, 4, 12, 16, 22] = some 1 is false'
       what='a two-orbit six-mark class with m* = 2 on every member' ;;
  esac

  log="$TMP/control$n.log"
  set +e
  LEAN_PATH=".:${LEAN_PATH}" lean "Control$n.lean" > "$log" 2>&1
  code=$?
  set -e

  if [ "$code" -eq 0 ]; then
    echo "    Control$n  FAIL: accepted. The false proposition was proved."
    echo "        case: $what"
    rm -rf "$TMP"
    exit 1
  fi
  if grep -q 'unknown module\|unknown identifier\|object file\|failed to open\|no such file' "$log"; then
    echo "    Control$n  FAIL: the rejection is a resolution failure, not the"
    echo "        mathematics. Cert.olean must be built first; see section 2."
    sed -n '1,6p' "$log" | sed 's/^/        /'
    rm -rf "$TMP"
    exit 1
  fi
  errors=$(grep -c ': error' "$log" || true)
  flat=$(tr '\n' ' ' < "$log" | tr -s ' ')
  if [ "$errors" -ne 1 ]; then
    echo "    Control$n  FAIL: $errors errors, expected exactly 1."
    echo "        A second error can hide an accepted case; see the log shape below."
    sed -n '1,10p' "$log" | sed 's/^/        /'
    rm -rf "$TMP"
    exit 1
  fi
  if ! printf '%s' "$flat" | grep -qF "$expect"; then
    echo "    Control$n  FAIL: rejected, but not by the expected diagnostic."
    echo "        case: $what"
    sed -n '1,10p' "$log" | sed 's/^/        /'
    rm -rf "$TMP"
    exit 1
  fi
  echo "    Control$n  ok: $what"
done

rm -rf "$TMP"

echo
echo "=============================================================================="
echo "RESULT: PASS"
echo "Lean v${PIN} with Mathlib: Cert.lean accepted and Cert.olean built, and all"
echo "seven false propositions rejected, each by its own native_decide diagnostic,"
echo "with the true companion of each accepted in the same file."
echo "The (7,25) split carries a kernel-checked proof term; Cert.lean is the file"
echo "that proves it, and this receipt is the evidence that the kernel ran."
