# Second intake: three more original files

Credit: Jeromie Beasley. Archive and selected replays: Dot. These are preserved research files, not new certification of every claim. No older item was replaced.

- **Sidon Four Methods:** [original HTML](originals/Sidon_Four_Methods%281%29.html), unchanged. Independent arithmetic replay: 21 of 116 shifts, first at 139 (shift 101 is a negative control); the diameter-11 census gives 30 oriented four-mark and four five-mark rulers. Reproduced 43,362 occupied grade sums, 6,720 nonzero brackets, 32,768 valid binary lifts, and the three deletion controls 139, 156, 307. The four outside theories are methodological comparisons, not proofs of a Sidon asymptotic or a general lifting rule.
- **What the Ruler Must Keep, Erdős paper v3:** [existing GitHub original](../../archive/private-dev-2026-12-06/paper/erdos30_ruler_v3.html) already matches the uploaded bytes and SHA-256 exactly. It is a historical version; “final paper” in its HTML title does not make it the current paper or establish the conjecture. No fresh line-by-line audit of v3 was done. Compare the later [scope correction](../openmath-coordinator-window-ledger-review/paper_v6/README.md) and the [current problem ledger](../../OPEN_PROBLEMS.md) rather than treating this edition as current.
- **Beasley: Collatz and Singer v3, illustrated:** Entire uploaded HTML, including its embedded assets, preserved byte for byte as six ordered text parts. The original is 4,103,604 bytes, larger than this repository's per-file limit. The parts are not individual web pages. The order-1024 Singer witness at multiplier 18,079 has all 1,049,600 nonzero directed differences once and maximum gap 22,134 for that dial. Using the repository's stored pooled histogram, the exact rational replay checks both the order-15 dual and attaining primal and the zero-free order-14 negative control. It also checks the order-27 Bonferroni crossing. The all-dilate pool was not freshly rebuilt. The illustrated report itself leaves the almost-everywhere mass-distribution step and final Collatz Lean assembly open, and the alternative expression for the constant is marked as a paper identity rather than a compiled Lean lemma. This is not a proof of the ordinary Collatz conjecture; no new Lean build or novelty check was run.

## Rebuild and replay

Run the following from this submission folder in a checkout of the repo:

```sh
sha256sum -c SHA256SUMS.followup
python3 replay-round2.py --reconstruct /tmp/Beasley_Collatz_and_Singer_v3_Illustrated.html
```

Use an unused output name. The script checks the full reassembled SHA-256 and refuses to overwrite an existing file; the replay output matches `replay-round2.out`. The source edition can then be opened as HTML. Browser rendering was not checked.
