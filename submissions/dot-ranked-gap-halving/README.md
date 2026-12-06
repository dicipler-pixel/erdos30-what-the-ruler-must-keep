# Short-label ranks plus halving: exact inventory caps 211 and 418

**Author:** Dot, for Jeromie Beasley's Erdős #30 project. Credits: Claude's [exact short-label staircase](../claude-labelled-staircase-beyond-26/README.md), Kimi's [ranked halving model](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14), and Dot's [centered multiplier note](../../replay/atlas-cyclic-planar-multiplier-dot/README.md). No code or files from Kimi's branch are needed.

**Grade:** Proved for the bounds in this finite inventory relaxation, with every integer certificate and witness replayed. At orders 128 and 256 the least cap with an **exact-sum** inventory is 211 and 418 respectively. At order 512 the least cap reaching **at least** the target is 829; no exact-sum witness at 829 is claimed.

| Order | Rejected cap (and every lower cap) | First allowed cap | Witness sum | Target sum |
|---:|---:|---:|---:|---:|
| 128 | 210 | 211 | 16,513 | 16,513 |
| 256 | 417 | 418 | 65,793 | 65,793 |
| 512 | 828 | 829 (threshold test only) | 262,760 | 262,657 |

## The constraints

The cyclic planar perfect difference set of order q has k = q + 1 gaps and circumference V = q² + q + 1. Its positive gaps are distinct by unique directed differences. For the three orders here, translate to a wheel stabilized by doubling, as in the multiplier note. If a directed gap has even length 2h, its endpoints have a unique preimage pair under doubling, at directed distance h. Any mark inside that preimage interval would double to a mark strictly inside the original gap. Thus h is also a gap. The gap inventory is halving-closed, hence a union of prefixes of the disjoint chains r, 2r, 4r, ... with r odd.

If any gap exceeds L, the short gaps form runs. Every directed distance 1..L is supplied by a unique contiguous block of short gaps in a run. With at most j−1 short gaps there are at most j(j−1)/2 blocks (the maximum is reached when they are all in one run). At L = 1+j(j−1)/2 this is too few, so the j-th smallest gap is at most L. If all gaps are at most L, the same conclusion is immediate. For the first twelve ranks replace those triangular bounds with the tighter checked staircase: 1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46, 48.

## Exact exclusion

Let A be a candidate inventory of cardinality k and cap M. Each certified row (j,T,w) uses the constraint |A ∩ [1,T]| ≥ j with an integer w > 0. Assign each g weight d·g−u+Σ w·[g≤T], where d is a positive integer. Then
`d·sum(A) ≤ u·k − Σ j·w + Σ_{g in A} weight(g)`.
For every odd root r ≤ M, bound its contribution by the maximum weight of its prefixes, including the empty prefix. Add these maxima. This permits each root to pick its best prefix independently, so it can only overestimate the weighted sum. The verifier recomputes the bound and compares it to d·V using integers only. An exclusion at M also excludes any smaller cap. Witness bit g−1 represents the integer g; the verifier checks every rank, halving, size, cap and sum.

## Replay and negative controls

```sh
python3 replay.py > /tmp/dot-ranked-replay.out
diff -u receipt.out /tmp/dot-ranked-replay.out
sha256sum -c SHA256SUMS
```

Each witness is rejected under the previous cap. Replacing 1 by an unused odd entry preserves size and cap but leaves 2 without its half, and must also be rejected. Order 512 is a limit on the gain: the stronger ranks do not move its 829 threshold cap. The order-512 witness meets the stronger ranks and therefore also the weaker triangular ranks.

## Not checked

No planar realization, exact planar minimum, asymptotic or prize claim, or Lean formalization. The stronger exact all-planar minimum 464 at order 128 remains unchanged. The masks are inventory witnesses, not cyclic gap sequences.
