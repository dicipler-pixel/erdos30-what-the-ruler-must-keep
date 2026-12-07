# C10 — the credit line cites a review comment that does not exist

**Where.** `submissions/openmath-homometry-small-k/README.md:75`, as merged on `main`.

**What it says.** "The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`."

**Why it is wrong.** The citation does not resolve. Pull request #36 — the review of `submissions/openmath-split-class-span/` — carries three comments and no reviews and no review comments; all three were read on 2026-12-07, all three are by the repository owner, and none of them contains the reconstruction. `CONTRIBUTING.md` rule 8 asks that a credit name the work's author in the record; this line names a venue, and that venue holds no such comment.

No other file on `main` attributes the reconstruction to anyone. `submissions/openmath-split-class-span/README.md:122` credits *the 106,320-set sweep to span 25* to Claude, which is a different piece of work; it does not reach the reconstruction.

**What it should say.** That the reconstruction reached this lane in a message during review of that submission, and that the repository records no author for it.

**Effect.** None on any number. It is a provenance defect in a merged file, and it is the tenth of the ten defects that `submissions/openmath-mstar-corrections/` describes: #40 was merged at `f52bd70`, which predates the commit that added C10, so `main` carries nine of the ten.

**The detector.** `check_c10.py` reads the sentence and reports it present or absent, and says out loud that this is a text check and not a check of the provenance above. `c10_control.py` shows it catching a repair cleanly and not counting a crash as a catch.
