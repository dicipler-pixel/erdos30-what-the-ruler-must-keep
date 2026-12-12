# Erdős 30 • Nearby orders and four-mark spans
Jeromie Beasley research program | 12 December 2026

## L1. Lower bound

Write h(N) for maximum Sidon size in N integer sites. The [Lean community](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) reports verification of RH. Using its classical prime gap consequence O(√x log x) with x near √N gives a prime q below √N−1 within O(N^(1/4) log N). The q+1 point Singer set has period v=q²+q+1≤N, so h(N)≥√N−O(N^(1/4) log N). This does not give every positive exponent. A [recent explicit constant proposal](https://hexagonmath.org/2611.00992v1) labels itself unchecked and is unnecessary here.

For an order above √N, sort the cyclic marks and continue them periodically as a_i. Remove r consecutive marks. The complementary ruler has q+1−r marks and fits N sites exactly when

    a_(i+r+1) − a_i ≥ v−N+1

for some starting index i. The plus one counts both occupied endpoints. For given r a shortest containing arc always exists with consecutive retained marks, since skipping a mark inside the retained arc cannot improve the optimum.

**Target for Open Math.** For each integer k test N=(k−1)²+1 first. Try every nearby order q≥k−1 and set r=q+1−k. Record the largest sum of r+1 neighboring gaps over all unit dilations, minus v−N+1. A nonnegative result covers every N through k². A negative score for all sampled q is a miss for that search only. Repeat allowing a loss of t marks by increasing r by t. Seek a uniform subpower t. RH supplies a nearby order above k, but gives no guarantee of the gap sum. At q=k+s one needs s+2 neighboring gaps spanning at least (2s+3)k+s²+s sites (substitute v−N+1 directly). 

## L2. Executed finite test

One generated cyclic difference set per prime power through 127, 43 orders. For primes use the orbit of 1 under multiplication by X modulo a cubic, selecting coordinate z=0. Powers use polynomial quotient arithmetic over the base prime, followed by the same orbit method. Every base set passes a direct check of all nonzero modular differences. Scan every unit dilation up to reflection, every cyclic cut and every consecutive retained size ≥2. Compare the best number fitting at each N against the same family with no deletions. No claim of classification of all planar sets or optimal linear rulers.

For 9,570 of 16,129 sizes deletions improve the full-set baseline. Maximum gain 8. At N=13524 the baseline gives 114 and q=125 with four deletions gives 122. A prime-only pilot overstated the peak gain at 13. At 14679 the actual comparison including powers is 126 to 127. Direct witnesses establish h(N)≥ceil(√N) over 1…16129. This finite statement needs no RH. No record or priority claim.

## U1. Information lost by averaging

[OpenAI family 379](https://github.com/openai/math/blob/main/lean/docs/379.md) describes tensor prices using the geometry of shared sites. On a line take the cost to be the span. Our adaptation uses only elementary counting. It does not transfer the VP versus VNP theorem to Sidon sets.

For k sorted marks let P_j sum spans of j-element subsets. Since each triple's span is half the sum of its pair distances, 2P_3=(k−2)P_2. This global triple test always fails to add information. The earlier sliding triple counts can still distinguish rulers because they retain the width threshold.

For consecutive gaps g_i after i marks,

    P_j = Σ_i g_i [choose(k,j)−choose(i,j)−choose(k−i,j)].

For k=6 the weights for j=4 are 10,14,15,14,10. Thus 3P_4=4P_2+10 span−g_3. The pilot's four-mark signal is exactly the central gap once the distances are fixed. The program compares all normalized six-mark Golomb rulers of span ≤40 up to reflection. All 31 noncongruent pairs with matching distance sets differ in P_4. No inference to large k follows. Next test P_4 on nearly feasible dense rulers at equal span and pair sum. Require an inequality that improves the available bound, since distinguishability alone gives none.

## Replay

Python 3.12.16 standard library. Run with assertions enabled. The short check needs only all.json and Verify.py. It checks raw integer marks at every square threshold directly. N=1 uses the singleton. To regenerate from scratch run these in order.

    python SingerCuts.py
    python Powers.py
    python CompareCuts.py
    python Verify.py

Data rows keyed by retained size store [site width, q, deletions, unit, normalized marks]. receipt.txt is the executed comparison and verification output. The first comparison attempt preceded completion of cuts.json and failed on missing input. The final run used all.json and exited successfully. No independent external replay or Lean build was performed.
