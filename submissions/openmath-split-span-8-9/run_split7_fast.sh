#!/bin/sh
# SCRIPT: SPLIT7_FAST_LEAN_01
# Run under lake env from the pinned Mathlib checkout.
set -eu

source_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
mathlib_pin=56a005855ea17e0b0958f73ec801ae140b0a1679
lean_pin=$(sed -n 's/^leanprover\/lean4:v//p' "$source_dir/lean/lean-toolchain")
lean_version=$(lean --version)
case "$lean_version" in
    "Lean (version $lean_pin,"*) ;;
    *) echo "FAIL: unexpected Lean version: $lean_version" >&2; exit 1 ;;
esac
if [ "$(git rev-parse HEAD)" != "$mathlib_pin" ]; then
    echo "FAIL: run at the pinned Mathlib commit $mathlib_pin" >&2
    exit 1
fi

scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cp "$source_dir/lean/Cert.lean" "$source_dir/lean/Split7_fast.lean" "$scratch/"
cd "$scratch"
export LEAN_PATH="$scratch:${LEAN_PATH:?run under lake env from the Mathlib checkout}"
printf 'Lean v%s\nMathlib %s\n' "$lean_pin" "$mathlib_pin"
lean -o Cert.olean Cert.lean
lean -o Split7_fast.olean Split7_fast.lean
printf 'import Split7_fast\n#print axioms no_split_below_25\n' > Audit.lean
lean Audit.lean > axioms.actual
cat > axioms.expected <<'AXIOMS'
'no_split_below_25' depends on axioms: [propext,
 Quot.sound,
 no_split_below_25._native.native_decide.ax_1_1,
 no_split_below_25._native.native_decide.ax_1_2]
AXIOMS
diff -u axioms.expected axioms.actual
cat axioms.actual
echo 'RESULT: PASS'
