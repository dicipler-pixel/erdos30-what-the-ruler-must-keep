# Singer gaps — independent builder–breaker handoff

2026-12-03. Local research only. No repository writes, no publication, no paid runs. Source pin and read limitations: `inputs/SOURCE_MANIFEST.md`. User assignment: `inputs/assignment.md`.

## Start here

- `proofs/PROOFS.md`: eight ordinary proofs and their exact hypotheses, including the sparse indexed-exclusion theorem, compressed Fourier tree, and universal gap lower bound.
- `proofs/PATCH_PROPOSAL.md`: proposed corrections to v2; nothing overwritten.
- `LEDGER.md`: scope, commands, outcomes, failures and next tests.
- `results/summary.csv`: one row per field size; exact LP bounds, caps, records and compression results.
- `results/q*_base.json`, `q*_rows.csv`: complete base mark lists and all translation-class representatives with exact observables. Raw dilate is `{u*d mod v : d in D}`. Canonical frame: subtract the start of the unique directed distance-one pair. Canonical gap sequence starts at that gap, retaining signed orientation. Reflection classes are merged only in collision counts. `verification.json` gives full cut coordinates and certified rounding intervals.
- `results/q*_pool.json`, `q*_certificate.json`: raw unit-weighted occupancy histograms and rational full-support/cap certificates, including previous-order zero-free laws. `single_dilate_certificates.json`: independent dense window scans for selected witnesses and record classes, with individual rational certificates.
- `breaker_results.json`: clipped witness coordinates, signed offsets, widths and immediate predecessors, collision groups and matched-budget tests. `fourier_results.json`, `q*_tree.json`: finite-field reconstruction and prefix controls. `indexed_exclusion.csv`: pointwise known-mark sample tests. `eye9_results.json`: numerical fixed-state geometry and controls.

## Main outcomes

Full pooled histogram, rational bound and least-order reproduction for q=16..256. Extension to q=512,1024,2048. The largest tested q gives G=59,724 at u=281459, v=4,196,353, N=4,136,630 and k=2,049, hence h(4,136,630)>=2,049. The excess of this construction is 15.1293; no infinite-family bound is established. Least full LP orders 5,5,7,9,11,13,15,15; odd Bonferroni 5,7,11,13,17,21,27,33. Proved cap improves least orders to 12 and 14 for q=512 and 1024. Selected record dilates need 7,7,9 at q=512,1024,2048. Certificates consume exact supplied moments, which were obtained from occupancy itself; they are not an independent proof of asymptotic existence.

Cubic pooled compression breaks at both supplied witness pairs. At q=2048, 203 S3 collision groups include 88 that mix empty-window and no-empty-window classes. Neither (S3,S4) nor (S3 at floor(r/2), S3 at 2r) collided in tested reflection-class catalogues; lookup separation is not a uniform theorem. All full-support degree<=3 positive moment certificates are ruled out at target r for every tested class by exhaustive evaluation of the proved cubic vertex family.

Signed adjacent-pair clipping at q512: width 2011 insufficient, 2012 sufficient for label lookup; width 2019 insufficient, 2020 sufficient for class lookup. These are catalogue-dependent thresholds. The four-anchor versus one-anchor versus raw fixed-window controls were evaluated at fixed bit budgets; no reliable superiority was established. Supplied q512 labels were already known; this is not a blind holdout. q1024/q2048 outcomes were generated before signature evaluation; no prospective generalization claim.

New proof candidates: the raw ordered-pair decoder; a Frobenius-quotient tree requiring M indexed Fourier coefficients rather than v−2 (M=26,72,236 at the three replayed q); G>=3q/2+sqrt(q)/3−O(1) universally from forced short gaps; an O(k^(2/3)(log k)^(1/3)) known-positive-mark certificate for full recovery by exclusion. The last is existential, not a binary-query discovery algorithm. No literature-priority claim. All four are ordinary mathematics, not Lean checked.

## Reproduce locally

Environment used: Python 3.13.5; g++ 14.2.0; numpy 2.3.5; scipy 1.17.0; sympy 1.14.0. No internet needed for numerical replay after dependencies are installed. From the extracted directory:

```bash
python -m pip install -r requirements.txt
bash run.sh
```

This rebuilds results, not source repository files. `run.sh` is a consolidated replay recipe; constituent stages were executed individually, not the consolidated shell script end-to-end. Runtime depends on host. q2048 enumeration took 26.95 s and canonical check 17.65 s in this environment. Use `python scripts/verify.py` for the no-solver certificate check of the supplied files. `python scripts/verify_single.py` separately verifies selected-dilate certificates. The solver is used only to propose supports; every accepted certificate is verified with rational arithmetic on the stated support. The certificate JSON rounding note describes the first decimal check; `verification.json` supersedes that note with rational interval proofs. `SHA256SUMS` hashes this local handoff, not the remote sources.

## What remains open / blocked

No Lean executable was available, so no formal theorem compiled, no axiom audit, and no claim of Lean certification. PDF was fetched but not visually rendered; original mixer JavaScript/WebGL/browser interactions were not run. All nine eyes received independent mathematical/numerical coverage, with varying depth: not all original controls were rerun. Original source files were fetched through the connector but not locally materialized; manifest records their hashes. No genuine blind holdout or uniformly predictive metric claim. No proof of unbounded G/q, no solution to Erdős 30, no general fourth-order sufficiency theorem. This is a checkpoint at the session's execution boundary, not an assertion that every experiment or authorized resource has been exhausted.

## Next three experiments (in order)

1. Freeze a new raw-query budget and use q4096 or an odd-prime-power field as a genuinely held-out case. Profile memory and integer ranges before scaling; do not run until safe. Reproduce the S3/S4 collision test and try to falsify all current compression signatures.
2. Turn the positive-mark exclusion theorem into a discovery problem: under a fixed binary-query budget, compare deterministic anchors, adaptive selection and random controls; count the cost of finding marks as well as certifying exclusions. Seek a lower bound or counterexample when positive marks are not supplied.
3. Pursue the actual asymptotic goal: derive constraints joining consecutive short-gap arcs and Singer line avoidance, then seek a symbolic dual or geometric construction valid for infinitely many q with G/q→∞. Reject any argument using the target gap to align states. If no inequality survives, formalize P1–P7 and produce the precise obstruction before claiming progress.
