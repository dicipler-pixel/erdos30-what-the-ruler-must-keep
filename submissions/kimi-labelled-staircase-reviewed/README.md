# The labelled staircase to L = 47, and the 1.5 q ceiling of the row-sum floor

Work package `kimi-labelled-staircase`, member `m4`, swarm `smxbpkz8x`, 6 Dec 2026.
Target of `OPEN_PROBLEMS.md` #2 ("labels against the square root") and of the
cap table used by `archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot`.
Nothing here is a claim about Erdos #30, about optimality of the gap floor, or about
realizability of a relaxation witness on a perfect difference circle.

## 0. Results in one place

**R1 (exact, finite exhaustive computation).** In the labelled short-gap relaxation the exact
least number `s(L)` of short gaps that supply every length `1..L` exactly once is

| L | 1 | 2-3 | 4-6 | 7-9 | 10-13 | 14-18 | 19-21 | 22-28 | 29-37 | 38-45 | 46-47 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s(L) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |

i.e. `Lam(h) := max{L : s(L) <= h} = 1, 3, 6, 9, 13, 18, 21, 28, 37, 45, 47` for `h = 1..11`.
The record this replaces stopped at L = 26 (receipt of `atlas-labelled-integer-floor-dot`);
`OPEN_PROBLEMS.md` still says L = 22. **The 8-gap level does not end at 26.** Its boundary is 28:
the published witness `0 2 10 24 25 29 36 42 45`, which the addendum reported as the L = 26
witness, is in fact a cover of `1..27` (`29-2 = 27`), so that line was the first witness found
and not a boundary. Levels 9, 10, 11 (L = 29..37, 38..45, 46..47) are new.

**R2 (proved).** The labelled caps can enter a largest-gap floor only through one inequality,
and that inequality has leading constant `3q/2` for **every** valid cap sequence. Hence no
further refinement of the labelled staircase can certify `G >= (3/2 + eps) q`, while the halving
method already proves `c* q = 1.6008... q` and the exact minima at q = 32, 64, 81, 128 are
`76, 185, 245, 464` = `2.375 q, 2.89 q, 3.02 q, 3.625 q`. So the staircase route cannot close
the gap; its remaining use is finite integer gains (R3). Section 5 has the statement and proof.

**R3 (finite computation, conditional on the prior envelope).** Substituting the three new levels
into the same panel code raises **26 further prime-power bounds by one** (43 gains in total on the
panel through 32768, against the published 17). Section 6 lists them.

**R4 (measured, not proved).** For all L <= 47 the measured `s(L)/sqrt(L)` lies in `[1.41, 1.72]`
and shows no upward trend (it is `1.71, 1.67, 1.62, 1.62` at the four most recent level starts).
So "does `s(L)` grow faster than `2 sqrt(L)`?" is answered **no on the entire computed range**, and
the honest reading is `s(L) = (1.5 +- 0.15) sqrt(L)`. No asymptotic theorem is claimed.

## 1. The object, and the two laws it obeys

A **labelled cover of 1..L by runs** is a finite family of runs, a run being a finite sequence of
positive integer gaps; the multiset of all interval sums (sums of consecutive gaps inside a run)
that are `<= L` must be exactly `{1,...,L}`, each value once. That is the relaxation of
`atlas-labelled-suppliers-dot` / `atlas-labelled-integer-floor-dot`: for a planar perfect
difference set of order q, cutting the circle at any gap > L turns the unique directed supplier of
each length `d <= L` into an interval of one run, and no length can be supplied twice.

**Law 1 (deletion).** A gap `> L` supplies nothing and every interval through it exceeds L. So a
cover with s gaps and a gap > L gives a cover with s-1 gaps. For "does a cover with at most s gaps
exist" we may therefore restrict every gap to `[1,L]`. *(proved; this is what makes the search
finite)*

**Law 2 (capacity).** A run of p gaps has p+1 marks and at most `C(p+1,2)` intervals; a ruler of s
gaps has `C(s+1,2)`, and `sum_j C(p_j+1,2) <= C(s+1,2)` with equality iff there is one run. Hence
`L <= C(s+1,2)`: **`s(L) >= (sqrt(8L+1)-1)/2`**. If a partition of s satisfies
`sum_j C(p_j+1,2) = L` the cover is **saturated**: every run must realize *all* of its intervals,
so every run is a Golomb ruler (all its differences distinct) whose differences are all `<= L`.
In that case the run of p gaps has p+1 marks and span `<= L`, so a minimum-span Golomb value
`G(p+1) <= L` is necessary. *(proved; this is the reduction used in section 3)*

