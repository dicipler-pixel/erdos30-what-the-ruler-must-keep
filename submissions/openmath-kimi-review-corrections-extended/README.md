# Extended independent review corrections

One additive correction-bearing review result.  It records six mathematical or
scope corrections in older explanations, plus the replay-discipline fixes
required for future packages.  Original delivered files are unchanged.

The exact counterexamples, repaired statements and source distinctions are in
`CORRECTIONS.md`.  The source pins and the external reference used only to
bound the scope of Singer-completeness are in `SOURCE.json`.
The audited commit `a594fe1e2e20cefdc32d66147af738b817aeb2c5` is
available from the `openmath-kimi` branch history, not from the `main` tree
used as this submission's base; comparisons are made against that exact commit.

## What is proved and what is computed

- **Proved:** the missing full-cycle case is excluded by `T < max(gaps)`, while
  treating `T >= max(gaps)` separately preserves the triangular rank
  corollary.  The cap relationship is `A_j <= 1+C(j,2)`, and the displayed
  `B(M)` expression decreases when an `A_j` increases.
- **Computed exhaustively at the stated finite scope:** every unit dial of the
  generated Singer sets at `q=4,8,16,32,64` for the support definitions, and
  at `q=128` as well for the orbit-minimum control.  Every cutoff for the two
  explicit full-run words at `q=16,32` is checked literally.
- **Computed exhaustively at `q=25`:** integer-ceiling
  maxima are 40 with generic caps and 41 with the established small caps.
  A uniform quadratic lower bound for `Lam` makes a weaker leading conclusion
  possible; it is not proved here.  The stronger old ceiling argument must
  not be cited as unconditional.
- **Measured table correction, checked with integers:** six lengths below 47
  fall outside the old stated ratio range.  No growth or asymptotic inference
  is made.
- **Recorded from another run (cited external classification):** the orbit minima `10,18,44,76,185,464` are computed
  exactly, but no claim is made here that every cyclic planar difference set
  is a Singer dilate without naming a separate completeness theorem.
  Hall's Result 11 is quoted for the bridge through 16 and 32, Bruck is cited for 64,
  and Huang--Schmidt Theorem 28 supplies it at 128.  With those external
  classifications the same numbers are all-planar floors.
- **Recorded, not newly replayed:** expensive labelled-cover exclusions,
  large LP/integer searches, broad all-planar classifications, and earlier
  cap certificates.  These corrections do not alter cap 210 or labelled 211
  evidence.

## Replay

From this directory:

```sh
sh replay.sh
```

The driver uses only Python 3's standard library.  Fresh output goes to
`_build/`; committed receipts remain untouched and must match completely.
It verifies all five complete full-unit/sign-reduced comparisons, the two
full-run counterexamples, proper-run inequalities at every cutoff of the two
words, the exact `q=25` ceiling calculations, the six ratio exceptions,
translation invariance, and all six explicit Singer-orbit minima.  Source
field/primitive-element code is independently re-applied from the rejection
review, not an optimizer or solver status claim.  Every raw Singer set is
literally checked for directed-difference planarity and doubling invariance.

### Negative controls

Run `sh replay.sh`.  Its receipt lines `FULL RUN q=16` and `FULL RUN q=32`
make the boundary cases explicit: `T=153/561` versus `T=154/562`.

`T=153` and `T=561` pass at the boundary while `T=154` and `T=562` refute the
old full-run clause; the proper-run rank corollary still has both cases.
At `q=16`, full-unit support 133 is distinguished from sign-reduced support
71, and `Gstar_nonzero=72` is distinguished from `Goff*=45`.  The cap
comparison uses both `800/20` and `803/20` before taking ceilings.  Replay
crashes and missing output lines are failures, never "infeasible" answers.

## Not checked

No original labelled-staircase exclusion, large ranked LP/integer inventory
search, external all-planar classification search, external multiplier theorem
proof, arbitrary planar-set doubling invariance, planar realization of inventory witnesses, or
asymptotic claim is re-proved here.  No all-planar minimum is derived solely from translation
or multiplicity existence.  The cited external classifications are recorded
separately at orders 4, 8, 16, 32, 64 and 128.  The conditional `Lam(h) >= c h^2`
argument is not substituted for its open input.  No Lean formalization or
new leading constant is supplied.
