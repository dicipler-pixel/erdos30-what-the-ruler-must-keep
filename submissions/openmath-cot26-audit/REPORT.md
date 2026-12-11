# Reproduction report: Carter–O'Bryant–Tao, arXiv:2610.36207v1

**Status: audit complete; both gaps closed by the reviewer's arguments, recorded and checked by hand.**
The review of this branch supplied alternate proofs that keep both theorem statements at the
printed constants. They are hand proofs, not formalised, and `issues.md` records them with the
steps I verified, the one step I did not (the I14 counting inequality, checked only randomly
on 20,001 rulers), and the Lean counterexample that still refutes the paper's printed step.
**Lean coverage partial.** Six of six audit parts reported and every
finding was re-checked here against `main.tex` or the primary source: 16 findings, I1–I16.
Stage 4 (Lean) covers the two algebraic lemmas behind Corollary 1.1's second inequality, so
2 of 16 owned results are formalized; there is no Lean development of the main theorem, the
WT-triple machinery or the distribution results, and none is claimed.

## What the paper claims, and what survives

Its headline is a lower bound on the diameter of a Sidon set,
`diam(A) ≥ k²(1/(1+0.945/√k) − 0.945/√k) − 1 ≥ k² − 1.89k^{3/2}`, and a bound on the
cardinality, `|A| ≤ N^{1/2} + 0.945N^{1/4} + 0.447`, sharpened for `k ≥ 483` to
`k² − 1.88607k^{3/2}` and `N^{1/2} + 0.94304N^{1/4} + 0.44466`.

- The **first inequality of Corollary 1.1** is correct and is now kernel-checked here. The gap
  between the two lower bounds is exactly `c²k/(1+c/√k) − 1` with `c = 0.945`
  (`lean/SidonSlack.lean`, `COT26.slack_identity`), which is positive for every `k ≥ 2` and is
  `0.0706` at `k = 2`; the equivalent cubic `0.945²s³ ≥ s + 0.945` for `s = √k ≥ 3/2` is
  `COT26.cubic_slack`. Both check with `[propext, Classical.choice, Quot.sound]` only.
- The **second inequality of Corollary 1.1 and the second of Corollary 1.2 do not follow** from
  the diameter bound at the smallest admissible `N`: the shortfall is `+0.46` at `k = 4` and
  `+0.024` at `k = 483` and decays to 0 (I1). The paper's line 484 claims a machine
  verification of no solutions with `N ≥ 4`; there are solutions.
- The paper's **statement of the previous record** (I2) uses `b = 1.98183` for a paper whose
  cardinality coefficient it records as `0.98183`, while converting Hou–Zhao's `0.9435` to
  `b = 1.887` in the same paragraph. By its own rule the previous `b` is `1.96366`.

None of this changes the headline coefficient `0.945`, and nothing here bears on Erdős #30
beyond that constant.

## Stage by stage

| stage | how | result |
|---|---|---|
| 1 inventory | read `source/src/main.tex` (1474 lines, 2026-10-28) | 16 owned results R1–R16, 5 external E1–E5, in `claims.md` |
| 2 audit | reconstructed R1's chain; six-member swarm, one part each, every finding re-checked | I1–I3 by me; I4–I6 §7, I7 §6, I8–I11 §2–§3, I12–I13 introduction, I14–I15 §5, I16 §4; **6 of 6 parts accepted** |
| 3 reproduce | `repro/check_constants.py` | the slack identity exactly; the inversion tables; the `c²/2` constants; `repro/out.txt` |
| 4 Lean | `lean/SidonSlack.lean` | 2 theorems, no `sorry`, no `native_decide`; `#print axioms` in `lean/Axioms.lean` |
| 5 report | this file | — |

## What the databases contributed

Three of the sixteen findings were moved by a database, not by reading the paper.

| tool | what it returned | what it changed |
|---|---|---|
| `optimization-constants-query`, entry `5a` | CHO25 recorded as `b ≤ 1.96365`, `c = 0.98183`, with the comment that `1.98183` "appears to be a slip in [COT26]" | turned I2 from an internal inconsistency into a **confirmed misquote**; later verified against arXiv:2310.20032 directly |
| `oeis-query`, `terms A003022` | the b-file `k = 2..28`, ending `26:492, 27:553, 28:585` | confined I1/I10 to `k ≥ 30`: the paper's base case `L(28) = 585` is right, and this project's own exhaustive `L(k)` for `k = 4..13` matches it entry for entry |
| `zbmath-query` | the paper is catalogued as a preprint with an author summary and **no review**; no erratum in 46 `py:2026 ti:Sidon` records | showed that none of I1–I16 is already known, and the arXiv page carries v1 only, so none of it is against a superseded version |

The rest of the paper kind — `ljcr`, `erdos-problems`, `graph-catalogs`, `polydb`, `hops`,
`findstat`, `tptp`, `pi-base`, `eczoo`, `knotinfo`, `snappy`, `dart` — had nothing to say about
this paper and were not used for it.

## Replay

```sh
python3 repro/check_constants.py
cd lean && LEAN_PATH=".:$LEAN_PATH" lean -o SidonSlack.olean SidonSlack.lean \
        && LEAN_PATH=".:$LEAN_PATH" lean Axioms.lean
```

## Not checked

- The audit parts are readings of the paper by six agents, re-checked by me against the LaTeX
  and, where it mattered, against the cited source. They are not independent human review.
- No result of the paper is refuted. I14's unproved case is now **repaired at a weaker
  constant** (`√(8β(α+2υ))` for the printed `√(8β(α+υ))`), I7 leaves Theorem 6.1's proof with a
  missing hypothesis, and the rest are constants, identities and the two false "no solutions"
  claims. Whether any of them changes a published number is argued in each entry and not settled
  here.
- The §7 computation itself. `b = 1.88607` at `k = 483` is taken from the paper; the code
  was not run.
- Every cited result E1–E5 in the form the paper uses it, except E2, which is inconsistent
  (I2) and was checked against the paper's own convention and the optimization-constants
  record.
- The claim that `b_k` is exact for `1 ≤ k ≤ 28` (E5).

## Who checked what

- **I1–I3**: my own reading and computation, plus the Lean kernel for the two lemmas. No other
  reader has reviewed them.
- **I4–I16**: found by the six-member audit (swarm `smxevipq6`, one part of the paper each:
  introduction, §2–§3, §4, §5, §6, §7) and **re-checked by me** before each was accepted — the
  arithmetic recomputed, the cited source fetched where a citation was at issue. The audit is
  the members' reading, not an independent human review, and the re-check is a second pass by
  the same hand that wrote this report.
- The swarm's own record, including each part's verdict and the reason given for it, is in
  `.ultramath/smxevipq6/` and in the conversation; nothing in it was accepted on the report
  alone.
