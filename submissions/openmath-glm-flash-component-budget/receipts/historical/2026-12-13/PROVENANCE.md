# Historical receipt provenance — 13 December 2026

Source head: original PR #52,
`45db82cc9631fef53eaf8d6fce011c3a8487e8aa`.

| Former path | Disposition | SHA-256 |
|---|---|---|
| `ComponentBudget.axioms.txt` | `root-axioms-pointer.txt` | `9fbe25c5404b3d114bd8982b5fab6ef16210583c2574f57170115996deefeed9` |
| `ComponentBudget.compile.log` | `root-compile-pointer.txt` | `88090f32acd1ab1c1248e22c757cd32098d6121ad3a682181cb96243f7742cb4` |
| `receipts/ComponentBudget.axioms.txt` | `axioms-with-query-header.txt` | `1d8cb6807f9285565d481bf906aed4c3bcc047c299ca04f7b82bd9af66cb5b1e` |
| `receipts/ComponentBudget.compile.log` | `compile-with-exit-status.txt` | `722530a446fef0f73f0001636b38fb008b676cf4ff288571d28bb54071ce75d8` |
| `receipts/fresh/build.log` | `scratch-build-with-exit-status.txt` | `e03023e6c09bad3b965fd8d6268a7c351b54759b71e18f9a70f7efe25e093aa7` |
| `receipts/fresh/axioms.log` | current `receipts/ComponentBudget.axioms.out` | `a438f1a139cf48c2832d4fc49f0301a023dd8934057216848f15f0b86ece86b3` |

The two raw axiom lines are now regenerated in scratch and compared with the
canonical `.out` file by `replay.sh`. The annotated query and silent-build
notes above are historical observations, not extra current runs. The
nine-row arithmetic check reads `receipts/numeric_replay.txt`; it validates
those stored rows and the 181/182 boundary but does not reconstruct the
original search that produced them.
