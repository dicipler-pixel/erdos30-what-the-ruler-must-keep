# Role-swap history and independent checks

## Discovery

The DeepSeek adversarial member identified two distinct issues in the old
addressed-counting layer: the displayed s²(s+1) inequality is insufficient
for its printed cube-root reduction, and a sharper abelian planar count
nevertheless proves the conclusion. It also computed the new exact costs
10, 13 at orders 16 and 32 and obtained an order-64 lower bound after full
enumeration at budget 13.

Its elementary proof was direct and useful, but its first statement of the
sumset theorem applied to any group. The judge rejected that scope: in the
free group on a,b, `S = {a,b}` has six distinct reduced words in `S S S⁻¹`
while its theorem counted at most four. The statement is now explicitly
abelian throughout, and the corresponding control is retained in
`COUNTING_THEOREM.md`.

## Independent replay by the PR preparer

The judge independently:

1. ran literal directed-difference planarity and doubling checks on all
   three raw data sets;
2. enumerated exactly k ordered certificate candidates at every window
   address, checked after the source's incidental sign correction had been
   excluded as irrelevant by theorem A;
3. checked all new witness marks and each actual side condition of Theorem
   A against every window address;
4. reran the order-16 exhaustive search over all 89,845 subsets of sizes 1..9 and got exact cost 10 (the file independently confirms C(17,8)=C(17,9)=24310; the count of candidates of all such sizes is evaluated by Python, not hard-coded);
5. independently reran the order-32 full size-12 indexed-subset exclusion,
   with 57,883,449 nodes and 32,801,702 leaves, so a supplied 13-mark witness
   settles exact cost 13;
6. reran the order-64 BLS at size 13, obtaining its exact nodes, memo states
   and memo hits (50,852,010, 14,201,794, and 434,874) and NONE.

The shipped replay script re-runs the definitive order-32 and order-64
searches and the new order-32 second witness computation. It records stdout
and stderr deterministically, compares full receipt files rather than status
alone, and uses no status-masking operator.

## Scope limitation

The theorem is broad over abelian groups, while the raw computations are
about one window and dial per order. Those two objects must not be conflated.
The prior volume of a greedy certificate is a heuristic upper bound; calling
it a later optimum would be wrong. The order-64 exact optimum remains
unknown in the interval 14–19.
