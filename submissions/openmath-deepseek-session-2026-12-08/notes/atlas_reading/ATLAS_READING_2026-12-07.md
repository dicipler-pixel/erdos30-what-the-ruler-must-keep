# Reading the Operator-First Atlas against today's results

Five results came out of the two swarms today. Each is a method, not a subject,
so the question is which of the 211 cards carries the same method. The cards
already have the right schema for this — **Carry / Check / Arrive / Closed when**,
206 of 211 of them — and that is what was matched, not the physics.

The automatic reader was built first and **failed**. Matching on shared method
words ranked cards by "level", "above", "closed" and "constant" and returned
noise. Lexical overlap does not find method transfer. What follows is a reading,
not a search, and each match is stated with the reason it holds and the scope
line that limits it.

---

## Matched

### Q1 the gap lemma ← **B104** (L5→L0) *Silence is certified by finitely many moments*

Card: `B(zI − D)⁻¹C ≡ 0` iff `BD^jC = 0` for `j = 0,…,q−1`; Cayley–Hamilton does
the rest; "checking fewer can miss a delayed response: the finite bound is sharp".

Mine: `rec(B,j) = rec(A,j)` for every `j ≤ m` iff every gap at most `m` coincides
and every gap above `m` stays above `m` and the totals agree.

**Same method.** An apparently infinite family of conditions — all times, all levels —
collapses to a finite test, because a finite-dimensional structural fact (Cayley–Hamilton
there, the gap decomposition here) carries the rest. Both cards are explicit that the
bound is tight: q moments are necessary there, and here `m` cannot be lowered.

*Closed when:* B104's silence is relative to its declared input and output maps, not
absence of the hidden state. Mine is relative to the ruler pool at the fixed `(k,D)`;
change the pool and the lemma says nothing.

This is also the card the earlier pass graded "wrong direction" for fitting a
recurrence to prices. That verdict was about the moment-fitting *application*. The
method transfers; the application did not.

### Q2 reflection invariance ← **B152** (L4→L5) *A particle–hole symmetry pins the offset at zero*

Card: if a unitary carries the regional covariance to its complement, occupations
pair as `ν` and `1−ν` and the offset is exactly zero. In the Rice–Mele chain
reflection plus sublattice conjugation does this **for every even interval**;
**an odd interval is not protected**.

Mine: `rec(ρA, m) = ρ(rec(A,m))` and the ruler pool is reflection-closed, so
`m*(ρA) = m*(A)`. A split therefore needs two distinct reflection orbits.

**Same method, and the same caveat, which is the useful part.** The symmetry pins a
quantity *within an orbit*. It says nothing *across* orbits — B152's odd interval is
precisely the unprotected case. That is exactly why reflection invariance cannot
settle the six-mark question: six marks have genuine two-orbit classes, so the
symmetry is silent there. The card states the failure mode I had to find by
computation.

### Q4 reconstruction ← **B115** (L7→L3) *Three distances lose the triangle's orientation*

Card: normalised squared mutual distances keep two components of the shape-sphere
vector and **lose the sign of the oriented area**; a triangle and its mirror share a
record; their sheets meet at the collinear circle, where the distance pullback has a
transverse kernel.

Mine: for four and five marks the difference multiset determines the set up to
reflection, at every span.

**Same method, and B115 is the k = 3 case of my theorem.** The statement is that the
distance map is injective up to the isometry group, and the card supplies the sharper
framing: the question is not "does it reconstruct" but **where the map loses rank**.
B115 names its loss locus (the collinear circle). Mine has none at four or five marks
and one at six — the first non-trivial homometry class appears at `k = 6`, span 11.

So the card predicts the shape of the theorem and the question it should provoke. That
question is the one the swarm answered today, from the other end.

### Q5 the span-bound search as proof ← **B5** (L3→L4) *Without a boundary there is no list to count*

Card: with no interface there are no channels to enumerate; the cut is what makes the
census a definable object. Entered as a rhyme, not a derivation.

Mine: the depth-first search over Sidon sequences prunes only on the span bound, so
"NO RULER below `L(k)`" is a finite, complete statement rather than a failed search.

**Same method.** The bound is not a convenience — it is what converts an infinite
family into a countable one, and the negative answer is only a statement because the
bound exists.

---

## Not matched

### Q3 dilation erases a split

The result: doubling every mark sends the (7,25) quartet's values `2,1,1,2` to
`6,6,6,6` at (7,50), because the ruler pool at the larger span has 164,518 members
against 10 and is not the scaled pool.

**No card in the atlas carries this method.** The failure mode is a statistic defined
relative to a comparison set that grows with the parameter, so a map of the object is
not a map of the comparison class. Nothing in the 211 cards states that. B63's
rescaling card says the *opposite* — that a global rescaling leaves dimensionless
observables untouched — which is true when the comparison class is fixed and false
here.

Recorded as a gap rather than forced onto a card.

---

## What the reading gave back

1. **B115 reframes the k ≤ 5 theorem.** State it as injectivity of the distance map up
   to reflection and ask where it loses rank. That is a better statement than "the
   multiset determines the set", and it makes the six-mark class the natural next
   object rather than a surprise.
2. **B152 explains why reflection invariance is vacuous at six marks** — it protects
   within an orbit and nothing across — which I had established computationally and
   not conceptually.
3. **B104 says the gap lemma's `m` is sharp**, which is worth checking: is there a
   set where level `m−1` already suffices? If the bound is never attained the lemma
   is stronger than stated.
4. **No card for the dilation failure**, so that result is the one piece of today's
   work with no precedent in the author's own instrument.

---

## The sharpness test B104's pattern prompted

Point 3 above was testable and is now tested. The gap lemma gives `m* ≤ dmin(A)`,
the least repeated difference. B104's pattern says the finite bound is *sharp*, so
the question is whether `m* = dmin` actually happens.

It does. Over 9,972 mark sets carrying a repeated difference, at `k = 5, 6, 7` and
spans to 20, **4,719 have `m* = dmin` exactly**. The bound is attained in nearly
half the cases, so the lemma is not loose.

This is the transfer working as the author describes it: the card supplied a
question about sharpness that the result had not asked itself.

## Reproducing this reading

`card_reader.py` parses all 211 cards from `results/atlas_cards_v5.json` into the
Carry / Check / Arrive / Closed schema (206 of 211 expose it) and runs the lexical
matcher. It is kept because **it fails honestly**: run it and the top hits are ranked
by "level", "above", "closed". Reproducing the failure is the evidence that the
matches above are a reading and not a search.
