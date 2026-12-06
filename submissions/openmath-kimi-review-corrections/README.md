# Independent review corrections for the five Kimi submissions

One correction-bearing review result: the finite computations in the five reviewed folders survive, but five statements or table entries require additive corrections. This folder supplies independent executable checks for the corrections; it does not replace the original folders or invent new extrema.

## Source scope and grades

The text reviewed is commit `a594fe1e2e20cefdc32d66147af738b817aeb2c5` (`a594fe1`), under:

- `submissions/kimi-addressed-exclusion-reviewed/`;
- `submissions/kimi-arc-rank-dilates-reviewed/`;
- `submissions/kimi-halving-rank-small-reviewed/`;
- `submissions/kimi-labelled-staircase-reviewed/`;
- `submissions/kimi-singer-zero-address-reviewed/`.

The original text stays untouched. These are the grades here:

- **Proved:** elementary parity, interval-counting and algebra steps in S1--S3 and A1 of `CORRECTIONS.md`. In particular, if an interval has at least two integers, it has an even integer; and the displayed cardinality estimate proves the weaker cube-root bound, not the stronger one.
- **Computed exhaustively:** independent directed-difference checks, census of multiplier-orbit unions through `q=64`, direct rank-halving inventories at `k=17`, and unpruned small labelled-cover enumeration. The newly correct extremal counts at `h=2,4,5` are `2,4,4`.
- **Recorded from another run:** the heavier source-package replays discussed in the review; they are not re-executed by this small correction package. No receipt here is presented as a new full re-run of those searches.
- **Open:** the stronger addressing bound remains in need of an actual second argument if it is retained; all-planar completeness above the stated finite orders, planar realization of inventory maxima and any asymptotic interpretation are not settled.

### The five additive corrections

1. The odd interior count for a through-zero gap is `L0/2-1`, not `L0/2`. The ordinary-interior/odd-constraint ratio is `(L0-2)/(2(L0-1))`, tending to one half.
2. The gap-uniqueness claim also fails for an empty interior. Its repair is a genuine gap with at least two interior integers. Do not state the repair for an arbitrary abstract integer interval.
3. `sum(g^2)/v` is a length-biased mean of the gap following an address. The strict-interior uniform-address choices instead use `sum(g(g-1))/v`, or conditional on nonmarks divide by `v-k`, not `v`. The existing numerical ratio is measured, not a proved limiting theorem.
4. Kimi's staircase table at `(Lam(h),h)=(3,2),(9,4),(13,5)` has `2,4,4` covers, not `1,2,2`. Its representatives, boundary exclusions and cap sequence are unchanged.
5. The displayed `|W| <= |S||S+S|` argument gives the integer condition `c(W)^2(c(W)+1) >= 2|W|`, hence the sharp integer lower bounds **5, 6, 7** at the three printed windows, not `4,5,6`. Equivalently it proves `c(W) >= (2|W|)^(1/3) - 1/3`, because `(s+1/3)^3 >= s^2(s+1)`. It still does not prove `c(W) >= (2|W|)^(1/3)`: only the original `q=64` value `8` loses support, to `7`. This is a proof-gap finding at that row, not a counterexample to the stronger inequality or to the greedy upper bounds. An independent review of this correction caught the need to use the integer condition rather than weakening the first two rows too much.

None alters `Lam(h)`, a largest-gap floor, a planar exact minimum, or a ranked-halving threshold. Therefore this correction note does not change `OPEN_PROBLEMS.md`.

## Replay and negative controls

From this directory:

```sh
sh replay.sh
```

The replay writes only ignored `_build/` products, compiles the independent C++ program, executes the independent Python program, and compares both complete outputs with the committed receipts. It takes about 11 seconds on the current 4-core shared VM; this is a timing observation, not a complexity claim.

- `python3 independent_checks.py` imports no submitted solver. It checks planarity and every proper arc sum at `v=7,21`, exhaustive multiplier-orbit unions at `q=8,16,27,32`, all supplied labelled witness records, every odd-root chain prefix in the three `k=17` inventory optima, and unpruned small labelled-cover searches.
- `independent_census64.cpp` separately visits all 16,839,776 size-65 multiplier-orbit unions at `q=64`, then applies literal directed-difference planarity at every candidate. It returns 144 planar sets and exact minimum maximum gap 185. Use of Hall's multiplier theorem as the completeness bridge is external to this presentation; its proof is not re-derived here.
- `fixtures/labelled_witnesses.json` is the exact 22-record source file obtained with `git show a594fe1:submissions/kimi-labelled-staircase-reviewed/witnesses.json`; it is a test input, not a full copy of a delivered package.
- Negative controls distinguish one-step failure examples from global exclusion proofs. The script also includes a rank-removal rejection, the original singleton interior and the additional empty-interior vacuity, and the `q=2` comparison `sum(g^2)/v=3` versus strict-interior means `2` (all addresses) and `7/2` (nonmarks).

## Not checked

- No new second replay is claimed of the exact `L=48` exclusion, the second `q=8192` scan, the expensive `k=65` upper-bound DP or Claude's separate `independent.cpp` path.
- All-planar orbit-union enumeration is complete only within the stated source model and external multiplier completeness theorem. There is no all-planar census here at `q>=81`, no claim at `q=32768`, and no asymptotic proof.
- No Lean formalization is supplied. The scripts perform exact integer enumeration and literal checks, not formal theorem proving.
- Only the claimed `8` at `q=64` remains unproved by the displayed counting argument; the source `5` and `6` are justified by exact integer algebra. If the full `(2|W|)^(1/3)` lower bound is wanted, another step is still necessary. No optimum of `c(W)` is decided by the integer bound.

See `CORRECTIONS.md` for the exact counterexamples and algebra, and `SOURCE.json` for the pinned comparison source.
