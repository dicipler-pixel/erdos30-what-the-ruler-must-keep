# Exact statements of the extended corrections

The reviewed delivered text is at `a594fe1e2e20cefdc32d66147af738b817aeb2c5`.
The present folder adds corrections and bounds interpretations; it does not
rewrite those delivered files or change their sources.

## 1. A full cyclic run is not a proper run

Let `T >= 1`, select the gaps of length at most `T`, and split the selected
cyclic gaps into maximal runs of lengths `r_i`.  A proper run with `r_i` gaps
has `r_i+1` endpoint marks and hence `C(r_i+1,2)` arcs.  Consequently, when
`T < max(gaps)`, the original argument gives

  `T <= sum_i C(r_i+1,2) <= C(r+1,2)`.

The additional condition excludes the full cycle, when there are no maximal
proper runs.  If `C(k+1,2) < T <= v-1` and every gap is at most `T`, the whole
cycle carries `k(k-1)` proper arcs, not `C(k+1,2)` arcs.  For the trace-zero
Singer gap words at `q=16` and `q=32`, literal checks give

- `q=16`: at `T=153`, both the displayed capacity and the number of arcs with
  sum at most `T` are 153; at `T=154`, the displayed capacity is still 153 but
  that number of arcs is 154.  The first inequality fails at every `T=154..272`.
- `q=32`: the corresponding boundary is `T=561` versus `T=562`, and the
  original first inequality fails at every `T=562..1056`.

The capacity can contain arcs with sum greater than `T`; hence this is a
comparison of `T` with the capacity, not an assertion that every such arc has
sum at most `T`.  The repaired proof uses the distinct arc labels `1..T`.

The downstream rank corollary survives with both cases.  At
`T=1+C(j,2)`, if all gaps are at most `T`, the `k >= j` selected gaps already
give the required count.  Otherwise the repaired bound yields
`r(r+1) >= 2T > j(j-1)` and thus `r >= j`.  Hence
`g_(j) <= 1+C(j,2)` is unaffected.

## 2. The cap inequality points the other way

With `C(j,2)=j(j-1)/2`, a run of `j-1` gaps has `j` endpoint marks and at most
`C(j,2)` arcs.  Therefore a set of `j-1` gaps cannot supply all labels
`1..(1+C(j,2))`, and

  `1 <= A_j <= 1+C(j,2)`.

For example, the actual fifth threshold is `A_5=10<11`; it already refutes the
reverse inequality.  In

  `B(M) = (v - sum_{j<=M} A_j + C(k-M,2))/(k-M)`,

`B(M)` decreases when an `A_j` increases.  Small actual caps therefore give
the larger, not smaller, bounds.  At `q=25`, `k=26`, `v=651`, an exact integer
replay over `M=1..25` gives maximum integer-ceiling value 40 for
`A_j=1+C(j,2)` and 41 for the first eleven established small caps followed by
that generic rule.  In particular at `M=6`, the two unrounded expressions are
`800/20=40` and `803/20`, whose integer ceiling is 41.  This also shows why
one must distinguish the exact expression from its ceiling; several `M`
values can attain the same ceiling.

A uniform quadratic lower bound `Lam(h) >= c h^2` is still *sufficient* for the
weaker leading conclusion

  `max_{1<=M<k} B(M) <= 1.5 q + O(sqrt(q))`.

Equivalently one needs an appropriate *upper* estimate `s(L)=O(sqrt(L))` to
control the sum of small thresholds.  This folder does not establish that
input, an unconditional coefficient `1/3`, or an extremal cap formula.  The
old stronger proof is therefore not carried forward.

## 3. A measured range was over-stated

For the measured level table printed in the original staircase source,
integer-square comparisons find six violations of the sentence claiming
`s(L)/sqrt(L) in [1.41,1.72]` for every `L <= 47`.  The exceptional lengths
are exactly

  `L = 1, 3, 5, 6, 9, 13`.

All six have ratios below 1.41.  There is no asymptotic conclusion in this
finite correction, and the underlying integer search is retained rather than
replaced by a fitted range.

## 4. Sign-reduced addresses are not all unit addresses

Let `M[a]` be the largest gap through address `a` over the selected dial
family.  Negation preserves gap lengths but sends a gap interior `I` to `-I`,
so an address-wise statement cannot silently follow its class reduction.

