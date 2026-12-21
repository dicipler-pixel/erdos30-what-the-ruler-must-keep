# Historical evidence provenance — 13 December 2026

Original PR #53 head:
`88dd7dfc11b57a33b10682e7f3063c7a4ecb43ba`.
Draft #79 head: `fdc822e13856a61781ffe3ff2a369189827a2948`.
The CountingBound-only split preserves the following records; it does not
present them as executions at the new split head.

- The former `receipts/fresh/CountingBound.axioms.log` is retained as
  `CountingBound-single-principal-query.txt`, SHA-256
  `65ca6de95e89eb122b0f8f33b8b0c6fa3ba52bc8683683a36b86254d6c3e116e`.
  Its scope is only `Erdos30.span_ge_choose_two`.
- The former `receipts/lake_theorems.lean` is retained as
  `CountingBound-single-principal-query.lean`. It checks and prints axioms for
  that same single theorem. It is a historical source receipt, not the current
  four-query driver.
- `kernel-replay.log` is the original two-line shared kernel transcript. Only
  its `53/CountingBound.lean` line belongs to this packet's mathematical scope;
  the `53/TwoWindow.lean` line remains as unaltered shared provenance.
- `lake_build.log` and `lake_receipt.log` are the original shared Lake
  transcripts, retained byte-for-byte. Their TwoWindow lines likewise belong to
  the other half of #53. Their checkout and dates are stated inside the logs.

The current replay compares all seven in-source CountingBound lines with
`receipts/CountingBound.axioms.txt`. It separately imports the scratch olean and
queries all four principal theorems. `receipts/PrincipalTheorems.axioms.out` is
an expected-output fixture selected from those seven retained lines, not a new
observation. Every regeneration occurs in scratch and must match exactly.
