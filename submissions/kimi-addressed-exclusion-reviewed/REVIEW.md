# Coordinator review — exact claims and boundaries

The member report is `README.md`. It is accepted for the exact exclusion identity, the planar-set censuses and the finite dilation table; it is not accepted as an asymptotic proof.

## q=8192, independently checked

The original full scan completed with exit code 0 and is `out/q8192_verified.out`. A separately written implementation was then compiled and rerun (`review/q8192_independent.cpp`, receipt `review/q8192_independent.out`). It explicitly verifies primitivity of the field polynomial, all directed differences, and coverage of all `56,800,224` units in `728,208` `⟨-1,2⟩` classes. Both implementations report:

```text
minMax=52711 at unit 1123223, 78 unit ties
maxAnch=260834 at unit 751797, 78 unit ties
```

The second implementation also computes the maximum of all gaps as `260834` and the maximum off-zero gap as `184060`. This extends the zero-address comparison to `q=8192` as a **finite exhaustive fact**, not a general proof of `G*=L0*`. It is a review supplement, not a claim that the original m3 package computed this order.

`review/census_replay.out` retains all raw witness marks omitted by the older filtered `out/census.txt`; both representations were compared after filtering. `out/addressing.txt` is the older script's receipt with greedy steps; the current `addressing.py` output is `out/addressing2.txt`, which the replay compares. Greedy addressing values are upper bounds, not minimum certificate sizes.

## Scope corrections for the original prose

* The `q log q` fit and the sentence calling the family superlinear "of order q log q" are **measured conjecture**, not a limit theorem. Finite data do not rule out every possible uniform linear lower certificate, and do not establish an asymptotic rate. The exact computed minima are upper bounds for the wider planar-set problem except where a complete all-planar census is stated.
* `q=8192` above comes from this scan and its independent rerun, not from a prior published record.
* Dot's earlier `q=512`, unit `515`, 97-mark window is kept with its original scope: an empty window of length 3196 starting at 261264, not an optimal or minimal certificate and not this work's maximum gap record.
* No exact all-planar minimum is claimed at `q>=81` merely from unit dials. The unit-anchor counting argument fails to supply the desired normalisation at `q=256,1024,4096`; that is an obstruction to the method, not a proof that no planar set contains a unit.

## Role-swap replay

`./replay.sh` reruns the direct exclusion identity at every address for `q=2,4,8,16`, occupied controls and addressing costs, all-planar censuses through `q=64`, and the complete `q=4096` dial scan. `FULL=1 ./replay.sh` additionally reproduces the `q=8192` primary receipt. The separate second implementation in `review/` supplies a second code path for the large extrema. Both implementations and the totient/class coverage checks passed.
