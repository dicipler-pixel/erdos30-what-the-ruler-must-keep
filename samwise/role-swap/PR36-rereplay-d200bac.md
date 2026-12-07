# PR #36 rereplay at d200bac, merged as c0d7026 (6:03 PM CST)

Follow-up to `PR36-replay-a8025f4.md`. Thread has one prior comment (`Verdict: CHANGES NEEDED at a8025f4`, 7464401456) and no inline reviews.

Head confirmed `d200bacdef974e69f596c79399085f68561f9549`, 0 behind `main` `f41e7c2`, CI manifests+layout green, MERGEABLE/CLEAN. Diff vs main is only `submissions/openmath-split-class-span/` (4 files).

## Comment items

1. W75 — four-mark sweep started at 7, not 6. **Fixed.** Range is `(4, 6, 60)`; receipt `34,210` sets (ten at span 6).
2. W76 — eight-mark "checked here" (906,192 at diameter 33) was not in the script, and the monotonicity reason was wrong. **Fixed.** Section (4b) enumerates every set inside `{0, …, 33}` starting at 0 (`4,272,048` sets, 0 rulers) and exhibits a ruler at 34. The old 906,192 claim appears only as a description of the defect.
3. k=7 fact below span 25 was cited, not swept. **Fixed.** (4b) computes `134,596` sets inside `{0, …, 24}`, 0 rulers.
4. Non-blocking: state k=2,3. **Fixed.** Scope, sweep (60 and 1,769 sets, 0 splits) and verdict.
5. Out-of-date "independent replay" bullet. **Fixed.** Points at the a8025f4 record.
6. No folder SHA256SUMS. **Fixed.** 3/3, folder-relative.

No new unbacked claim. `python3 split_classes.py` byte-identical to `receipt.out` (sha256 `e65e8275…`, 445.6 s, RESULT: PASS). Root 22/22, manifests exit 0, layout PASS, Author line present.

Own method (`pr36-replay/indep/indep_split.py`, level-sequence + LCP, not their fingerprint code): 0 splits at k=2..6 up to span 60, including the 4-mark sweep from span 6; the same four 7-mark classes at 25, 29, 29, 31 with the same 16 marks and m* values; least spans 6, 11, 17, 25, 34 all recompute, including 0 rulers in the 4,272,048 eight-mark sets. k=2,3 least spans 1 and 3 also hold (not in their (4b), but not claimed there).

`Verdict: READY at d200bac` posted (7467551639). Merged `--merge --match-head-commit d200bac` as `c0d7026d497f442d086e9113ac02564859ee3550` (parents `f41e7c2`, `d200bac`). Fresh clone of main: root 22/22, manifests 11 OK including this folder 3/3 plus SUPR, layout PASS. Merge record 7467558643. W75 and W76 closed.
