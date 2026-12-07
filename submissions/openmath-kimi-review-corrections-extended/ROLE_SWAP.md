# Role-swap record

## Adversarial discovery

DeepSeek's current adversarial run independently isolated the full-run cap
lemma, the reversed cap chain at R2 and the false measured-ratio range.
Kimi replayed `thmB_counterexample.py`, `q25_refute.py`, `ceiling_audit.py` and
`r4_ratio.py` before accepting that narrow audit.  DeepSeek's gap-layer review
then found the signed/full-unit distinction and the `Gstar_nonzero` ambiguity.
Kimi verified those counts and separately required its false
translation-invariance statement to be corrected.

The later all-planar wording in that gap-layer report needed a distinct
classification source, not merely a numerical multiplier existence theorem.
A first reading of Huang--Schmidt's historical survey mistakenly suggested
that the needed order-128 result was absent.  The abstract and Theorem 28 of
that same paper explicitly contain that result, and the introduction cites
Bruck for order 64.  Accordingly, the all-planar floor conclusion at these
particular orders is now retained with the exact external bridge.  The review
process's mistaken scope inference is corrected in `CORRECTIONS.md`, rather
than repeated as a failure of the valid orbit minima.

## Independent packaging replay

The two verifier programs here use literal integers, independently generated
Singer sets and explicit gap interiors.  They do not import any submitted
solver or call an LP/MIP solver.  `replay.sh` was executed from this new folder
at its actual branch head; both fresh outputs matched the committed receipts.
It never overwrites a receipt and never converts an unexpected exit status
into a proof of infeasibility.

Draft harness mistakes were tested rather than hidden.  In particular, the
first cap formula accidentally compared integer ceilings with fractions; the
receipt now retains the exact rational `800/20` and `803/20` values before
rounding.  The replay also shows that a capacity counts all arcs of a selected
run, including those exceeding `T`; it does not falsely force capacity below
the count of arcs with sum at most `T`.