At all five recomputed orders, the full unit-dial family has two record
interiors, `I` and `-I`, while the sign-reduced representative family has one.
When they are record gaps at the same address, the full support is their union,
of size

  `2(G*-1) - |I intersect (-I)|`.

At `q=16`, the two interiors have integer endpoints `[-66,4]` and `[-4,66]`,
their intersection contains nine addresses, and the full support has
`2*71-9 = 133` addresses, not 71.  The complete comparisons are:

| q | `G*` | full units | sign-reduced | class representatives |
|---:|---:|---:|---:|---:|
| 4 | 10 | 13 | 9 | 1 |
| 8 | 28 | 49 | 27 | 4 |
| 16 | 72 | 133 | 71 | 6 |
| 32 | 198 | 301 | 197 | 30 |
| 64 | 568 | 673 | 567 | 72 |

These quantities are verified literally by generating every unit dial of the
constructed Singer set and computing its integer gap interiors.  Gap-length
extrema are unaffected.

## 5. Nonzero addresses versus interiors excluding zero

`Gstar_nonzero = max_{a != 0} M[a]` means the best gap through any nonzero
address.  Such a gap can also contain zero in its interior.  It is not the
best gap whose entire interior avoids zero, here denoted `Goff*`.

The same literal census gives `max_{a != 0} M[a] = G*`, but

- `q=4`: `G*=10`, `Goff*=5`;
- `q=8`: `G*=28`, `Goff*=18`;
- `q=16`: `G*=72`, `Goff*=45`;
- `q=32`: `G*=198`, `Goff*=178`;
- `q=64`: `G*=568`, `Goff*=455`.

At `q=16`, some nonzero addresses in `[-66,4]` attain the record gap whose
interior does contain zero.  The two statistics are therefore genuinely
different.  There is no numerical contradiction between their receipts.

## 6. Translation and Singer-completeness are separate issues

For a translate `E+b`, addition modulo `v` rotates the cyclic order of marks,
hence rotates its cyclic gap word and preserves every gap length, including
the maximum.  Translation invariance does *not* prove that every cyclic planar
difference set is a translate of a unit dilate of the chosen Singer set.

The replay recomputes, only over the stated trace-zero Singer dilation orbit,

  `min_{u in Z_v^*} max-gap(uD) = 10, 18, 44, 76, 185, 464`
  at `q = 4, 8, 16, 32, 64, 128`.

These are exact Singer-orbit minima.  Larger all-planar conclusions need their
own explicit completeness bridge, with an exact source and applicable
hypotheses.  Translation invariance and a numerical multiplier theorem do not
themselves prove Singer-completeness.

That additional bridge genuinely is available for these particular orders,
but it must be cited correctly.  Huang--Schmidt's Result 11 records Hall's
classification for orders at most 16 and order 32; their introduction cites
Bruck's *Quadratic Extensions of Cyclic Planes* for order 64; and their
Theorem 28 proves every cyclic projective plane of order 128 is desarguesian.
The latter agrees with the abstract, which names order 128 explicitly.
Conditional on these external classifications, the six minima above are also
the corresponding all-planar floors.  Their large searches were not re-run in
this small review package, and no classification at other orders is inferred.

The introduction's historical statement that then-known results reached only
81 must not be mistaken for the paper's own final results: its abstract and
Theorem 28 include 128.  An intermediate reading of this correction review
made exactly that mistake; it is corrected here without changing the literal
orbit enumeration or confusing the external proof with the raw multiplier
theorem.

This scope clarification does not change the established generic cap 210 or
labelled 211 conclusions, their literal inventories, or any finite
multiplier-orbit census whose exact class is named.

## 7. Replay discipline (W81/W82)

The separate review record for the preceding small-join submission warned
that its replay overwrote its committed receipts and masked nonstandard exit
statuses.  This new driver takes the required narrow precautions: fresh output
is written only to `_build/`, Python bytecode is disabled, every complete
fresh output is compared with its committed receipt using `cmp`, and no
solver invocation is masked by `|| true`.  This prevents crashes and missing
lines from becoming apparent infeasibility.  It is not a new numerical cap
result and does not modify the historical join replay.
