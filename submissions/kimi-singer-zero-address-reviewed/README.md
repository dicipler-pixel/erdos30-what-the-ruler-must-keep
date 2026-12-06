# The zero-address bias in the trace-zero Singer family: exact orbit census, the parity mechanism, and a scope correction

Work in `.scratch/team-study/submissions/kimi-singer-zero-address/` (untracked; needs review before any push).
Pinned tree: `team-study` revision `7dbae0e` (parent `d46e8be`, the revision named in the archive).
Nothing here pushes, merges, overwrites or edits a delivered file.

**Grade summary.** Two lemmas are **proved**. All numbers below are **exact integers or exact
rationals obtained by exhaustive computation** over the whole unit-dilate family (no sampling, no
floating point in any decisive quantity). One structural claim is **measured** and explicitly not
proved: the identity `G* = L0*` of §5. The next step for `q = 32 768` is named in §7.

---

## 1. What was computed, from scratch

`q = 2^m`, `d = 3m`, `v = q^2+q+1`, `k = q+1`. `GF(2^d) = GF(2)[x]/(f)` with `f` primitive of
degree `d` (found by search; `x` has order `2^d-1`). Address of the coset `g^i·GF(q)^*` is `i mod v`,
`g = x`, and

    D = { i mod v : Tr_{q^3/q}(g^i) = 0 },      Tr(y) = y + y^q + y^{q^2}

is well defined mod `v` because `Tr(c y) = c Tr(y)` for `c ∈ GF(q)`, and it is the trace-zero Singer
planar difference set. The *dial* of a unit `u ∈ Z_v^*` is `uD`. Since `q` is a power of 2,
`Tr(y^2) = Tr(y)^2 = Tr(y)`, so `2D = D`, and hence `2(uD) = uD` for **every** dial: every dial is
doubling-invariant. `Tr(1) = 3 = 1` in characteristic 2, so `0 ∉ uD` for every dial: the address 0 is
the one address that is never a mark, and therefore a gap always passes through it.

