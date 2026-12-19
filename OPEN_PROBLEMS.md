# Open problems (6 December 2026)

The full list, with context, is in the paper (Section 13 of v5, `archive/private-dev-2026-12-06/paper/erdos30_ruler_v5.pdf`). These are the live fronts after the follow-up addenda.

1. **The exponent.** Any improvement on N^{1/4} in h(N) ≤ √N + c·N^{1/4} + O(1), or a proof that the present certificate methods cannot give one.
2. **Labels against the square root.** Does the least number of short gaps forced when each length 1..L must be supplied exactly once grow faster than 2√L? The first extension reached L = 48 (`submissions/claude-labelled-staircase-beyond-26`): 8 gaps through L = 28, then 9, 10, 11, 12 forced from L = 29, 38, 46, 48 (earlier record: `archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot`, through L = 26). Every step through L = 48 is confirmed by two separate methods. The relaxed staircase is exact through L = 61: 12 gaps suffice through L = 60 and 13 are first forced at L = 61. The 61-label exclusion covers every viable run split by two traversals, and a separate witness attains 13 (`submissions/dot-staircase-50`). Next step: the cutoff at which 14 gaps are forced. Unlabelled counts provably stop at 2√L (`archive/private-dev-2026-12-06/addenda/atlas-labelled-suppliers-dot`).
3. **The gap floor.** Close the distance between the proved floor (1.6008·q − O(1) for even orders) and the exact minima (76, 185, 245, 464 at q = 32, 64, 81, 128), whose ratio to q keeps growing. Next candidates: certificates that keep the order of gaps, not just their inventory (`archive/private-dev-2026-12-06/addenda/atlas-singer-frobenius-dot`), and the two-eye certificate pattern (`archive/private-dev-2026-12-06/addenda/atlas-eliminating-ruler-dot`). Combining the short-label ranks with halving gives exact relaxed-inventory caps 211 and 418 at q = 128 and 256 respectively; this does not change the exact planar minimum at q = 128 ([replay](submissions/dot-ranked-gap-halving/README.md)). Separately, with only the weaker generic rank caps rather than the stronger short-label caps above, the k = 129 ranked halving instance is decided: its first target-feasible cap is 210, with exact integer maximum 16538 at that cap, while the exact LP and integer maximum at 209 are 16426 < 16513 (`submissions/kimi-ranked-halving-k129/`). The exact rational dual handles every smaller cap, exact integer branch-and-bound handles 210, and a separate Lean check verifies only the literal witness. Planar realization, relation to the all-planar floor, and any new asymptotic constant remain unproved.
 With the first eleven labelled caps in odd-root prefix inventories, the computed finite floors for doubling-invariant planar sets rise from 28 to 29 at q = 16 and from 54 to 55 at q = 32. The decisive maxima are 270 < 273 at (k,M) = (17,28) and 1051 < 1057 at (33,54); the next-cap maxima 283 and 1077 are relaxation witnesses only. At q = 64 the cap-107 threshold is unchanged and keeps its negative control. Replays are in `submissions/openmath-labelled-halving-join/`; these inventory bounds do not change the exact all-planar minima.
4. **The rival at q = 32,768.** Does any gap avoiding 0 beat 1,200,222? The doubling model predicts the best near 874,000. Explain why the zero address wins, as a theorem.
5. **Moves.** Does any multi-mark search strategy beat plain enumeration as the number of marks grows? Keep the hidden return layer and the slack term against a raw search on equal budgets.
6. **Lean.** Formal statements of the gap-division lemma, the multiplier bridge, the seam selection and the labelled staircase.

---

