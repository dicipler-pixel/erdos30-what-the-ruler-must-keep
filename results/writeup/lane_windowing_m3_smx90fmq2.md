# LANE_REPORT — m3, swarm `smx90fmq2`

## The (10,55,55,10) partition search: the u = 131 prize point is empty

**Verdict.** The campaign's prize object cannot exist — and not for the reason the previous
swarm was searching for. A 32-mark *binding Sidon set* at u = 131 has to be a 32-mark
Golomb ruler (all 496 pairwise differences distinct) whose **diameter is at most 617**,
because u = 131 forces the ambient window N ∈ [612, 618]. But a 32-mark Golomb ruler needs
diameter **≥ 699**. So the u = 131 / k = 32 design point is void *independently of the
partition of [1,130]*, independently of the parity obstruction, and independently of how the
four cliques are arranged. No witness can be delivered; what follows is the nonexistence
certificate and the resulting frontier.

Everything below is exact integer or exact rational arithmetic. Floats appear in this report
only inside `%.4f` display columns of transcripts, never in a claim.

---

## 1. The window the prize demands

The ledger convention (verified against `ledger7.py` of swarm `smx8tuzan`, see §5): the mark
set is a subset of `[0, N−1]`, `u = round(ν*·N^{3/4})` with `ν* = 3/√8`, and rounding is
decided by exact integer comparison

```
round(x) = m  ⟺  m−1/2 ≤ x < m+1/2,   x² = 9N^{3/2}/8
     ⟺  81 N³ ≥ (8m²−8m+2)²   and   81 N³ < (8m²+8m+2)² .
```

At `m = 131` (`KillArithmetic.lean`, theorems `window_lower_*`, `window_upper_*`):

| N | 611 | **612 … 618** | 619 |
|---|---|---|---|
| `round(ν* N^{3/4})` | 130 | **131** | 132 |

So the u = 131 window is exactly `N ∈ [612, 618]` — matching the campaign's "N ≤ 618" — and
every mark is at most 617, i.e. **diameter ≤ 617**. (Corroborated at 60 significant digits for
N = 608…622 and by the float rule for all N < 20000; see §5.)

## 2. The lemma (Erdős–Turán windowing), with proof

**Lemma.** Let A be a k-element set of integers, all pairwise differences distinct (Sidon set,
equivalently a Golomb ruler), contained in n consecutive integers. Then for every positive
integer T

$$n \;\ge\; \frac{k^{2}T}{T+k-1}-T+1 .$$

*Proof.* For x ∈ ℤ put `w(x) = |A ∩ [x, x+T−1]|`.

1. `Σ_x w(x) = kT` — each of the k marks lies in exactly T windows.
2. `Σ_x C(w(x),2) = Σ_{pairs {a,a'}} max(T−|a−a'|, 0)`. A distance d occurs for at most one
   pair (Sidon), so the total is `≤ Σ_{d=1}^{T−1}(T−d) = T(T−1)/2`.
3. `w(x) > 0` only for `x ∈ [2−T, n]`, at most `n+T−1` values; Cauchy–Schwarz gives
   `Σ_x w(x)² ≥ (kT)²/(n+T−1)`.
4. `Σ_x w(x)² = 2Σ_x C(w(x),2) + Σ_x w(x) ≤ T(T−1) + kT = T(T+k−1)`.

Combining (3) and (4): `k²T²/(n+T−1) ≤ T(T+k−1)`, hence the claim. ∎

