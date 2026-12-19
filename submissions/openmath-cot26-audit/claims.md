# Inventory: Carter–O'Bryant–Tao, "On the diameter and distribution of Sidon sets"

Source: arXiv:2610.36207v1, LaTeX from `arxiv.org/e-print/2610.36207` (gzip, 201,025 bytes),
`source/src/main.tex` 1474 lines, dated 2026-10-28. Read 2026-12-08.

`R` = a result the paper owns. `E` = a result it cites and uses.

| id | where | statement (short) | status here |
|---|---|---|---|
| R1 | Cor 1.1, line 131 | diam(A) ≥ k²(1/(1+0.945/√k) − 0.945/√k) − 1 ≥ k² − 1.89k^{3/2}; and \|A\| ≤ N^{1/2}+0.945N^{1/4}+0.447 | first inequality **proved** (Lean, `lean/SidonSlack.lean`); second **gap**, I1 |
| R2 | Cor 1.2, line 139 | k ≥ 483 ⇒ diam ≥ k²−1.88607k^{3/2} and k ≤ N^{1/2}+0.94304N^{1/4}+0.44466 | diameter part rests on the §7 computation (not verified); cardinality part **gap**, I1 |
| R3 | Def, line 304 | γ-Golomb ruler | definition, read |
| R4 | Cor, line 317 | minimum diameter of a γ-Golomb ruler | audit in progress |
| R5 | Cor, line 341 | distribution bound on \|a_ℓ−a_1−((ℓ−1)/(k−1))(a_k−a_1)\| | audit in progress |
| R6 | Cor, line 349 | distribution bound on max_i(a_{i+1}−a_i) | audit in progress |
| R7 | Def 2.1, line 399 | WT-triple | read |
| R8 | Lemma 2.2, line 421 | WT-triples lemma | audit in progress |
| R9 | Thm 2.3, line 521 | the Caicedo–Martos–Trujillo bound | **external, E1** (restated with proof from the source; not proved again here) |
| R10 | Lemma 3.1, line 578 | `lem:big L` | audit in progress |
| R11 | Lemma 3.2, line 609 | `lem:tau slide` | audit in progress |
| R12 | Thm 4.1, line 620 | the main theorem (`thm:motivation`) | audit in progress |
| R13 | §5, lines 746–972 | distribution of γ-Golomb rulers | audit in progress |
| R14 | Thm 6.1, line 977 | lower bound on WT-triples | audit in progress |
| R15 | Conj 6.2 / Thm 6.3 / Thm 6.4, lines 1000–1057 | WT-triple structure; Δ lower bound | audit in progress |
| R16 | §7, lines 1100–1291 | the optimization computation behind b = 1.88607 at k = 483 | audit in progress |

## External assumptions

| id | where used | statement | checked against |
|---|---|---|---|
| E1 | Thm 2.3, line 521 | the Caicedo–Martos–Trujillo bound, as restated | the paper's own restatement only |
| E2 | line 143 | the previous best diameter bound, attributed to Carter–Hunter–O'Bryant | **inconsistent with the paper's own convention**, I2 |
| E3 | line 145 | Hou–Zhao, \|A\| ≤ N^{1/2}+0.9435N^{1/4}+O(1) | as stated by the paper; not fetched |
| E4 | line 147 | Erdős–Turán 1941: b_k ≤ 2; Singer 1938: b̄∞ ≥ 0 | as stated by the paper |
| E5 | line 155 | b_k exact for 1 ≤ k ≤ 28, b_28 = 199/(56√7) | not verified |

## Coverage

Results formalized in Lean: **2 of 16** (the slack identity and the cubic inequality behind
R1's second inequality). Results whose statement was read and compared with the source: 16 of
16. Results whose proof was reconstructed: R1 only, by me. The rest are the six-member audit
recorded below and in `audit/`.
