# From counting short pairs to assigning their labels

This verifies the four several-centres small maxima in [the preceding run](../atlas-multicentre-2026-12-05/README.md), extends the exact small search, proves the proposed constant ceiling **for the unlabelled span-only relaxation**, and finds a strict finite separation once directed difference labels are kept. It is not a new full largest-gap floor.

## Labelled test: 14 pairs need not supply the 14 lengths

A planar circle has exactly one directed supplier of every length d in 1,…,L. If there is a gap longer than L, all these suppliers lift into the runs of gaps at most L. A run contributes a mask of the **actual short lengths** it creates; the masks must partition {1,…,L} with each short length occurring once. The replay generates all runs with no repeated short length (state = suffix sums still within L, occupied mask) and does an exact minimum-cost cover by their masks. It ignores duplicate lengths above L and does not require assembling all the runs into a full circle. Thus it is a necessary condition, not a construction of a planar set.

At **L=14**, the local span-only condition allows **five short gaps** to produce **14 pairs**: the six marks (0,3,4,6,11,17) satisfy every stated consecutive-block span bound. But 3, 6 and 11 repeat; 9, 10 and 12 are missing. Its 14 pairs do not cover all 14 labels. Across all runs, the labelled condition requires **at least six short gaps**. There is a second simple exhaustive check: if five gaps split into multiple runs, they supply at most C(5,2)+C(2,2)=11 pairs (split 4+1 gives the maximum). With five gaps in one run, all **14^5=537,824** possible ordered gap vectors fail to supply the 14 labels exactly once. The labelled relaxation is sharp at this width: (1,3,6,2,5,14) supplies each label through 14 exactly once with six short gaps. Hence the sixth shortest gap is at most 14 for each planar set of this size or larger; if there is no gap longer than 14 the assertion is automatic.

The exact labelled cover test runs for L=1…16. The local span-only minimum and labelled minimum first split at L=14 on that panel. This is a small, concrete improvement in the short-gap staircase, not yet a claim that the resulting lower bound for the largest gap has jumped an integer.

## Ceiling, with a real bridge rather than a long gap inside a short run

Write a(n) for the least span of an n-mark Sidon ruler, a(0)=a(1)=0. We use the classical a(n)∼n²: for the lower estimate see [Carter–O’Bryant–Tao](https://arxiv.org/abs/2610.36207); in the other direction, the [Singer construction](https://doi.org/10.1090/S0002-9947-1938-1501951-4) at the next prime and p/n→1 give a ruler of span (1+o(1))n².

For large n put L=a(n+8). Take two copies of an optimal n-mark ruler, and, if needed, a third optimal r-mark ruler, where r is the smallest nonnegative integer with C(r,2)≥max(0,L−n(n−1)). Since L∼n², r=o(n); omit the third block when r=0. The copies' diameters are at most L. Join each successive pair of clusters with **five successive gaps of length exactly L**, adding four filler marks per join. There is never a gap exceeding L, so the whole construction really is one short run.

- Blocks lying wholly in one cluster inherit its Sidon span bounds.
- A block that touches at most one cluster but is not contained in it spans at least L if it contains more than one mark and crosses a bridge step. It has at most n+8 marks, so its required span is at most a(n+8)=L. A block of fillers only has the same guarantee unless it is a singleton.
- A block that touches two clusters spans at least 5L, while it has at most 2n+r+8 marks, whose required span is (4+o(1))L.

Thus all consecutive-block span bounds hold. There are at least n(n−1)+C(r,2)≥L pairs at distance at most L, with only 2n+o(n)=(2+o(1))√L short gaps. The slight extra cluster guarantees reaching L, not merely (1−o(1))L. For a uniform inference s≥λ√L from **those span bounds and the unlabelled pair count alone**, this proves λ≤2, and hence the ceiling √2/3 on the square-root coefficient through that conversion. The construction repeats short labels across the copies. It neither limits true planar rulers nor limits new inequalities that retain the labels.

## Replay

`node labelled.js` recomputes the independent small-profile maxima, exact cover table and L=14 direct check. `receipt.out` records the observed outputs. No changes to earlier addenda, the paper, hooks or CI.
