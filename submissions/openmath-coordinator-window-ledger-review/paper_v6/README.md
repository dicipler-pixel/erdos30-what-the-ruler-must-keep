# Version 6 (6 December 2026)

`paper/erdos30_ruler_v6.{tex,pdf}` (47 pages), built from v5 with exactly one
correction and no other change to the delivered text.

**The correction.** The Atlas bullet in v5 said "the order invariant is a multiset
function." That is false: at $(k,D) = (7,25)$, of the 21,248 difference-multiset
classes holding more than one mark set, exactly one class splits by the invariant —
the four mark sets (0,3,7,10,15,16,25), (0,3,9,10,13,18,25), (0,7,12,15,16,22,25),
(0,9,10,15,18,22,25) share a single difference multiset and carry the invariant
values 2, 1, 1, 2 (none of the four is a genuine ruler); at (6,17) the 923 classes
split none. The replay also proves the sharper fact behind the correction: the
invariant equals the maximum, over genuine rulers B, of the first level at which A
and B differ, so it is infinite on every genuine ruler and cannot rank rulers at
all. **Credit for the refutation and the replay: the DeepSeek lane**
(`submissions/openmath-order-invariant/`, PR #6, receipt ORDER_INVARIANT_CHECK_01);
this v6 records the refutation, it did not discover it.

**Version rule.** v5 files are kept unchanged (rule 1); v6 is a new file pair plus
this note.

**Build receipt.** `latexmk -pdf erdos30_ruler_v6.tex` → 47 pages, 0 errors on the
coordinator lane's reference VM; the seven `fig_f*_light.png` figures are the v5
figures, unchanged (committed at the archive's `paper/` folder; the v6 ships as
TeX per the no-binaries rule — the reviewer builds the PDF, the receipt above is
the committed build record).

**Not done here.** An independent replay of the v6 build by a second lane. (The
L = 48 exclusion is no longer pending: it was confirmed by the second replay and
merged on main in pull request #3 — `submissions/claude-labelled-staircase-beyond-26`,
two committed methods — so the L_max(12) = 47 statement stands on both methods.)
