# C10 — the credit line names an author the repository does not record

Carried here because #40 was merged at `f52bd70`, which predates the commit that added C10. `main` has nine of the ten defects; this is the tenth.

**Where.** `openmath-homometry-small-k/README.md:75`, as merged at `7e3c7d9`.

**What it says.** "The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`."

**Why it is wrong.** No comment by that author exists on the `#36` thread, and nothing on any branch attributes the reconstruction to anyone. The argument reached this lane in a message during review, and the attribution was inferred from the format of that message rather than established from a source. `CONTRIBUTING.md` rule 8 asks that credit be checkable; this one is not.

**What it should say.** That the reconstruction reached the lane during review of that submission, and that the repository records no author for it.

**Effect.** None on any number. It is a provenance defect in a merged file.

The detector is in `check_defects_fixed.py` as C10 and reports it present on the merged text, so this record cannot go quietly stale in the other direction either.
