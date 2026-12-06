# Cyclic planar multipliers and the eight-length certificate

**Main results.** The [gap-division bounds](../atlas-singer-frobenius-dot/README.md) hold for every cyclic planar perfect difference set, with p chosen as any prime divisor of its order q. They do not depend on a Singer construction or on a classification conjecture. At q=32 the exact minimum largest gap is **76**. Under the centered orbit constraint, detecting repeated adjacent-gap lengths at just eight fixed lengths already proves this exact floor, and seven fixed lengths cannot suffice for that particular test.

## Why the bounds are not Singer-only

Let \(v=q^2+q+1\), \(k=q+1\), and regard the mark set D as its coefficient-one sum in the integral group ring of \(\mathbb Z/v\mathbb Z\). Write J for the sum of all group elements, * for reflection, and \(D_p\) for multiplication of labels by p. Perfect directed differences give \(DD^*=q\,1+J\). For p dividing q we have \(p\nmid v\), so multiplication by p is an automorphism. In the commutative group ring, \(D_p\equiv D^p\pmod p\) by the freshman's dream. Set \(C=D_pD^*\). Then
\[
C\equiv D^{p-1}J=k^{p-1}J\equiv J\pmod p.
\]
Each coefficient is \(1+p b_x\) with \(b_x\ge0\), and summing gives \(\sum b_x=q/p\). Also \(CC^*=(q\,1+J)^2\); comparing its identity coefficient \(q^2+2q+v\) with \(\sum_x(1+p b_x)^2\) gives \(\sum b_x^2=(\sum b_x)^2\). Every cross term is nonnegative, so there is exactly one nonzero \(b_x\). Its coefficient in C is k, hence at that shift the two mark sets coincide: \(pD=D+b\). This is the planar case of [Hall's multiplier theorem as used by Hall and Ryser](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/8A4F036F206D98F37E7E8AB2EE934B6E/S0008414X00031205a.pdf/cyclic-incidence-matrices.pdf#page=4).

Set \(c=k^{-1}\sum_{x\in D}x\) modulo v, well-defined as \(-qk=1-v\). Summing the translated-set identity gives \(b=(p-1)c\), so \(p(D-c)=D-c\) for every prime p dividing q, with the **same** center c. Translation preserves clockwise gaps; the gap pullback by p and all tests from the previous note now apply to the translated set. This gives \(G\ge1.60082823617q-O(1)\) for all even cyclic planar orders, and the finite bound 52,457 for all cyclic planar sets at q=32,768. For each fixed odd p the earlier strictly-above-1.5 coefficient likewise holds for cyclic planar orders divisible by p. No such implication for general Sidon sets is claimed.

### Joint multiplier bound when 6 divides q

This is a conditional refinement; no existence assumption is made. Use the binary score \(g-tG\) at \(t=11/27\). For each root r coprime to 6 with \(1/8<r/G<1/6\), its binary chain has three terms and every nonempty prefix has score at most \(-G/18\) (substitute the endpoint 1/6). The distinct odd root 3r has a two-term binary chain with full score at least \(67G/216\) (substitute 1/8). Any nonempty prefix of that chain selects 3r and therefore forces r by the multiplier 3. Relative to optimizing the two chains independently, either selection pays at least G/18, or omitting the second chain loses at least 67G/216. These chain pairs are disjoint, since r is not divisible by 3. Their number is \(G/72+O(1)\), so the old quadratic coefficient \(295507/2177280\) can be reduced by \(1/1296\). The resulting positive quadratic root is 1.603182808919…, giving the corresponding leading coefficient for cyclic planar orders divisible by 6.

## Eight lengths are enough at q=32

Here \(v=1057\), and multiplication by 2 has seventy 15-cycles, two 3-cycles, and the singleton 0. A normalized 33-mark candidate must choose two of the 15-cycles and one 3-cycle. This gives exactly 4,830 candidates. The smallest maximum gap is 56 without further restrictions. Checking distinctness of the 33 consecutive-gap lengths leaves 160 candidates and lifts the floor to 76. Requiring all directed differences leaves 60 candidates but does not lift the floor further.

| q | All centered orbit unions | Orbit-only floor | Distinct adjacent-gap lengths count | Floor | Perfect difference count | Exact floor |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 44 | 26 | 14 | 37 | 12 | 44 |
| 27 | 95284 | 42 | 628 | 61 | 84 | 67 |
| 32 | 4830 | 56 | 160 | 76 | 60 | 76 |

We can drop most of the distinctness check. Among the 88 candidates with largest gap below 76, the sets of repeated adjacent-gap lengths give 44 distinct profiles. Every profile contains at least one of **3, 5, 9, 15, 17, 19, 21, 23**. Checking only that those eight lengths do not repeat therefore rules out every cap below 76. Equivalently, a contiguous cutoff at length 23 suffices, whereas cutoff 22 does not. The receipt includes the latter breaker, which has maximum gap 63 and smallest repeated gap 23.

Seven arbitrary fixed lengths cannot suffice for the same check: the following are eight pairwise disjoint repeated-length sets, each realized by a candidate below 76. Any list excluding those candidates must meet all eight sets:
- {15, 30, 53}
- {3, 6, 71}
- {21, 37, 74}
- {23, 46, 47}
- {5, 10, 20, 40}
- {19, 29, 38, 58}
- {17, 34, 35, 68}
- {7, 9, 18, 36}

The minimum is for **fixed length labels, testing only their repetitions among adjacent gaps**. It is not a lower bound for all possible tests, adaptive rules, or other orders q.

## Exact perfect-set floors at larger sizes

Every perfect set in the sizes below contains a unit: for each prime \(\ell\mid v\), the h marked multiples of \(\ell\) satisfy \(h(h-1)\le v/\ell-1\) by uniqueness. Summing these subgroup upper bounds is less than k. Scale a unit to 1, force its multiplier orbit, and enumerate all completions, rejecting any repeated folded distance \(\min(d,v-d)\). Since v is odd, distinct folded distances for the unordered pairs are equivalent to distinct directed differences. There are \(k(k-1)=v-1\) directed pairs, so uniqueness is sufficient. Redilate all completions by all units and deduplicate centered mark sets. No Singer-classification assumption or sample is used.

| q | Search prefixes | Completions containing 1 | Centered perfect sets | Exact floor |
|---:|---:|---:|---:|---:|
| 32 | 7 | 2 | 60 | 76 |
| 64 | 52 | 2 | 144 | 185 |
| 81 | 33829 | 6 | 432 | 245 |
| 128 | 2956 | 5 | 672 | 464 |

In particular, the exhaustive q=81 minimum is 245, not the earlier sampled value 272. The receipt includes explicit mark witnesses. There is no claim of a full q=125 census.

## Reproduction

Run `node replay.js > verify.out && diff -u receipt.out verify.out`. The q=32 counts are checked by both a general orbit recursion with directed differences and a direct three-loop enumeration using folded differences. The 44 repeat profiles, minimal fixed-label covering, and disjoint obstruction certificate are replayed; the multiplier correlation is also checked under 42 translations of verified sets. No Lean check, v5 edit, or publication.
