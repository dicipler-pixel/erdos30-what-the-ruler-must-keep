# Hotel Erdős | What neighboring slots must share

Jeromie Beasley research program · December 12, 2026 · working proof for independent review

**Result.** Both remaining 40-mark profiles and every 41-mark profile are impossible in the linear single-parity model of *Hotel Erdős — The Alignment Key*. At least **42 marks** are necessary. The general inequality in §3 proves this without profile enumeration. Existence at 42 is open in this analysis.

## 1. The short argument for the two remaining profiles

Let the marks be distinct integers. Every distance 1 through 124 occurs exactly once. All even distances in that range occur within one parity class P. The other parity class Q has gaps of at least 126. Longer distances may repeat.

A P mark can see at most two Q marks within distance 123. A mark seeing two lies between consecutive Q marks. Call this interval a slot and count only these double-neighbor P marks in its occupancy. Their positions inside a slot have diameter at most 120. Each supplies two different odd labels, its left and right distances to the Q endpoints.

Both remaining profiles have eight Q marks, seven occupied slots and 30 double-neighbor marks. Let S be the sum of all within-slot P pair distances. Let T be the sum of the nearest P distances to the two ends of each slot, adding 14 odd numbers.

**At each of the six shared Q boundaries, take the nearest P mark on either side.** Their distance is the sum of the two inward distances to Q. These are six new pairs. Their sum is at most T, since T includes the two unused outer ends.

If there are m internal pairs, S + T therefore pays for m+6 different pairs. Up through 62 pairs the least possible total is 2+4+…+2(m+6). A distance above 124 costs at least 126, so duplicates there cannot invalidate this lower bound.

For a slot holding t marks, sort its odd distances from the left. The sum of the internal pair distances has coefficients 2j−t+1 for j = 0,…,t−1. Sorting from the right gives the same sum. Add the two readings. To include twice the nearest distance on each side, increase the first coefficient by 2 in each list. Add two zero weights for the unused odd labels. Sort all 62 coefficients and pair them with 1,3,…,123 in increasing order. This is an upper bound on twice S + twice T by the rearrangement inequality.

| Occupancies | Internal pairs | Required minimum | Available maximum | Shortfall |
|---|---:|---:|---:|---:|
| 4,4,4,4,4,5,5 | 50 | 3,192 | 2,884 | 308 |
| 3,4,4,4,5,5,5 | 51 | 3,306 | 2,980 | 326 |

For a hand check the multiplicities of weights −2,−1,0,1,2,3,4 are respectively (8,20,6,10,4,10,4) and (12,12,12,6,8,6,6). A consecutive block of odd numbers from indices a+1 through b sums to b²−a². No position search is needed.

## 2. General rule for any cutoff and depth

Replace 124 by 2L for a positive integer L. Write e = |P|, o = |Q|, n = e+o. The o−1 intervals between successive Q marks have positive occupancies t₁,…,tₕ after empty slots are omitted. Let r = Σtᵢ. Counting the L odd labels gives e ≥ L−r. Each double spends at least 2L+2 in odd labels. The remaining L−2r labels sum to at least (L−2r)². Thus

    (2L+2)r + (L−2r)² ≤ L².

For L ≥ 2 the internal pairs spend distinct even labels through 2L−4. Thus m = Σ choose(tᵢ,2) ≤ L−2.

Choose any integer depth p ≥ 1. A slot is eligible if t ≥ p. Among H eligible slots at least max(0,2H−o) boundaries join two eligible slots. Indeed the other o−1−H slots can separate at most o−H runs of eligible slots.

At each such boundary select ranks i,j from the two sides, counting from 1 nearest Q, with i+j ≤ p+1. This supplies c = p(p+1)/2 new pairs. They are distinct from the internal pairs and from pairs at every other boundary. There are at least M = m + c max(0,2H−o) pairs altogether.

For each slot take two copies of these weights, one per sorted endpoint list, indexing j from 0.

    w(t,j) = 2j−t+1 + 2 max(p−j,0) · 1[t≥p].

The extra weight includes all eligible ends, even if no suitable neighbor is present. That only increases the allowance. Add L−2r zero weights and sort to get w₁ ≤ … ≤ w_L. Put u = min(M,L). A necessary condition is

    u(u+1) + (M−u)(2L+2) ≤ ½ Σᵢ wᵢ(2i−1).

