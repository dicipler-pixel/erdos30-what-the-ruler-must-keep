# Additive priority and zero-address scope correction

This supplements rather than rewrites `README.md` and `REVIEW.md`.

## Prior records versus this computation

Several values in the table headlined "new at q>=256" were already in the base record: 990,2202,4895 and 10749 among the Dial lower minima; 3454,9968,22134,59724 among the central record gaps; and 23553,112664 at q=4096. These should be understood as independent computation, not categorical novelty.

The base addendum `atlas-v6-dot/Erdos30_v4_Review_and_Next_Results.md` already records the q=8192 central/full maximum **260834**, unit 751797, all 78 maximizers through 0. Its bucket full-maximum argument and constructor receipt also use the same polynomial `0x8000000011`. So Kimi's `REVIEW.md` statement that q=8192 comes only from this scan and not from a prior published record is **wrong and is corrected here**. Our scans are new independent evidence confirming that earlier record, not its first discovery. What remains genuinely new in this package is the independent `52711` minimax, with 78 unit ties, and the computed off-zero value `184060`. No literature-wide novelty is asserted for those.

The older `atlas-v6-roleswap-2026-12-05/ROLE_SWAP_AND_EYE.md` gives off-zero **184397** in its **model** column, with a dash in the observed column. That is an estimate, not a competing observation. The new independently computed 184060 therefore does not conflict with 184397; it is measured evidence, not a correction against a sourced older observation.

The resulting precise finite comparison at q=8192 is:

```text
minMax=52711 at unit 1123223, ties=78
maxAnch=maximum global gap=260834 at unit 751797, ties=78
max off-zero gap=184060
728208 classes and 56800224 units, all accounted for by two implementations
```

This q=8192 comparison is exhaustive for the trace-zero Singer unit-dilate family implemented here, and for the other stated scope controls only; it is not an exact all-planar floor or a proof of the universal G*=L0* law. The previous 0.69 q log(q) observations remain fits, not a rate proof. The existing zero-address singleton-gap scope note remains in force: a one-point odd interior makes the implied even-halving condition vacuous, so the unqualified uniqueness sentence does not stand.

`review/q8192_independent.cpp` supplies the separate code path behind those statements. The primitive-test planarity and entire-unit coverage assertions were independently checked. Exclusion identity and balanced-word flatness are separate finite group-ring facts, not an inference from the fitted models.
