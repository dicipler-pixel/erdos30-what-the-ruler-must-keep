# Role swap on atlas-v6-dot follow-up (commit 0e47c27), 2026-12-05

Scripts: ATLAS_V6_FOLLOWUP_ROLE_SWAP_01, ANCHOR_EXTREME_VALUE_EYE_01/02 (run in the Claude Science kernel; code below in summary).

## Donor join (span 39 + span 39 -> span 34)
- Donors (0,1,4,9,16,26,37,39) and (0,5,6,9,20,27,37,39) are Sidon; best span from each donor's own halves = 39 and 39.
- Join (0,1,4,9,15,22,32,34) is Sidon, span 34. Exhaustive: no 8-mark Sidon ruler of span <= 33, so 34 is the optimum (known value).
- Forbidden-translation rule (join Sidon iff t not in H+L-R, given no repeated internal distance): 117,000 independent random tests, 0 mismatches.

## q = 32,768 witness
- File SHA-256 matches; 32,769 sorted marks; all 1,073,774,592 nonzero differences mod V = 1,073,774,593 distinct (perfect difference set); doubling-fixed.
- Gap through zero 1,200,222 from -74,499 to 1,125,723. Largest other gap 600,111 at (536,850,047, 537,450,158) = the predicted half sister ((V-b)/2, (V+a)/2).
- Not rerun: the full anchored maximum over all 11,748,240 classes (heavy; Open Math).

## Eye: what the records look like against independent dials
Doubling-fixed set: an even mark x in the zero gap would put x/2 closer to zero, so only odd residues need to be empty -> effective density halves -> anchored gap ~ Gamma(2) at half density. Max over M classes: solve (1+x)e^-x = 1/M, gap = 2x V/k.
Off-zero gaps get no such boost: max over M*k ordinary gaps ~ ln(Mk) V/k.

| q | anchored obs | model | ratio | off-zero obs | model | ratio |
|---|---|---|---|---|---|---|
| 4096 | 112,664 | 119,572 | 0.942 | - | 82,605 | - |
| 8192 | 260,834 | 267,912 | 0.974 | - | 184,397 | - |
| 16384 | 571,140 | 567,631 | 1.006 | 398,076 | 395,161 | 1.007 |
| 32768 | 1,200,222 | 1,264,144 | 0.949 | open | 874,134 | - |

Heuristic, untested at q = 32,768: an off-zero gap near 874k is expected; beating 1,200,222 would need ~1.37x the ordinary extreme. Treats classes and gaps as independent, which they are not exactly.

## Role swap on atlas-two-scale-dot (commit e263484)
- two_scale.py reruns byte-for-byte to two_scale.out (25,596 controls); replay_raw.py: 10,463 raw (dilate, L) checks pass.
- Independent algebra (TWO_SCALE_ROLE_SWAP_01): f(lambda)=1 lands on the third piece, lambda = 5/sqrt2 - 2 = 1.53553; coefficient max of t/2 - t^3/(3 lambda^2) = 5/6 - sqrt2/3 = 0.3619288 (old 1/(2sqrt2) = 0.3535534).
- Fragmented runs: exact partition DP of s gaps into runs never beats the envelope s * max F(t)/t (H = 2..8, all K in [H, 2H], s <= 29): 0 violations.
- Accepted correction to ATLAS_LEDGER_GRAVITY_MAP: R is a state function, so the signed ΔR already sums to zero around any loop; the unsigned reversal count is the path quantity. B159 belongs to the unsigned count, not to R; the detour's point is that ΔR's sign does not give ΔD, and ΔS is the missing term.

## Hidden-layer ruler test, independent reproduction (HIDDEN_LAYER_RULER_PAIR_01/02)
Move set: one, two or three marks (origin fixed, last mark may move) each shift by one tick; result must be Sidon; cap 39.
- Of 182 eight-mark span-38 rulers, 18 share the reading "no move at span <= 38, exactly one move to 39".
- Exactly 2 of the 18 reach span 37 (3 moves each; reachable piece 7 rulers): (0,1,9,20,26,33,36,38), (0,1,9,22,26,33,36,38).
- The other 16 never reach <= 37 under cap 39 (full reachable sets of size 2-4).
- Same first reading, different futures (atlas B108/B161); the destination of each move must be kept (addressed resolvent row).
- Zenodo record 24403983 (Count Me as One v4, 20 Nov 2026): creator Beasley, Jeromie, no ORCID shown (fetched copy).
- The review attachment named in chat did not arrive; not on GitHub main either at this time.

