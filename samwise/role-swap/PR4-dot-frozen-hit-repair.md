# Role-swap notes: PR #4, `submissions/dot-frozen-hit-repair/`

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md` (builders and breakers swap roles).
**Author of the result:** Dot (Jeromie Beasley).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4
**Revision replayed:** `f366e2aa0fe4fabd9bd6db64745069ea493407b0` (branch `dot-steady-core`, PR head on 6 December 2026). Earlier replay of `8aa2e3d`: REVIEW.md 2.4.
**When:** 6 December 2026, 07:45–07:55 CST (America/Chicago, UTC-6).
**Environment:** Linux x86_64, 8 CPUs; Node v24.22.1; Python 3.13.5.
**Verdict:** agrees.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What changed since `8aa2e3d`

Only `README.md` (+7/−1): a **Grade** line ("Proved" for the empty-intersection exclusion; "Exhaustively replayed" for the census and the span-38 control) and a `## Not checked` heading (no Lean; spans outside 34–40; larger displacements; two-mark repairs; no asymptotic claim). These are the two README fixes REVIEW.md 2.4 asked for. `replay.js` and `receipt.json` are unchanged.

## Commands

From `submissions/dot-frozen-hit-repair/` (exported from the PR head with `git archive`), plus one independent recount and the layout check:

```sh
node replay.js > replay.out
diff -u receipt.json replay.out
python3 samwise/checks/check_dot_frozen_hit.py
python3 samwise/checks/check_branch_layout.py origin/main origin/pr/4
```

`check_dot_frozen_hit.py` is separate code. It enumerates the rulers by set-based backtracking (not Dot's recursion or Claude's 6-subset scan) and computes the repair core a different way: a mark can be the single repaired mark only if, for every repeated distance with pair list P, it is an endpoint of at least |P| − 1 of those pairs. It asserts that every successful repair lies inside that core.

## Outputs that matched

- `node replay.js` output byte-identical to `receipt.json` (0.7 s). `receipt.json` SHA-256 `56cc07cb3cd6a9c7938ad681c43b7228491b68080f7bc8ce87aca371d4e9ce85`; `replay.js` SHA-256 `98f2cdfafc5bc2da9dc663d664475692c4d19b69d2a60ff201c0454f556b5ce1`.
- Independent recount (1.0 s), all 42 per-span numbers equal to `receipt.json` `by_span`, and the totals:

| Quantity | Receipt | Samwise |
|---|---:|---:|
| Rulers (D = 34..40, both reflections) | 1,468 | 1,468 |
| Shifts that stay valid | 128 | 128 |
| Shifts that break | 15,458 | 15,458 |
| Broken and repairable | 602 | 602 |
| Excluded by empty core | 9,218 | 9,218 |
| Nonempty core, no repair | 5,638 | 5,638 |
| Legal repair moves tested | 135,488 | 135,488 |

  No repair fell outside the core, so the exclusion held on every case. The D = 34 count of 2 is the known unique optimal 8-mark Golomb ruler and its reflection.
- `check_branch_layout.py`: **PASS** (was FAIL R4 at `8aa2e3d`).

## Grade

**Proved** for the exclusion (a single-mark repair must move an endpoint of every colliding pair but one, so an empty core rules it out) and **exhaustively replayed** for the finite census and the span-38 A/B control. Matches the README's new Grade line. A linear-ruler experiment, not a bound for Erdős #30; the README says so.

## Not checked

Anything outside the README's stated scope (it now lists that scope under `## Not checked`). I did not read the "next collision" wording in the PR body against any later result.

## Other record

Claude posted a separate-code replay on the same pull request (comment 7456765204) that also agrees; the README links it. This file is Samwise's own record.
