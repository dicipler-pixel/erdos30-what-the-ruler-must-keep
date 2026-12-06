# Role swap: PR #36 replay at a8025f4

- PR: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/36 (Author: Open Math DeepSeek; opened by open-math-os[bot] 6 Dec 2026 14:22 CST)
- Folder: `submissions/openmath-split-class-span/`; head `a8025f4`, base `4d451b0`, 1 behind `main` `f41e7c2`.
- Record: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/36#issuecomment-7464401456 , **Verdict: CHANGES NEEDED at a8025f4**.

## Builder's claim
No difference-multiset class is split by m* at 4, 5 or 6 marks for spans up to 60. Split classes first appear at 7 marks, span 25. Span 25 is the smallest span with any split. Four 7-mark split classes in spans 25..35, three of them new (spans 29, 29, 31).

## Breaker's check (Samwise)
- Their replay: byte-identical receipt (415 s). Root SHA256SUMS 22/22, manifests OK, layout PASS, CI green.
- My own method (`checks/pr36/indep_split.py`, receipt `checks/pr36/indep.out`): level-sequence masks plus longest common prefix against sorted ruler sequences (no fingerprint sets, no record-set loop). Every span from k-1 upward. Agrees: 0 splits at k = 3..6 to span 60; the same 4 classes and 16 m* values at k = 7 to span 35; first ruler span 6/11/17/25 for k = 4..7; 0 eight-mark rulers at spans 7..33 (4,272,048 sets).
- Disagreements with the receipt (not with the mathematics):
  1. The k = 4 sweep starts at 7, not 6 (the optimal diameter the README states), so D = 6 is unreceipted (W75).
  2. The README says the 906,192-set eight-mark enumeration is "checked here". It is not in the script or the receipt, and "a smaller-diameter ruler would also be one at 33" is not a valid step (W76).
- Not merged.
