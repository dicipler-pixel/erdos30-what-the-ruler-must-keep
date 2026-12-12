# Shared budgets | Samwise review handoff

Jeromie Beasley · Erdős #30 · 12 December 2026  
Research and replay prepared with ChatGPT/Codex. Base main is `c13d3f9cd1fe61cc7137107c9df19b46335fc866`.

**Independent review requested.** This branch backs up the research session. It is a working checkpoint. Treat each result separately for any future pull request. No merge verdict, Lean verification or solution claim.

[Prediction 01](PREDICTION-01.md) · [Slow-mode results and limits](MODE-RESULT.md) · [All 1,468 rulers](modes.csv)

## Start here

1. [Hotel Erdős proof](hotel/Shared-Budgets.md). Check the nearest pair on each shared boundary, then ranks (1,1), (1,2), (2,1). Try to break the single-parity assumption, indexing, convex-envelope coefficients and final rounding. The proposed minimum is 42 marks at cutoff 124. Long distances may repeat. This does not apply to a general cyclic dial.
2. [Two earlier exclusions](windows/Erdos30-Plan.md). Review A and B independently. A assumes an exact partition with no extra internal distances. B uses the specific 26-mark end model, gaps at least 132, end spans at most 131 and the paper's cost condition. The G2 control is included.
3. [The 199 remaining profiles](hotel/profiles-42.csv) pass only the three stated tests. A row records parity sizes, sorted nonempty occupancies and upper minus lower allowance at each depth. Reproduce these before searching for actual placements. Next test the true order and remove unused endpoint allowances.

Record the exact commit reviewed, commands, environment, independent implementation, disagreements and smallest witnesses. For any new work retain this snapshot and use a new versioned folder. The owner will coordinate sharing and review.

## Replay

From this directory run `sh replay.sh` on Linux with Python 3, Node, g++, sha256sum, cmp and diff. Leave Python assertions enabled. The wrapper checks the manifest and receipts and rebuilds the chamber data in a temporary directory. It checks saved Singer witnesses directly. To repeat the longer generation, copy singer into a scratch directory and follow its README. The Node text receipts can be formatting-sensitive across versions.

| Record | Grade and limit |
|---|---|
| [Hotel count](hotel/receipt.txt) | Exhaustively replayed for the listed profile filters. Proof awaits external review. The first small controls had zero double-neighbor cases. The second series exercised 11,332. |
| [Earlier atlas bridge](atlas/Erdos30-Atlas-Bridge.md) | Historical 39/40 stage, superseded by the 42 floor. Its evidence/ paths map to atlas/ here. [Index](atlas/Atlas-index.csv) preserves edition-specific numbering. |
| [Alignment and Hall controls](atlas/results.txt) | Measured with extracted viewer code. L=62 exclusion shard was not run. The 14-gap example is a witness only. |
| [Singer cuts and four-mark spans](singer/README.md) | Finite computations. Prime-only gain 13 dropped to 8 with powers. The four-span signal at six marks reduces to the central gap. No transfer of a circuit lower bound or RH to an improved exponent. |
| [Window controls](windows/receipt.txt) | Exact integer replay. The two passes share an author. |
| [Exploratory calculations](discovery/) | Historical working code, including failed relaxations. Run from discovery if needed, with NumPy and SciPy for optimization. The initial wrong-sign dual was discarded. Only the corrected exploratory version is retained. The integer proofs do not depend on these scripts. hotel/alt.py is another exploratory filter. |

The public checkpoint includes research outputs, source code and generated raw witnesses. [Source fingerprints](atlas/source-hashes.txt) identify the atlas editions and original inputs. Full background publications, private records and unrelated uploads stay outside this branch. The branch does not change the official open-problem ledger. No outside review is recorded here yet.
