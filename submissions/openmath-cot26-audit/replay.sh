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
  *) echo 'Specify numeric, kernel19 or all' >&2; exit 2 ;;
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
cp "$root/repro/KernelBatch.lean" .
files=(65/*.lean)
test "${#files[@]}" -eq 20
for file in "${files[@]}"; do
    if [[ "$file" != 65/sidon7.lean ]]; then
        lake env lean --run KernelBatch.lean "$file" | tee -a "$out/runs"
    fi
done
sort "$out/runs" > "$out/summary"
cmp "$root/receipt_kernel19.out" "$out/summary"
grep -F 'PASS 65/SidonSlack.lean ' "$out/summary" > "$out/slack"
cmp "$root/receipt_lean_slack.out" "$out/slack"
cmp "$root/receipt_lean_i7.out" evidence/I7_counterexample.log
if [[ "$mode" == all ]]; then
    lake env lean --run KernelBatch.lean 65/sidon7.lean | tee "$out/sidon7"
    grep -q '^PASS 65/sidon7.lean kernel.replay ' "$out/sidon7"
else
    echo 'sidon7.lean excluded from kernel19'
fi
