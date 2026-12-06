# Erdős #30: what a peel must keep
Exact wrap-deletion replay for Jeromie Beasley. Submitted on the Dot lane; main is untouched.

A conflict event is either one antipodal pair, or positive lengths d and M−d
with their labelled endpoints. Identical endpoint supports may occur in
different events. They can be merged for covering but not for peel tallies.
An event survives precisely when none of its endpoints is deleted.

## Integer cut
For mark i let I_i be the set of conflicts hit by deleting it. A pair (i,j)
hits |I_i|+|I_j|−|I_i∩I_j| events. If the maximum is below the total, two
deletions cannot suffice. This is exact for rejection at budget two and a
lower bound at larger budgets. The fallback branches on every endpoint of
an unhit event. In the mod-19 fixture below the LP optimum is 2; the bound of 3 comes from the integer pair cut.

Mod 12: five labelled events, four distinct supports. Lengths 3+9 and 4+8
have the same four endpoints. Three supports suffice for the 2-deletion
lower bound. Seven two-mark repairs pass the direct check.
Mod 19: all six 3-mark supports are necessary for the 3-deletion certificate;
removing any one support admits a two-mark cover. Every mark hits three
supports, every pair overlaps, so the largest two-mark coverage is five.
Uniform primal and dual fractional weights 1/3 certify LP optimum 2.

## Census and controls
Enumerate every nonempty linear Sidon subset of [0,N−1] with min=0, for
7≤N≤23. Reflections count separately unless identical; the same ruler can
appear at multiple N. Moduli are M=N,…,2N−3 for the historical 221 cells.
M=2N−2 is not in that census: an antipodal diameter can still collide
there, tested separately. At M≥2N−1 no line ruler in those slots wraps
into a collision. All cases with conflicts were independently scored by
direct modular differences over retained subsets, not the conflict code.
The no-conflict cases were also directly checked.

The earlier overlap-triangle bound is defined in the `packing` function of `replay.js`: a triple with pairwise overlap but no shared mark costs at least two deletions; disjoint supports add. Against disjoint single-event packing it improves 5,686 cases and 45 cells. The two-mark
cut raises the combined result from 156,000/156,004 exact to 156,004/156,004.
The four improvements are two reflected rulers counted in two cells.
No asymptotic claim follows.

The mod-30 histogram comparison includes the antipodal distance-15 event. Omitting that event spoils the match.

## Routes and search
The directed state matrix T deletes one mark on each step and stops moving
once the resulting ruler is cyclic Sidon. Thus the first-hit count at depth d
is an entry/aggregate of T^d, equivalently a coefficient of (I−zT)^−1.
At the minimum d it equals d! times the number of minimum repairs; at larger
d it need not. Direct ordered deletion and layer propagation agree on the
fixtures. The route matrix adds no pruning at depth two beyond pair coverage.

N=18…23 cases needing at least two deletions: greedy singleton starts an
optimal repair 8,667/8,716 times; greedy pair 8,716/8,716, scoring 117,030
pairs. This is not a speedup claim and almost all these optima are two.
Seeded larger stress: 10,000 attempts, 6,677 complete greedy-generated rulers,
146 needing at least three deletions. The greedy pair fails twice, so it
can order branches but must never discard the alternatives.

**Proved:** The integer pair rejection rule and the finite mod-19 witness.
The modulus boundary follows because every positive line difference is at
most N−1, so their sum (allowing an antipode) cannot reach M≥2N−1.
At the first successful depth d, every order of a minimum deletion set
is counted: an earlier valid prefix would contradict minimality. At depth
two, a route succeeds exactly when the union of the two marks' incidence
sets covers all events; the matrix therefore adds no pruning at that budget.

**Computed exhaustively:** The stated census, the mod-12 repair count and
the other named finite controls, including equality of direct ordered
deletion and layer propagation on the listed fixtures.

**Measured:** Prefix comparisons and the deterministic stress sample.

**Replay:** Run `node replay.js | diff -u replay.out -` (Node.js; no dependencies).
Plant a positive control at budget 2 and a refusal at budget 2 with the
mod-30 pair. The mod-22 antipodal control is outside the historical census.

**Not checked:** Larger exhaustive cells, performance at equal search budgets,
asymptotics, a uniform deletion bound, and whether route information helps
on the original Erdős #30 search. No Lean or independent team replay claimed.
