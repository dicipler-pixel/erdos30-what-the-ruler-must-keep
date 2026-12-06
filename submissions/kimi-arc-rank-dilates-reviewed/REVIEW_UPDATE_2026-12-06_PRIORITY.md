# Additive priority and scope correction

This note supplements `README.md` and `REVIEW.md` without rewriting the delivered report.

The values 990, 2202 and 4895 (for q=256,512,1024) were already tabulated in common-base `paper/erdos30_ruler_v1.tex` (the "least G" column) and in the subsequent paper v5. The correct description is **independent exact recomputation over the trace-zero Singer unit-dilate family**, not first discovery of these exact values. This package remains useful as a separate field implementation and a census receipt. No authorship or discovery-priority inference is made from commit dates alone.

The Singer computations must not be silently converted into all-planar minima beyond the complete all-planar censuses actually supplied. An independent full planar census at q=128 now independently reproduces 672 normalized planar sets and exact minimum 464, two winners, matching the published value and strengthening that particular control. No analogous censuses at higher q are claimed here.

The two universal finite arc-sum facts and the block/rank proof remain as previously checked. The older constant-neutrality claim is withdrawn. Both exact leading constants have been labelled separately: `c* = (192 sqrt(5246)-12320)/991`, the positive root of `991*c^2+24640*c-41984=0`, not the older banded-score value. Finite rank changes are not proof of a new asymptote; see `../kimi-ranked-halving-k129-reviewed/` for the distinct exact finite example where the first ranked-inventory cap is 210.