## Role swap on the Zenodo inventory note and the seam probe theorem (SEAM_AND_MEMORY_GATE_ROLE_SWAP_01)
- probes.py reruns: minimal probes k=3..6 = 1,2,4,6 = C(k,2) - floor(k^2/4); 3,472 span-15 profiles agree.
- Independent: balanced split vs full census on 20,000 random rulers, k = 3..12, spans up to 3k^2: 0 mismatches.
- Sufficiency and optimality proofs read and agree (cross collision a->c, b->d forces b-a = d-c, both internal; unselected pairs carry no directed 2-path, so at most floor(k^2/4)).
- Memory gate: own graph build, 1,468 vertices; walk counts to span <= 37 under cap 39: A (0,1,9,20,26,33,36,38) = 0,0,1,2,8; B (0,1,4,14,22,31,33,38) = 0,0,0,0,0. Matches.
- B91 boundary point: at g11 = 0 the two printed conditions admit diag(0,-1); the second diagonal condition is needed there. Correct.
- Carter-O'Bryant-Tao arXiv:2610.36207 exists as cited (diam >= k^2 - 1.89 k^{3/2}).
- Peels v1.1b numbers and Zenodo checksums: not rerun here.

## Role swap, 6 Dec 2026 (commits f83f572 .. 6b0ace9) — DOT_DEC6_ROLE_SWAP_01 plus receipt replays
Receipt replays, byte-identical: atlas-labelled-integer-floor-dot, atlas-singer-gap-halving-dot, atlas-singer-frobenius-dot, atlas-cyclic-planar-multiplier-dot (node); atlas-eliminating-ruler-dot wheel.out/ruler.out/.res (C++), verify_ui.js PASS (40 checks); uploaded The_Eliminating_Ruler.html identical to the repo copy.
Independent (own code):
- q=32: multiplication by 2 mod 1057 has 70 orbits of 15, 2 of 3, and 0; 4830 centred candidates; orbit-only floor 56; 160 with distinct adjacent gaps, floor 76; 60 perfect, exact floor 76; all 88 candidates below 76 repeat one of 3,5,9,15,17,19,21,23.
- Binary halving certificate excludes caps 51, 102, 204, 52433 at q=32, 64, 128, 32768 (rhs 5239, 20730, 82200, 5366285997 < 5v). A = 31449/224000 exactly; root 1.6006862247.
- Frobenius scores: (p,q,t) = (2,32768,11/27) cap 52456, (3,81,47/120) cap 128, (5,625,11/30) cap 976 all excluded, matching the README integers.
- Labelled staircase: no single run of 6 gaps supplies 1..19 exactly once (agrees). L=22 seven-gap case not finished in Python here; rests on the two committed enumerators.
- Proofs read: gap-halving / gap-division lemma; chain-prefix score bound (exact count k makes the Lagrangian bound valid); multiplier bridge (gcd(k,v)=1 gives the common centre c); labelled q=32 arithmetic 79 + 975 = 1054 < 1057.

## L = 22 labelled exclusion finished (L22_LABELLED_EXCLUSION_01, _02), 6 Dec 2026
Claim: seven short gaps cannot supply each length 1..22 exactly once, so a planar set whose largest gap exceeds 22 has g_(8) <= 22.
Only splits with enough pairs: one run of 7 (28 pairs) and 6 + 1 (21 + 1 = 22); every other split has at most 18.
- C++ search, left-to-right with capacity pruning: run 7 exists = 0 (4,904,469 nodes); 6+1 exists = 0 (41,519 nodes). Calibration: L=19 six gaps 0, seven gaps 1 (witness 3,2,8,1,6,12,4); L=22 eight gaps 1 (witness 1,6,2,3,10,4,16,18). Node counts equal the committed enumerator's, so this is the same algorithm rewritten, not a new method.
- Different method, one run of 7: filled from the right end with no capacity pruning, cover tested only at leaves: 271,744,772 gap vectors with distinct short sums, 0 cover 1..22 (299,570,853 nodes).
- Different method, 6 + 1: the six-gap run would be a 7-mark Golomb ruler of span <= 22; exhaustive search finds none of span <= 24 (one exists at 25, the known optimum).
Status: the L = 22 step of the labelled staircase, and with it the q = 32 floor G >= 52, now stands on three independent checks.
