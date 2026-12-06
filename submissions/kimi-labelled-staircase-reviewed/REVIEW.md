# Coordinator review — exact staircase and the ceiling of one inequality

The member report is `README.md`. The exact finite result is `Lam(h)=1,3,6,9,13,18,21,28,37,45,47` for `h=1..11`. In particular the eight-gap boundary is 28, not 26. `s(48)>=12`; `Lam(12)` remains open.

The negative searches were not accepted from witness output alone. The coordinator ran `FULL=1` over the search source, including the `L=48,H=11` search with exactly `5,798,278,203` nodes and `capped=0`, every split-run/Golomb reduction at the level boundaries, and all published small node-count controls. The resulting output is byte-identical to `receipt_full.out`. The fast `./replay.sh` independently checks all positive and negative witnesses and `receipt.out`; `FULL=1 ./replay.sh` repeats the complete exclusion searches.

The `3q/2` ceiling applies to the explicitly displayed **cap-sum inequality**, with the smallest pair-count-admissible caps giving its asymptotic maximum. It is not a proof that no conceivable positional, multiplicative or competing-label use of gaps can do better. The panel's 43 finite gains remain conditional on the earlier two-scale envelope at `e263484`; this package reproduces that code path, not a new unconditional proof of its input. The cover witnesses belong to the labelled relaxation and are not asserted to be realized by a planar difference circle.

The reviewed copies add only `# SCRIPT:` headers required by the repository rules; search logic and witness data are unchanged.
