# The two-gap test: when the q=32 shortcut breaks

Companion to *What the Ruler Must Keep*, v5, sections 10.5–10.6, and to the [centered multiplier census](../atlas-cyclic-planar-multiplier-dot/README.md). Source edition: the supplied “Erdős 30_ What the Ruler Must Keep — version 5.html” (5 Dec 2026). This entry extends the supplier section, not a new full-paper review. No change to the uploaded HTML or v5 manuscript.

**Result.** q=64 is a breaker for carrying the q=32 one-gap shortcut to larger wheels. Over all centered multiplier-invariant mark sets, allowing repeated gaps gives a smallest maximum gap of 114; requiring distinct adjacent gaps only gives 161. Include all clockwise spans of two consecutive gaps in the same uniqueness check and the lower bound jumps to the exact cyclic planar minimum **185**. The same two-gap test reaches the exact value at q=16 and 27. This is about a finite certificate, not the asymptotic Sidon problem.

## What each test retains

For cyclic ordered marks x_i, take positive successive gaps g_i with cyclic indexing. Test 1 checks that the k labels g_i are distinct. Test 2 checks that all 2k labels in the combined list \(g_i\) and \(g_i+g_{i+1}\) are distinct. The labels are exact clockwise distances modulo v, each recorded with its supplier endpoints while deriving the test. If one width-two span and one adjacent gap supply the same label, that is a failure even if each width separately has no repeats. For k>2, a perfect directed-difference set passes both tests. No IQGT construction is used or claimed in this lane.

| q | Orbits only | Distinct adjacent gaps | Joint width-1 and width-2 uniqueness | Full directed differences |
|---:|---:|---:|---:|---:|
| 16 | 26 | 37 | 44 | 44 |
| 27 | 42 | 61 | 67 | 67 |
| 32 | 56 | 76 | 76 | 76 |
| 64 | 114 | 161 | 185 | 185 |

For q=16 and 27, the earlier full-difference witnesses and the new exclusion give the exact width-two minima. The set at q=32 already reaches its exact floor at width one. For q=64 the attainment at 185 is the explicit verified witness in the linked earlier census, not a witness inferred from the relaxation.

## What actually fails at q=64

There are 227 length-18 orbits, eight length-9 orbits, one length-2 orbit and the zero singleton. A 65-mark invariant set must use the length-2 orbit and omit zero: modulo 9, the remaining orbit lengths vanish and 65 leaves remainder 2. If it uses j long orbits, it must use 7−2j short orbits, for j=0,1,2,3. The exact census is \(\sum_{j=0}^3\binom{227}{j}\binom{8}{7-2j}=16,839,776\). Two implementations, a sorted-coordinate merge and an independent occupancy bitset, agree on the funnel:

- 572,818 candidates have largest gap strictly below 185.
- 572,744 of those fail adjacent-gap uniqueness.
- The remaining 74 pass adjacent-gap uniqueness and all fail the joint width-one/width-two test.

For a concrete raw example, a centered wheel with maximum gap 161 has 255→263→276, a two-gap length of 21, and 2658→2679, a one-gap length of 21. This is a repeated label the first test cannot see. Another has max gap 175 and first repeated width≤2 label 49, supplied by 399→400→448 and 521→570. Hence after the adjacent test the cutoff 49 suffices for the joint collision test, while 48 does not. Both mark lists are in the receipt.

## A different compression: query complete suppliers at fixed lengths

Instead of checking every short span, pick fixed labels d and ask whether \(m_D(d)=\#\{x:x,x+d\in D\}=1\). This includes all arcs at that distance, not just neighboring marks or width-two arcs. For a centered multiplier wheel the count is constant along multiplication by p and reflection, so it suffices to try one representative from each such label orbit. A minimum-cover search repeatedly chooses an uncovered bad profile and branches over all labels that reject it. This enumerates all possible fixed probes of the given size without an adaptive choice of probes on an individual wheel.

| q | Candidate pool being excluded | Minimum fixed full-supplier probes | Example labels |
|---:|---|---:|---|
| 16 | All 12 centered candidates below 44 | 1 | 7 |
| 27 | All 3,856 centered candidates below 67 | 6 | 1, 2, 4, 5, 7, 13 |
| 32 | All 88 centered candidates below 76 | 3 | 1, 3, 5 |
| 64 | The 74 candidates below 185 left after adjacent uniqueness | 2 | 71, 135 |

The three q=32 probes replace the earlier eight *adjacent-repeat* probes only by changing what is read at each label: missing and duplicate **full** suppliers both cause failure. The two q=64 probes are conditional on having already run the adjacent check; they are not a two-probe certificate over the unfiltered 572,818 wheels. If restricted to the joint width≤2 repeats on the 74 remaining wheels, the minimum number of fixed labels is eight; one choice is 13, 21, 33, 37, 39, 71, 73, 109. These are minima only for the stated fixed-label tests and pools, not arbitrary or adaptive sensors.

## Replay

```sh
g++ -O3 -std=c++17 census.cpp -o /tmp/erdos-gap-census
/tmp/erdos-gap-census > /tmp/erdos-gap-candidates.out
g++ -O3 -std=c++17 breaker.cpp -o /tmp/erdos-gap-breaker
/tmp/erdos-gap-breaker > /tmp/erdos-gap-breaker.out
diff -u breaker.out /tmp/erdos-gap-breaker.out
node replay.js /tmp/erdos-gap-candidates.out > /tmp/erdos-gap-receipt
diff -u receipt.jsonl /tmp/erdos-gap-receipt
```

Evidence grades: exact centered-orbit enumeration, independent q=64 replay, and exact fixed-probe search on the listed candidate pools. The smaller q=16, 27, and 32 horizon checks are newly executed from the raw cyclic mark sets. No q=128 relaxation claim, Lean certification, publication, or result on the unrestricted Erdős #30 problem.
