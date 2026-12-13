# The addressed-certificate cardinality theorem

Throughout, the binary operation is written additively, and the ambient group
is abelian. The ambient commutativity is not optional: the theorem counts
unordered pairs.

## Exact sumset size

For every finite subset `S` of an abelian group and `s = |S|`,

  `|S+S-S| <= s(s^2 - s + 2)/2`.

Proof. Form the `s(s+1)/2` unordered pairs `{b,c}` with repetition allowed
and map them by `({b,c},d) -> b+c-d`. For each `x in S`, the `s` inputs
`({b,x},b)` are pairwise distinct and all map to `x`; their first component
already determines `b`. Across distinct `x` these preimage classes are
disjoint, because the pair determines which `x` is being halved. Hence the
`s` inputs for each `x in S` are distinct and disjoint across `x`, so at
least `s(s-1)` of the `s(s+1)/2` inputs are redundant. Subtracting this
multiplicity gives

  `|S+S-S| <= s*s(s+1)/2 - s(s-1) = s(s^2-s+2)/2`. ∎

If noncommutative associativity is allowed, the conclusion fails. In the
free group on `a,b`, take `S = {a,b}`. The six distinct reduced words
`a,b,a²b⁻¹,aba⁻¹,bab⁻¹,b²a⁻¹` all belong to `S S S⁻¹`, already bigger than
the proposed size 4. This is why the abelian qualifier is in the theorem.

## Its exterior in a planar set

For a planar perfect difference set `D` (all `k(k-1)` differences distinct)
in an abelian group and `S ⊆ D`,

  `(S+S-S) ∩ D = S`.

Proof. `S ⊆ S+S-S` by choosing `b=c=d`. Conversely, if `b+c-d = e in D`,
and `b = d`, then `e = c in S`. If `b != d`, the nonzero differences
`b-d` and `e-c` are equal; planarity identifies their ordered pairs, so
`b=e in S`. Therefore, with `s = |S|`,

  `|(S+S-S) \ D| = |S+S-S|-s <= s^2(s-1)/2`. ∎

For a full certificate window outside `D`, no address of `S+S-S ∩ D=S`
For a full certificate window outside `D`, no address of `S+S-S ∩ D=S`
counts; an `s`-mark provider has at most `s²(s-1)/2` new addresses. Set
`c(∅)=0`. For a nonempty window, zero or one mark has no nonzero difference,
so any provider has at least two marks. At its optimum `c=c(W) >= 2`, the
exterior bound gives `c²(c-1) >= 2|W|`. Hence

  `c(W) >= min{s in Z_{>=2} : s²(s-1) >= 2|W|}`.

There is **no universal requirement for three marks**. In the planar dial
`D = {1,2,4}` modulo 7, the strict gap interior is `{3}` and
`S = {1,2}` covers it, because `2+2-1 = 3 mod 7`. This is a separate small
literal replay control: its provider has exactly two marks.

Because `s²(s-1) <= s³` for `s>=2`, this restores
`c(W) ≥ (2|W|)^(1/3)` with the same nonempty-window qualification. At widths
61, 90 and 184 the sharper integer floors are **6,6,8**. The initial, weaker
display inequality from the reviewed text merely uses `s²(s+1)` and leaves
floors **5, 6, 7**. Thus the new proof does not reinstall that deduction. It
also preserves the correct factor of two and makes no unsupported
universal three-mark claim.

This is an exact school-level count, not a theorem formalized in Lean, and
not a claim of optimality of an arbitrary greedy cover.

## Scope

The theorem is general for the stated abelian sumset; the planar-exterior
identity is general for a planar perfect difference set in `D`. The costs
reported in the companion README and searched with the packaged programs
are for the one raw dial and window per order supplied in `data/`. They are
not all-dilate costs or exact all-planar values.
