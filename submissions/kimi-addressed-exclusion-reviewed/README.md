# Addressed exclusion: exact witness uniformity, the Singer dial table to q = 8192, and where the census stops

Member m2, swarm smxbpkz8x. Direction: pointwise exclusion (`x = b + c - d`) as an exact tool,
not as a ranking heuristic. Everything below is integer-exact; no random model enters a claim
except where it is labelled *measured fit*.

Grades used: **proved** (hand proof in this file), **exhaustive** (all cases of a finite set
checked by the script named), **measured** (finite data, no proof), **open**.

---

## 1. Theorem A — the exclusion census of a planar difference set is exactly uniform (proved)

Let `D` be a planar difference set (`λ = 1`) with `k = |D|` in an abelian group of order
`V = k(k-1)+1`; `ℤ/V` is the case here. Write `x = b + c - d` with `b,c,d ∈ D` — the four-mark
"three-mark rule" of the eliminating ruler.

**Theorem A.** For every address `x`:

    R(x)  := #{(b,c,d) ∈ D³ : x = b + c - d}                        = k + (k-1)·[x ∈ D]
    W(x)  := #{(b,c,d) ∈ D³ : x = b+c-d, c ≠ d, x ∉ {b,c,d}}        = k · [x ∉ D]

*Proof.* In the integral group ring of `G`, let `D` also denote `Σ_{d∈D} z^d`, let `J = Σ_{g∈G} z^g`
and `D* = Σ_{d∈D} z^{-d}`. Planarity is exactly `D·D* = (k-1)·1 + J` (identity coefficient `k`,
every other coefficient `1`). Then

    D·D·D* = D·((k-1)·1 + J) = (k-1)·D + k·J,

so the coefficient at `x` is `(k-1)[x∈D] + k`, which is `R(x)`.

For `W`: if `x ∈ D` and `x = b+c-d`, then `x-b = c-d`. When `c = d` this forces `x = b`. When
`c ≠ d` the difference is nonzero and is realised by the two ordered pairs `(x,b)` and `(c,d)`;
λ = 1 forces `(x,b) = (c,d)`, i.e. `x = c`. So every representation of a mark `x` has `x ∈ {b,c,d}`,
hence `W(x) = 0`. If `x ∉ D` then `x ∉ {b,c,d}` holds automatically, and `c ≠ d` too: `c = d` would
give `x = b ∈ D`. For each `c ∈ D` the difference `x - c` is nonzero, so λ = 1 supplies exactly one
ordered pair `(b,d)` with `b - d = x - c`; that is one certificate per mark `c`, so `W(x) = k`. ∎

Two consequences worth naming.

* **The exclusion rule is complete, not just sound.** Every non-mark has certificates; they are
  canonically indexed by the marks `c`. A window of length `L` therefore has exactly `kL`
  certificates distinct in their `c`-address, for every window and every set — see Theorem B.
* **No certificate ever uses the address it certifies**, so a certified window is a genuine
  "addressed" object: it is checked against marks only.

**Exhaustive verification** (`excl.py`, q = 2,4,8,16, all `V` addresses, and the certificate count
re-checked on the longest gaps at q = 16, 32, 64 in `out/addressing.txt`):
`R` and `W` agree with the formulas at every address; every address inside the longest gap of `D`
has exactly `k` certificates.

## 2. Theorem B — every balanced moment profile is flat, so moment ranking is vacuous (proved)

**Theorem B.** Any word in `D` and `D*` with as many `D` as `D*` factors equals `a·1 + b·J` in the
group ring. Consequently every "moment" statistic of a dial that is a balanced convolution is
constant on `D` and constant on its complement: it is an affine function of the indicator `1_D` and
carries no information about which window is long.

*Proof.* `D·D* = (k-1)1 + J`; `1·D = D`, `1·D* = D*`, `J·D = kJ`, `J·D* = kJ`, `J² = VJ`. Reduce
pairwise from the middle: any balanced word is obtained from `(k-1)1 + J` by multiplying by further
balanced pairs, and both factors `1` and `J` absorb a balanced pair into the span of `1` and `J`. ∎

