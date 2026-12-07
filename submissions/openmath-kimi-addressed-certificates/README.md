# Repaired certificate-counting bound and exact small-window costs

One result: a sharper exact sumset count in an abelian planar difference set,
with the derived lower bound on certificates and its consequences for the
three supplied raw gap windows. This corrects the *proof* of the old
addressed cube-root reduction; it is separate from the previously merged
review-correction package.

## The mathematical result

For finite `S` of size `s` in an abelian group and a planar difference set
`D ⊆ Z_v`, with `S ⊆ D`,

  `|S+S-S| ≤ s(s²−s+2)/2` and `(S+S-S) ∩ D = S`.
  Hence `|(S+S-S) \ D| ≤ s²(s−1)/2`.

With `c(∅)=0` handled explicitly, the complete elementary proofs and the
necessary abelian qualification are in `COUNTING_THEOREM.md`. If `W` is
nonempty, `s=0,1,2` cannot provide a nonzero difference, so any provider
has `s ≥ 3`. Equivalently, for nonempty `W`,

  `c(W) ≥ min{s ≥ 3 : s²(s−1) ≥ |W|}`.

The old cube-root conclusion is restored in that same regime because
`s²(s-1) <= s³`.

At the three widths 61, 90 and 184 these floors are respectively **6, 6, 8**.
The original printed floor is recovered now by a different argument. No
support is derived from the older insufficient `s²(s+1)` argument alone,
which leaves only 5, 6 and 7 at these widths.

## Exact consequences for the three raw dials

| order `q` | `v` | longest-gap window | new counting floor | exact or bounded cost `c(W)` | literal upper witness |
|---:|---:|---|---:|---|---|
| 16 | 273 | 61 strict interior addresses | 6 | **10 exactly** | 10 marks |
| 32 | 1057 | 90 strict interior addresses | 6 | **13 exactly** | 13 marks |
| 64 | 4161 | 184 strict interior addresses | 8 | **14 ≤ c(W) ≤ 19** | 19 marks |

The lower bounds on exact costs are **computed exhaustively** on the
supplied dials, not deduced from the count:

- Every proper subset of the order-32 dial of size 12 is covered or rejected
  by `cover_search2`: **NONE** after 57,883,449 nodes and 32,801,702 leaves;
  the literal 13-mark witness then settles 13.
- The order-64 branch-on-least-covered-address solver, `bls2`, returns **NONE**
  at size 13 after 50,852,010 nodes (14,201,794 memo states, 434,874 hits).
  No optimum is claimed at order 64; **14–19** is an interval, not a value.
- The direct exhaustive order-16 enumeration checks all 89,845 proper subsets
  of the 17-mark dial (sizes 1..9; no cover), with no cover. The direct literal 10-mark witness
  then settles 10 there. The same source's prior greedy witnesses
  of sizes 14 and 26 at orders 32,64 were upper bounds, not optimal counts.

## Literal reading of certificates

Each `data/data_q*.txt` file gives `v,k,|W|,gap,start`, then the ordered marks
of one planar difference set, followed by its strict cyclic gap interior.
`verify_addresses.py` checks all directed differences separately, verifies
`2D=D`, and enumerates exactly `k` ordered triples `(b,c,(b+c−x) mod v)` for
each window address. Witness coverage is also checked with Theorem A's actual
side conditions: `c != d` and `x not in {b,c,d}`. Every new witness satisfies
these restrictions. Since the windows avoid `D`, these checks also imply the
source's restriction-free `S+S-S` certificate convention.

All `bls2`/`cover_search2` triple tables are literally checked to contain `k`
ordered candidates per window address before any exhaustive decision. They
reject abnormal triple-table status rather than turning a crash into
infeasibility. No floating point, external optimizer, solver-select flag, or
state-key count overflow enters the proof.

## Replay

From this folder:

```sh
sh replay.sh
```

Build and fresh outputs go to ignored `_build/`; no committed receipt is
rewritten. The driver compiles both independent C++17 search procedures,
then compares complete output files and complete `stderr` lines with the
committed receipts using `cmp`. It never uses `|| true`.

It runs the literal Python readback, the complete order-32 size-12 indexed
enumeration, the order-64 size-13 branch search, and an order-32 size-13
follow-up witness-producing BLS. This produces an *additional* distinct
13-mark cover rather than merely copying the canonical witness checked by
`verify_addresses.py`. Receipts have no timings and are deterministic.

The exact order-64 exclusion takes about 11 minutes in this shared VM. This
is a resource note, not a complexity or optimality certificate. The result's
proof does not depend on runtime.

### Negative controls and falsifiability

- A free nonabelian example, `{a,b}`, violates the claimed bound if the group
  is not abelian; the six listed reduced words in the theorem show why.
- Removing the starting mark from the order-32 or order-64 raw witness makes
  literal coverage incomplete; `verify_addresses.py` asserts that fact.
- At each width the exact predecessor fails `s²(s−1) < 2|W|`:
  5 gives `50 < 122`, while 6 gives `180 ≥ 122` at width 61;
  5 likewise `50 < 90` while 6 gives `90`, and 7 gives `147 < 368` while 8
  gives `448` for the doubled width 184. The source's weaker s²(s+1)
  predecessor arithmetic is printed separately in the receipt.
- A bad certificate table fails solver startup; there is no fallback to
  heuristics or a returned infeasibility claim.
- The order-64 interval is intentionally left open; no exact value 14 or 19
  is claimed and no all-dilate minimum is asserted.

## Grades

- **Proved:** the abelian sumset bound, the planar-exterior identity, and the
  exact integer counting floors 6,6,8.
- **Computed exhaustively:** the order-32 size-12 exclusion and the order-64
  size-13 exclusion in this replay, and the order-16 direct subset control
  obtained during the cited independent adversarial replay.
- **Computed exactly by raw witness:** the literal covers of sizes 10,13,19,
  and the second unrelated 13-mark BLS cover.
- **Recorded but not reestablished here:** any separate external multiplier
  or classification theorem. None is needed for these discrete computations.
- **Open:** the true order-64 `c(W)` in [14,19], all-other-dilate values,
  larger order costs, general optimality rules, and asymptotics. The same
  incumbent greedy counts still are not promoted into exact minima.

## Not checked

No exhaustive `c(W)` search at other dials, no exact order-64 optimum, no
budget-14 BLS search, no every-dilate classification, no planar realization
of an inventory witness, no leading asymptotic coefficient, and no Lean
formalization is supplied. There is no new inflation of the approximate
counting bound into an optimality statement.

`SOURCE.json` gives commit/path provenance and the exact history of the
searches used to verify the new results.
