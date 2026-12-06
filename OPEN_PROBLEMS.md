# Open problems (6 December 2026)

The full list, with context, is in the paper (Section 13 of v5, `archive/private-dev-2026-12-06/paper/erdos30_ruler_v5.pdf`). These are the live fronts after the follow-up addenda.

1. **The exponent.** Any improvement on N^{1/4} in h(N) ≤ √N + c·N^{1/4} + O(1), or a proof that the present certificate methods cannot give one.
2. **Labels against the square root.** Does the least number of short gaps forced when each length 1..L must be supplied exactly once grow faster than 2√L? The staircase is exact through L = 48 (`submissions/claude-labelled-staircase-beyond-26`): 8 gaps through L = 28, then 9, 10, 11, 12 forced from L = 29, 38, 46, 48 (earlier record: `archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot`, through L = 26). The single-run exclusion at L = 48 is held for its second-method replay. Next step: where 13 gaps are forced. Unlabelled counts provably stop at 2√L (`archive/private-dev-2026-12-06/addenda/atlas-labelled-suppliers-dot`).
3. **The gap floor.** Close the distance between the proved floor (1.6008·q − O(1) for even orders) and the exact minima (76, 185, 245, 464 at q = 32, 64, 81, 128), whose ratio to q keeps growing. Next candidates: certificates that keep the order of gaps, not just their inventory (`archive/private-dev-2026-12-06/addenda/atlas-singer-frobenius-dot`), and the two-eye certificate pattern (`archive/private-dev-2026-12-06/addenda/atlas-eliminating-ruler-dot`).
4. **The rival at q = 32,768.** Does any gap avoiding 0 beat 1,200,222? The doubling model predicts the best near 874,000. Explain why the zero address wins, as a theorem.
5. **Moves.** Does any multi-mark search strategy beat plain enumeration as the number of marks grows? Keep the hidden return layer and the slack term against a raw search on equal budgets.
6. **Lean.** Formal statements of the gap-division lemma, the multiplier bridge, the seam selection and the labelled staircase.