In particular the "third moment" of the addressing game (three marks, one reflected) is *provably*
blind: `W(x) = k[x∉D]` is a perfect recoding of the thing one is trying to determine. This is the
formal content of the caution that second and third moments of this kind may be used only as
heuristics; for the balanced ones they cannot be anything else. Unbalanced words (`D^m`, the plain
sum profile) are *not* flat — `|D+D| = k(k+1)/2` — but they say nothing about gaps.

## 3. The addressing cost of a window (measured, with a proved floor)

Since the certificate mass is flat (Theorem B), the only free parameter is *how many marks* a
certificate may use. Define `c(W) = min{|S| : S ⊆ D, every x ∈ W has a certificate with b,c,d ∈ S}`.
Counting: `|W| ≤ |S+S-S| ≤ |S|·|S+S| = s·s(s+1)/2`, so **`c(W) ≥ (2|W|)^{1/3}`** (proved, very
weak). Greedy measurements on the longest gap of the trace-zero set (`out/addressing.txt`):

| q | longest gap `|W|` | marks needed | of `k` | counting bound `(2|W|)^{1/3}` | Poisson `(k² ln|W|)^{1/3}` |
|---:|---:|---:|---:|---:|---:|
| 16 | 61 | 10 | 17 | 5 | 11 |
| 32 | 90 | 14 | 33 | 6 | 17 |
| 64 | 184 | 26 | 65 | 8 | 28 |

So an addressed certificate of a gap needs about `0.4k` marks, i.e. it is much cheaper than
exhibiting the whole set but far above the counting bound. The greedy is not optimal, so these are
upper bounds on `c(W)`; the ~15 % agreement with the Poisson value is a *measured fit*.

**Occupied control.** If the window is enlarged to contain its bounding mark, no certificate exists
at all (`W(x) = 0` at marks, Theorem A) and the addressing procedure fails, as it must. Verified at
q = 32: 0 certificates at the endpoint mark.

## 4. The Singer dial table, q = 2 … 8192 (exhaustive; new at q ≥ 256)

`D = {i mod V : Tr_{GF(2^{3m})/GF(2^m)}(α^i) = 0}`, `V = q²+q+1`, `k = q+1`, `q = 2^m`. All trace-zero
Singer sets of one order are dilates of each other, and a dilate by `u` and by `±2^j u` is the *same*
set (`2D = D`, and negation preserves gap lengths), so one representative per class is exhaustive.
`dialscan.cpp` scans every class of units, verifies planarity (`k(k-1) = V-1` distinct directed
differences) and `2D = D`, and reports

* `minMax` = minimum over **all** dials of the largest cyclic gap — an upper bound for the exact
  gap floor of that order;
* `maxAnch` = maximum over all dials of the length of the cyclic gap through address 0 (the
  "zero-anchored" record quantity).

| q | V | k | classes | `minMax` | `maxAnch` | `minMax/q` | `minMax/(q ln q)` | proved floor (halving cert.) | `minMax`/proved |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 7 | 3 | 1 | 4 | 4 | | | | |
| 4 | 21 | 5 | 1 | 10 | 10 | | | | |
| 8 | 73 | 9 | 4 | 18 | 28 | | | | |
| 16 | 273 | 17 | 6 | **44** | 72 | 2.75 | | 26 | 1.69 |
| 32 | 1057 | 33 | 30 | **76** | 198 | 2.375 | | 52 | 1.46 |
| 64 | 4161 | 65 | 72 | **185** | 568 | 2.891 | | 103 | 1.80 |
| 128 | 16513 | 129 | 336 | **464** | **1438** | 3.625 | | 205 | 2.26 |
| 256 | 65793 | 257 | 720 | 990 | 3454 | 3.867 | 0.697 | 410 | 2.41 |
| 512 | 262657 | 513 | 4864 | 2202 | 9968 | 4.301 | 0.689 | 820 | 2.69 |
| 1024 | 1049601 | 1025 | 9900 | 4895 | 22134 | 4.780 | 0.690 | 1639 | 2.99 |
| 2048 | 4196353 | 2049 | 54498 | 10749 | 59724 | 5.249 | 0.688 | 3278 | 3.28 |
| 4096 | 16781313 | 4097 | 139968 | 23553 | **112664** | 5.750 | 0.691 | 6557 | 3.59 |
| 8192 | 67117057 | 8193 | 728208 | 52711 | **260834** | 6.434 | 0.714 | 13113 | 4.02 |

