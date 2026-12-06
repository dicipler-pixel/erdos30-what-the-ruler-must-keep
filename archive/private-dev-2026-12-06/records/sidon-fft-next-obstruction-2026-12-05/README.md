# The FFT hands: next obstruction for every mark of optimal rulers (5 Dec 2026)

Cell SIDON_FFT_NEXT_OBSTRUCTION_01 (code in the session notebook; identity from the Sidon Reciprocal Atlas):
take one mark out of an optimal ruler, and one FFT gives, for every landing site x in [0, D] at once,
the number of new repeated distances: new distances hitting old ones (a convolution with the autocorrelation)
plus x being a midpoint of two kept marks (the self-convolution at 2x). All 9,372 FFT values checked against direct counts.

Result, optimal rulers 4 to 16 marks (11 marks: both optimal rulers A and B):
- from 7 marks up, no interior mark of any optimal ruler has a legal new home inside its span;
- 5 and 6 marks have one each, and each lands on another optimal ruler;
- the cheapest one-tick nudge costs 1,1,2,2,3,3,4,(5 A, 4 B),6,4,6,6,6 new repeated distances; the mean grows about 0.6k.

## Twin and ladder probes with noise cancelling (SIDON_TWIN_LADDER_NOISECANCEL_01)
Probes: single mark, twin (two marks moved together), ladder (a run of consecutive marks slid together).
Noise cancelling: background = changed distances × (used distances / D); antiphase = cost(+1) − cost(−1).
- Twin finds a legal move single cannot: 7 marks, marks 2 and 4 together by +2 → 0,3,4,12,18,23,25 (another optimum). 6 marks: twin/ladder → 0,1,8,12,14,17.
- From 8 to 16 marks no probe finds a legal slide inside the span.
- After the background is removed, single nudges sit near chance (−0.1 to −1.5); twins −2 to −4.7; ladders −3 to −14.8, growing with k.

## Role swap on "The Grid and the Wall" and the descent race (later, 5 Dec)
GRID_AND_WALL_ROLE_SWAP_01: own enumerator, all seven 8-mark census rows (spans 34–40) match exactly; span-40 triple has 0 wall flips, span-36 triple 4; the half-tick schedule 3,4,3,6,4,6 is clear and lands on the doubled finish.
SIDON_DESCENT_RACE_01/02: same 8 seeds per size at span optimum+3, 30,000 cost evaluations per seed.
- 8 marks: enumeration reaches the optimum on 6 of 8; best move strategy (tail first, single moves, full-neighbourhood repair) 4 of 8; twin/squeeze 2 of 8; pair 0.
- 9 marks: enumeration makes no step on any seed; multi-mark moves get one step on 2–3 seeds (tail pair 3, tail triple 3), single 1.
- Race 01 (random moves, no neighbourhood scan) was weaker: no strategy reached an optimum.
