#!/bin/sh
# SCRIPT: SPLIT_SPAN_LEAN_01
#
# The Lean half of this folder, kept out of run.sh so that the C++ census still
# replays on a machine with no Lean. Nothing here can pass by failing to start: a
# missing toolchain, a toolchain other than the pin in lean-toolchain, a Mathlib
# that will not import, a missing Cert.olean, a crash, an accepted falsehood, a
# rejection for the wrong reason, and a prover that is killed after printing the
# right diagnostic all fail the run. Section 4 re-tests that last rule against
# planted exit codes, so the rule itself is in the receipt.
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
# One rule, used for the seven controls here and re-tested against planted inputs
# in section 4. A control is a proper rejection only when all of these hold: the
# prover exited 1 (Lean's exit for an elaboration error, not 0, not a signal), the
# log is not a resolution failure, the prover was not killed, exactly one error was
# reported, and its text is the expected native_decide diagnostic.
# Prints the reason on failure and nothing on success.
judge_rejection() {
  j_code=$1
  j_log=$2
  j_expect=$3
  if [ "$j_code" -eq 0 ]; then
    echo "accepted: the false proposition was proved"
    return 1
  fi
  if [ "$j_code" -ne 1 ]; then
    echo "exit $j_code, not Lean's rejection exit 1 (a signal, a kill or a tool failure)"
    return 1
  fi
  if grep -q 'unknown module\|unknown identifier\|object file\|failed to open\|no such file' "$j_log"; then
    echo "a resolution failure, not the mathematics"
    return 1
  fi
  if grep -q 'Killed\|Segmentation fault\|core dumped\|out of memory' "$j_log"; then
    echo "the prover was killed"
    return 1
  fi
  j_errors=$(grep -c ': error' "$j_log" || true)
  if [ "$j_errors" -ne 1 ]; then
    echo "$j_errors errors, expected exactly 1"
    return 1
  fi
  j_flat=$(tr '\n' ' ' < "$j_log" | tr -s ' ')
  if ! printf '%s' "$j_flat" | grep -qF "$j_expect"; then
    echo "rejected, but not by the expected diagnostic"
    return 1
  fi
  return 0
}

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

  if ! reason=$(judge_rejection "$code" "$log" "$expect"); then
    echo "    Control$n  FAIL: $reason"
    echo "        case: $what"
    sed -n '1,10p' "$log" | sed 's/^/        /'
    rm -rf "$TMP"
    exit 1
  fi
  echo "    Control$n  ok: $what"
done

echo
echo "(4) the rejection rule, tested against planted runs"
echo "    The rule that judges section 3 is fed exit codes and logs that were not"
echo "    produced by Lean. Only the first may be accepted: a prover that prints the"
echo "    expected diagnostic and is then killed exits 137 or 139, and that is not a"
echo "    rejection. Without this section the rule is asserted; with it, it is in the"
echo "    receipt."
echo
EXPECT_REAL='Tactic `native_decide` evaluated that the proposition mstar 7 25 [0, 3, 7, 10, 15, 16, 25] = some 1 is false'
make_log() { printf '%s\n' "$2" > "$TMP/$1"; }
make_log planted_ok "Control1.lean:20:62: error: Tactic \`native_decide\` evaluated that the proposition
  mstar 7 25 [0, 3, 7, 10, 15, 16, 25] = some 1
is false"
make_log planted_two_errors "$(cat "$TMP/planted_ok")
Control2.lean:20:62: error: something else"
make_log planted_module "Control1.lean:1:0: error: unknown module prefix 'Cert'"
make_log planted_killed "$(cat "$TMP/planted_ok")
Killed"

planted=0
planted_failures=0
plant() {
  p_name=$1
  p_code=$2
  p_log=$3
  p_want=$4
  planted=$((planted + 1))
  if reason=$(judge_rejection "$p_code" "$p_log" "$EXPECT_REAL"); then
    p_got="accepted"
  else
    p_got="rejected"
  fi
  if [ "$p_got" = "$p_want" ]; then
    p_mark="as required"
  else
    p_mark="WRONG"
    planted_failures=$((planted_failures + 1))
  fi
  echo "    $p_name: exit $p_code -> $p_got, $p_mark"
}

plant "the real rejection shape           " 1   "$TMP/planted_ok"          accepted
plant "the same log, killed (137)          " 137 "$TMP/planted_ok"          rejected
plant "the same log, killed (139)          " 139 "$TMP/planted_ok"          rejected
plant "the same log, accepted (exit 0)     " 0   "$TMP/planted_ok"          rejected
plant "the same log with a second error    " 1   "$TMP/planted_two_errors"  rejected
plant "a missing module instead            " 1   "$TMP/planted_module"      rejected
plant "the right text, 'Killed' in the log " 1   "$TMP/planted_killed"      rejected
echo "    planted cases: $planted, failures: $planted_failures"
if [ "$planted_failures" -ne 0 ]; then
  echo "    FAIL: the rejection rule does not do what section 3 relies on"
  rm -rf "$TMP"
  exit 1
fi

rm -rf "$TMP"

echo
echo "=============================================================================="
echo "RESULT: PASS"
echo "Lean v${PIN} with Mathlib: Cert.lean accepted and Cert.olean built, and all"
echo "seven false propositions rejected, each by its own native_decide diagnostic"
echo "and a clean exit 1, with the true companion of each accepted in the same file."
echo "The rule that decides that was itself tested on seven planted runs, including"
echo "the expected diagnostic followed by a kill (137 and 139), which it rejects."
echo "The (7,25) split carries a kernel-checked proof term; Cert.lean is the file"
echo "that proves it, and this receipt is the evidence that the kernel ran."
