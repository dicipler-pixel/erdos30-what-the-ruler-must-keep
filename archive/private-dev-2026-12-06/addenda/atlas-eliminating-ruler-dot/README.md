# The Eliminating Ruler: a compound exact sieve

**Artifact:** [The Eliminating Ruler.html](The%20Eliminating%20Ruler.html). One offline instrument, two separate kinds of ruler. The old *Harmonic Field Mixer v1* sieve switches on 2, 5, 3 and 7 over the same number addresses; an address goes dark if any active layer catches it. This transfers that interaction pattern, not the prime rules or the old assets. Each new layer reads the same candidate ID and ordered marks, including the actual supplying endpoints. No IQGT has been constructed for this lane, so the elimination rules remain exact integer predicates. A visual layer or heuristic may rank a queue, but cannot reject a candidate without an independently proved necessary condition.

## Record and intersection

For every enumerated candidate, retain the raw marks and which eyes reject it. The replay aggregates identical rejection masks and saves representative addresses. If the set of active gates is A and a candidate's failure mask is f, keep it exactly when `(f & A) == 0`. This enables one-eye attribution, overlap, and rollback without treating the observations as independent. The visual shows marginal eliminations in the displayed order, as well as how many candidates return if an eye is removed from the current intersection. The output mask says why a candidate was rejected, not whether it is a proof until its predicates and domain are justified.

## A. Cyclic q=64: only two eyes are needed

Scope: all centered doubling-invariant 65-mark sets in Z/4161 after the gap-cap screen. The prior [multiplier bridge](../atlas-cyclic-planar-multiplier-dot/README.md) justifies this universe for all cyclic planar sets of order 64. The independently verified attainment is in the prior [two-gap census](../atlas-two-gap-scale-dot/README.md).

| Exact eye alone | Survivors with largest gap <185 |
|---|---:|
| No eyes (cap already applied) | 572,818 |
| A: neighboring gaps all distinct | 74 |
| B: two-gap spans all distinct | 98 |
| C: no neighboring gap equals a two-gap span | 6 |
| Exact one supplier at 71 | 214,768 |
| Exact one supplier at 135 | 218,058 |
| Exact one supplier at each of 1, 3, 5 | 18,394 |
| Every six-mark span at least 17 | 572,454 |
| All directed differences unique | 0 |

**A + C leaves 0.** B + C also leaves 0. Thus the old joint width-one/two stack (A + B + C) was overbuilt for the cap in question. All six C survivors are rejected by A; all 74 A survivors are rejected by C. A + B without C leaves two. Those are exact overlap results, not multiplication of pass rates. The separate mask search also finds C plus the bundled 1/3/5 eye is enough, which is two layers but four individual queries. There is no sufficient single cheap eye among these tested layers. At the included boundary, A + C leaves two candidates; the full directed verifier confirms both.

A raw A-pass/C-fail sample gives 228→255 and 526→552→553, both 27. Another provides 255→263→276 versus 2658→2679, both 21, in the preceding q=64 receipt. The on-screen candidate is the first one. The animated eye can show both compound and direct suppliers over the same wheel.

## B. Linear eight-mark rulers: the seam closes what the local eyes miss

Scope: all increasing 8-mark sets beginning at 0, using diameter ≤33 when the boundary switch is off; no modular or multiplier assumptions. There are binomial(33,7) = 4,272,048 such sets and a further binomial(33,6) = 1,107,568 at diameter 34.

| Stacked conditions | Survivors through diameter 33 | Additional survivors at diameter 34 |
|---|---:|---:|
| None | 4,272,048 | 1,107,568 |
| A only | 95,760 | 55,440 |
| A + B + C | 202 | 422 |
| Add collision test for distances touching either endpoint | 4 | 12 |
| Add six-mark span ≥17 | 4 | 12 |
| Instead add the targeted repeat check at length 15 | 0 | 8 |
| Exact balanced-seam verifier, or full pair verifier | 0 | 2 |

All four remaining sub-34 sets repeat 15. The six-mark window contributes no extra rejection once the four are reached, even though it is a necessary constraint (replay verifies no six-mark Sidon ruler fits within span 16, and supplies a span-17 witness). The length-15 predicate was fitted on this finite pool; it is a valid rejection rule anywhere but has not been shown to close another size. It does not distinguish the six false positives at the boundary.

The **balanced seam** verifies distances supplied within either four-mark half against all pair distances. If two different cross-seam pairs have equal distance, write c−a=d−b with left marks a<b and right marks c<d. Then b−a=d−c, so the repeated label also appears on both internal halves. This is why 12 internal suppliers are sufficient as the addressed probes, not why only 12 distances need to be computed. This equivalent verifier and the full 28-pair check agree on the complete panel. The two span-34 winners are mirror images.

## Replay and limits

```sh
g++ -O3 -std=c++17 wheel.cpp -o /tmp/compound-wheel
g++ -O3 -std=c++17 ruler.cpp -o /tmp/compound-ruler
/tmp/compound-wheel >/tmp/wheel.out 2>/tmp/wheel.res
/tmp/compound-ruler >/tmp/ruler.out 2>/tmp/ruler.res
diff -u wheel.out /tmp/wheel.out
diff -u ruler.out /tmp/ruler.out
diff -u wheel.res /tmp/wheel.res
diff -u ruler.res /tmp/ruler.res
node verify_ui.js 'The Eliminating Ruler.html'
```

Both enumerators exited 0 with g++ 14.2.0. The instrument passed 40 raw fixture/eye checks, switches, and boundary counts in a Node v24 DOM and canvas API simulation. The local Chromium launcher was not runnable, so this is not a separate visual browser certification. Preserve v5 and the original mixer unchanged. No Lean or unrestricted Erdős #30 claim.

```text
e789490ea04aed4266bf12d87e4cc6ef26ee1fa3b9c8c9e56c0b8626933cb790  wheel.out
1abc9eb86b7244857f3af3d1a16e1955ed659874a3af1706bdb1e336cb38d6b6  ruler.out
2d43ebbbac4a886ab468033fb0fbf5a85cef4abc4476ae25ff763180dba01f82  The Eliminating Ruler.html
```
