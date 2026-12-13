-- SCRIPT: M4Check.lean
/-
Re-verification of the m4 counterexample's ledger numbers inside Lean (evaluated, not proved:
the kernel cannot reduce `Finset.Icc` over ℤ + Rat equality, so these are `#eval`s of the very
definitions of Foundation.lean, to be compared with the exact-rational Python recomputation in
ledger_check3.py and with R/.ultramath/smx59roc1/m4/ + CONJECTURE_2P_WRITEUP.md §4 item 2),
plus the axiom audit of the foundation theorems.
-/
import Foundation

namespace Erdos30

/-- The m4 counterexample's mark set: A = [0,1,23,30,33,35,41,50,54], N = 55, u = 14. -/
def m4A : Finset ℤ := {0, 1, 23, 30, 33, 35, 41, 50, 54}

#eval m4A.card
#eval (Delta m4A 14)
#eval (BOUND 55 14 9, EDGE m4A 55 14, LAG m4A 55 14, INTERIOR m4A 55 14)
#eval (BOUND 55 14 9 - EDGE m4A 55 14 - LAG m4A 55 14 - INTERIOR m4A 55 14)
#eval (Pw m4A 14, ((14 : ℤ) * 13 / 2 : ℚ))
-- the 45 unordered pair sums are distinct: m4A is Sidon (evaluated)
#eval ((m4A.product m4A).image (fun p : ℤ × ℤ => p.1 + p.2)).card

#print axioms sum_bub
#print axioms sum_bub_sq
#print axioms pairSum_eq_lagSum
#print axioms lagCount_le_one
#print axioms lagCount_symm
#print axioms Pw_add_Delta
#print axioms gauss
#print axioms V_eq
#print axioms ledger
#print axioms ledger_slack
#print axioms erdos_turan

end Erdos30
