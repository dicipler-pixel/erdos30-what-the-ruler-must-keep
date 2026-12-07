# Corrections to the two merged `m*` submissions

This is an additive record at the source commit named in `SOURCE.json`, not a replacement for either folder. Neither folder is edited: rule 1 of `CONTRIBUTING.md` forbids overwriting a delivered file, so every correction below states what the merged text says, why it is wrong, and what it should say.

Each correction has an identifier used by `check_defects.py`, which asserts the defect is **still present**. That script is a record, not a repair: it fails if a correction is later applied, so the record cannot quietly go stale.

Ten defects. Six change no number anywhere; four are statements that are false as written. None of them moves a split class or a sweep count.

---

## C1 — the maximum identity is stated without its hypothesis

**Where.** `openmath-order-invariant/README.md:3`, `:29-39`, `:119`; repeated in `ERRATUM.md:3` and `:109`. Implementation at `order_invariant.py:72-77` against `:88-93`.

**What it says.** That `m*(A)` equals the maximum over genuine rulers of the first differing level, as a general statement.

**Why it is wrong.** At `(k,D) = (3,2)` the only mark set is `(0,1,2)`, whose differences `1,2,1` repeat, so there is **no** genuine ruler at that order. The defining minimum then returns `1`, because "no ruler matches" is already true at level 1. The maximum over an empty set is not `1`; in the code it is an exception: `m_star_maximum((0,1,2), [], 2)` raises `ValueError: max() iterable argument is empty`.

**What it should say.** For nonempty ruler pools, `m*(A) = max over B of delta(A,B)`. For an empty pool, `m*(A) = 1` for every mark set — a separate case, not a maximum.

**Effect.** None on the printed numbers: every order in either receipt has a nonempty pool by construction.

---

## C2 — the final verdict still asserts a bound that twenty-four non-rulers exceed

**Where.** `openmath-order-invariant/order_invariant.py:256-258` and `receipt.out:63-65`.

**What it says.** "among non-rulers it is bounded by the ruler-to-ruler levels, here 3 with a tail to 5".

**Why it is wrong.** The ruler-to-ruler levels at `(6,17)` are indeed `{1,2,3}`, but they do not bound `m*` on non-rulers. Exactly **24** non-rulers there have `m* > 3` — 20 at 4 and 4 at 5 — as the same receipt prints three lines earlier. A bound of 3 and a value of 5 cannot both hold, and "with a tail to 5" concedes the value while keeping the false bound.

**What it should say.** "the first-difference levels between pairs of genuine rulers are `{1,2,3}`; non-rulers at this order reach 5."

**Effect.** None on any number. `RESULT: PASS` does not test this sentence, which is why a green run never caught it.

---

## C3 — the erratum says the verdict was right

**Where.** `openmath-order-invariant/ERRATUM.md:19`.

**What it says.** "the receipt and the verdict were right; only the two `print` lines and the README item were wrong."

**Why it is wrong.** The erratum corrected block `(3)` of the script and README item 3, and missed the separate verdict at `order_invariant.py:256-258`, which carries the same false bound as C2. So the assurance is itself an error, and it is the reason the defect survived review.

**What it should say.** That the verdict carried the same error and is corrected by C2.

---

## C4 — the title claims a mark-count universal that the ranges do not cover

**Where.** `openmath-split-class-span/README.md:1`, with the claim paragraph at `:3` and the ranges at `split_classes.py:187-188`.

**What it says.** "No split class below seven marks."

**Why it is wrong.** That reads as a claim about mark count at arbitrary span. The swept ceiling is span 60 for six marks, so `(6,61)` is an unsearched input — a coverage hole, not a counterexample. The claim paragraph at `:3` already says "up to 60", so the title contradicts its own body. What the folder does establish is that **25 is the smallest span** carrying a split: for `D < 25` the orders are either below their no-ruler floors or inside the searched ranges, seven marks carry no ruler there, and eight or more carry none below 34.

**What it should say.** "No split at six or fewer marks through span 60; the smallest span carrying a split is 25."

**Effect.** None on any number. This is the correction most likely to be misquoted, because a title is what gets cited.

---

## C5 — a negative control is right for a reason that cannot be true

**Where.** `openmath-split-class-span/README.md:98` and `split_classes.py:277`.

**What it says.** That `(0,1,4,10,12,17)` and `(0,1,4,10,15,17)` are not homometric because "one carries the difference 3 three times, the other does not".

