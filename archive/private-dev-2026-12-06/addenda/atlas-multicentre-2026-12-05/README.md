# The several-centres joint condition: what it can and cannot buy (2026-12-05)

Follows `atlas-two-scale-dot` (L/2L floor, coefficient (5 − 2√2)/6 ≈ 0.3619). Question: if every chain of windows across a run must obey the Sidon cap for its combined length — not just one window (H) or one 2L window (K) — how much larger must the number s of short gaps be?

## The exact relaxation
A run of t short gaps (all ≤ L) has marks x₀ < … < x_t. Any k consecutive marks of a Sidon set span at least G(k), the optimal Golomb length. Imposing x_j − x_i ≥ G(j − i + 1) for every pair is the joint condition at every centre and every number of windows at once. The proof's quantity is E = number of pairs at distance ≤ L in the run (the supplier edges). The old proof caps E by F(t) using H and K only.

## 1. Small exact search (multi_centre_exact.py, cut off after L = 11)
| L | t | old F(t) | exact max E | greedy anchored profile |
|---|---|---|---|---|
| 6 | 4 | 9 | 8 | 7 |
| 6 | 5 | 11 | 9 | 8 |
| 6 | 6 | 13 | 8 | infeasible |
| 6 | 8 | 17 | 8 | infeasible |
| 11 | 5 | 14 | 13 | 12 |
| 11 | 6 | 16 | 15 | 13 |
| 11 | 7 | 19 | 16 | 14 |

From t = 4 on, the joint condition cuts E below the old cap, and the cut widens with t. The anchored profile x_i = G(i + 1) is not the maximiser, so the worst case cannot be read off that shortcut. Exhaustive search grows too fast past L = 11.

## 2. Ceiling for this route (derived; asymptotic)
Cluster construction: n clusters, each a near-optimal Golomb ruler of √L marks in span L, joined by filler marks spaced ≤ L, with clusters spaced ≳ nL apart so every window condition holds as L → ∞. Each cluster supplies ≈ L/2 pairs at distance ≤ L. So E ≥ (L/2)·(t/√L) for such runs: in normalised units E(x)/x → 1/2.

The proof turns a per-run cap into s ≥ λ√L with λ = 1 / sup_x E(x)/x. Hence any per-run joint-window cap gives λ ≤ 2, and the coefficient λ/(3√2) ≤ √2/3 ≈ 0.4714. Two clusters already supply E = L with s ≈ 2√L. The true optimum of the relaxation lies in λ ∈ [1.5355, 2]; finding it is an extremal problem not solved here.

## 3. Eye on real data (multi_centre_eye.py)
s(L) = fewest cyclic gaps ≤ L over all dilates, real Singer sets:

| q | s(L)/√L at L = q/4, q/2, q, 2q, 4q, 8q |
|---|---|
| 16 | 1.50, 1.77, 2.50, 2.47, 2.00, 1.50 |
| 32 | 1.77, 2.50, 3.18, 3.25, 2.74, 2.06 |
| 64 | 2.50, 3.71, 4.38, 4.68, 3.94, 2.83 |
| 128 | 3.71, 5.25, 6.54, 6.69, 5.48, 4.00 |
| 256 | 5.62, 7.69, 9.31, 9.46, 7.72, 5.63 |

At L ≈ q the real ratio grows like √q (it is about 0.6√q), while every bound of this type is a fixed λ ≤ 2. The looseness the commit comment measured (1.6× at q = 16 rising to 2.5× at q = 256) comes from the √L shape of the supplier argument itself. Local window conditions cannot remove it; a gain at finite q needs a condition that couples different L, or uses the planar (not merely Sidon) structure, such as all residues appearing exactly once across the whole circle.

## Status
- Proved: nothing new.
- Measured: the exact small-size cut (table 1) and the real-data ratios (table 3).
- Derived, asymptotic, not machine-checked: the λ ≤ 2 ceiling for any per-run joint-window bound.
- Open: the true optimum of the relaxation in [1.5355, 2].
