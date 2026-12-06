# Lean replay and its precise scope

`RankedInventory.lean` is a small exact kernel replay of the **literal 210 integer witness**,
not a Lean formalization of the LP dual or of integer maximality. The Lean build
recomputes cardinality 129, sum 16538, distinctness, positivity, cap at most 210,
halving closure, and every one of the 20 rank rows on the delivered raw list.
It then prints the axioms required by those proofs.

The exact LP dual, full integer branch-and-bound, all exact rational certificates and the
cap theorem are in the C++/Python files (`Fraction` only for claims, never a floating-point
minimum). The group-based, exact rational verification is separate from this small Lean
addition, and deliberately does not claim to be the full theorem in Lean.

The pinned toolchain is `leanprover/lean4:v4.35.0`. `lakefile.lean` compiles the module.
Run `sh run_lean.sh` from this directory. No `sorry`, temporary axiom or `native_decide`
is present.

The replay uses only Lean's core list syntax, arithmetic and `decide`; it requires no
Mathlib package. `review/check_lean_output.py` checks the successful build, the exact
literal outputs, and the printed axiom dependencies. There are no generated `.olean`
files in the committed result folder: `.lake/` and `*.olean` are ignored build products.
