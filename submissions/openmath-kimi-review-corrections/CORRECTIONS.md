# Exact correction statements

This is an additive review note at source commit `a594fe1e2e20cefdc32d66147af738b817aeb2c5`, not a replacement for any source README or receipt.

## S1 — odd through-zero addresses

The singer package's Lemma 1(3) considers a gap `(-B,A)`, with odd positive endpoints and `L0=A+B`, in a doubling-invariant set omitting zero. Its count of odd interior integers should be

```
(A-1)/2 + (B-1)/2 = L0/2 - 1.
```

A concrete planar example is `E={1,2,4}` modulo 7. The through-zero gap runs from 4 to 1, so `A=1,B=3,L0=4`. Its interior is `{-2,-1,0}`, with only `-1` odd. The printed count `L0/2=2` is false; `L0/2-1=1` is right. Excluding an ordinary gap's `L0-1` interior addresses therefore requires a ratio `(L0-2)/(2(L0-1))` for the odd constraints, not exactly `1/2`. The limiting one-half mechanism is unchanged. `independent_checks.py` tests the formula for every odd `A,B<=31` and checks the example's planarity.

## S2 — singleton and empty interiors

The source REVIEW's singleton counterexample is valid: modulo 21, `E={3,6,7,12,14}` is planar and doubling-invariant and omits zero. Its gap from 12 to 14 has interior `{13}`; the halving implication is vacuous without containing zero. The same set has adjacent marks 6 and 7, whose empty interior is another vacuous counterexample to an unqualified uniqueness statement.

The repair for a **genuine gap** is `|I|>=2`. If `I` contains zero, there is nothing to show. Otherwise its nearest-to-zero integer has magnitude `a>=2`. Its first even integer has magnitude at most `a+1`. Halving that even integer by hypothesis gives another member of the interval whose magnitude is at most `(a+1)/2<a`, contradicting minimality. This reasoning uses the complete integer interval between two consecutive marks, not an arbitrary subset of an interval.

Long-gap conclusions and the numerical extrema do not depend on the false unqualified uniqueness clause.

## S3 — which gap mean is being computed

The code computes `sum(g^2)/v` per dial. That is a length-biased mean (a following-gap mean when marks are assigned the ordinary next-gap convention).

For strict-interior sampling, a length-`g` gap has `g-1` eligible addresses. The all-address mean is

```
sum_g g(g-1)/v = (sum_g g^2-v)/v,
```

and conditioning on nonmarks divides the numerator by `v-k`. At `E={1,2,4}`, the code statistic is 3, while these strict-interior means are 2 and 7/2. Thus the precise prose choice must be separated from the code's length-biased quantity. The exact rationals already printed in the receipt are not thereby corrupted. Calling the observed ratio a proved limit would require a separate asymptotic argument.

## L1 — three labelled extremal counts

The independent unpruned product search enumerates every vector of `H` positive integers in `[1,L]`, forms all consecutive sums, and compares the resulting sorted label list with `1..L`. It finds:

| `(L,H)` | table's count | independently enumerated count |
|---|---:|---:|
| `(3,2)` | 1 | 2 |
| `(9,4)` | 2 | 4 |
| `(13,5)` | 2 | 4 |

At `(3,2)`, the two vectors are `(1,2)` and `(2,1)`. The underlying `labcover` search also returns 4 at the latter two positive cases, with `capped=0`. The one-step empty results at `(7,3),(10,4),(14,5)` are checked independently as well. This does not change which `L` has a cover, the `Lam` boundaries, the listed representatives, or any row cap. The `h=11` count remains only a lower bound, as the source table says.

## A1 — the displayed addressed-counting argument

For a set `S` of size `s>=1`, the displayed argument gives

```
|W| <= |S+S-S| <= |S| |S+S| <= s^2(s+1)/2 <= s^3.
```

Consequently a minimum covering-cardinality `c(W)` satisfies `c(W) >= |W|^(1/3)`. It assigns a value to `s^2(s+1)/2`, not to `s^3/2`; it does not by itself give the desired implication `2|W| <= s^3` or `c(W) >= (2|W|)^(1/3)`. The `s>=1` comparison used for the weaker bound is explicitly checked in the text, not silently treated as a proof of the stronger one.

This is a gap in a lower-bound proof, not a counterexample to the stronger inequality or to the displayed greedy witnesses. It doesn't affect the greedy upper bounds, exclusion identities, Singer extrema or planarity checks. At window sizes 61, 90 and 184, the weaker integral lower bounds round up to 4, 5 and 6. Any stronger retained statement must name its additional mathematical input.

## What is unchanged

The corrections above do not negate the direct planarity tests, integer rank-halving DP maxima, labelled boundary exclusions or largest-gap floors. `independent_checks.py` independently obtains the `k=17` maxima 252, 267 and 275 at caps 26, 27 and 28, and exhaustive census minima 18, 44, 67 and 76 through `q=32`. `independent_census64.cpp` independently obtains 185 at `q=64`. These comparisons establish the correction's limited mathematical scope; they do not manufacture any new larger census or planar realization.