**Validation (independent of the archive's code).**

| check | result |
|---|---|
| planarity: all `k(k-1) = v-1` directed differences distinct | holds for every `m = 2..12` (`receipts/singer.out`) |
| this paper's record gaps `q = 16,32,64,128,256,512,1024,4096` | `72, 198, 568, 1438, 3454, 9968, 22134, 112664` — exact match to `part2_v5` Table (`tab:bigq`) and `SESSION_RECORD_2026-12-05.md` line "Record gaps recomputed for q = 16 to 1024" |
| small-gap census "exactly one gap of length 1 and one of length 2 per dilate" | reproduced for every `q ≤ 2048` (read off the exact tail split in `receipts/forces.out`) |
| q=16, 32 exact planar floors from the multiplier addendum: 44, 76 | reproduced independently by the all-planar enumeration of §6 |
| q=512: `v = 262657` prime | confirmed (`receipts/factorisations.txt`) |

## 2. The three exact quantities

For a dial `u` and a dial family `{uD : u ∈ Z_v^*}`:

* `G(u)` = largest cyclic gap of `uD`;
* `L0(u)` = length of the gap of `uD` whose interior contains the address 0 (always defined);
* `Goff(u)` = largest gap of `uD` whose interior does **not** contain 0.

Then `G* = max_u G(u)`, `L0* = max_u L0(u)`, `Goff* = max_u Goff(u)`. `L0* ≤ G*` always. The
paper's open question 4 is exactly `Goff* ≤ G*` at `q = 32768`.

## 3. Lemma 1 (parity / halving-closure of the through-0 gap) — proved

Let `E ⊆ Z_v`, `v` odd, be doubling-invariant (`2E = E`) with `0 ∉ E`. Let the gap through 0 be the
open integer interval `(-B, A)` with `A, B ≥ 1` (so `A`, `B` are the least positive marks on each
side and `L0 = A+B`). Then:

1. **`A` and `B` are odd.** If `A` were even, `A/2 ∈ E` (closure under halving) lies strictly between
   0 and `A`, contradicting the gap; same for `B`.
2. **No even integer of `(-B,A)` is a mark**, and for every even `y ∈ (-B,A)` also `y/2 ∈ (-B,A)`
   (because `0 < y/2 < y < A`, resp. `-B < y/2 < 0`). So the interior is closed under halving.
3. **Consequently** `E ∩ (-B,A) = ∅ ⟺ E ∩ {odd y : -B < y < A} = ∅`, and the number of odd integers
   in the interior is exactly `L0/2`.
4. **Uniqueness.** If a gap has interior `I` (an interval of integers with `|y| < v` for `y ∈ I`) with
   the property "`y ∈ I` even ⟹ `y/2 ∈ I`", then `0 ∈ I`. So the through-0 gap is the *only* gap
   whose emptiness constraint is closed under halving.

**Why this is the force behind the bias.** To exclude a gap of length `L` through a non-zero address
one must exclude `L-1` consecutive addresses. To exclude the through-0 gap of the same length one
must exclude only its `L/2` odd addresses — the even ones are excluded automatically. The
"constraint density" of the through-0 gap is exactly `1/2` of every other gap's, and the factor `2`
is an identity, not a fit. This is the exact combinatorial content of the half-density model of
`part3_v5` §"Why the address 0 wins"; that note asserted it as a modellistic device, §3 proves it.

## 4. Lemma 2 (addresses 0 and 1 share their gap) — proved

`0` is never a mark and `0, 1` are consecutive addresses of `Z_v`. If `1` is not a mark of `uD` then
the gap through 1 must contain 0 (no address lies between them, and a gap endpoint is a mark). Hence
for every dial, `L1(u) ∈ {0, L0(u)}`, so `max_u L1(u) ≤ L0*`. This is why the computed `max L1`
equals `max L0` at every order in §5: the record through-0 gap is longer than 1, so it swallows the
address 1. (It also disposes of the tempting but wrong idea that gap lengths are invariant under
dilation: they are not — multiplication by a unit is a group automorphism but not order preserving,
so it does not carry gaps to gaps. `receipts/census.out` shows the gap multisets of different dials
differ.)

## 5. Exact census of the whole family (`receipts/census.out`, `receipts/forces.out`)

All dials `u ∈ Z_v^*`, reduced to classes mod `<u ↦ 2u, u ↦ -u>` (both preserve the gap lengths and
`L0`). "classes" is the number of classes, `G*` the global maximum over **all** gaps of **all** dials.

| q | v | classes | `G*` | `L0*` | `Goff*` | `Goff*/G*` | dials with `G=G*` | dials with `L0=G` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 21 | 1 | 10 | 10 | 5 | 0.500 | 1 | 1 |
| 8 | 73 | 4 | 28 | 28 | 18 | 0.643 | 1 | — |
| 16 | 273 | 6 | 72 | 72 | 45 | 0.625 | 1 | 5 |
| 32 | 1057 | 30 | 198 | 198 | 178 | 0.899 | 1 | 18 |
| 64 | 4161 | 72 | 568 | 568 | 455 | 0.801 | 1 | 31 |
| 128 | 16513 | 336 | 1438 | 1438 | 1203 | 0.837 | 1 | 116 |
| 256 | 65793 | 720 | 3454 | 3454 | 2617 | 0.758 | 1 | 181 |
| 512 | 262657 | 4864 | 9968 | 9968 | 7202 | 0.723 | 1 | 872 |
| 1024 | 1049601 | 9900 | 22134 | 22134 | 14974 | 0.677 | 1 | 1331 |
| 2048 | 4196353 | 54498 | 59724 | 59724 | 35129 | 0.588 | 1 | 5500 |
| 4096 | 16781313 | 139968 | 112664 | 112664 | 99369 | 0.882 | 1 | — |

Three exact facts, for every order computed:

* **`G* = L0*`**: the global maximum over the entire family is attained by a gap through address 0.
  So no gap anywhere beats the through-0 record at these orders — in particular the answer to open
  problem 4 is **no** for `q ≤ 4096`.
* **`Goff* < G*` strictly, by a wide margin** (ratio `0.50 – 0.90`, no trend towards 1). The
  archive's `q = 16384` value, `Goff* = 398 076` against `G* = 571 140` (ratio `0.697`), fits this
  band. These `Goff*` values are new: the archive gives `Goff*` only at `q = 16384`.
* **the record dial is unique**: exactly one class attains `G*` at every order (its `2·ord_v(2)`
  dilates are the archive's "72 maximisers" at `q = 4096`; `2·ord_v(2) = 72` there).

**Address-support map** (`receipts/addrmap.out`): let `M[a] = max_u` (length of the gap of `uD`
through address `a`). At `q = 16,32,64,128,256` the number of addresses with `M[a] = G*` is exactly
`G* - 1` (`71, 197, 567, 1437, 3453`), i.e. exactly the size of the interior of one record gap: all
record gaps of the whole family share one and the same interior interval. That interval is a
consecutive block containing 0, breaks across *all* the divisor classes of `v` (e.g. at `q = 256` it
meets `gcd = 1,3,7,13,21`), so the record is not an artifact of a single multiplicative class.

**The tail force.** For each threshold `L` count gaps `≥ L` over the whole family, split by
"through 0" / "not through 0" (`receipts/forces.out`). The through-0 gaps are one per dial, the
others `k-1` per dial, so without a bias the off-zero column should be about `k-1` times the
through-0 column. It is far smaller in the tail:

| q | `k-1` | `L = G*` | `L = 0.8G*` | `L = 0.7G*` | `L = 0.6G*` | `L = 0.5G*` |
|---:|---:|---|---|---|---|---|
| 128 | 128 | 1 / 0 | 15 / 1 | 25 / 9 | 42 / 27 | 82 / 88 |
| 512 | 512 | 1 / 0 | 5 / 0 | 16 / 1 | 58 / 5 | 172 / 81 |
| 1024 | 1024 | 1 / 0 | 4 / 0 | 22 / 0 | 66 / 7 | 228 / 110 |
| 2048 | 2048 | 1 / 0 | 2 / 0 | 13 / 0 | 40 / 0 | 233 / 34 |

(counts `#through-0 ≥ L` / `#off-zero ≥ L`.) At `q = 2048` not one of the `54498·2048 = 1.1·10^8`
off-zero gaps reaches `0.6 G*`, while 40 of the 54498 through-0 gaps do.

**The mean.** Exact rationals (`receipts/forces.out`). `mean L0` over dials, `mean address gap`
`= Σ_g g^2 / v` (the gap through a uniformly random address of a dial), ratio:

| q | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 |
|---|---|---|---|---|---|---|---|---|
| `mean L0 / mean address gap` | 1.799 | 1.774 | 1.848 | 1.978 | 1.927 | 1.954 | 1.979 | 1.995 |

The ratio goes to 2, the value Lemma 1 forces: the through-0 gap carries twice the mean length of a
generic addressed gap. This is the bias in the mean, not in an extreme, and it is exact arithmetic.

## 6. Scope correction: the phenomenon is a property of the *orbit*, not of a single planar set

`all_planar.py` enumerates every doubling-invariant planar difference set in `Z_v` (all unions of
doubling cycles of total size `k`, planarity checked literally), and `all_planar_orbit.py` compares,
for each such set `E`, `max_u G(uE)` with `max_u L0(uE)` over the full unit orbit.

* `q = 16`: 12 centered planar sets (matches the multiplier addendum's count 12 and its exact floor
  44); **2 of 12** have their largest gap *not* through the centre (e.g. `G = 45`, `L0 = 18`).
* `q = 32`: 60 centered planar sets (matches the addendum's count 60 and floor 76); **24 of 60**
  fail at the single-set level.
* but over the dilation orbit: **12/12 and 60/60** satisfy `max_u G(uE) = max_u L0(uE)`.

So "the largest gap passes through the centre" is **false** as a statement about an individual
planar difference set, and a proof of the zero-address phenomenon must use the *family* (the
multiplier orbit) — which is what the archive computes. This also gives the negative control for
every script here: at `q = 16, 32` the single-set version of the claim is refuted by explicit sets.

## 7. What is proved, what is not, and what would settle `q = 32768`

* **Proved:** Lemma 1, Lemma 2 (elementary, complete).
* **Exhaustively computed** (finite, exact, replayable): every number in §5 and §6.
* **Measured, not proved:** `G* = L0*` (§5). `L0* ≤ G*` is trivial; the content is that no dial
  contains a gap longer than the through-0 record. A proof would need a mechanism that turns *any*
  long gap into a long through-0 gap; Lemma 1 supplies half of one (the factor 2) and the exact
  count of trials supplies the other half (one through-0 gap per dial, against `k` gaps per dial;
  since `2·ln M > ln M + ln k` for every order here, `M =` number of dial classes, the through-0
  extreme is predicted to dominate by the factor `2 ln M/(ln M + ln k)`). That is still a model.
* **For `q = 32768`:** `v = 1073774593 = 73 · 631 · 23311` (`receipts/factorisations.txt`). An
  interval of 4 consecutive addresses contains a unit (at most one multiple of each prime in a
  window shorter than any of them), so every gap of length `≥ 5` contains a unit address. Hence a
  rival to `1 200 222` cannot live on a non-unit address by accident: it would be a gap through a
  unit. But multiplication by a unit does **not** preserve gaps (§4), so that observation alone does
  not reduce the question — it only shows the rival must be found among gaps through units, where
  the multiplier symmetry is unavailable.
* **The honest statement:** the archive's `1 200 222` is the maximum over the through-0 family; the
  model and every computed order say the global maximum equals it; but the global maximum at
  `q = 32768` has not been computed, and no proof is offered here. What §5 adds is that at ten
  orders, including a full `1.4·10^5`-dial scan at `q = 4096`, the identity `G* = L0*` holds
  exactly, and the best off-zero gap stays in `0.50–0.90` of `G*`.

## 8. Replay

```
python3 singer.py                       # construction + planarity, q = 4..128
g++ -O2 -std=c++17 -o census census.c && for m in 2 3 4 5 6 7 8 9 10 11 12; do ./census $m; done
g++ -O2 -std=c++17 -o forces forces.c && ./forces 8        # JSON: tail split + exact means
g++ -O2 -std=c++17 -o addrmap addrmap.c && ./addrmap 6     # address-support map
python3 all_planar.py 16 32 && python3 all_planar_orbit.py 16 32
```

Runtimes: `census` `m = 12` (139 968 dials, `v = 1.7·10^7`) about 20 s; everything else under 4 s.
Committed outputs are in `receipts/`. Negative controls: (i) the single-set failures of §6; (ii)
`census.c` prints `nGfull = 1` — a control that the "record dial" count is not simply the number of
classes; (iii) `L0*` is reported separately from `G*`, and at `q = 4, 8` `Goff*` is far below `G*`,
so a bug that copied `G*` into `Goff*` would be visible immediately.
