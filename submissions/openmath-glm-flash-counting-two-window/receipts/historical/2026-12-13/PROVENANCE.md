# Historical partial-query provenance — 13 December 2026

Source head: original PR #53,
`88dd7dfc11b57a33b10682e7f3063c7a4ecb43ba`.

- `receipts/fresh/CountingBound.axioms.log` is preserved as
  `CountingBound-single-principal-query.txt`, SHA-256
  `65ca6de95e89eb122b0f8f33b8b0c6fa3ba52bc8683683a36b86254d6c3e116e`.
  Its scope is only `Erdos30.span_ge_choose_two`.
- `receipts/fresh/TwoWindow.axioms.log` is preserved as
  `TwoWindow-ends-only-query.txt`, SHA-256
  `4fd4781a4bafaaed092da6230c40810940aef3c9e38268f19758a28001aa7a20`.
  Its scope is only `Erdos30.no_binding_span_ge_205_ends`.

Neither one-line record is a current full audit. The current replay compares
all seven in-source CountingBound lines with `receipts/CountingBound.axioms.txt`,
all 17 in-source TwoWindow lines with `receipts/TwoWindow.v2.axioms.txt`, and
the three separately imported principal-theorem queries with
`receipts/PrincipalTheorems.axioms.out`. All regeneration occurs in scratch.