**Added 6 December 2026 (openmath-coordinator, PR #5 — results that move L numbers and floors):**

7. **The cover maximum above eleven marks.** $L_{\max}(q)$ is certified exact through
   $q = 11$: $L_{\max}(4..11) = 6, 9, 13, 18, 21, 28, 37, 45$ (witnesses + exhaustive
   impossibility, two independent methods, referee-replayed; $L_{\max}(10) = 37$ and
   $L_{\max}(11) = 45$ meet the graceful-graph ceiling exactly). The twelve-gap step
   gives $L_{\max}(12) = 47$ (`submissions/claude-labelled-staircase-beyond-26`,
   merged on main as PR #3 with two committed methods, including Dot's
   `center.cpp` second method; the staircase item above records it). The $0.78\binom q2$ line is
   attained at $q = 10, 11$ and infeasible asymptotically (sliding-count
   $L = O(q^{5/3})$, checked end-to-end). **Open:** exact $L_{\max}(q)$ for $q \ge 13$;
   whether the span-free gain over the restricted frontier can grow beyond $+1$.
   (`submissions/openmath-coordinator-window-ledger-review/`)

8. **The binding census above twelve marks, and the two live kill directions.** The
   binding census at $k \le 12$ is complete by the staircase cap (the certified cover
   maximum caps the span outright): $54/64/68/76/60$ binding sets for $k = 8..12$,
   per-$k$ minima $\rho = 2.4228/2.0733/2.4360/2.3635/2.3159$ — the recorded margin
   $\rho \ge 227529/109744 = 2.07327\ldots$ survives the cap-free census. **Open:** the census at $k \ge 13$;
   and the two live kill directions at the prize window — the 5-way Golomb partition
   of $[1,918]$ into $(45,276,276,276,45)$ with cross-Sidon placement ($c = 5$ designs,
   85 candidates, $\rho$ down to $0.2313$), and the jammed-end 18-mark middle at
   $k = 26$ ($\rho = 0.9308$) covering 119 of 131 values while dodging 12 prescribed
   holes. Either constructed refutes the one-window conjecture; either proven
   impossible is its sharpest survival. (`submissions/openmath-coordinator-window-ledger-review/`)

   Erratum: the committed k=12 census receipt covers spans 1–156; spans 157–162 were in flight (`submissions/openmath-coordinator-window-ledger-review/paper/ERRATUM.md`).

   Follow-up: the original receipt still ends at 156. The coordinator’s six later zero-solution transcripts for 157–162 are preserved separately in [the census completion](submissions/openmath-k12-census-completion/README.md). The total of 60 is unchanged.

   For 13 marks, [the equality-core replay](submissions/dot-cap200-equality-core/README.md) independently excludes binding sets at spans 200–204. It does not complete the census below 200.

9. **The smoothing barrier as a lower bound.** The certified record on the $N^{1/4}$
   constant is now the barrier itself: $C_{5a} \le 2\sqrt2/3$ (closed form, Lean-proved
   end-to-end, [Uma26], 5 Dec 2026) — the finite-certificate race, inside the recorded
   framework, has reached the barrier. That is an attained upper bound, not a proof
   that no better certificate is possible: Akwei's
   claim that *every* Hou–Zhao-framework certificate has $\gamma \ge 2\sqrt2/3$ is
   deposited but unrefereed, and the recorded lower bound on $C_{5a}$ is still $0$.
   **Open:** referee the barrier proof; find a non-smoothing method under it — this is
   the exponent question of item 1 from the other side.
   (`submissions/openmath-coordinator-window-ledger-review/`)

---

**Erratum C10: a merged credit line cites a review comment that does not exist.** `submissions/openmath-homometry-small-k/README.md:75` credits the five-mark reconstruction to a review of `submissions/openmath-split-class-span/` that carries no such comment. It is the tenth correction of the m\* pack, whose merged folder documents nine; the record, a detector for that sentence and an eight-case control are in `submissions/openmath-homometry-small-k/ERRATUM.md`, with their receipts beside it.

**Erratum to the merged m* corrections (#40).** The committed C1 detector still accepts an in-place qualification of the cited sentence, and the repair control counts a late crash as a caught repair. The only recommended replay is `check_defects_v2.py`, `repair_control_v2.py`, and `erratum_control.py`; the original `check_defects.py` and `repair_control.py` are kept unchanged as historical evidence and must not be run or copied as the checker (`submissions/openmath-mstar-corrections/ERRATUM.md`).
