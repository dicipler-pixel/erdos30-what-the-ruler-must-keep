# Frobenius across the whole Singer wheel

This extends the [characteristic-two gap-halving calculation](../atlas-singer-gap-halving-dot/README.md). There are two results: a leading coefficient above 1.5 for **every fixed Singer characteristic**, and an exact finite case in which keeping the order of the gaps excludes a cap that their entire inventory allows. The scope is the trace-zero Singer family and its unit dilates (translations preserve lengths and order), not arbitrary Sidon sets. We are not claiming literature priority or an improvement in the Erdős #30 exponent.

## The whole-circle bound, characteristic p

Let q=p^e, v=q²+q+1, and k=q+1. For the trace-zero Singer marks D modulo v, \(pD=D\) by \(\mathrm{Tr}(x^p)=\mathrm{Tr}(x)^p\); multiplication by a unit commutes with p. The map is invertible since \(v\equiv1\pmod p\).

Pull back the endpoints of a clockwise arc of length pd<v under multiplication by p. The new clockwise arc has length d, and its marks correspond exactly to the marks at offsets divisible by p in the old arc. In particular, if pd is a gap, then d is a gap. Difference uniqueness makes the k successive gap lengths distinct, and their sum is v.

At trial cap G, the gap inventory thus chooses a prefix from each chain \(r,pr,p^2r,\ldots\le G\), where p does not divide r. Give each selected length g score \(bg-aG\) with positive integers a,b and t=a/b. Scores on a chain increase, so the largest prefix score is attained at the full or empty prefix. Let m be the chain size and \(R_m=(p^m-1)/(p-1)\). A necessary condition is
\[
 b v\le aGk+\sum_{r\le G,\ p\nmid r}\max(0,brR_m-aGm).
\]
Both a direct sum and a banded arithmetic-progression sum compute the integer right side exactly. A strict violation excludes the trial cap and all smaller caps. A separate count-indexed knapsack checks selected cases by maximizing the sum of exactly k lengths over the chain prefixes.

For fixed p and t, writing x=r/G gives the quadratic coefficient
\[
C_p(t)=(1-1/p)\sum_{m\ge1}\int_{p^{-m}}^{p^{1-m}}(R_m x-tm)_+\,dx .
\]
Only finitely many bands contribute: within band m the average normalized length is less than \(p/((p-1)m)\). The allowed roots have density \(1-1/p\), so the piecewise linear sums have error \(O_{p,t}(G)\). Thus \(v\le tGk+C_p(t)G^2+O_{p,t}(G)\). If G≥2q the stated bounds are automatic; otherwise division by \(q^2\) gives \(G\ge c_pq-O_{p,t}(1)\), where \(c_p\) is the positive root of \(C_p(t)c_p^2+t c_p=1\).

**Why every fixed odd characteristic beats 1.5.** Take t=1/3. Dropping the chain condition lets every length above G/3 contribute independently, giving coefficient \(\int_{1/3}^1(x-1/3)dx=2/9\). In length-two chains with root x in \((\max(p^{-2},1/(3p)),1/p)\), the root has negative score but its child has positive score. Prefix closure prevents taking the positive child alone and loses a strictly positive amount on an interval of positive measure. Therefore \(C_p(1/3)<2/9\); the unrestricted quadratic equals 1 at 1.5, and the restricted one is strictly below 1 there. The improvement may shrink with p; no p-uniform coefficient improvement is asserted.

### Exact coefficients for selected rational scores

| p | t | C_p(t) | c_p |
|---:|---:|---:|---:|
| 2 | 11/27 | 295507/2177280 | 1.60082823617 |
| 3 | 47/120 | 152063/1010880 | 1.58650040541 |
| 5 | 11/30 | 458299/2615625 | 1.56174538942 |
| 7 | 5/14 | 477765/2554664 | 1.54692497210 |

