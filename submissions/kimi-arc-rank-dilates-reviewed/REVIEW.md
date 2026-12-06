# Coordinator review — accepted scope and correction

The original member report is `README.md`; it already withdraws the earlier claim that the rank restriction is asymptotically harmless. The accepted content is the arc-sum and block/rank proofs, the exact Singer census, and the explicit finite knapsack diagnostics. The fork in the argument matters: the plain halving optimum can violate the planar rank condition, so the join is **not** shown to be harmless.

The established floor constant is

```text
c* = (192*sqrt(5246)-12320)/991 = 1.600828418762903150...
991*c*^2 + 24640*c* - 41984 = 0.
```

The separate `1.600686224697...` value belongs to the older banded-score calculation and is not the exact halving-closure constant. The corrected member text now distinguishes them.

Proposal C and the closing scale estimate are **open**, not proved. In particular, the paragraph's condition `M(G)-M'(G)=o(k)` is inconsistent with its own expected `Theta(k^(3/2))` deficit and is not a useful sufficient pair as printed. A scale argument would instead need a controlled deficit (of the estimated `k^(3/2)` order) and a uniform lower increment bound near the critical cap. Neither assertion is proved here, and no `c*k+O(sqrt(k))` formula is accepted. The fitted `0.69*q*log(q)` law is measured only.

## Role-swap evidence

At base revision `7dbae0e`, the coordinator reran `./replay.sh`: the Singer census, Python arc verifier, and both revised knapsack programs match their committed receipts exactly. This includes the census values `44,76,185,464,990,2202,4895`, the negative controls, and the corrected diagnostic counts 32/32 and 24/24. The separate small rank DP is in `../kimi-halving-rank-small-reviewed/`; its results are finite exact computations, not an asymptotic answer to Proposal C.

The swarm verdict accepted this report only within the scope above. No Lean formalization was performed for these declarations.
