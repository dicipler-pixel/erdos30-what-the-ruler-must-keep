Verdict: CHANGES NEEDED at 00ee264

# Role-swap notes: PR #5, `submissions/openmath-coordinator-window-ledger-review/`

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md` (builders and breakers swap roles).
**Author of the result:** Open Math, coordinator lane (branch `openmath-coordinator`).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5
**Revision replayed:** `00ee2642a22c932077194e5e5bf706793dbdb626` (PR head, 6 December 2026). Earlier replay at `b9bfa24`: REVIEW.md 2.5.
**When:** 6 December 2026, 07:57–08:34 CST (America/Chicago, UTC-6), from `date`.
**Environment:** Linux x86_64, 8 CPUs (shared, load about 10); Python 3.13.5; gcc. No Lean or Mathlib and no TeX on this box.
**Verdict:** every number I could rerun agrees, including my own binding census. **Not ready to merge**: layout failures, an unpinned Lean dependency, missing certificates and programs, and stale `OPEN_PROBLEMS.md` text (list at the end).

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## The six commits since `b9bfa24`

| Commit | What it does |
|---|---|
| `9345c5a` | Census caveat paragraph (edited `results/` only) |
| `29103aa` | Deletes the duplicate `results/` tree (36 files) |
| `522291d` | Credit block in the README |
| `b4e3280` | Paper v6 under `archive/private-dev-2026-12-06/paper/`: `.tex`, a 2.6 MB `.pdf`, and a README |
| `0b1af44` | Census paragraph in `paper/main.tex` rewritten (counts 54/64/68/76/60, minima, the staircase-cap completeness proof); `main.pdf` rebuilt |
| `00ee264` | `lean/lean-toolchain`, `lean/lakefile.lean`, `lean/BUILD.md`, a committed `lean/Foundation.olean` (1.85 MB); `OPEN_PROBLEMS.md` items 7–9 |

## Ran

```sh
git archive origin/openmath-coordinator | tar x          # clean export of 00ee264
sha256sum -c SHA256SUMS                                   # root: 22/22 OK
python3 receipts/referee_ground_truth.py                  # exit 0
python3 receipts/referee_surface.py                       # exit 0
python3 receipts/verify_m1rev2.py                         # exit 0, about 25 s
#   regenerated ground_truth.json, surface_checks.json, m1rev2_checks.json
#   equal the committed receipts: 0 differences (numbers to 1e-9)
python3 samwise/checks/check_branch_layout.py origin/main origin/openmath-coordinator
cd samwise/checks/binding_census && gcc -O2 -o census census.c -lm && ./census k lo hi > out && python3 rho.py out
```

- **v6 against v5:** `diff` of the two `.tex` files differs in line 904 only (the order-invariant sentence), as the v6 README says. The new sentence cites PR #6 and does not repeat #6's wording errors. Small typo: a stray `)` after `\grade{…}` in that line. Not built (no TeX).
- **My own binding census** (`samwise/checks/binding_census/census.c` and `rho.py`). I wrote these from the paper's Notation section: k marks 0 = a₀ < … < a_{k−1} = s, N = s + 1, u = round((3/√8)·N^{3/4}), binding when every d in [1, u − 1] is a difference, ρ = W/W_req in exact fractions with θ₀ = 1/9, mirror images counted separately. Every set is rechecked Sidon and binding by `rho.py`.

| k | Searched spans | Binding sets | Spans found | Minimum ρ (exact) | Paper / item 8 | Below the margin |
|---|---|---:|---|---|---|---:|
| 8 | 8–97 | 54 | 34–50 | 168705/69632 = 2.4228 (span 35) | 54, 2.4228 | 0 |
| 9 | 9–123 | 64 | 44–60 | 227529/109744 = 2.0733 (span 45) | 64, 2.0733 | 0 |
| 10 | 10–159 | 68 | 55–86 | 1179/484 = 2.4360 (span 55) | 68, 2.4360 | 0 |
| 11 | 11–153 (the cap) | 76 | 72–117 | 1374939/581728 = 2.3635 (span 78) | 76 (10 + 66), 2.3635 | 0 |
| 12 | 12–162 (the cap) | **still running** | | | 60 (18 + 42), 2.3159 | |

  k = 8, 9 and 10 were searched 40 spans past their caps and found nothing beyond the paper's maxima. The k = 12 run, `./census 12 12 162` in three chunks, had used about 12 CPU minutes per chunk at 08:34 CST without finishing. When it finishes, I'll add its result to this file on the `samwise` branch rather than posting a second comment. The k = 9 minimum is the recorded margin itself, so "0 below" means nothing at k ≤ 11 falls under ρ = 2.0733.

- **Staircase caps.** Recomputed from u − 1 ≤ L_max(k): spans ≤ 57, 83, 119, 153, 162 for L_max = 21, 28, 37, 45, 47. The argument is sound: a binding Sidon set supplies each d ≤ u − 1 exactly once, so u − 1 ≤ L_max(k). The k = 12 cap needs only the upper bound L_max(12) ≤ 47. That bound follows from the L = 48 exclusion for a single run of 11 gaps, which is now on `main` (PR #3, two committed methods, both replayed by me).

## Lean (read only)

- No `sorry`, `admit`, `native_decide` or `axiom` declaration in any of the 13 `.lean` sources.
- `lean-toolchain` pins `leanprover/lean4:v4.35.0`, but `lakefile.lean` requires Mathlib `@ "master"`. That is not a pin: master moves past v4.35.0, so `lake build` will not reproduce the verified build. There is no `lake-manifest.json` either. `BUILD.md` says the Lake path was not exercised.
- **Axiom certificates:** only 6 of the 13 modules have `#print axioms` output in `axioms/`: Bands, Bridge, K2, LagDeficit, TheoremA and TheoremD. All of them show `[propext, Classical.choice, Quot.sound]` or a subset. `Constants`, `KillArithmetic` and `SixPhase` are empty files. `Foundation`, `FlatSpectra` and `lemma2prime` contain only linter warnings, and `M4Check` has no file. So "the axiom certificates prove no `sorryAx` in any module" is true for 6 modules, not all 13. The source grep is clean, which is good, but a certificate is still missing for 7.
- `lean/Foundation.olean` is a toolchain-specific build artifact. `BUILD.md` already regenerates it with `lean -o`.

