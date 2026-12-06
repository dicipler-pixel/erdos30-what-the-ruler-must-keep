# The doubling rule closes the gap lengths under halving

**Result.** For a doubling-invariant planar perfect difference set of order q in \(\mathbb Z/(q^2+q+1)\), the largest cyclic gap satisfies
\[
G\ge 1.6006862246\,q-O(1).
\]
More precisely the constant is the positive root of \((31449/224000)c^2+(2/5)c=1\). The finite certificates below give 103 at q=64, 205 at q=128, and 52,434 at q=32,768. This improves the coefficient 1.5 in the leading term **for this family**, not the exponent or the general Erdős #30 bound. Novelty against the literature is not claimed.

**Scope.** Here the marked residue set D satisfies \(2D=D\), or can be translated to satisfy it; translation does not change gap lengths. This includes the trace-zero Singer sets in characteristic two: \(\mathrm{Tr}(x^2)=\mathrm{Tr}(x)^2\), so squaring preserves their exponent labels, and all unit dilates preserve this property. The proof does not assume all planar sets are Singer, and makes no claim for a planar wheel lacking the doubling symmetry.

## The gap-halving lemma

Suppose two consecutive marks bound a clockwise gap of length \(2d\), starting at residue \(a\). Since the modulus v is odd, the inverse image under doubling starts at \(b=2^{-1}a\) and ends at \(b+d\). If there were an intermediate mark \(b+j\) for \(0<j<d\), its double \(a+2j\) would sit strictly inside the original gap. So the inverse-image interval is itself a gap of length d. In fact, in any supplied arc of length \(2d<v\), the marks at even offsets are exactly the doubles of the marks in its paired d-arc, with their relative offsets doubled. The gap lemma is its empty-interior case.

Perfect difference uniqueness ensures that the k=q+1 successive gaps all have distinct positive lengths. Their sum is v. Therefore, under a trial cap G, the gap lengths in each odd-root chain \(o,2o,4o,\ldots\le G\) are an initial segment. This gives a necessary condition on the entire circumference, not just on short runs.

## Finite exact certificate

For each odd o through G, score an included length g by \(5g-2G\). Along the chain the scores increase, so the partial sums of the scores are discrete convex. The best prefix score is attained by taking the full chain or the empty chain. Hence
\[
5v \le 2Gk + \sum_{o\le G,\ o\ {\rm odd}}\max\left(0,\sum_{j\ge 0:\,2^jo\le G}(5\cdot2^j o-2G)\right).
\]
If the right-hand side at trial cap \(G_0\) is less than \(5v\), every cap at most \(G_0\) is excluded. The code also independently computes the exact maximum circumference over k chain-prefix lengths by ordinary integer knapsack. For small caps it checks both routes against brute-force subsets. Knapsack remains a relaxation: it forgets the cyclic order and the other difference labels.

| q | Proved floor (trial cap + 1) | Right-hand side at trial cap | 5v |
|---:|---:|---:|---:|
| 16 | 26 | 1320 | 1365 |
| 32 | 52 | 5239 | 5285 |
| 64 | 103 | 20730 | 20805 |
| 128 | 205 | 82200 | 82565 |
| 256 | 410 | 328078 | 328965 |
| 512 | 820 | 1311946 | 1313285 |
| 1024 | 1639 | 5244097 | 5248005 |
| 2048 | 3278 | 20974277 | 20981765 |
| 4096 | 6557 | 83903318 | 83906565 |
| 8192 | 13113 | 335550984 | 335585285 |
| 16384 | 26220 | 1341810689 | 1342259205 |
| 32768 | 52434 | 5366285997 | 5368872965 |

At q=64 and 128 the exact knapsack gives the same respective floors 103 and 205. At q=32,768 the old two-scale floor was 49,216. The new floor is not an estimate of the true minimum there.

## Asymptotic coefficient

Let \(t=o/G\). Among roots with exactly m terms allowed, \(2^{-m}<t\le2^{1-m}\). Divide the score by 5G; the full chain has surplus \((2^m-1)t-2m/5\). For \(m\ge5\) the average allowable length on such a chain is at most \((2-2^{1-m})G/m< (2/5)G\); such chains contribute zero. For \(m=1,2,3,4\) the positive bands start at \(1/2,4/15,6/35,8/75\) respectively and end at \(1,1/2,1/4,1/8\). Odd roots are spaced by \(2/G\). Summing the four piecewise linear surpluses therefore yields
\[
v\le (2/5)Gk+AG^2+O(G),\qquad
A=7/80+49/1200+121/11200+121/96000=31449/224000.
\]
The error is absolute: there are just four bands, each linear, whose odd-root sums differ from their integrals by a bounded amount after the surplus is normalized. If \(G\ge2q\) there is nothing to do. Otherwise divide by \(q^2\) and use the strictly positive derivative of \((2/5)y+Ay^2\) for \(y\ge0\); this proves \(G\ge cq-O(1)\).

## How the short-supplier test led here

Earlier [ordinary exact labels](../atlas-labelled-integer-floor-dot/README.md) remember which lengths appear but not which two marks supply them. If the suppliers of d and 2d start at offsets x and y in short runs with unknown origins a and b, then \(b-2a\equiv2x-y\pmod v\). Repeated instances with the same ordered pair of origins must agree. For s short gaps the integer comparison is safe at \(v>3sL\); the table below only uses that regime, and no-wrap short runs are taken by cutting across a long gap. If no gap is long the rank bound is immediate.

| Width L | 5 | 8 | 10 | 12 | 16 |
|---|---:|---:|---:|---:|---:|
| Gaps excluded | 3 | 4 | 5 | 6 | 7 |
| Consequent rank cap | g₄≤5 | g₅≤8 | g₆≤10 | g₇≤12 | g₈≤16 |

The smaller gap budgets are ruled out by the earlier ordinary staircase or, for L=12 and 16, by the preceding rank caps. Two prefix cutoff strategies gave the same exclusions. At L=5 this can be done by hand: three gaps must be one run; the five short distances must be a,b,c,a+b,b+c (the full sum cannot fit alongside the other five distinct distances). Their sum 15 gives \(2a+3b+2c=15\); the only distinct possibilities up to reversal are (2,1,4) and (1,3,2). The two requirements from 1→2→4 have discrepancies 7 and 12 respectively, so neither is compatible modulo v when \(v>12\).

Separately, ordinary labels alone give g₉≤29: the possible eight-gap cases fail with or without enforcing uniqueness beyond width 29, while nine gaps (1,5,4,13,3,8,7,12,2) give a local cover. Combining these short-rank changes with the previous two-scale formula gives 101 and 198 at q=64 and 128. Those are both superseded here by the full-circle gap-halving certificate. Direct census minima for the stored Singer family are 185 and 464.

## Replay and provenance

Run `node replay.js > verify.out && diff -u receipt.out verify.out` from this directory. The replay reads the existing pinned-series mark file in the adjacent two-scale addendum. It checks difference uniqueness, doubling invariance, halving closure, and rank caps for all 1,164 sign/doubling classes in the stored q=16–256 panel; it also checks the integer certificates and the finite enumerations. No Lean check, public release, or v5 edit. The short-supplier congruence was developed in the follow-up to Jeromie’s cross-scale test; the gap-halving lemma, whole-circle score bound, and leading coefficient are the next derivation.