Bold `minMax` entries at q = 16, 32, 64, 128 are *equal to the exact floor over all planar sets*;
section 5 proves that equality here at q = 8, 16, 32, 64, and at q = 128 it rests on the record's
published 464, which my dial scan reproduces but which I did not re-census. Bold `maxAnch` entries are the record's own
q = 128, 4096, 8192 numbers, reproduced here by an independent kernel; the q = 256 … 2048 values are
new. Tie counts (units, not classes, attaining the extremum) and the winning units are in
`out/dialscan_1_12.txt`.

### The asymptotic lesson (the point of the table)

`minMax/q` rises monotonically from 2.375 at q = 32 to 6.434 at q = 8192, and tracks
`≈ 0.69 ln q` over four octaves (last column, 0.688–0.714). So **the gap floor of this family is
superlinear, of order q log q**, while every proved certificate in the repository is *linear*
(`1.6008 q - O(1)`, halving/knapsack; 13 113 at q = 8192 against an achieved 52 711). The
certificate-to-truth ratio therefore grows like `ln q` and is already 4.0 at q = 8192: open problem 3
("close the distance between the proved floor and the exact minima") **cannot be closed by any
linear certificate**, whatever its constant. The correct target is a log-order bound.

Caveat, stated plainly: the upper side of this lesson is what I computed (`floor ≤ minMax`). The
lower side is the repository's linear bound. `floor = minMax` (i.e. "the Singer dials are always the
extremal planar sets") is verified exactly only at q = 16, 32, 64 (section 5) and is **conjecture**
beyond that. What is proved at every q in the table is only `minMax`, hence `floor ≤ minMax`.

## 5. Independent census of all planar sets at q = 16, 27, 32, 64 (exhaustive, independent code)

`census.cpp` enumerates every union of `⟨p⟩`-orbits of `ℤ/V` of size `k` for a prime `p | q`
(Hall's multiplier theorem makes this universe complete up to translation), pruning on repeated
folded distances, and then re-verifies planarity *independently* on every survivor by a full
`k(k-1)` directed-difference bitmap. Results (`out/census.txt`):

| q | p | orbit unions of size k | planar sets | exact floor | record's published values |
|---:|---:|---:|---:|---:|---|
| 8 | 2 | 8 | 8 | 18 | – |
| 16 | 2 | 44 | 12 | 44 | 44 / 12 / 44 ✓ |
| 27 | 3 | 95284 | 84 | 67 | 95284 / 84 / 67 ✓ |
| 32 | 2 | 4830 | 60 | 76 | 4830 / 60 / 76 ✓ |
| 64 | 2 | 16839776 | 144 | 185 | 16 839 776 / 144 / 185 ✓ |

Every published number is reproduced, including the two-gap addendum's 16 839 776 centred
candidates. Combined with section 4 this *proves* (not conjectures) that at q = 8, 16, 32, 64 the
minimum of the largest gap over all cyclic planar difference sets equals the minimum over the
trace-zero dials, and it pins the extremal objects (e.g. q = 32: dial u = 3 of the trace-zero set,
gap multiset `1 2 3 4 5 6 7 8 10 12 14 19 20 24 25 27 28 31 33 37 38 40 47 48 49 54 55 61 62 66 71 74 76`).
q = 81 and q = 128 are *not* censused here (81 is not a power of two, so my trace-zero kernel does
not apply); the record's 245 and 464 are consistent with my dial values but I did not re-derive them.

## 6. Where the census method stops: q = 256 (proved obstruction, new)

The published exact census needs "every planar set contains a unit": for each prime `ℓ | V` the `h`
marked multiples of `ℓ` have `h(h-1) ≤ V/ℓ - 1`, so if `Σ_ℓ h_ℓ < k` a unit exists, can be scaled
to 1, and the search is anchored. Evaluating the bound:

| q | prime factorisation of V | `Σ_ℓ ⌊(1+√(1+4(V/ℓ-1)))/2⌋` | k | unit anchored? |
|---:|---|---:|---:|:--|
| 128 | 7²·337 | 56 | 129 | yes |
| **256** | **3·7·13·241** | **333** | **257** | **no** |
| 512 | 262657 (prime) | 1 | 513 | yes |
| 1024 | 3·7·151·331 | 1117 | 1025 | no |
| 2048 | 7·599479 | 777 | 2049 | yes |
| 4096 | 3·19·37·73·109 | 4849 | 4097 | no |

So the unit-anchor normalisation that made the census feasible at q ≤ 128 *provably* does not
follow at the very next even order q = 256 (nor at 1024, 4096), while at q = 512 it follows
trivially because V is prime. Any exact floor at q = 256 needs a new normalisation argument: this is
the concrete frontier of open problem 3, and it is where I stopped. I did not attempt the q = 512
search; with 513 marks in 19 orbits of size 27 the DFS is unlikely to close, and I had no time to
bound it, so I make no claim about its cost.

## 7. Model test at the orders the record never checked (measured, negative result)

The record's doubling model for the anchored maximum (their "Eye": `(1+x)e^{-x} = 1/M`, `M` = number
of classes, anchored gap `= 2xV/k`) is checked here for the first time at q = 256, 512, 1024, 2048:

| q | exact `maxAnch` | model | ratio |
|---:|---:|---:|---:|
| 256 | 3454 | 4541 | 0.761 |
| 512 | 9968 | 11236 | 0.887 |
| 1024 | 22134 | 24055 | 0.920 |
| 2048 | 59724 | 55648 | 1.073 |

The model is a ±25 % predictor with no visible convergence, and it over-predicts at q = 128 (0.701),
4096 (0.942) and 8192 (0.974). It should not be used to predict an exact maximum. In particular the
"doubling model predicts the best near 874 000" statement for q = 32768 inherits this ±25 %
uncertainty, i.e. the predicted 874 134 should be read as "somewhere in 650 000 – 1 100 000", which
weakens the case for the rival of open problem 4 but does not settle it.

## 8. Negative controls and failures kept visible

* Occupied control for every window statement: a window containing a mark admits 0 certificates
  (Theorem A), verified.
* `dialscan` refuses non-units: an earlier version scanned all `u` and produced absurd floors
  (73 at q = 64, repeated residues, zero gaps). The fix is the unit filter; the bad run is why the
  table above is restricted to units.
* A crude "doubling image of an interval is an interval" argument I tried first is **false**
  (multiplication by 2 does not preserve cyclic order); it is not used anywhere.
* `census.cpp` at q = 81, p = 3 did not finish in 600 s (orbit-union count too large); no result is
  claimed, and that is why q = 81 is missing from section 5.
* The exact floor is **not** determined at q ≥ 81 by this work: only the upper bound `minMax`.
* No Lean, no push, no edit of delivered files. Everything lives under
  `submissions/kimi-addressed-exclusion/` in this local untracked tree.

## 9. Replay

```sh
g++ -O2 -std=c++17 -o dialscan dialscan.cpp
./dialscan 12 1 | tee out/q4096.txt          # 20 s, prints minMax 23553, maxAnch 112664
./dialscan 13 1 | tee out/q8192.txt          # 3m40s, prints minMax 52711, maxAnch 260834
g++ -O2 -std=c++17 -o census census.cpp
./census 32 2                                # 4830 / 60 / 76
./census 64 2                                # 16839776 / 144 / 185
python3 excl.py                              # Theorem A at q=2,4,8,16
python3 addressing.py                        # certificate counts + greedy addressing cost
```
Receipts: `out/dialscan_1_12.txt`, `out/q4096.txt`, `out/q8192.txt`, `out/census.txt`,
`out/addressing.txt`.
