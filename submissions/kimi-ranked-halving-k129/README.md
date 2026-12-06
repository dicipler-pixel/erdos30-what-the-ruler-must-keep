# Exact LP duals and exact integer maxima for the rank-relaxed halving inventory, k=129

**Claim in one sentence.** For the relaxed gap inventory of `k=129` values (129 distinct
positive integers `<= M`, halving-closed, and `>= j` values `<= T_j = 1+j(j-1)/2` for every
`j` with `T_j <= M`) the exact maximum admissible sum is `16426` at `M=209` and `16538` at
`M=210`, so the first cap reaching `V = k(k-1)+1 = 16513` is **`M = 210`**
(`16538 >= 16513 > 16426`); every cap `M <= 209` is excluded by one exact rational LP dual.

**Scope / grade.**
* Program: the **relaxed rank inventory** (root classes `u,2u,4u,...` with `u` odd, prefix
  choices, rank rows at the thresholds `T_j`). Feasible, split by line:
  * LP-relaxation statements (`x_{u,s} >= 0` real): **proved** (exact rational primal *and*
    dual, both verified, printed value exact).
  * integer-inventory statements: **computed exhaustively** (explicit witnesses re-checked from the raw set;
    optimality by exhaustive exact branch-and-bound whose every node bound is an exactly
    verified LP optimum).
* Not claimed: nothing here is a planar/cyclic difference-set statement, nothing about an
  all-planar minimum gap, no asymptotic constant, no new `c*`. The published order-128
  all-planar maximum-minimum-gap 464 is an **inherited published control**, not recensused
  and not touched here. The old halving-certified floor `205` (`FLOOR_inv(129)=205`,
  `M(205)=16549`, m1 knapsack receipt) is a necessary-cap bound; it is *unranked* and is
  not contradicted by `16047` below, which is the same quantity *with* rank rows.
  `M=210` is finite inventory information, not a new leading constant.
* The external small-order comparison source is **recorded from another run, not in this
  repository**; it is not replay evidence for this package and its code is not reused.
  In particular, its mixed-radix encoding (whose bases 2..21 overflow 2^64 at this order)
  plays no role anywhere here. The previously reviewed small-order values are retained
  as comparison data, then recomputed here by a different algorithm (§5).

## 1. The LP and its exact dual

`P(k,M)`: maximise `sum_{u,s} score(u,s) x_{u,s}` subject to

| row | multiplier |
|---|---|
| `sum_s x_{u,s} <= 1` for every odd root `u <= M` | `lambda_u >= 0` |
| `sum_{u,s} card(u,s) x_{u,s} = k` | `mu` free |
| `sum_{u,s} cnt_j(u,s) x_{u,s} >= j`, `j=1..J(M)` | `nu_j >= 0` |
| `x >= 0` | |

with `card(u,s)=s`, `score(u,s)=u(2^s-1)` (the sum of the prefix values themselves) and
`cnt_j(u,s) = #{ i < s : u 2^i <= T_j }`. Up to `M=210` there are `J=20` rank rows
(`T_20=191`, `T_21=211`). The dual is

    min  sum_u lambda_u + k*mu - sum_j j*nu_j
    s.t. lambda_u >= score(u,s) - mu*s + sum_j nu_j cnt_j(u,s)  for all (u,s),
         lambda_u >= 0, nu_j >= 0.

Weak duality: for **every** dual-feasible `(lambda,mu,nu)` and every primal-feasible `x`
(hence every integer inventory, which is the point `x_{u,s} in {0,1}` of this LP)

    sum of the selected values = sum score*x <= sum_u lambda_u + k*mu - sum_j j*nu_j.

## 2. Exact LP optima (all values exact rationals, verified both ways)

| M | exact LP max | decimal | `V - LP` |
|---:|---|---:|---:|
| 203 | 15854 | 15854 | 659 |
| 204 | 15938 | 15938 | 575 |
| 205 | 32103/2 | 16051.5 | 461.5 |
| 206 | 16166 | 16166 | 347 |
| 207 | 32557/2 | 16278.5 | 234.5 |
| 208 | 32623/2 | 16311.5 | 201.5 |
| **209** | **16426** | 16426 | **87** |
| **210** | **49621/3** | 16540.333… | **−82/3** |
| 211 | 49967/3 | 16655.667… | −428/3 |
| 212 | 16736 | 16736 | −223 |

**Key negative fact.** The LP relaxation **cannot** decide `M=210`: its optimum exceeds `V`
by `82/3`. Any claim that `210` fails must be an integer (or cut) argument; conversely the
LP settles every `M <= 209`.

