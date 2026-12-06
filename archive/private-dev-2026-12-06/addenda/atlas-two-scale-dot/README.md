# The Atlas L/2L probe: a two-sided capacity bound for planar Singer gaps

The Atlas map proposed counting suppliers in windows L and 2L together. This proves a stronger **universal** largest-gap floor for cyclic planar difference sets:
```text
G >= (3/2)q + [(5 - 2 sqrt(2))/6] sqrt(q) - O(q^(1/4)).
```
The square-root coefficient is **0.3619288…**, versus **0.3535534…** for the prior one-sided capacity bound and **1/3** in the v4 short-run argument. This is a stronger asymptotic coefficient, not an additional integer improvement on the finite table below. It still says only that G is at least linear in q, not that G/q diverges or that the Erdős #30 exponent changes.

## What the second scale actually keeps

Take L with 2L<v, where v=q²+q+1. Mark a gap “short” if its length is at most L. If some gap is long, cut there and split the short gaps into maximal runs of t₁,t₂,… gaps. Put s=Σtᵢ. Every integer d=1,…,L has exactly one directed supplier. Its arc lies wholly in one run of short gaps. On a run with t gaps index its t+1 marks by i=0,…,t. Make an edge for a pair of marks at distance at most L, and count the edges in all runs. There are exactly L edges.

Let H bound h(L+1)−1, and let K bound h(2L+1)−1. The classical distinct rank-span count gives H=√L+O(L^(1/4)) and K=√(2L)+O(L^(1/4)). For a direct proof of these estimates, on n marks in span A take the M=rn−r(r+1)/2 differences of ranks 1 through r. Their sum is both at least M(M+1)/2 (distinct positive integers) and at most Ar(r+1)/2 (each gap occurs at most r(r+1)/2 times). Take r of order A^(1/4); the case n≤r is harmless. Here h(X) is maximum size of a Sidon set on X consecutive integer sites.

No mark can have more than H such neighbors to the left, or H to the right. But both sides share **one** 2L-window centered at the mark, with at most K neighbors in total. Thus the degree at i is at most
```text
min(K, min(i,H) + min(t-i,H)).
```
This is the extra constraint. Treating the left and right windows as independent double-books suppliers at the same address. The circle lifts consistently for this test because 2L<v. Each lifted subset is an ordinary Sidon set.

## Exact integer bound and its asymptotic form

Assume H≤K≤2H; for the finite bounds we can replace the supplied K by min(2H,max(H,K)), since the one-sided counts also cap the degree by 2H. The edge bound F(t) is half the sum of the degree upper bounds. Its exact doubled value is:
```text
t <= H:        2F(t) = t(t+1)
H <= t <= K:   2F(t) = 2Ht - H(H-1)
K <= t:        2F(t) = (t+1)K - (K-H)(K-H+1).
```
The first two ranges sum the one-sided rank caps. In the last range, relative to degree K, only the two end strips lose neighbors. On each end the deficits are K−H,K−H−1,…,1. The control code checks the formulas at both shared endpoints and against the literal degree sum.

For finite calculations, bound ΣF(tᵢ) by s times max_{1≤t≤s} F(t)/t. In the first two ranges the ratio is nondecreasing. In the last it has the form a+b/t and hence is monotone. So only t=s and t=min(s,K) are needed. This avoids guessing that an arbitrary fragmented run is equivalent to one connected run.

For the asymptotic argument put x=t/√L. Divide F(t) by L and replace H and K by their leading terms. The resulting function is
```text
f(x) = x²/2                                  (0 <= x <= 1)
     = x - 1/2                               (1 <= x <= sqrt(2))
     = x/sqrt(2) - (sqrt(2)-1)²/2            (x >= sqrt(2)).
```
The error per run is O(t L^(1/4)): changing either cap changes each summand by O(L^(1/4)), and replacing the integer sums by integrals costs O(t) (a bounded-slope sum with endpoint terms of size at most t). This error also follows by integrating the caps at real values √L and √(2L) before choosing the discrete cuts. The ratio f(x)/x is nondecreasing on x>0, including across the two joins. Therefore Σf(tᵢ/√L)≤f(s/√L), exactly the step that permits fragmented runs. This gives
```text
L <= L f(s/sqrt(L)) + O(s L^(1/4)).
```
If s>2√L the next lower estimate is automatic. Otherwise divide by L and use the increasing slope near the unique solution f(λ)=1, namely **λ=5/√2−2**. Hence s≥λ√L−O(L^(1/4)). If every gap is short, the same estimate is automatic for L=O(q), the only range used next.

Inverting gives g_(j)≤j²/λ²+O(j^(3/2)) for j=O(√q), where gaps are in increasing order. Distinctness comes from the planar difference property. Sum the first s gaps using this inequality. Sum the remaining k−s gaps using the fact that distinct integers at most G sum to at most (k−s)G−C(k−s,2). With s=t√q+O(1), k=q+1, and total circumference q²+q+1, the resulting coefficient is
```text
t/2 - t³/(3λ²).
```
Choose t=λ/√2 to obtain λ/(3√2)=(5−2√2)/6. The errors from summing j^(3/2) and dividing by k−s are O(q^(1/4)).

## Replay, negative results, and the supplied map

```sh
python3 two_scale.py
python3 replay_raw.py
```

- **25,596** exact controls compare the finite formulas and envelope to the literal degree sum.
- **10,463** raw (dilate, L) checks on q=16,32,64,128,256: count all short supplier arcs, independently slice the runs, and test the two-sided upper bound. All agree. The JSON input is the pinned small-dilate fixture from ruler v4.
- With the elementary local bound, two-sided and one-sided checks give the **same final integer floor** at the twelve tabulated powers q=16…32,768. Examples: both 3,089 at q=2,048, both 24,621 at 16,384, both 49,216 at 32,768. The proof improves the asymptotic term, not those integers. A tighter local h bound or a joint condition across multiple nearby centers is a separate next test.
- A wording correction to the Atlas map: the **signed** adjacent-gap rank change ΔR already sums to zero around a loop. It is the change of a state function. The **unsigned** number of wall reversals is not a state function, and ΔR alone is not the physical span change. The missing term for the span is ΔS. Neither the unsigned reversal count nor the gap-cap proof requires a physical metric or a replacement IQGT.
- The q=32,768 off-zero rival remains unchecked by this work. No paper version, previous commit, or Atlas card was overwritten.

Related source: [the prior Atlas addendum and ordered proofs](../atlas-v6-dot/README.md). This note develops the L/2L transfer; it is an analytic proof and a finite replay, not a Lean build.