**Law 3 (cap transfer).** For a planar perfect difference set of order q, v = q`^2`+q+1, k = q+1,
let `g_1 <= ... <= g_k` be its cyclic gaps (they are distinct positive integers summing to v).
If `L < v` and `s(L) = j` then `g_j <= L`. *Proof.* If `g_j > L`, at most `j-1` gaps are `<= L`, so
the cover of `1..L` uses at most `j-1` gaps, i.e. `s(L) <= j-1`. So
`g_j <= A_j := min{L : s(L) >= j}`, vacuous when `A_j >= v`.
The caps `A_j = min{L : s(L) = j}` are the "prefix" of the addendum's table; R1 extends them to
`A = (1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46, ...)`, the first eight being exactly the published
`prefixNew`.

**Law 4 (monotonicity).** Ignoring label L keeps every length `1..L-1` supplied exactly once, so
`s` is nondecreasing in L and `g_j <= A_j` is the sharpest statement of this shape.

## 2. Exact values (R1): what was computed and what it costs

Solver: `labcover.cpp` (one file, no dependencies). It walks the marks of a run left to right,
tracks the used labels in a 64-bit mask, and prunes with Law 2 plus the spatial bound "a placed mark
at `c` can still meet at most `min(r, L-(end-c))` of the r future marks". `count` mode enumerates
*all* covers of `1..L` (so `found=0` is a proof of non-existence at that budget); `near L h m`
searches runs that supply `L-m` of the labels; `golomb.cpp` decides Golomb span questions.

Validation against numbers published in the repository (this is the load-bearing check that the
search, the pruning and the run/relabel bookkeeping are right):

| check | this code | published |
|---|---|---|
| covers of `1..22` by 7 gaps | `found=0 nodes=249887` | `{"L":22,"s":7,...,"nodes":249887}` in `atlas-labelled-integer-floor-dot/replay.js` |
| covers of `1..19` by 6 gaps | `found=0 nodes=14298` | `{"L":19,"h":6,...,"visited":111195}` and `solve` line `nodes:14298` |
| covers of `1..14` by 5 gaps | `found=0 nodes=2057` | `{"L":14,"s":4,...,"nodes":2057}` |
| covers of `1..22` by 8 gaps | `found=34` | `atlas-run-solid-2026-12-06/covers22.txt` has exactly 34 vectors |
| 7-gap vectors covering 21 of 22 labels | `found=34` | run-solid census `"21: 34`" |
| covers of `1..18` by 6 gaps | `found=4` | consistent with `{"L":18,"min":6}` |
| staircase for L <= 26 | identical | `atlas-labelled-integer-floor-dot/receipt.out` |

Both node counts that are published are reproduced **exactly**, and so is the 34-cover census.

### Level values and their boundary certificates

For each level the table gives the extremal cover (marks), the count of extremal covers found, and
the run partitions that could still reach `L = Lam(h)+1` (Law 2); every listed partition was
refuted, which is what makes `Lam(h)` exact.

| h | Lam(h) | extremal marks | #covers at Lam | partitions with capacity >= Lam+1 | refutation |
|---|---|---|---|---|---|
| 1 | 1 | 0 1 | 1 | (1) | direct |
| 2 | 3 | 0 1 3 | 1 | (2) | direct |
| 3 | 6 | 0 1 4 6 | 2 | (3) | direct |
| 4 | 9 | 0 2 7 8 11 | 2 | (4) | `count 10 4` = 0 (335 nodes) |
| 5 | 13 | 0 1 4 10 12 17 | 2 | (5) | `count 14 5` = 0 (2057) |
| 6 | 18 | 0 5 7 13 16 17 31 | 4 | (6) | `count 19 6` = 0 (14298) |
| 7 | 21 | 0 4 5 17 19 25 28 35 | 2 | (7),(6,1) | `count 22 7` = 0 (249887); (6,1) capacity 22 saturated -> needs `G(7) <= 22`, `golomb 7 22` = 0 (4051); also `multi 22 7` = 0 |
| 8 | 28 | 0 7 10 16 18 30 31 35 57 | 6 | (8),(7,1) | `count 29 8` = 0 (2418278); (7,1) capacity 29 saturated -> `golomb 8 29` = 0 (24082); also `multi 29 8` = 0 |
| 9 | 37 | 0 16 17 28 36 42 46 49 51 73 | 2 | (9) only | `count 38 9` = 0 (19261890) |
| 10 | 45 | 0 18 19 22 31 42 48 56 58 63 91 | 2 | (10),(9,1) | `count 46 10` = 0 (218999301); (9,1) saturated -> `golomb 10 46` = 0 (896879) |
| 11 | 47 | 0 2 6 24 29 40 43 55 68 75 76 85 | >=1 | (11),(10,1),(9,2) | `count 48 11` = 0 (5798278203); `near 48 10 1` = 0 (238327417); (9,2) saturated -> `golomb 10 48` = 0 (1320349) |