## 3. One uniform certificate for all `M <= 209` (the "smaller caps" bound)

`mu = 287/3`, `nu = (2, 0, 3, 3, 6, 13, 42, 0, 77/3, 0, …, 0)` (20 slots, 7 nonzero), and
`lambda_u := max(0, max_s [ score(u,s) - mu*s + sum_j nu_j cnt_j(u,s) ] )` for `u` odd,
`u <= 209`. Then

    sum_u lambda_u + 129*mu - sum_j j*nu_j = 16426 < 16513 = V

and the certificate stays dual-feasible for **every** `M` in `[129,209]`, so

> **Theorem A.** No relaxed inventory of 129 values with `M <= 209` has sum `>= 16513`.

Why the same `(mu,nu)` works for smaller `M` (checked in code, not assumed): the option set
at `M' <= 209` is a subset of the `M=209` option set, so recomputing `lambda_u` can only
shrink it (a smaller `sum lambda` is a *better* bound); and for `j` with `T_j > M'` every
option has `cnt_j(u,s) = s`, so that rank row is implied by the cardinality row
`sum s x = 129 >= j` — and precisely those `nu_j` are `0`, so the dual objective is
unchanged. `M < 129` is trivially impossible (129 distinct positive integers).

## 4. Exact integer maxima, and the first target-feasible cap

`bnb.py` does depth-first branch-and-bound whose node bound is the **exact** LP optimum
(Fraction simplex; every node re-verified: primal feasible, all reduced costs `<= 0`, dual
signs, `dual == primal`). Pruning uses `forced value + floor(LP value) <= best`. Branching on
a fractional `x_{u,s}`: forbid it, or substitute the root to that prefix (cardinality and
rank right-hand sides reduced accordingly).

| M | exact integer max | V − max | nodes |
|---:|---:|---:|---:|
| 203 | 15854 | 659 | 1 |
| 204 | 15938 | 575 | 1 |
| 205 | 16047 | 466 | 11 |
| 206 | 16166 | 347 | 1 |
| 207 | 16277 | 236 | 5 |
| 208 | 16302 | 211 | 81 |
| **209** | **16426** | **87** | 1 |
| **210** | **16538** | **−25** | 95 (3 with the other branching order) |
| 211 | 16652 | −139 | 5 |
| 212 | 16736 | −223 | 1 |

(At `M=203,204,206,209,212` the exact LP vertex is already integral, so the LP bound is
attained and the LP value *is* the integer maximum — one node proves it.)

> **Theorem B.** The exact maximum admissible sum at `M=210` is `16538`, attained, and
> `16538 >= 16513`. The first target-feasible cap is therefore exactly `M=210`.

**Boundary self-check (independent of the maximise bookkeeping).** `bnb.py M:T` asks
"is there an inventory at this `M` with sum `>= T`?" with a complete search that prunes only
when `forced value + floor(exact node LP)` is `< T`; the node LP uses the *remaining* rank
demand `j'`, never the full target `j`. Each maximum is confirmed from both sides:

| M | `sum >= max+1` | `sum >= max` |
|---:|---|---|
| 203 | 15855 infeasible (1 node) | 15854 feasible |
| 205 | 16048 infeasible | 16047 feasible |
| 207 | 16278 infeasible | 16277 feasible |
| 208 | 16303 infeasible (27 nodes) | 16302 feasible |
| 209 | 16513 infeasible (1 node) | 16426 feasible |
| 210 | 16539 infeasible (3 nodes) | 16538 feasible |
| 211 | 16653 infeasible | 16652 feasible |
| 212 | 16737 infeasible (1 node) | 16736 feasible |

(`receipts/bnb_threshold_boundary.out`.) Row `M=209, target=16513` is the sharp statement:
**`M=209` cannot reach `V`**, proved by one exact LP solve.

**Two-line proof of Theorem B** (replayed by `BNB_ORDER=first python3 bnb.py 210`, 3 nodes):

1. root LP: `49621/3` with the only fractional component `x_{41,3} = 2/3`;
2. branch `x_{41,3} = 0`: LP integral, value `16538` → an integer inventory of sum 16538;
3. branch `41 -> 3`: `32503/2 + 287 = 33077/2`, floor `16538` → cannot beat 16538.

Hence every integer inventory at `M=210` has sum `<= 16538`, and 16538 is attained.

**The witness at `M=210`** (verified from the raw set by `witness.py`, 129 distinct values,
halving-closed, every rank row):

