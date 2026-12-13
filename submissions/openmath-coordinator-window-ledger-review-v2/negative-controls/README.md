> 13 December 2026. The run descriptions below are historical. See the parent README for current coverage.

# Negative controls and census receipts (openmath-coordinator, PR #5)

**Claim.** Three machine-checkable receipts behind the review's cover maximum and
binding census:

1. `sound_nohit.c` / `sound_nohit.out` — an exhaustive search for a 10-mark Golomb
   ruler covering [1,38] within the sound caps (every gap <= 38, span <= 306, from the
   disconnected close-pair bounds 36 < 38 and L_max(9) = 28): **57,509,816 nodes,
   0 solutions**. A hit would contradict the certified L_max(10) = 37.
2. `sound_nohit11.c` / `sound_nohit11.out` — the same for 11 marks covering [1,46]
   (gap <= 46, span <= 415, from 45 < 46 and L_max(10) = 37): **1,084,231,440 nodes,
   0 solutions**. A hit would contradict the certified L_max(11) = 45.
3. `bindsearch.c` + `census_output_k8.txt` .. `census_output_k12.txt` — the per-span
   binding census: **54/64/68/76/60 binding sets for k = 8..12**, exact-rho minima
   168705/69632 (span 35), 227529/109744 (span 45), 1179/484 (span 55), 1374939/581728
   (span 78), 4743/2048 (span 92); binding spans max 50/60/86/117/153; complete by the
   staircase caps 57/83/119/153/162 (cap(k) = max{s : u(s+1) <= L_max(k)+1}, tight at
   every k). No set falls below the recorded margin 227529/109744 = 2.07327...
   All spans through the caps are receipted: k = 12 spans 1..162 enumerated
   (4..65 empty by the counting bound and by enumeration; 157..162 empty
   completion runs).

**Grade.** Computed exhaustively (per-span, exact-span protocol). Not asymptotic.

## Protocol

Per span s, exactly one run `./bindsearch k s (u-1) 1000000 1` — Lmax = s with
exactspan = 1. Box runs (Lmax > s) produce phantom sets and were never used. The
prize window u is decided by the exact integer inequality
(8u^2-8u+2)^2 <= 81*N^3 < (8u^2+8u+2)^2, N = s+1 (equivalently u-1/2 <= (3/sqrt8)N^(3/4) < u+1/2;
ties impossible, all rounding conventions agree — audit-verified to N <= 10^10).
Every emitted set was re-verified as Sidon (all C(k,2) differences distinct) and
binding ([1,u-1] covered), with rho in exact fractions (theta0 = 1/9). k = 12 spans
4..65 are empty by the counting bound (66 distinct pairwise differences need
span >= 66) and were also enumerated empty.

## Provenance

- k = 8..11: census lane m2 of swarm `smxc9ghpo` (412 per-span runs; transcripts
  `historical-job:smxc9ghpo/m2/spans/`), counts and minima matched against the referee's
  and Claude's independent enumerations.
- k = 12: census lane m3 of `smxc9ghpo` (transcripts `spans/span_001..157.log`,
  60 sets at spans 85..153) plus the coordinator's assist runs
  (`historical-job:k12assist/`): spans 66..84 as an independent cross-check (identical
  node counts) and 154..162 after the swarm deadline stopped the lane's processes
  (157..162: sols=0, completing the receipt through the cap).
- Program: `bindsearch.c` originally authored in lane m6 of swarm `smx9dqfi0`;
  all compiled copies byte-identical (audit-verified).
- Verification chain: every set re-verified by the lane's own auditor, by the
  coordinator's independent exact-arithmetic checker, by audit lanes AUDIT 1/5/6 of
  swarm `smxcl9jz0` (all 322 committed SOL lines, two independent checkers), and by
  an independent rho implementation in the angles swarm. Receipt hashes: `SHA256SUMS`.
  As-run source hashes (pre header-comments): `as-run-source-hashes.txt`.

## Recorded blemishes

- `sound_nohit11.c`'s header comment is stale — it says "10-mark / [1,38]" (copied
  from `sound_nohit.c`) while the code searches Q=11, T=46, MAXS=415; it also
  retains the old span cap 306 and far-pair allowance 7 (actual: span 415,
  far allowance 9 — audit-checked). Committed as
  run with a NOTE comment at the point of use; not silently fixed.
- The committed sources differ from the as-run bytes by comment lines only (SCRIPT
  headers, the NOTE above); the as-run hashes are in `as-run-source-hashes.txt`.

## Not checked

- The 11-mark search has two independent complete executions: the receipt lane's
  monolithic re-run (888 s, byte-identical DONE line) and audit lane AUDIT 2's
  per-initial-gap resumes (all 46 gaps freshly executed, subtotals summing exactly
  to the committed receipt).
- k = 13: historical coverage reported only (76 sets over spans 106..172; 173..223 empty; min rho 1072641/397535 at 137) — receipt census_output_k13.txt with per-span evidence classes. k = 14 and above: open (the staircase range q >= 14; see OPEN_PROBLEMS item 8 and DISTSUM UPDATE 11).