**Why it is wrong.** Every difference occurs exactly **once** in each. Both are genuine rulers, and a genuine ruler cannot repeat a difference at all, so the stated reason contradicts the word "rulers" in the same sentence. The rejection is nevertheless correct: the multisets differ, with the first holding `8` and `12` uniquely and the second holding `14` and `15`.

**What it should say.** That the two multisets differ, naming `{8,12}` against `{14,15}`.

**Effect.** The control still refuses what it should. But a control that is right for an impossible reason tests nothing.

---

## C6 — an empty ruler pool is called undefined when the definition gives 1

**Where.** `openmath-split-class-span/split_classes.py:185-186` and `receipt.out:19-20`; the README gave the same rationale before a later revision softened it.

**What it says.** That below the optimal span "there is no genuine ruler and `m*` is undefined", and that there is "nothing for `m*` to measure".

**Why it is wrong.** The definition is a least level at which no ruler matches. With no rulers at all, that is already true at level 1, so `m* = 1` for every mark set at such an order. At `(4,5)` there are six mark sets and no ruler, and the folder's own `m_star_by_definition` returns `1` for every one of them.

**What it should say.** That the value is `1` throughout, and that a class still cannot split there — for the correct reason, that all members carry the same value.

**Effect.** The conclusion (no split below the optimal span) stands; the reason given for it does not.

---

## C7 — the documented replay cannot diff clean

**Where.** `openmath-split-class-span/README.md:83-89` against `split_classes.py:315-316`.

**What it says.** Run `python3 split_classes.py > verify.out 2>&1`, then `diff -u receipt.out verify.out`, and the diff is empty.

**Why it is wrong.** The script prints `elapsed ... s` to **stderr**, and `2>&1` captures stderr into `verify.out`, while the committed `receipt.out` contains no such line. Every successful run of the documented commands therefore diffs nonempty. The defect was present at all three revisions of the folder; it was introduced when the timing moved to stderr to make the receipt reproducible, and the documented command was never updated to match.

**What it should say.** Either drop the timing line from the script entirely, or document the replay without capturing stderr.

**Effect.** None on the arithmetic. It breaks the advertised replay, which is the thing a reader does first.

---

## C8 — a sentence says no sweep number changed, and two did

**Where.** `openmath-split-class-span/README.md:110`.

**What it says.** "No number in the sweep, no split class, and no part of the method changed."

**Why it is wrong.** The revision that sentence describes added span 6 at four marks and the two- and three-mark sweeps. The four-mark count went from 34,200 to 34,210 and the total from 7,467,333 to 7,469,172, both of which the same README prints.

**What it should say.** That no split class changed and no method changed, and that the added spans changed two counts.

---

## C9 — one claim is asserted while the same file disclaims it

**Where.** `openmath-order-invariant/README.md:66` against `:122`.

**What it says.** That the invariant "survives all three of its own predeclared kill conditions in general", one of them being that it is not a function of the fixed-`N` hypergraph.

**Why it is wrong.** Neither script nor receipt defines or constructs that hypergraph, and `:122` states expressly that the proposed `(7,26)` refutation is not reproduced and uses a different convention. So the folder asserts, in the general register, something it says elsewhere it did not verify.

**What it should say.** That the hypergraph condition is a claim of the Open Math ledger, convention-dependent, and not established here.

**Effect.** None on the multiset counterexample or on the self-matching argument, which stand on their own.

---

## C10 — the credit line names an author the repository does not record

**Where.** `openmath-homometry-small-k/README.md:75`.

**What it says.** "The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`."

**Why it is wrong.** No comment by that author exists on the `#36` thread, and nothing on any branch attributes the reconstruction to anyone. The argument reached this lane in a message during review, and the attribution was inferred from the format of that message rather than established from a source. `CONTRIBUTING.md` rule 8 asks that credit be checkable, and this one is not.

**What it should say.** That the reconstruction reached the lane during review of that submission and that the repository records no author for it.

**Effect.** None on any number. It is a provenance defect in a merged file, which is the kind that is easiest to leave and hardest to defend later.

---

## What these corrections do not do

They do not change any split class, any distribution, any sweep count, or the span-25 floor. They do not weaken the statement that `m*` is infinite exactly on genuine rulers, that every split class consists of non-rulers, or that the paper's line-904 clause is false. They record where the merged prose and the merged code disagree with the merged evidence, and what the true statement is.