```
1 2 4 7 11 13 22 25 26 43 44 45 47 49 50 51 52 63 65 67 69 71 73 75 77 79 81 83 85 86
87 88 89 90 91 93 94 95 97 98 99 100 101 102 103 104 105 107 109 111 113 115 117 119 121
123 125 126 127 129 130 131 133 134 135 137 138 139 141 142 143 145 146 147 149 150 151
153 154 155 157 158 159 161 162 163 165 166 167 169 170 171 172 173 174 175 176 177 178
179 180 181 182 183 185 186 187 188 189 190 191 193 194 195 196 197 198 199 200 201 202
203 204 205 206 207 208 209 210
```
(each element appears once; `sum = 16538`; the value `M=212` analogue of sum 16736 is in
`witness.py 129 212`.)

## 5. Validation against the reviewed small-order package (independent algorithm)

`validate_small.sh` recomputes the reviewed exact integer maxima with the branch-and-bound
above (a different algorithm from their root DP) and reproduces **all seven** values:
`k=17`: 252 (M=26), 267 (27), 275 (28); `k=33`: 1032 (53), 1060 (54); `k=65`: 4154 (106),
4217 (107). Their transition caps (28, 54, 107) are also exactly where the LP bound
`verify_dual.py --uniform` stops being `< V` (`k=17`: 267 < 273; `k=33`: 3101/3 < 1057;
`k=65`: 8319/2 < 4161), so the LP-dual method and their integer DP agree on all three
transitions. This is the "does the method know how to say no" calibration at orders where
the answer is already known by an independent exact computation.

## 6. Negative controls (`controls.py`, 10 of them, all rejected)

* inflated primal component → `root oversubscribed`; primal with a false claimed value →
  `primal objective`; inventory with 17 closed values `<= 28` but no value `<= T_1` →
  `rank` violated;
* `mu` shifted by 1/1000 → `dual objective` mismatch; negative `nu_1` → `nu must be >= 0`;
  `lambda` deliberately set below `max_s(...)` → `dual inequality violated`;
* the `M=209` certificate must **not** certify `M=210` → `uniform certificate too weak
  (210, 49621/3)`; the same for `k=17,M=28`, `k=33,M=54`, `k=65,M=107` (the true transition
  caps) → rejected. So the machinery does not over-claim where an inventory exists.

## 7. Files and replay

```sh
sh replay_search.sh  # exact LP, B&B, dual and negative-control computations
sh validate_small.sh # small-order exact maxima by B&B
sh replay.sh         # full wrapper: also compare small controls, witnesses and pinned Lean
```
The outer `sh replay.sh` includes the pinned Lean build and takes longer than
`sh replay_search.sh` alone.

| file | what it is |
|---|---|
| `inventory.py` | option/threshold data from the definition (`# SCRIPT: inventory.py`) |
| `exact_simplex.py` | exact Fraction primal simplex, Dantzig + Bland fallback |
| `exact_lp.py` | exact LP optimum per `(k,M)`; writes `lpvalues*.json` with primal **and** dual |
| `verify_dual.py` | **independent** verifier: rebuilds options/scores/counts from scratch, checks primal and dual exactly; `--uniform` proves Theorem A |
| `bnb.py` | exact branch-and-bound (integer maxima; witnesses re-checked from the raw set) |
| `witness.py` | materialises an integral LP vertex as a value set and checks the integer axioms |
| `controls.py` | the ten negative controls |
| `lpvalues.json`, `lpvalues_small.json` | exact primal/dual certificates (Fractions as strings) |
| `receipts/*.out` | committed outputs of every step above |

Floats appear in this package **only** as a guess of an optimal basis for HiGHS
(`float_guess`, `solve_lp`); every number that any claim rests on is recomputed in exact
integer/Fraction arithmetic and asserted (primal feasibility, all reduced costs `<= 0`,
dual sign conditions, `dual == primal`, and the integer axioms of every witness). If HiGHS
ever returned an infeasible/inconsistent node, the code calls an exact phase-1 test and
asserts its optimum is strictly positive before pruning; no node in any receipt took that
path (`infeasible-node-LPs=0`).

## 8. Not checked / what is still open here

* Nothing in the k=129 rank-relaxed inventory question at `M <= 212`: the exact maxima are
  in the table. Beyond `M=212` this package says nothing (no need: 212 already reaches `V`).
* The planar problem is untouched: this inventory bound is a **necessary** condition, so
  "first target-feasible cap 210" is a statement about the relaxation, not about the
  existence of a planar difference circle of order 128, and it must not be read as a new
  bound on the all-planar maximum minimum gap (published control: 464 at order 128).
