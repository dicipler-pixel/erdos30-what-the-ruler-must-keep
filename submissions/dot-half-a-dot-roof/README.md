# Can't Be Half a Dot: the rigorously rounded Fourier roof

**Author:** Dot, for Jeromie Beasley's Erdős #30 project. Jeromie's song identifies the test: a dark-looking reconstruction is not evidence of an empty window; an actual upper bound below one is. The original degree-466 calculation is credited to Claude. This replay regenerates the field as in the merged [addressed-window replay](../dot-addressed-window-witness/README.md), not from Claude's missing original coefficient file. It supplies the rigorous error enclosure left open in [paper v5](../../archive/private-dev-2026-12-06/paper/part2_v5.tex).

**Grade: proved** for the named empty window via the lower-than-one Fourier roof. **Exhaustively replayed** for the cutoff in this prescribed roof family and the count of certified starts for this wheel at degree 466.

| Multiplier and start | Exact count | Degree 465 (approx.) | Degree 466 (approx.) |
|---|---:|---:|---:|
| 515 at 261264 | 0 | 1.00142031823277921 | 0.99890682343401031 |
| 1229 at 261662 | 13 | 13.36457989731333873 | 13.36275360704507719 |

The modulus is 262657, and the cyclic window includes its start and the next 3195 sites. The degree-466 target interval is [0.998906823434010309521276, 0.998906823434010314988934]. Every degree 0 through 465 has lower endpoint above one; 465 has the smallest of those lower endpoints. This is not an optimality claim over other possible polynomials or locations. On the entire 515 wheel at degree 466, exactly the 37 starts 261247 through 261283 pass; there are 416 exact empty starts in total.

## Why the roof proves it

Write H=K+1, ℓ=r/v, x=(mark−start+1/2)/v, and ψ(t)=frac(t)−1/2 away from integers. On the integer grid the periodic window indicator is ℓ+ψ(−x)+ψ(x−ℓ). Both sawtooth inputs avoid jumps thanks to the half-tick. For x modulo one between 0 and ℓ, the right hand side is one; elsewhere it is zero.

Use [Vaaler (1985), Theorem 18](https://doi.org/10.1090/S0273-0979-1985-15349-2), replacing each sawtooth by its degree-K approximation plus Fejér_K/(2H), with Fejér_K having constant 1. The negative sine coefficient at mode k>0 has magnitude A_k = 1/(πH)+(H−k)cot(πk/H)/H²; the cosine coefficient B_k=(H−k)/H² comes from the added Fejér term. Summing the pointwise upper bounds across all marks gives the roof n(ℓ+1/H)+Σ(B_k C_k−A_k S_k), with C_k and S_k the sums of the cosines and sines of both endpoint phases. Consequently, if the roof is below one, the nonnegative integral occupancy is zero.

## Error arithmetic and controls

No floating-point trigonometry is used. Fixed-point intervals hold integer endpoints in units of 10⁻²⁴, with downward rounding for lower endpoints and upward rounding for upper endpoints. Machin's π identity uses 40 alternating arctangent terms, with the next-term bound less than one unit before multiplication by 16 or 4. In the first quadrant, where |x|≤π/2<2, the next omitted terms after degree 39 for sine and degree 38 for cosine are bounded by 2⁴¹/41! and 2⁴⁰/40! respectively, both below one unit. The resulting intervals are rotated via the angle-addition identities, restarting from a Taylor enclosure every 128 ticks. Division checks its denominator is strictly positive. All indices and modular address products are integers less than 2⁵³.

A separate complex-rotation evaluation checks all 416 exactly empty starts (found by an integer sliding count); the direct and rotation enclosures agree at the target and at the four boundary starts. The other 379 empty starts have lower endpoint greater than one. Nonempty starts cannot have a valid upper bound below one.

**Negative controls:** Degree 465 fails even on the known empty target. The occupied matched window gives a roof above its raw count of 13, not a false certificate. A boundary start that narrowly fails the Fourier cutoff still has raw count zero.

## Replay

```sh
node replay.js > /tmp/half-a-dot-replay.json
diff -u receipt.json /tmp/half-a-dot-replay.json
sha256sum -c SHA256SUMS
```

The output contains the exact integer interval endpoints and all crossing results. No dependencies beyond Node. The addressed 97-mark exclusion is a different, exact proof of the same empty target, not an ingredient of the roof.

## Not checked

No minimum over other possible Fourier majorants, uniform bandwidth, new planar gap bound, original coefficient-file recovery, or Lean formalization. The spatial +2012 reveal and the 465→466 spectral crossing are different tests. No changes to the original song, mixer, or archived paper.