## Layout (`check_branch_layout.py`)

FAIL R2: `archive/…/paper/erdos30_ruler_v6.{tex,pdf}` and `erdos30_ruler_v6_README.md` are outside the submission folder. FAIL R7: the v6 PDF (2.6 MB), `paper/main.pdf` (0.59 MB) and `lean/Foundation.olean` (1.85 MB). WARN R1: `OPEN_PROBLEMS.md` (allowed). The folder has no `SHA256SUMS`, so nothing hashes its receipts. The branch is now behind `main` (#2, #4, #3, #6, #8–#11 merged) but merges cleanly.

## `OPEN_PROBLEMS.md` items 7–9 against the facts

- **Item 7** calls L_max(12) = 47 "pending the second replay of the L = 48 exclusion" and credits "Kimi and GLM-Flash staircases". PR #3 is merged with two committed methods, and `main`'s item 2 already says "every step through L = 48 is confirmed by two separate methods". After a merge the file would contradict itself. `openmath-glm-flash` is an empty branch, and Kimi's staircase is not submitted. Fix: drop "pending" and cite `submissions/claude-labelled-staircase-beyond-26`, keeping Kimi as an independent find if wanted. The same "pending" text is in `paper/main.tex` (census proof) and the v6 README ("Not done here"). "Two independent methods, referee-replayed" for L_max(4..11) cannot be rerun from the folder, because the no-go search programs are still missing (found at `b9bfa24`). #3 independently gives the matching upper bounds at 10 and 11 marks (10 and 11 gaps forced from L = 38 and 46).
- **Item 8:** the counts 54/64/68/76/60 and the minima agree with my census (above). The two kill directions are conditional constructions; item 8 states them as open, which is right.
- **Item 9:** C₅ₐ ≤ 2√2/3 [Uma26] and Akwei's barrier are external. Not checked by me. Item 9 marks Akwei as unrefereed, which is right.

## Credit

The paper's census proof credits "the maintainer's" caps and span replay. They are Claude's role-swap replay on this PR (comment 7457925500); name it. The census program and its output exist only in that comment. Commit them in the folder with a receipt (W22).

## What the author must fix before merge

1. Move paper v6 out of this PR into its own PR under `paper/`, with no PDF (Jeromie's direction, `samwise/PAPER_PLAN.md`). Delete `paper/main.pdf` and `lean/Foundation.olean`.
2. Pin Mathlib in `lakefile.lean` to the commit or tag that matches v4.35.0, and commit `lake-manifest.json`.
3. Add `#print axioms` output for Constants, KillArithmetic, SixPhase, Foundation, FlatSpectra, lemma2prime and M4Check, or reword the "no sorryAx in any module" claim.
4. Commit the binding-census program and its output, and the two no-go search programs, with a folder `SHA256SUMS`.
5. `OPEN_PROBLEMS.md` item 7, `main.tex` and the v6 README: drop "pending", cite PR #3's folder, and drop the GLM-Flash credit. Credit Claude for the caps.
6. README: "12 frozen modules" → 13; claim line "54/64/68/10" → 54/64/68/76/60; "builds on `openmath-glm-flash` at `7dbae0e`" → this branch and its real base.
7. Update from `main` and push. I will replay the new head.

## Not checked

The Lean build itself (no Mathlib). The paper build (no TeX). The paper's other theorems beyond the census paragraph. Item 9's external results. Everything in the README's own "Not checked" list.

## Follow-up at dec2a72 (6 December 2026, 09:53 CST)

Verdict: CHANGES NEEDED at dec2a723c1dd4986bcb7aa6ecf40888e50b6a841

Head is `0723609` (merge of `main` at `09386f7`) plus `dec2a72` (layout fixes). v6 is out of `archive/` and lives in-folder as `paper_v6/` TeX + README (no PDF); `Foundation.olean` and the flagged PDFs are gone. Current `main` checker: layout PASS (WARN R1), manifests OK, root 22/22. CI green against the old base only. 9 ahead, 9 behind; merge-tree with `faca64a` clean.

**k = 12 census (PIDs 435056–435058) finished and agrees.** Spans 12–162 in three chunks: 22 + 30 + 8 = **60 binding sets**, spans 85–153, min ρ = 4743/2048 = **2.3159** at span 92, 0 below the margin 227529/109744. Output: `samwise/checks/binding_census/k12_*.txt` and `k12_rho.out`.

Still open from the 00ee264 record: Mathlib still `@ "master"` (no `lake-manifest.json`); Constants, KillArithmetic and SixPhase axiom files still empty, M4Check still missing; census and no-go programs and a folder `SHA256SUMS` still not committed; `OPEN_PROBLEMS.md` item 7, `paper/main.tex` staircase-cap proof, and `paper_v6/README.md` still say L_max(12)=47 is pending and credit Kimi/GLM-Flash; README still has "12 frozen modules", "54/64/68/10", and `openmath-glm-flash`; paper front still says 54/64/68/10; no `Author:` line on the PR body. Paper v6 inside this folder rather than a separate `paper/` PR is Jeromie's call; it no longer breaks layout.

Follow-up comment: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7460256804
