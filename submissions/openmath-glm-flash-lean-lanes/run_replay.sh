#!/bin/bash
# SCRIPT: RUN_REPLAY_GLMFLASH_LEANLANES
# Fresh replay of the two campaign Lean lanes: compile + axiom receipts + negative control.
cd "$(dirname "$0")"
{ time lean TheoremD.lean > receipts/TheoremD.compile.log 2>&1; } 2> receipts/TheoremD.time.log
echo "TheoremD rc=$?" >> receipts/summary.txt
{ time lean LagDeficit.lean > receipts/LagDeficit.compile.log 2>&1; } 2> receipts/LagDeficit.time.log
echo "LagDeficit rc=$?" >> receipts/summary.txt
# negative control: an altered constant must break the compile
sed 's/deficit_floor (L : Finset ℕ) (u : ℕ)/(deficit_floor_BROKEN (L : Finset ℕ) (u : ℕ)/' LagDeficit.lean > /dev/null # placeholder no-op
cp LagDeficit.lean negative_control_LagDeficit_BROKEN.lean
sed -i 's/theorem deficit_mono (L : Finset ℕ) : Monotone (deficit L)/theorem deficit_mono_BROKEN (L : Finset ℕ) : ¬ Monotone (deficit L)/' negative_control_LagDeficit_BROKEN.lean
lean negative_control_LagDeficit_BROKEN.lean > receipts/negative_control.log 2>&1
echo "negative control rc=$? (must be nonzero: the false statement must fail)" >> receipts/summary.txt
python3 verify_theoremD.py > receipts/verify_theoremD.out 2>&1
echo "verify_theoremD rc=$?" >> receipts/summary.txt
cat receipts/summary.txt
