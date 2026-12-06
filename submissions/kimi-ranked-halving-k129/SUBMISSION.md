# One-result submission: exact rank-relaxed halving inventory at k=129

The exact maximum-ranked halving inventory at cap 209 is 16426, and at cap 210 is 16538; hence the first cap attaining 16513 is rank-relaxed inventory cap 210, proved by an exact rational dual and exact integer branch-and-bound, with a literal integer witness.

## Grade

- **Proved:** the exact rational LP dual and its objective values, by option-by-option `Fraction` verification.
- **Exhaustively replayed:** the integer maxima at 203..212, exact LP subproblems, both maximality boundaries, and the literal interval witnesses.
- **Measured:** the comparisons with the older halving threshold, the obtained cap 210 and the inherited published all-planar 464 at order 128. These are not one quantity or an asymptotic trend.
- **Open:** realizability by a planar difference circle, a new leading constant, any exact all-planar minimum beyond the complete census bounds, and full formalization of LP/double-integer optimality in Lean.

## Scope correction for previous prose

This finite result does not prove planar realizability, change the leading `c*`, or identify the all-planar gap minimum at order 128 (published 464, independently checked separately). It is also not the earlier unranked halving claim: cap 205 has unranked maximum 16549, while the rank-admissible maximum is instead 16047. Inherited published citations are labelled rather than treated as fresh numerical discoveries.

## Not checked

- No perfect-difference-circle realization of the inventory is claimed.
- No exact all-planar minimum is asserted from the inventory bound.
- No full general theorem about larger k (including k≥257), better asymptotic leading coefficient, or q log q growth is claimed.
- The published all-planar q=128 value 464 is inherited as a comparison input here; the independent q=128 census was performed in the separate broader review, not by this package's LP solver.
- Lean checks are narrowly limited to the literal witness: cardinality, sum, distinctness, positivity, cap, halving closure and the 20 rank rows. The LP dual and integer optimality declarations are **not** formalized in Lean.
- This submission contains no result concerning q=49 labelled staircase boundaries and does not update that topic.

## Replay and negative control

`sh replay.sh` runs the complete rational LP and integer B&B replay, its threshold-side negative controls and the independent exact read-back. The uniform-certificate-too-far control must reject a false claim at cap 210. Additional controls deliberately corrupt primal, dual and rank data and must reject them; the recorded outcome is `controls failed: 0`.

`sh run_lean.sh` runs the literal Lean witness checker with pinned Lean 4.35.0. Its axiom list is printed. The Lean proof checks only the raw witness, not the optimal-cap result.