For p=0 simply omit cross pairs. At p=2 the selected ranks are (1,1), (1,2), (2,1). The finite checks give the following counts of occupancy profiles, ignoring order and empty slots. A passing profile is only a necessary condition.

| Marks | Initial | Internal only | Then p=1 | Then p=2 |
|---|---:|---:|---:|---:|
| 39 | 1 | 0 | 0 | 0 |
| 40 | 60 | 4 | 0 | 0 |
| 41 | 375 | 101 | 16 | 0 |
| 42 | 1,267 | 544 | 250 | 199 |

## 3. A direct bound for all L

Here is an arithmetic certificate for p=2 that removes the occupancy enumeration. Define

    R = floor(L²/(2L+2)).
    n ≥ ceil((543L − 300R + 360)/610).

In particular n ≥ (393/610)L + 36/61. At L=62 the rounded formula gives R=30 and n ≥ ceil(25026/610) = 42. These coefficients are a feasible choice, with no claim of optimality.

**Proof.** Normalize an odd label d to x=d/(2L). For any integer weight w use the following function.

    f(w) = −1/15 for w<0,   f(0)=0,   f(1)=1/3,   f(2)=14/15,
    f(w) = w−4/3 for w≥3.

Write y₊ = max(y,0). For 0 ≤ x ≤ 1,

    wx ≤ f(w) + φ(x),
    φ(x) = (1/15−x)₊ + (x−1/3)₊ + (x−3/5)₊ + (x−11/15)₊.

For w=−1,0,1,2,3 the five lines wx−f(w) form exactly this upper envelope. Smaller or larger slopes cannot raise it on [0,1]. The integral of φ is (1+100+36+16)/450 = 17/50. Convexity bounds its sum on the L midpoints by 17L/50.

Let F(t) be the sum of f on one copy of the p=2 weights of a slot. For every t ≥ 1,

    choose(t,2) + 6·1[t≥2] − F(t) ≥ (31/10)(t−1).

For t=1,…,11 the margins multiplied by 30 are 0,17,0,1,0,1,10,37,76,133,202. For t≥12 the first two modified weights are nonpositive. Since f(w) ≤ max(w,0), F(t) ≤ floor(t²/4), the positive sum of the unmodified weights. The margin is at least t²/4−3.6t+9.1, positive and increasing from 12 onward.

Let D be the sum of the selected internal and cross distances. Among any M selected pairs the total discount below a cost of 2L per pair cannot exceed Σᵢ₌₁…L (2L−2i) = L(L−1). This uses short-distance uniqueness only. For p=2, the actual number selected is at least m+6H−3o. Consequently

    m+6H−3o−(L−1)/2 ≤ D/(2L) ≤ Σᵢ F(tᵢ) + 17L/100.

The upper bound follows by applying wx ≤ f(w)+φ(x) to both copies and dividing by two. Singles have zero weight and f(0)=0. Subtracting and using the slot inequality gives

    31(r−h) ≤ 30o + 6.7L − 5.
    31r ≤ 61o + 6.7L − 36, since h ≤ o−1.
    610n ≥ 543L − 300r + 360, since e ≥ L−r.

Finally r ≤ R by the odd-label sum. This proves the bound.

## 4. Scope, checks and next test

The hypothesis about a single parity class is essential. An odd cyclic modulus can flip parity on reduction. The q=512 control in the supplied Alignment Key splits its even suppliers between both classes. This proof cannot exclude that dial or settle Erdős #30.

Run `python verify.py` in the extracted folder with assertions enabled. Python 3.12.16, standard library. The two implementations check profile generation through 41 and the weight arithmetic through 42. The checks also evaluate the local certificate and envelope. The first exhaustive sweep found 1,498 valid oriented cases on sites 0…16, none with doubles. It did not exercise the new step. A second test built 11,332 valid configurations with neighboring two-mark slots and all three selected cross distances short. Both tests passed. These checks were written in the same session. Independent human or Open Math review is outstanding.

The envelope constants were chosen using exploratory linear optimization and then replaced by the exact fractions proved above. The proof does not depend on floating-point output. The 199 survivors are for the three stated filters only. The next useful test is to remove the extra allowances charged at the two outside ends and at borders of empty slots, while retaining the actual order of the slots. Keep the weak uniqueness assumption throughout.
