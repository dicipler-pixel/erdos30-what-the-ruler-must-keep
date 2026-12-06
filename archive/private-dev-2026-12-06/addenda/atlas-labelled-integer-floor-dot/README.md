# Exact distance labels lift the finite planar gap floor

**Result.** At order \(q=32\), every planar perfect difference set in \(\mathbb Z/1057\mathbb Z\) has a largest cyclic gap \(G\ge52\), up from the preceding method's integer lower bound 51. On the test panel of prime powers through 32,768 the same substitution raises 17 lower bounds by one. These are statements about a finite, reproducible lower bound, not about optimality, the asymptotic exponent, or the Erdős #30 prize bound. The prior Singer census gives an actual minimum largest gap of 76 at q=32; that census is not rerun by this addendum.

## Why labels transfer to the circle

In a planar perfect difference set of order q, k=q+1 marks lie on v=q²+q+1 sites. Every residue from 1 to v−1 is supplied by exactly one ordered pair. Thus the k successive gap lengths are distinct. For an integer L<v, if any gap is longer than L, cut at such a gap and split the gaps into runs of lengths ≤L. A directed arc of length d≤L cannot pass a longer gap, so d is supplied by a contiguous subword of one of those runs, and is supplied exactly once across all runs. Forget every condition except this exact short-label cover; that is a relaxation. If no gap exceeds L, all k gaps are already short. We use rank conclusions only when the listed rank exists and L<v.

The extension of the [prior labelled proof](../atlas-labelled-suppliers-dot/README.md) finds the minimum total number of gaps in this relaxation:

| L | 1 | 2–3 | 4–6 | 7–9 | 10–13 | 14–18 | 19–21 | 22–26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |

The minimum is nondecreasing in L: from a cover through L, remove every gap of length L and split the runs there, then ignore label L. Any subword straddling a removed gap has length at least L, so all smaller labels are preserved. This lets the main enumeration start its budget from the previous minimum. A run of h gaps has at most h(h+1)/2 suppliers, which prunes impossible integer partitions of the budget. Each new integer endpoint is checked for repeated labels across all runs. If r gaps remain in the present run, then at most r(r+1)/2 new short spans start at or beyond the current endpoint; a previous endpoint at distance d can contribute to at most min(r,max(0,L−d)) later endpoints, since increments are positive integers. Adding the full pair capacities of later runs gives a safe pruning bound. Run witnesses are then checked by direct subtraction.

For L=19 with six gaps, any split has at most 16 suppliers, so a single run is the only case. For L=22 with seven gaps, only a single run and a 6+1 split can supply enough pairs. The latter would require all 21 pairs of the six-gap run to have distinct short lengths. A separate gap-vector enumerator checks these three exclusions, without the positional supplier pruning, and checks two positive controls. The committed receipt records counts and witnesses. These are executable integer certificates; no Lean check is claimed.

## The one-line gain

The first eight sorted gaps satisfy the componentwise upper bounds (1,2,4,7,10,14,19,22), summing to 79. With 25 remaining distinct gaps no greater than G, their sum is at most 25G−(0+⋯+24)=25G−300. Therefore 1057≤79+25G−300, i.e. 25G≥1278, so G≥52. If G≤51, the circle falls three sites short. The old finite two-scale program returned 51, using nine small gaps. The new eight-gap proof can be read and replayed independently of that prior program.

## Prime-power comparison

This reproduces the finite integer two-scale envelope at [e263484](https://github.com/dicipler-pixel/periodic-primes-private/commit/e263484a20f03f1f4236dc0ff3e9c4491d4949d4) and changes only the applicable short-gap upper bounds. The maximizing tested rank may change. This panel has 3590 prime powers; 32 is the only power of two that moves. No raised bounds outside the tested panel are asserted.

| q | Prior bound | Labelled bound | Prefix used for labelled bound |
|---:|---:|---:|---:|
| 23 | 37 | 38 | 8 |
| 25 | 40 | 41 | 8 |
| 32 | 51 | 52 | 8 |
| 53 | 83 | 84 | 9 |
| 59 | 92 | 93 | 10 |
| 61 | 95 | 96 | 10 |
| 113 | 174 | 175 | 13 |
| 277 | 422 | 423 | 19 |
| 383 | 582 | 583 | 21 |
| 647 | 980 | 981 | 27 |
| 1381 | 2085 | 2086 | 39 |
| 1607 | 2425 | 2426 | 42 |
| 1849 | 2789 | 2790 | 45 |
| 4013 | 6042 | 6043 | 67 |
| 9619 | 14463 | 14464 | 103 |
| 15391 | 23130 | 23131 | 130 |
| 28949 | 43483 | 43484 | 178 |

## Replay and version handling

From this directory: `node replay.js > verify.out && diff -u receipt.out verify.out`. No dependencies beyond Node. This is a new additive record following v5 §10 (PDF/HTML/TeX unchanged); the earlier claim of no integer gain describes the prior tests only. Do not infer that a locally admissible witness is realizable on a perfect difference circle. The next finite test worth trying is to impose joint restrictions on *which short gaps can coexist*, rather than bounding each sorted gap separately.