For h = 9..11 the capacity list is exhaustive by computation over all partitions of h (`replay.sh`
regenerates it); e.g. for h = 11 the partitions reaching 48 are only (11) [66], (10,1) [56] and
(9,2) [48], because (9,1,1) reaches 47 and (8,3) reaches 42.

Census (all covers, single run, gaps in `[1,L]`; a mirror pair counts twice):

| h | L = ... | counts |
|---|---|---|
| 6 | 18, 19 | 4, 0 |
| 7 | 21, 22 | 2, 0 |
| 8 | 21, 22, 23, 24, 25, 26, 27, 28, 29 | 100, 34, 24, 14, 12, 10, 10, 6, 0 |
| 9 | 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 40, 22, 10, 6, 6, 6, 6, 4, 2, 0 |
| 10 | 38, 44, 45, 46 | 14, 2, 2, 0 |
| 11 | 45, 46, 47, 48 | >=1, >=1, >=1, 0 |

The extremal covers are mirror pairs except at h = 8, where there are 3 pairs. Spans of the
extremal covers: 11, 17, 31, 35, 57, 73, 91, 85 for h = 4..11; all lie in `[2L-1, 2L+1]` for
h = 8, 9, 10 (`57 = 2*28+1`, `73 = 2*37-1`, `91 = 2*45+1`), i.e. the extremal labelled covers are
two clusters separated by one long gap. That is a measured pattern, not a theorem.

## 3. Growth of the staircase (R4, measured)

`Lam(h)` against `C(h+1,2)` (the pair count of Law 2), and the ratio that decides #2:

| h | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lam(h) | 1 | 3 | 6 | 9 | 13 | 18 | 21 | 28 | 37 | 45 | 47 |
| C(h+1,2) | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 | 45 | 55 | 66 |
| waste | 0 | 0 | 0 | 1 | 2 | 3 | 7 | 8 | 8 | 10 | 19 |
| rho = Lam/C | 1 | 1 | 1 | .90 | .87 | .86 | .75 | .78 | .82 | .82 | .71 |

`s(L)/sqrt(L)` at the first L of each level (h = 4..11): `1.63, 1.58, 1.60, 1.71, 1.67, 1.62, 1.62`
(and `2sqrt(L)` would be `2.83` downwards). The pair-count floor is `sqrt(2) = 1.414`.
Conclusion (measured): on `L <= 47` the labelled staircase is nowhere near `2 sqrt(L)`; the natural
conjecture is `s(L) = Theta(sqrt(L))`; whether the constant tends to `sqrt(2)` (waste `o(h^2)`) or
settles near `rho = 0.75` (`s ~ 1.63 sqrt(L)`) is **open**, and the waste sequence above does not
decide it. `rho > 1/4` throughout, so the answer to #2 on all computed values is no.

## 4. The ceiling theorem (R2, proved)

Fix q, v = q^2+q+1, k = q+1. Suppose `g_1 <= ... <= g_k` are the cyclic gaps of a planar set, so
`v = sum g_j`, and suppose caps `g_j <= A_j` are available for `j <= M` (Law 3 gives
`A_j = min{L : s(L) >= j}`, and any such cap satisfies `A_j >= C(j,2)+1`, because `j-1` gaps can
supply at most `C(j,2)` lengths). The only way caps become a floor is

    v = sum_j g_j <= sum_{j<=M} A_j + (k-M) G - C(k-M,2)
    =>  G >= (v - sum_{j<=M} A_j + C(k-M,2)) / (k-M) =: B(M).

**Proposition.** `max_{1<=M<k} B(M) <= (3/2) q + (1/3) sqrt(q) + O(1)`, and the maximum is attained
in the limit by the *smallest admissible* caps `A_j = C(j,2)+1`. Hence **no staircase, however
refined, certifies more than `1.5 q + O(sqrt(q))` from this inequality.**

