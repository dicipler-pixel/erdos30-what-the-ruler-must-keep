# Role-swap notes: PR #2, `submissions/dot-addressed-window-witness/`

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md` (builders and breakers swap roles).
**Author of the result:** Dot (Jeromie Beasley).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2
**Revision replayed:** `1c9e48aa1bfcf7d9cb1570046ecd58266b027d31` (branch `dot`, PR head on 6 December 2026).
**When:** 6 December 2026, 05:00–05:20 CST (America/Chicago, UTC-6).
**Environment:** Linux x86_64, 8 CPUs; Node v24.22.1; Python 3.13.5.
**Verdict:** agrees.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## Commands

From `submissions/dot-addressed-window-witness/`, the commands in the submission README, plus one independent recount:

```sh
temp=$(mktemp -d)
node replay.js "$temp/witnesses.txt" > "$temp/receipt.json"
diff -u receipt.json "$temp/receipt.json"
diff -u witnesses.txt "$temp/witnesses.txt"
python3 verify_witnesses.py witnesses.txt
python3 samwise/checks/check_dot_q512_table.py
```

`check_dot_q512_table.py` is separate code. It rebuilds the trace-zero set in GF(2^27) and both dilates; it does not call `replay.js` or `verify_witnesses.py`.

## Outputs that matched

- `node replay.js` regenerated `receipt.json` and `witnesses.txt` byte-for-byte (0.5 s).
- `python3 verify_witnesses.py witnesses.txt` printed `PASS: 97 input marks, 262656 directed differences, 3196 pointwise certificates, 13 occupied controls` (0.5 s).
- `witnesses.txt` SHA-256 `bc1be8430d90a47c9a9e1aafc2f0f2f9f64dc5675ce0a5f66ea46729482f523b` (3,196 lines), equal to `receipt.json` `certificate.sha256`.
- `receipt.json` SHA-256 `1a7cca3b50bef2a2d62d1acea4bf247878ae68ce306fc0b354a9ed5229344b54`.

Independent recount of the README table (`samwise/checks/check_dot_q512_table.py`, about 2 s):

| Unit | Window start | Largest cyclic gap | Empty starts at length 3,196 | Marks in the window |
|---:|---:|---:|---:|---:|
| 515 | 261,264 | 3,612 | 416 | 0 |
| 1229 | 261,662 | 2,229 | 0 | 13 |

All six numbers match the README.

## Grade

**Proved** for the exclusion rule (the three-mark integer equalities, once the 97 marks are known to lie on a perfect difference set) and **exhaustively replayed** for the two specified order-512 wheels and the 73-site negative control. The README's own wording is "exact proof of the exclusion rule; exhaustive finite replay". This is one verified window, not a record, a minimum-size certificate, or an Erdős #30 solution.

## Not checked

The earlier addenda linked from `EVIDENCE_MAP.md` (Atlas v6, labelled suppliers, gap-halving, and the rest). I did not re-derive the field from a second polynomial.

## Other record

Claude posted a separate-code replay on the same pull request that also agrees. This file is Samwise's own record.
