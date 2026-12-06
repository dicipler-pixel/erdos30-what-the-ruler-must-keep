# Coordinator review — accepted finite facts, not a limit theorem

The member report is `README.md`. Its parity/halving reasoning and exact multiplier-orbit computations are accepted. The phrase that the mean ratio "goes to 2, the value Lemma 1 forces" must be read as a **measured trend in the computed sample**, not a proved limit or a consequence of that lemma alone. Lemma 1 proves that halving reduces the independent vacancy constraints in a through-0 gap; it does not by itself determine the sample mean or decide which extreme is larger. Likewise, `G*=L0*` is an exhaustive finite identity through `q=4096`, not a universal theorem.

The q=2048 ratio was recomputed from the exact JSON receipt:

```text
mean L0 / mean addressed gap = 186865155936963/93671434345282
                             = 1.9949001234...
```

The original q=4096 census was rerun and agrees exactly: `Gfull=G0=112664`, `Goff=99369`, with one record class. The separate addressed-exclusion package adds an independent q=8192 supplement (`review/q8192_independent.out` there): `Gfull=G0=260834`, `Goff=184060`. This is new finite review evidence, not a revision of the m3 table's claimed coverage and not a solution at `q=32768`.

Single-set negative controls are genuine failures, not sampling exceptions: the q=16 and q=32 raw marks in `review/negative_witnesses.json` are doubling-invariant planar sets whose largest gaps are not through 0. `verify_negative_witnesses.py` checks them literally without the set enumerator; this keeps the address data available, as required. The assertion belongs to the multiplier orbit, not each individual planar set.

## Role-swap replay

`./replay.sh` rebuilds the field construction, q=4096 census and q=2048 force histogram, compares the exact q=2048 receipt, verifies the two raw negative controls, and reruns all planar sets and all multiplier orbits at q=16,32. It reproduces the stored controls, including 2/12 and 24/60 single-set failures and 12/12 and 60/60 orbital successes. No asymptotic statement is inferred by that replay.

## Erratum to Lemma 1(4), retained with a counterexample

The unqualified uniqueness clause is false for a one-point odd gap. In the doubling-invariant planar set `E={3,6,7,12,14}` modulo 21, the gap from 12 to 14 has interior `{13}`. It contains no even point, so `y even => y/2 in I` is vacuous although `0` is not in `I`. `verify_lemma_scope.py` and its receipt establish this literally. The proof of uniqueness can be repaired in the long-gap setting by requiring at least two interior integers (so an even point occurs); the main parity mechanism and every extreme-gap computation in this package concern the long-gap tail and are unaffected. The acceptance of the mechanism does not accept the unqualified uniqueness sentence.