*Proof sketch.* `B(M)` is decreasing in every `A_j`, so the largest value over all admissible cap
sequences uses `A_j = C(j,2)+1`; then `sum_{j<=M} A_j = C(M+1,3) + M`. Put `M = t sqrt(q)`:
numerator `= 1.5 q^2 - (t + t^3/6) q^{3/2} + O(q)`, denominator `= q (1 - t q^{-1/2} + O(1/q))`, so
`B = 1.5 q + sqrt(q) (t/2 - t^3/6) + O(1)`, maximised at `t = 1` giving `1.5 q + sqrt(q)/3`.
Exact integer check (`floor_panel.py`): with `A_j = C(j,2)+1` the bound is `155, 1512, 15035,
1500335, 150003335` at `q = 10^2, 10^3, 10^4, 10^6, 10^8`, against `1.5 q + sqrt(q)/3 = 153.3,
1510.5, 15033.3, 1500333.3, 150003333.3`. With the published pair-count caps `A_j = C(j+1,2)` the
same computation gives `154, 1511, 15034, ...`, also `1.5 q + sqrt(q)/3 + O(1)`. QED.

Numeric forget-me-not: at q = 32, 64, 81, 128 the caps in force give `52, 100, 126, 197` (section 6),
the ceilings are `1.5 q = 48, 96, 121.5, 192`, the proved halving bound is
`c* q = 51.2, 102.5, 129.7, 204.9`, and the exact minima are `76, 185, 245, 464`. The labelled route
is therefore dominated by halving asymptotically, and is 24..270 short of the exact minima; the
missing ingredient is supply-side structure (which pairs can coexist), not more labels.

## 5. Finite panel gains (R3, conditional)

`floor_panel.py` is a faithful port of the panel code of
`atlas-labelled-integer-floor-dot/replay.js` (the `priorCaps` / `hbound` / `twice` two-scale
envelope of e263484, the max over j of `floor((v - sum_{i<=j} C_i + C(k-j,2))/(k-j))`). It
reproduces the published table exactly: prior prefix `(1,2,4,7,11,16,21,28,36,45,55)`, labelled
prefix `(1,2,4,7,10,14,19,22,...)`, 3590 prime powers, **17 gains**, and the same 17 `q` values.
Injecting the three new levels (`A_9 = 29, A_10 = 38, A_11 = 46`) gives **43 gains**; the 26 that
were not previously claimed are

    47, 49, 97, 101, 103, 107, 109, 173, 179, 181, 269, 271, 379, 503, 643, 977, 1171,
    1847, 2381, 2383, 5189, 7993, 9059, 11393, 12659, 14683

each raised by exactly one (e.g. q = 47: 74 -> 75; q = 2381: 3589 -> 3590; q = 14683:
22067 -> 22068), with the maximizing prefix index j between 10 and 127. **Scope:** these numbers
inherit the validity of the prior two-scale envelope at e263484, which this package reproduces but
does not re-derive; the only new input is Laws 1-4 and R1. At q = 32 (the one order where the
published addendum raised the exact order-q bound, 51 -> 52) nothing changes.

## 6. Files, replay, limits

    labcover.cpp   exact labelled-cover search: count | first | near | ncount | multi L s [cap]
    golomb.cpp     exhaustive Golomb-span decision (k marks, span <= S)
    verify.py      independent witness checker + negative controls (pure enumeration of intervals)
    floor_panel.py the two-scale envelope port and the R2/R3 numbers
    witnesses.json 22 cases: the 11 extremal covers and the 11 negative controls at L+1
    replay.sh      fast replay (default) and full replay (FULL=1, about 25 min of CPU)

`bash replay.sh` rebuilds both binaries, re-checks all 22 witnesses, re-runs the seven published-number
validations, and re-runs the R2/R3 numbers. `FULL=1 bash replay.sh` additionally re-runs the 21
exclusion searches at the level boundaries (node counts and wall times in section 2's table).
`receipt.out` is the recorded output of the fast replay.

**Limits.**
* Every exact statement here is about the labelled *relaxation*. A relaxation witness need not be
  realizable on a perfect difference circle, and no witness here is claimed to be.
* No asymptotic theorem for `s(L)`; section 3 is data.
* The h = 11 extremal count (`>= 1`) was not enumerated; only the boundary search at L = 48 is a
  proof of non-existence.
* `Lam(12)` is open; `s(48) >= 12` is all that is known here.
* The 26 new panel gains rest on the e263484 envelope (section 5).
* All searches are deterministic; node counts are given so that a rerun can be compared exactly.