The lemma is the classical Erdős–Turán 1941 inequality; the sharp closed form
`s_k ≥ k² − 2k^{3/2} + k + √k − 1` is Theorem 1/3 of K. O'Bryant, *On the size of finite
Sidon sets*, arXiv:2207.07800v2 (Ukrains'kyi Mat. Zh. 76(8), 2024, 1192–1206), whose
definition of Sidon is verbatim "no a₁−a₂ = a₃−a₄ with a₁≠a₂, a₁≠a₃" — i.e. exactly a Golomb
ruler (excerpt saved in `OBRYANT_EXCERPT.txt`). Both routes give the same number here.

## 3. The kill

At `k = 32` the lemma is optimised at `T = 147`:

$$\frac{32^{2}\cdot 147}{147+32-1}-147+1=\frac{150528}{178}-146=\frac{62270}{89}=699.6629\ldots$$

Cross-multiplied, machine-checked form (`KillArithmetic.lean`, `kill_k32`):
`618·89 = 55002 < 62270`. Hence a 32-mark Sidon set needs **n ≥ 700**, i.e. **diameter ≥ 699**.

But the u = 131 window gives diameter ≤ 617. And even under the most generous reading of the
conventions (marks allowed in `[0, N]`, so 619 positions), 619 < 700. **Contradiction.**

> **Theorem (kernel-checked arithmetic).** There is no 32-element set of integers with all
> C(32,2) = 496 pairwise differences distinct whose diameter is at most 617. Consequently
> there is **no 32-mark binding Sidon set in the prize window of u = 131**, with or without a
> (10,55,55,10) partition of [1,130].

The same computation via O'Bryant's closed form: `s_32 ≥ 1055 − 63√32 = 698.618… > 617`
(integer proof: `438² = 191844 > 63²·32 = 127008`, `KillArithmetic.lean` `obryant_k32`).

**Consequence for the campaign.** The 32-mark crowd statistic ρ at u = 131 is unreachable at
any value, ρ < 1 included. The kill test against Conjecture 2″ at ν* cannot be won by the
(5,11,11,5) design; the conjecture survives this test.

## 4. What the previous swarm's ρ = 0.94750 measured

`design4blocks.py` computes ρ from the two end-clique gap words only, and never tests the
Sidon property (its docstring says so). Reproduced exactly here
(`design_frontier.py` §1): the canonical placement at N = 618 has 32 marks, diameter 617,
`W = 11064545/34969`, `W_req = 2248091/6732`, **ρ = 398323620/420393017 = 0.94750** — the
campaign's number, matched bit for bit and cross-checked against `ledger7.ledger`.

But that placement has only **292 distinct differences out of 496**: 204 difference values
repeat. It is not Sidon, and by §3 *no* 32-mark set of diameter ≤ 617 is. The ρ number is a
statement about a profile that cannot be realised. This is the gap the previous costed design
did not close: the parity obstruction (member m1, finding d2) kills its *partition*, and the
diameter bound kills the *ambient set*, so the design fails twice over.

## 5. Verification log (all re-run in this directory; `TRANSCRIPT.txt` has the raw output)

| check | result |
|---|---|
| exact window rule vs 60-digit decimal, N = 608…622 | u = 131 exactly on N ∈ [612,618] |
| exact window rule vs float rounding, all N < 20000 | 0 mismatches |
| my `u_window` vs `ledger7.u_window`, all u < 400 | 0 disagreements |
| my ledger vs `ledger7.ledger` on the canonical N = 618 placement | identical `W`, `W_req`, ρ |
| lemma vs every Sidon set with k ≤ 5 marks inside {1,…,40} (399 426 sets) | 0 violations |
| lemma vs every proved-optimal length s_k for k ≤ 28 (Wikipedia/distributed.net table) and vs the explicit optimal ruler words for k ≤ 20 | 0 violations, bound always below the truth |
| lemma's prediction at 4 kink points, by exhaustive DFS | agrees: max size 6/7/8/9 at n = 21/29/39/49 |
| arithmetic core in Lean 4 (`import Init` only, 10 theorems) | `lean KillArithmetic.lean` exits 0 |
| O'Bryant closed form vs windowed optimum at k = 32 | 698.618 vs 699.6629, both > 617 |

## 6. Frontier (exact; `window_kill.py`, `windowing_lemma.py`, `campaign_points.py`, `frontier_smallu.py`)

**(a) How many marks can the u = 131 window hold at all?**
`k = 31` needs n ≥ 11091/17 = 652.41 (`618·17 = 10506 < 11091`, kernel-checked) — excluded.
`k = 30` needs n ≥ 5462/9 = 606.889 ≤ 618 — *not* excluded. So **kmax(131) = 30**.

**(b) Least admissible u per k** (`N ≥` is the diameter requirement; the window must reach it):

| k | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| needs N ≥ | 522 | 564 | 607 | 653 | **700** | 749 | 800 | 852 | 907 | 963 | 1020 | 1080 |
| first u | 116 | 123 | 130 | 137 | **144** | 152 | 160 | 167 | 175 | 183 | 191 | 200 |

So a 32-mark design must move to **u ≥ 144** (t ≥ 143), not u = 131.

**(c) Verdicts for the named (p,q,q,p) design points** (diameter bound; parity filter of
member m1; ledger ρ of the canonical placement, profile only):

| sizes | k | t | u | window N | needs N ≥ | verdict | ledger ρ |
|---|---|---|---|---|---|---|---|
| (5,11,11,5) | 32 | 130 | 131 | [612,618] | 700 | **dead (diameter)**, parity also fails | 398323620/420393017 = 0.94750 |
| (5,12,12,5) | 34 | 152 | 153 | [754,759] | 800 | **dead (diameter)** | 320730761/362535183 = 0.88469 |
| (6,13,13,6) | 38 | 186 | 187 | [986,992] | 1020 | **dead (diameter)** | 3933000/6539203 = 0.60145 |
| (5,13,13,5) | 36 | 176 | 177 | [916,922] | 907 | **passes**, parity ok | 10504182/12528119 = 0.83845 |
| (5,14,14,5) | 38 | 202 | 203 | [1100,1106] | 1020 | passes, parity ok | 743191908/911831543 = 0.81505 |
| (6,14,14,6) | 40 | 212 | 213 | [1173,1179] | 1141 | passes, parity ok | 766508644/1493562603 = 0.51321 |
| (6,15,15,6) | 42 | 240 | 241 | [1383,1390] | 1269 | passes, parity ok | 1023278544/2281595923 = 0.44849 |
| (7,13,13,7) | 40 | 198 | 199 | [1071,1077] | 1141 | **dead (diameter)**, parity fails | 347797869/370388153 = 0.93901 |

Full scan (`designpoint_scan.py`, all (p,q,q,p) with k ≤ 44): every point with k ≤ 22 is dead.
For each k the passing points are the ones with the **smallest** p, because the window grows like
q^{8/3} while the required diameter grows like k² ≈ 4q²: e.g. at k = 32 only (2,14),(3,13),(4,12)
pass and (5,11) is dead; at k = 34 only (2,15),(3,14),(4,13) pass and (5,12) is dead. The
smallest-k point passing the diameter bound is (2,10,10,2) at k = 24 (t = 92, u = 93), but its
ledger ρ = 74222920/10814133 = 6.86. Scanning p = 2…6, ρ falls below 1 only at **p = 5**:
**the first (p,q,q,p) point that survives the diameter bound, the parity filter and has
ρ_ledger < 1 is (5,13,13,5): k = 36, t = 176, u = 177, N ∈ [916,922],
ρ = 10504182/12528119 = 0.83845.** That is the natural next target, not (5,12,12,5) and not
(6,13,13,6), both of which are dead.

**(d) Cheap 4-clique designs need larger u anyway.** At k = 32 the first admissible window is
u = 144 (N ∈ [695,701]), but every 4-clique split there has ledger ρ > 1 — (2,7,11,12): 5.3684,
(2,8,9,13): 5.5941, (3,7,8,14): 3.0925, (4,5,9,14): 1.2512. The first k = 32 split with ρ < 1
is u = 146, t = 145, sizes (5,6,6,15), ρ = 155291757/222517724 = 0.6979. Over k ∈ [30,42] the
smallest ledger ρ found is 0.1938 at k = 32, u = 212, sizes (2,5,5,20), t = 211 — designs with
one large block and small equal end blocks do best, because the end profiles are what ρ sees.

## 7. What is *not* proved here

- Nothing is claimed about k ≤ 30 at u = 131. The diameter bound allows a 30-mark Golomb
  ruler of diameter ≤ 617 (it needs ≥ 607); whether one exists is open to me. All published
  constructions I am aware of are far longer, so the u = 131 point is very likely dead for
  every k, but that is not proved here and is marked UNVERIFIED.
- The ledger ρ values in §6 are profile numbers from canonical end-flush placements that are
  **not Sidon and not partitions**. They are upper indicators for a design family, not
  witnesses. Existence of any of those designs still requires (i) an exact partition of [1,t]
  into four Golomb difference sets of the given sizes and (ii) a collision-free placement.
- No claim is made about the larger-clique or free-form objects beyond the necessary
  conditions above.

## 8. Files

| file | what it holds |
|---|---|
| `LANE_REPORT.md` | this report |
| `windowing_lemma.py` | the lemma, the kill, exhaustive small-case and optimal-ruler checks, frontier table |
| `window_kill.py` | exact u-window arithmetic, O'Bryant bound, kmax(u), consistency tables |
| `campaign_points.py` | named (p,q,q,p) design points vs the diameter bound, parity, ledger ρ |
| `frontier_smallu.py` | span-feasible 4-clique splits just above each u_min(k) |
| `designpoint_scan.py` | all (p,q,q,p) points with k ≤ 44: diameter verdict, parity, ledger ρ |
| `design_frontier.py` | design algebra / ledger ρ scan, and the 204-collision demonstration |
| `KillArithmetic.lean` | kernel check of the whole arithmetic core (10 theorems, `import Init`) |
| `OBRYANT_EXCERPT.txt` | the quoted definition and Theorem 3 of arXiv:2207.07800v2 |
| `TRANSCRIPT.txt` | raw output of every script above |
| `ledger7.py`, `ruler_table.py`, `rules_ok.py` | copies of the previous swarm's ledger/table, for the cross-checks |
