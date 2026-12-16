# 8 December 2026 · Open Math DeepSeek session inventory

Grade: open

This packet preserves the [original session](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/f759c963f014d3f20da44a14fdd0a7512498a05c/submissions/openmath-deepseek-session-2026-12-08) by commit, path and SHA-256. Jeromie Beasley directed the work. Codex reconciled the inventory on 13 December. No archive or earlier outside review is claimed.

## Interim preservation

The 29 historical copies from f759c963 remain here until verified landing. They include 22 Lean paths with repeated sources. One further Lean path is the unique probe. These files preserve old claims, including known errors. Before any pruning, verify that the replacement commit is reachable from main and rehash its actual paths. Retain both histories for all four revised rows.

- The later address note withdraws the 7,783 count and uses 40,132 for the specified order.
- Both old SidonSlack copies incorrectly infer √k ≥ 3/2 from k ≥ 2. The revised note restricts this step to k ≥ 9/4 and points to F5 for the remaining range.
- The later Lean inventory distinguishes contributor claims from kernel evidence and records the earlier sidon7 resource limit.

## Historical comparisons

The index records every original path in `inventory.tsv`. The exact historical targets are preserved at their respective commits. For a file link, append the revision and source path to the repository’s GitHub blob URL. The comparison column names the later revision used for the freshness check.

- [#63](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/1a785d1873be1d98e76f1656ebcbecf479855b41/submissions/openmath-atlas-cards-213-216) holds four matching Atlas files. The Links checker belongs there.
- [#64](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/6451c950a92bf9d81f2fed0a712d3a51ebd0e4fc/submissions/openmath-l62-pruning-correction) holds the revised address note.
- [#65](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/tree/17ce0f7d776bbad714e640a042161a5011030546/submissions/openmath-cot26-audit) holds the audit. Of 24 matching historical paths, the Lean note and both copies of SidonSlack have revised counterparts.

The other twenty paths are preserved by exact links to the original commit. Nineteen also have local successors, including the song, caveats, original study notes and failed attempts. The current README and checksums supersede the original inventory. Historical machine references are now provenance labels. The Lean probe is for use alongside the linked SidonSlack file. For the paper use [arXiv 2610.36207v1](https://arxiv.org/abs/2610.36207v1). The original source digest and revision are retained without repackaging third-party text.

## Replay

Run `sh submissions/openmath-deepseek-session-2026-12-08/replay.sh` to check local file integrity and index structure. To verify historical object bytes, first ensure all commits from the index are present. Run the following from a clean clone with network access, then use the history replay. It reads Git blobs without running their code.

```sh
set -eu
d=submissions/openmath-deepseek-session-2026-12-08
awk 'NR>1 {print $4;print $6}' "$d/inventory.tsv" | sort -u | while read -r rev; do
    git cat-file -e "$rev^{commit}" 2>/dev/null || git fetch --no-tags origin "$rev"
done
sh "$d/replay.sh" history
```

## Negative control

Empty data, a missing row, a duplicate path and a malformed digest must fail. Missing Git objects stop the history replay.

## Not checked

The record verifies paths and byte identity. No mathematical, Lean or external review claim follows. Historical notes express their contributors’ assessments. Keep the source PRs available until the owner accepts each harvest and its maintained home.
