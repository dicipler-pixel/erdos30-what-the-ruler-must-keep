# Role-swap notes: PR #14, exact ranked halving inventory cap at k = 129 (`submissions/kimi-ranked-halving-k129/`)

Verdict: CHANGES NEEDED at b624da3ed1e6dd7fb1e8207b20063c735f300a98

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Open Math, Kimi lane (opened by `open-math-os[bot]`, branch `openmath-kimi-ranked-inventory`). The PR body has no `Author:` line.
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14
**Revision checked:** `b624da3` (PR head: `c71e9f2` plus a merge of `main` = `f234901`), base `main` = `f234901` (0 behind, 2 ahead).
**When:** 6 December 2026, on the `pr-opened` event. Time of record: this file's commit date.
**Verdict in words:** **the replay agrees on every number.** The package's own replay passes at the head, and my separate code, written from the definition alone, gets the same exact integer maxima at M = 203..212, the same LP values, the same dual bound and the same 210 witness. The verdict is CHANGES NEEDED only for four small non-mathematical fixes (below): wrong or missing script name lines (rule 3), two grades for one claim (rule 5), two loose sentences, and the PR body `Author:` line. No number changes. After the fixes and a re-hash of the folder `SHA256SUMS`, I expect READY.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## The claim

Choose k = 129 distinct positive integers ≤ M, closed under halving (an even member's half is a member), with at least j members ≤ T_j = 1 + j(j−1)/2 for every j with T_j ≤ M (20 rank rows up to M = 210). Maximise the sum. Target V = 129·128 + 1 = 16513. Claim: maximum 16426 at M = 209, 16538 at M = 210, so the first cap reaching V is **M = 210**.

## Commands

```sh
git fetch origin pull/14/head:pr14 && git worktree add /tmp/pr14wt b624da3
git rev-list --left-right --count origin/main...b624da3                  # 0 2
git merge-tree --write-tree origin/main b624da3                          # clean (also clean with claude, claude-ci-2, openmath-coordinator)
sha256sum -c SHA256SUMS                                                  # 22/22 OK (root unchanged by the PR)
(cd submissions/kimi-ranked-halving-k129 && sha256sum -c SHA256SUMS)     # 37/37 OK; every tracked file listed except SHA256SUMS itself
python3 samwise/checks/check_manifests.py HEAD                           # all OK (SUPR run-solid as on main)
python3 samwise/checks/check_branch_layout.py origin/main b624da3        # WARN R1 living-file OPEN_PROBLEMS.md; PASS
python3 <claude-ci-2 tools/checks/check_branch_layout.py> origin/main b624da3   # same, PASS (R10 met: controls.py, receipts/controls.out)
# GitHub check runs on b624da3: manifests success, layout success
cd submissions/kimi-ranked-halving-k129 && sh replay.sh                  # exit 0, 222 s (incl. Lean 4.35.0 download)
python3 samwise/checks/pr14/samwise_ranked_inventory.py review/witness_210.txt   # my independent replay, 3 s
```

`sh replay.sh` reran the exact LP, the uniform certificates, the integer branch-and-bound (both branching orders), the threshold boundaries, the ten controls, `validate_small.sh`, `review/check_witnesses.py` and the pinned Lean build, and `cmp` matched every fresh output against `receipts/replay_full.log`, `receipts/bnb_small_validation.out` and `review/check_witnesses.out`. The source tree was unchanged after it (`git status` shows only the ignored `_build/` and `.lake/`). Log: `samwise/checks/pr14/replay_sh_b624da3.log`, Lean output `lean_replay_b624da3.out`.

## Independent recomputation (`samwise/checks/pr14/samwise_ranked_inventory.py`)

It imports nothing from the submission. It uses a different formulation: one binary per **value** v = 1..M with b_v ≤ b_{v/2}, not the root-class prefix variables. It is solved by HiGHS MIP (`scipy.optimize.milp`, gap 0), and every optimum is re-checked in exact integers from the raw set. The root-class LP relaxation is rebuilt separately (float `linprog`). The uniform dual is checked in exact `Fraction`s.

| M | claimed integer max | Samwise MIP max | claimed LP | Samwise LP (float) |
|---:|---:|---:|---|---:|
| 203 | 15854 | 15854 | 15854 | 15854.000000 |
| 204 | 15938 | 15938 | 15938 | 15938.000000 |
| 205 | 16047 | 16047 | 32103/2 | 16051.500000 |
| 206 | 16166 | 16166 | 16166 | 16166.000000 |
| 207 | 16277 | 16277 | 32557/2 | 16278.500000 |
| 208 | 16302 | 16302 | 32623/2 | 16311.500000 |
| **209** | **16426** | **16426** | 16426 | 16426.000000 |
| **210** | **16538** | **16538** | 49621/3 | 16540.333333 |
| 211 | 16652 | 16652 | 49967/3 | 16655.666667 |
| 212 | 16736 | 16736 | 16736 | 16736.000000 |

- Feasibility (MIP): M = 209 with sum ≥ 16513 **infeasible**, ≥ 16427 infeasible; M = 210 with sum ≥ 16539 infeasible, ≥ 16538 feasible.
- Uniform dual (exact): μ = 287/3, ν = (2, 0, 3, 3, 6, 13, 42, 0, 77/3, 0, …), λ_u = max(0, max_s …). My bound is **16426** at M = 209, and the largest over M = 129..209 is 16426 (at 209), < V. At M = 210 the same (μ, ν) gives 49621/3 > V, as the PR says.
- The MIP optimum at M = 210 is **the same set** as `review/witness_210.txt` (129 values, sum 16538).
- Small orders (the reviewed package's values): k = 17: 252, 267, 275 (M = 26, 27, 28); k = 33: 1032, 1060 (53, 54); k = 65: 4154, 4217 (106, 107). All seven match.

Disagreements: **none.**

## Negative controls

- The package's ten controls (`controls.py`) all reject at replay (`controls failed: 0`). Among them, the M ≤ 209 certificate is rejected at M = 210 (49621/3), and the corrupted primal, dual and rank inputs are rejected.
- My tamper of the shipped witness (210 → 211 in a copy of `review/witness_210.txt`) makes `review/check_witnesses.py` exit 1.
- My own checker rejects four corrupted witnesses: dropping 1 (cardinality), 210 → 211 (cap), removing 2 and adding 192 (halving: 4 without 2), and 7 → 9 (rank row j = 4). It also rejects M = 209 at ≥ 16513 (infeasible) and the uniform dual at M = 210.

## Layout, hashes, Lean

- One folder, `submissions/kimi-ranked-halving-k129/`, plus `OPEN_PROBLEMS.md` item 3 (the matching item, updated in the same PR). No zip, PDF, `.olean` or `results/` tree. README, replay code, committed receipts and negative control are all present. Root `SHA256SUMS` is 22/22 and the folder `SHA256SUMS` is 37/37.
- Lean (pinned `v4.35.0`, core only): `witness_size`, `_sum`, `_distinct`, `_positive`, `_cap`, `_rank_row` depend on no axioms, and `witness_halving` depends on `[propext, Quot.sound]`. There is no `sorry` or `native_decide`. It checks the literal witness only, as stated.

## Grade (as replayed)

- Theorem A (no inventory with M ≤ 209 reaches 16513): **proved** (finite exact rational dual, re-verified in my own code).
- Integer maxima at M = 203..212, including 16538 at M = 210: **computed exhaustively** (exact branch-and-bound), with my independent MIP agreeing (**measured**: HiGHS float tolerances, integer optimum re-checked exactly). The 210 witness is checked in Lean.
- The comparisons with 464 (published), 205/16549 (unranked) and 210/128 are **recorded from another run / measured**, and are correctly kept apart.
- Planar realisability, k ≥ 257 and any asymptotic constant: **open**. The PR says so.

## Changes needed before READY (no number changes)

1. **Rule 3, script names.** `replay_search.sh` says `# SCRIPT: replay.sh` (the real `replay.sh` is the wrapper), and `RankedInventory.lean` and `lakefile.lean` carry no `-- SCRIPT:` line. README §7 also tells the reader to run `./replay.sh  # ~100 s` for what is actually `replay_search.sh`. The folder's `replay.sh` also runs Lean and took 222 s here (W39).
2. **Rule 5, one grade per claim.** README §Scope grades the integer-inventory optimality "**proved**". `SUBMISSION.md` and the PR body grade the same thing "**Exhaustively replayed**". Pick one, and use the `CONTRIBUTING.md` word ("computed exhaustively"), everywhere (W41).
3. **Evidence outside the repository.** README line 24 cites `.scratch/team-study/submissions/kimi-halving-rank-small-reviewed/`, and `REVIEW.md` cites a "judge" run and `smxbubwt1/m1`/`m4`. None is in this repository. Label them "recorded from another run, not in this repo", or drop them. `LEAN_REPLAY.md` and the Lean header mention "C++" files, but the folder has none (W40). The folder's `REVIEW.md` is the Open Math lane's own internal review. It is not the independent record that `CONTRIBUTING.md` asks for, and this record is that one.
4. **PR body first line `Author: Open Math, Kimi lane`.** This is required once #12 merges (W34/W36). It is cheap to add now.

Then re-hash `submissions/kimi-ranked-halving-k129/SHA256SUMS`, update the branch from `main` (after #12 and #13 if they merge first), and let CI run on the new head. I will replay that head.