These are verified choices of t, not a proof that the parameters are optimal. Integer trial-cap certificates:

| p | q | Proved floor | Score at preceding cap | Required b v |
|---:|---:|---:|---:|---:|
| 2 | 32768 | 52457 | 28991824944 | 28991914011 |
| 2 | 16384 | 26228 | 7247826576 | 7248199707 |
| 3 | 81 | 129 | 793832 | 797160 |
| 3 | 243 | 386 | 7104960 | 7115160 |
| 3 | 729 | 1157 | 63835292 | 63860520 |
| 3 | 19683 | 31227 | 46490947746 | 46492820760 |
| 5 | 625 | 977 | 11732854 | 11737530 |
| 5 | 3125 | 4881 | 292993420 | 293062530 |
| 7 | 343 | 531 | 1650572 | 1651902 |
| 7 | 2401 | 3714 | 80711665 | 80740842 |

At q=32,768 the preceding binary addendum obtained 52,434. The stricter score raises that floor by 23, not the best observed gap. The two score implementations agree in another 9600 controls.

## Order: the third witness sees what the pair test misses

If a block of h consecutive gaps sums to a value divisible by p, retain only the partial sums divisible by p (including both endpoints), then divide by p. The differences between the retained sums must occur as a consecutive gap word on the same wheel. This test is necessary, not sufficient; it searches for the output word without requiring the exact cyclic start address.

At q=9 a generated trace-zero wheel has marks (0,7,19,21,57,58,63,67,80,83) and cyclic gaps
`7,12,2,36,1,5,4,13,3,8`.
Swap the final 3 and 8. The entire inventory and all tested Frobenius pairs survive, but the three-gap block (13,8,3) has partial sums 0,13,21,24. Keeping 0,21,24 and dividing by 3 demands the consecutive gap word (7,1). The only 7 on the modified wheel is followed by 12. This is a strict pair-versus-triple separation for this predicate, not a perfect difference set counterexample. The reordered fixture may also fail other necessary tests.

### Exact miniature: what each simplification loses at q=9

| What the test keeps | Smallest possible largest gap |
|---|---:|
| Distinct chain-closed lengths with sum 91, no order | 15 |
| Same inventory plus every Frobenius word | 16 |
| Actual multiplication-by-3-invariant mark coordinates, with distinct successive gaps | 16 |
| Invariant mark coordinates with all directed differences unique | 22 |

At cap 15 the inventory and circumference conditions leave exactly two length sets. Exhausting their 362,880 cyclic orders up to reflection rules all of them out with words of width at most six. Some pass all tests through width five, for example `2,6,13,10,14,7,8,5,15,11`: its six-gap block (13,10,14,7,8,5) would have to produce a gap of length 19. At cap 16, `1,9,13,3,8,14,5,16,7,15` passes every proper Frobenius word test, so 16 is exact for this relaxation. This matches the old four-short-gap numerical floor at this size; it improves the inventory-only bound, not the previous best lower bound.

An independent coordinate census of multiplication by 3 modulo 91 finds one orbit of length 1, four of length 3, and thirteen of length 6. There are 56 unions of size 10. Of these, 22 have distinct successive gaps (minimum max 16), and 12 are perfect difference sets (minimum max 22). This last exact value also agrees with the generated Singer census. It illustrates the remaining gap between a covariance test and the actual labelled difference condition.

## Replay and scope

Run `node replay.js > verify.out && diff -u receipt.out verify.out`. It verifies the rational coefficients with integer fractions, compares the two finite score routes, checks the knapsack transitions at the stated small sizes, exhausts the cyclic order controls, and independently builds nine finite fields. The generator finds a monic quotient for which x has order \(p^{3e}-1\); then its powers exhaust all nonzero ring elements, so it is a field. The raw checks verify every directed difference on each base set and test every dilation class modulo reflection and multiplication by p for one- through four-gap Frobenius words. No Lean check, public release, or v5 edit.
