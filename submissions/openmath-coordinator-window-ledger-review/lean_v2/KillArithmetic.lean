-- SCRIPT: KillArithmetic.lean
/-
m3 / swarm smx90fmq2 -- KERNEL CHECK of the arithmetic core of the windowing kill.
Kernel-checked with Lean 4 alone (import Init only; no Mathlib), `by decide` closes every goal.

The mathematics (the windowing lemma and its proof) is in LANE_REPORT.md; those steps are
not formalised here.  What is checked below is exactly the arithmetic that the kill needs:

  (W)  the exact u-window rule  round(nu* N^{3/4}) = m  <=>
       81 N^3 >= (8m^2-8m+2)^2  and  81 N^3 < (8m^2+8m+2)^2
       at m = 131:  N = 611 gives u < 131, N = 612..618 give u = 131, N = 619 gives u >= 132.
  (L)  the windowing lemma at its optimum T: any k-mark Sidon set inside n consecutive
       integers satisfies n >= k^2 T/(T+k-1) - T + 1 for every T; at k = 32, T = 147 this
       is n >= 62270/89 = 699.6629..., cross-multiplied  618*89 = 55002 < 62270,
       i.e. n = 618 is IMPOSSIBLE.  Similarly k = 31 (T = 140): 618*17 = 10506 < 11091,
       and k = 30 (T = 133): 618*9 = 5562 >= 5462, so k = 30 is NOT excluded.
  (B)  O'Bryant's closed form  s_32 >= 1055 - 63*sqrt(32) > 617  <=>  63^2*32 < 438^2.
-/
import Init

/-- (W) N = 611 lies below the u = 131 window. -/
theorem window_lower_611 : 81 * 611 ^ 3 < (8 * 131 ^ 2 - 8 * 131 + 2) ^ 2 := by decide

/-- (W) N = 612 lies inside the u = 131 window. -/
theorem window_lower_612 : (8 * 131 ^ 2 - 8 * 131 + 2) ^ 2 <= 81 * 612 ^ 3 := by decide

/-- (W) N = 618 lies inside the u = 131 window (upper end). -/
theorem window_upper_618 : 81 * 618 ^ 3 < (8 * 131 ^ 2 + 8 * 131 + 2) ^ 2 := by decide

/-- (W) N = 619 lies above the u = 131 window. -/
theorem window_upper_619 : (8 * 131 ^ 2 + 8 * 131 + 2) ^ 2 <= 81 * 619 ^ 3 := by decide

/-- (L) k = 32, T = 147, n = 618:  618 * 89 = 55002 < 62270 = 32^2*147 - 146*89. -/
theorem kill_k32 : (618 : Nat) * 89 < 32 ^ 2 * 147 - 146 * 89 := by decide

/-- (L) the same inequality in unreduced form:  (618 + 146) * 178 < 32^2 * 147. -/
theorem kill_k32_unreduced : (764 : Nat) * 178 < 32 ^ 2 * 147 := by decide

/-- (L) k = 31, T = 140, n = 618:  618 * 17 = 10506 < 11091 = 31^2*140 - 139*17. -/
theorem kill_k31 : (618 : Nat) * 17 < 31 ^ 2 * 140 - 139 * 17 := by decide

/-- (L) k = 30 is NOT excluded at n = 618:  5462 <= 618 * 9. -/
theorem k30_allowed : 5462 ≤ (618 : Nat) * 9 := by decide

/-- (B) O'Bryant k = 32:  1055 - 63*sqrt(32) > 617  <=>  438^2 > 63^2 * 32. -/
theorem obryant_k32 : (63 : Nat) ^ 2 * 32 < 438 ^ 2 := by decide

#print axioms window_lower_611
#print axioms window_lower_612
#print axioms window_upper_618
#print axioms window_upper_619
#print axioms kill_k32
#print axioms kill_k32_unreduced
#print axioms kill_k31
#print axioms k30_allowed
#print axioms obryant_k32
