# Window ledger review v2 · 13 December 2026

Grade: open

Research direction by Jeromie Beasley. Open Math coordinator supplied the campaign record. Codex reconstructed four examples from the reflected core. This packet checks the **118 window cutoffs** from span 106 to 223 inclusive and exhibits **two oriented rulers each at 142 and 143**. It makes no claim of a complete census.

## Scope correction · 17 December 2026 rebuild

Only this new versioned folder is added. The repository-root `OPEN_PROBLEMS.md` is unchanged; the file with that name here is a local historical snapshot. This section supersedes contrary freeze, root-index and coverage wording in earlier pull-request descriptions. The attached historical reports and all four errata are preserved as evidence, not promoted to fresh verification.

- **COMPUTED:** the default replay checks all 118 cutoff rows by exact integer arithmetic, validates four reconstructed rulers (two orientations at each of spans 142 and 143), and rejects the planted negative controls.
- **MEASURED:** the optional `nohit` replay recompiles and reruns the two implemented negative searches and compares their captured standard output plus exit statuses with the committed receipts; progress on standard error is not part of the receipts. It is outside the default replay and establishes those two searches only.
- **PROVED:** no new mathematical theorem or Lean certificate is supplied by this packet.
- **OPEN / historical report:** census completeness, historical counts and coverage, unavailable raw transcripts, and wider search claims are not independently replayed here. In particular, the 108–136 inputs and historical 173–199 coverage remain reports. No asymptotic Erdős #30 bound or prize claim is made.

## Replay

From repository root run `sh submissions/openmath-coordinator-window-ledger-review-v2/replay.sh`. Python 3 uses nested integer square roots and verifies the defining inequalities. The receipt lists all four rulers. Every list starts at zero, has 13 distinct increasing marks and 78 distinct positive differences, and covers 1 through 47. The required cutoff at both spans is 43. These are reconstructed witnesses, not a recovered original run.

## Negative controls

The opposite 12-mark core fails the insertion test at both spans. A repeated endpoint fails. Omitting or duplicating a row or changing a cutoff fails the same table validator.

## Not checked

This packet does not establish historical coverage or validate every source in the [prior draft](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/14d0fdf69006ee864710fed50f7508aa3926cc3a/submissions/openmath-coordinator-window-ledger-review-v2). The 108–136 inputs, the historical 173–199 source and run logs and all earlier raw search transcripts have not been recovered here. The count and status columns remain reports. Reflection parity and the single-top examples give no completeness proof. Historical job identifiers label provenance only. Machine prefixes have been removed and the k=12 command lines normalized to local executable names. The prior draft preserves the original byte sequences and superseded claims.

- For spans 200–204 see [the separate #57 calculation](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/c13d3f9cd1fe61cc7137107c9df19b46335fc866/submissions/dot-cap200-equality-core). Its 6,272 candidates are distinct from the earlier 580 over 201–205. This packet does not rerun them.
- The k=12 157–162 source is [the separately merged #56 census](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/c13d3f9cd1fe61cc7137107c9df19b46335fc866/submissions/openmath-k12-census-completion).
- No Lean, paper build or full negative search was performed for this correction. The optional `nohit` argument separately compiles both historical negative searches using a C11 compiler. It appends the observed exit codes before receipt comparison. This can take substantial time.
- UPDATE 12 remains an unverified record, including G2's miss. It is not evidence for this arithmetic replay. Historical assessments in the attached texts do not change this scope.
