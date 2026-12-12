# Two atlases and a short proof for Hotel Erdős

Jeromie Beasley research program · December 12, 2026 · working result for independent review

## What changed

Under the linear assumptions in The Alignment Key, 39 marks are impossible. Under global Sidon uniqueness, 40 are impossible too. Neither statement applies automatically to the cyclic Singer dial. No exponent improvement is claimed.

## 1. The proof on paper

Assume finite distinct integer marks. Every distance 1 through 124 occurs exactly once. All 62 even labels are supplied within parity class P. Write e for its size and o for the size of the other class Q. Successive Q marks have separation at least 126. Each P mark sees at most two Q marks at distances at most 123. When it sees two, they are consecutive, on opposite sides. Call their interval a slot.

**Add the odd labels first.** Their sum is 62² = 3844. If r marks see two neighbours, then r ≥ 62−e. Each double contributes its entire Q gap, at least 126. Thus 31 doubles would cost at least 3906. Consequently r ≤ 30 and e ≥ 32.

**Count the even labels.** The P marks in one slot lie in an interval of length at most 246−126 = 120. A slot with t such marks spends t(t−1)/2 distinct even labels. All slots together have only 60. Given a fixed total occupancy, balancing slot sizes minimizes this spend, by moving one mark from a larger to a smaller slot.

For at most 39 marks and e ≥ 32, the only possibility is e = 32, o = 7. Indeed with o ≤ 6 one needs at least 23+o doubles across o−1 slots. Even at o = 6 this costs 70 pairs (five slots holding 5,6,6,6,6), and fewer slots are worse by the same balancing rule. One Q mark cannot support doubles. With seven Q marks the six slots must each hold five. All even labels 2,4,…,120 are now spent.

**Square the odd labels around their mean.** Their total squared deviation about 62 is 79,422. In one slot of width g put the five marks at distances xᵢ from its left endpoint. Each spends two odd labels xᵢ and g−xᵢ. For any t marks in a slot,

    Σᵢ [(xᵢ−62)² + (g−xᵢ−62)²]
      = 2 Σᵢ (xᵢ−g/2)² + 2t(g/2−62)²
      ≥ (2/t) Σᵢ<ⱼ (xᵢ−xⱼ)².

This follows by centering at the sample mean. With t = 5 throughout, the odd labels must spend at least

    (2/5) Σⱼ₌₁…₆₀ (2j)² = 118,096 > 79,422.

This contradiction excludes every size through 39. No assumption about long repeated distances was used.

## 2. What remains at 40

The exact profile check in evidence/check.py loops over all e,o and r and all sorted nonempty occupancies. Empty slots are allowed. It caps each occupancy at 11 because 12 would spend 66 pairs. In addition to the pair limit it applies three necessary bounds.

1. The unpaired 62−2r odd labels cost at least (62−2r)². Add this to 126r.
2. For the variance bound assign the smallest even distances to the largest coefficients 2/t first. This minimizes the required energy by rearrangement.
3. For m internal pairs the sum of their distances is at least m(m+1). In a slot the sorted left distances have coefficients 2j−t+1 for j from 0 to t−1 in that sum. The sorted right distances give the same sum. Pool both lists, assign zero weights to singles and sort weights against ascending odd labels. Half this dot product bounds the sum from above.

Four profiles remain. All have e = 32, o = 8 and r = 30. The two singles sum to at most 64. Repeating step 3 after reserving each possible pair of singles leaves the following upper slacks, computed in evidence/tight.py.

| Sorted occupancies | Upper slack |
|---|---:|
| 4,4,4,4,4,5,5 | 66 |
| 3,4,4,4,5,5,5 | 28 |
| 4,4,4,4,4,4,6 | −14 |
| 3,4,4,4,4,5,6 | −20 |

Only the first two remain open under short-label uniqueness. Positive slack does not certify placement. Under full Sidon uniqueness the seven Q gaps are distinct even integers. Pair descending occupancies with 126,128,…,138 to minimize the odd cost. Both surviving patterns cost more than 3844 even before singles. This proves a lower bound of 41 in that stronger setting. No existence claim is made at either threshold.

**Open Math assignment.** Start with the slack-28 case. Enumerate the singles, then pair the remaining odd labels into seven groups. Each group must have one common even sum at least 126. Enforce distinct even differences inside groups. Only then order the slots and test distances across adjacent slots and singles. Allow repeated long gaps for the relaxed test. Return a raw witness or a replayable exclusion. Independently check the proof before updating any ledger.

## 3. Atlas map

The archive preserves the original 84-bridge Operator-First PDF, the separate 207-card v7 HTML release, continuous v5 and v6, and both Erdős Atlas editions. The continuous v6 file matches the recorded SHA-256 7edcacbd1469c246f20f9f42061d44baaeada42c0b09f4169a12f320c312b023 from [the pinned GitHub source](https://github.com/dicipler-pixel/light-ledger-lean/blob/0ab51ce28687fa3591106502cf3ce30f55983c06/results/atlas/operator_first_atlas_continuous_v6.html). All 211 shared article bodies match v5. B212 is added. Later proposed cards need their own source and version. The source grades in Atlas-index.csv are transcriptions of the first badge, not new certifications.

| Operator-First cards | Erdős Atlas v2 | Test to carry forward |
|---|---|---|
| B1, B132, B212 | E30, Hotel alignment | A shared budget can rule out a placement even when separate counts pass. The slot argument above is elementary. |
| B36, B66, B115, B121 | E29, Face Lab | Retain signed walls and offsets. Check any proposed move at each intermediate position. |
| B5, B104, B110, B202 | E9, E10, E26–E28 | Distinguish the address through zero from all other cuts. Compare retained sizes across prime powers before spending on the RH route. |
| B35, B132, B206 | E11–E14 | Look for two inputs with the same measured data and different answers. At six marks the previous four-span test reduces to the central gap. Require a gain on new sizes. |

The uploaded 26-plate E25 and E26 correspond to v2 E29 and E30. Use edition and heading together. The 30 embedded extensions in the Operator-First ledger are a separate collection from the 30 Erdős plates. The research families index identifies two distinct Operator-First deposits. The larger physics and recovery uploads were screened for scope and provenance only. No physics analogy is assumed as a mathematical premise.

## 4. Executed checks

Run python evidence/tight.py, node evidence/hotel.cjs and node evidence/face.cjs. The JavaScript files extract the supplied viewer computations with the display code removed or stubbed. Output appears in evidence/results.txt and evidence/face.log. The 428 alignment cases give 52 alignments and 376 rejects, including 76 parity passes. The q=512 replay at multiplier 515 gives 35 and 27 suppliers across parities, so it fails the single-parity hypothesis. The half-tick calculation gives 44 routes and reproduces the embedded spans 34–40 census.

The supplied Python and C++ hashes match the recovery record. Running the Python geometry generator rebuilt 626 solids and 5,813 facets. The C++ control compiled with g++ -O3 -std=c++17 and ran with arguments 57 1 1 12, finding the witness after 12,700,962 nodes. The two-run witness covers 1–63 exactly once. This is a construction only. The L=62 exclusion shard was not run. The proof and checks here have no outside referee yet.

The archive includes the original relevant uploads, earlier working notes and discovery ledgers. Keep historical grades attached to their original dates. The attached recovery record describes a missing viewer and vanished receipts. Rebuilding the geometry does not restore those originals.
