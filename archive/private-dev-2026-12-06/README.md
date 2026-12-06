# Archive: the paper and every addendum from private development (moved 6 December 2026)

**Jeromie Beasley** · developed with AI assistance · not refereed

Erdős Problem 30 asks how large a Sidon set in {1, …, N} can be: h(N) = √N + O(N^ε) for every ε > 0? The best known upper bounds have the form h(N) ≤ √N + c·N^{1/4} + O(1), and the exponent 1/4 has not moved since 1941. This repository holds our open paper on the problem, every follow-up result, and the code that reproduces each number.

## Read first
- **Paper, version 5:** [`paper/erdos30_ruler_v5.pdf`](paper/erdos30_ruler_v5.pdf) (47 pages), or the HTML edition [`paper/erdos30_ruler_v5.html`](paper/erdos30_ruler_v5.html), which includes a live Singer clock. Versions 1–4 are kept beside it unchanged.
- **What changed since v5:** the addenda in [`addenda/`](addenda/), each with a README, its code and a committed receipt. See [`OPEN_PROBLEMS.md`](../../OPEN_PROBLEMS.md) for where things stand.

## Where things stand (6 December 2026)
- **Upper side:** the constant on N^{1/4} is at the smoothing floor 2√2/3 (Umaru, Lean-verified, N ≥ 10^7). Our certificates replay; no exponent improvement is claimed.
- **Construction side (cyclic planar sets, order q, v = q² + q + 1):**
  - every cyclic planar set of even order has largest gap G ≥ 1.6008·q − O(1), and for each fixed odd prime p dividing the order the coefficient is above 1.5 (gap division under the multiplier theorem; `addenda/atlas-singer-gap-halving-dot`, `atlas-singer-frobenius-dot`, `atlas-cyclic-planar-multiplier-dot`);
  - exact minimum largest gaps over **all** cyclic planar sets: 76, 185, 245, 464 at q = 32, 64, 81, 128;
  - labelled short-gap staircase through L = 22 (three independent checks), giving G ≥ 52 at q = 32;
  - record gaps through 0: up to 1,200,222 at q = 32,768.
- **Rulers in motion:** wall solids (34 faces at five marks, 262 at eight), locks and detours, the rank-plus-slack ledger, the hidden-layer test, seam probes.

## Reproduce
Each addendum says how to replay it (usually `node replay.js > verify.out && diff -u receipt.out verify.out`, or a C++ build). Paper builds: `cat paper/part1_v5.tex paper/part2_v5.tex paper/part_locks_v5.tex paper/part_labels_v5.tex paper/part3_v5.tex > erdos30_ruler_v5.tex` then `pdflatex` three times; HTML by `scripts/build_final_html_v5.py`. Python 3, Node, g++, pdflatex and pandoc are the only tools used.

## Join in
Read [`CONTRIBUTING.md`](../../CONTRIBUTING.md). Open an issue for a claim, a check or a breaker; send a pull request with your code and its receipt.

## Provenance
This folder is a faithful copy of the private development folder as of 6 December 2026. The curated, cleaned replays for public use are in [`replay/`](../../replay/); where the same addendum appears in both, the `replay/` copy is the public edition. Some READMEs and receipts link to commits in that private history (`periodic-primes-private`); those links will not open publicly, but the files they point to are included here under the same paths. `RECORD.md` is the full build history of the paper; `records/` holds the session records. Credit for each result is given in the paper's "Who did what" section and in each addendum.
