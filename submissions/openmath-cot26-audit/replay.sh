#!/usr/bin/env bash
# SCRIPT: replay.sh
set -euo pipefail
export LC_ALL=C
cd -- "$(dirname -- "$0")"
root=$PWD
sha256sum --quiet -c SHA256SUMS
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
python3 -B repro/check_constants.py > "$out/constants"
cmp receipt_constants_v2.out "$out/constants"
python3 -B repro/control.py > "$out/control"
cmp receipt_control.out "$out/control"
echo 'PASS numerical receipts and exact sign controls'
case "${1:-}" in
  numeric) echo 'Lean not run'; exit 0 ;;
  kernel19|all) ;;
  audit)
    test -n "${2:-}" || { echo 'Specify a new audit directory' >&2; exit 2; }
    mkdir -- "$2"
    report=$(realpath -- "$2")
    ;;
  *) echo 'Specify numeric, kernel19, all or audit' >&2; exit 2 ;;
esac
mode=$1
rev=$(cat mathlib.rev)
unset LEAN_PATH LEAN_SRC_PATH LEAN_SYSROOT
git clone --no-checkout --filter=blob:none https://github.com/leanprover-community/mathlib4.git "$out/mathlib"
cd "$out/mathlib"
git checkout --detach "$rev"
test "$(git rev-parse HEAD)" = "$rev"
cmp lean-toolchain "$root/lean-toolchain"
lake exe cache get
git diff --exit-code -- lake-manifest.json lean-toolchain
mkdir evidence 65
cp "$root"/lean/*.lean 65/
driver=KernelBatch.lean
if [[ "$mode" == audit ]]; then driver=KernelBatchAudit.lean; fi
cp "$root/repro/$driver" .
run_lean() {
    if [[ "$mode" == audit ]]; then
        local log="$out/$(basename "$1").stderr" status=0
        lake env lean --run "$driver" "$1" 2> "$log" || status=$?
        cat "$log" >> "$report/details.log"
        cat "$log" >&2
        return "$status"
    else
        lake env lean --run "$driver" "$1"
    fi
}
files=(65/*.lean)
test "${#files[@]}" -eq 20
for file in "${files[@]}"; do
    if [[ "$file" != 65/sidon7.lean ]]; then
        run_lean "$file" | tee -a "$out/runs"
    fi
done
sort "$out/runs" > "$out/summary"
cmp "$root/receipt_kernel19.out" "$out/summary"
grep -F 'PASS 65/SidonSlack.lean ' "$out/summary" > "$out/slack"
cmp "$root/receipt_lean_slack.out" "$out/slack"
cmp "$root/receipt_lean_i7.out" evidence/I7_counterexample.log
if [[ "$mode" != kernel19 ]]; then
    run_lean 65/sidon7.lean | tee "$out/sidon7"
    grep -q '^PASS 65/sidon7.lean kernel.replay ' "$out/sidon7"
    sort "$out/runs" "$out/sidon7" > "$out/all.out"
    cmp "$root/all.out" "$out/all.out"
    if [[ "$mode" == audit ]]; then
        grep -E '^(SKIP|AXIOMS) 65/' "$report/details.log" | sort > "$report/audit.out"
        test "$(grep -c '^SKIP ' "$report/audit.out")" = 6
        expected=$(awk -F'theorems=' '{n+=$2} END {print n}' "$out/all.out")
        test "$(grep -c '^AXIOMS ' "$report/audit.out")" = "$expected"
        cp "$out/all.out" "$report/all.out"
    fi
else
    echo 'sidon7.lean excluded from kernel19'
fi
