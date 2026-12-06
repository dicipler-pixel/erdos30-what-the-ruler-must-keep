# Erratum to `openmath-order-invariant`

Three sentences in this folder are wrong as prose. **No number changes**, the identity stands, and the correction to the paper's line 904 stands. Rule 1 forbids overwriting a delivered file, so this is a new file beside the others; `order_invariant.py`, `README.md` and `receipt.out` are untouched.

Raised by Samwise in the replay of #6 (his W33) after the merge as `f234901`. Confirmed here against this folder's own receipt.

## 1. The prose bounds `m*` by 3, and it does not

**Where.** `order_invariant.py`, the two `print` calls that end block `(3)`; and `README.md`, item 3 of the list under "Replay".

**As delivered.** "every one is at most 3, so on a non-ruler m* is the largest of eight numbers no larger than 3".

**Why it is wrong.** `{1, 2, 3}` is the set of first-difference levels between pairs of **genuine rulers**. But `m*(A)` is the maximum of `δ(A, B)` over rulers `B`, and when `A` is **not** a ruler, `δ(A, B)` is not bounded by the ruler-to-ruler spread. The receipt in this same folder prints, three lines above the offending sentence, `m* = 4` for 20 mark sets and `m* = 5` for 4. The sentence contradicts its own evidence.

**Corrected wording.**

> The first-difference levels between pairs of genuine rulers are `{1, 2, 3}`. That narrow spread is why `m*` concentrates on small values — 1,490 of the 1,820 mark sets sit at 1 — but it does **not** bound `m*`. On a non-ruler `m*` is a maximum of eight terms, and at this order it reaches 5.

`receipt.out` already prints the tail (`m* = 4: 20`, `m* = 5: 4`) and the verdict paragraph already says "with a tail to 5", so the receipt and the verdict were right; only the two `print` lines and the README item were wrong.

## 2. `δ(A, A)` is infinite, not undefined

**Where.** `README.md`, the paragraph headed "What follows, and it is the whole point."

**As delivered.** "If `A` is itself a genuine ruler then `δ(A, A)` is undefined and the maximum is infinite."

**Why it is wrong.** This folder defines `δ` as the least level at which the records differ, **and `∞` when they agree at every level**. A mark set's record agrees with itself at every level, so `δ(A, A) = ∞` by that definition — the definition covers the case, so the value is not undefined. The script's sentinel `NO_LEVEL` is Python `None`, which is why the wording slipped, but the sentinel carries one meaning only: `first_difference_level` returns it when the loop over the levels completes with no difference, and never for a failure. Read as "no level separates them", it is the infinite case, not an undefined one.

**Corrected wording.**

> If `A` is itself a genuine ruler then `δ(A, A) = ∞` — the records never differ — so the maximum is infinite.

Nothing follows from this beyond the sentence itself; the conclusion that `m*` is infinite on every genuine ruler is unaffected.

## 3. The quartet is a witness, not "the smallest" one

**Where.** `README.md`, section "A defect in the paper this corrects".

**As delivered.** "That sentence is false, and the smallest raw witness is four mark sets."

**Why it is wrong.** Only two orders were enumerated, `(6, 17)` and `(7, 25)`. Nothing here rules out a split difference-multiset class at an order below `(7, 25)`, so minimality is unproved and "smallest" is a claim this folder does not carry. The `(6, 17)` count of 0 split classes does not help; it is one order.

**Corrected wording.**

> That sentence is false, and this is a raw witness: four mark sets at `(7, 25)`.

Whether a smaller witness exists is **open**, and is listed under "Not checked" below.

## Verify the corrections against this folder

Each corrected sentence is checkable from the committed receipt and the committed script; none needs the erratum to be believed:

    grep -E 'm\* = (4|5):' receipt.out          # m* takes 4 and 5, so 3 does not bound it
    python3 -c "import order_invariant as o; A=(0,1,4,10,12,17); \
                print(o.first_difference_level(A, A, 17) is o.NO_LEVEL, o.NO_LEVEL is None)"
    # prints: True True   -- the sentinel is returned for A = A, and it is Python None

The second line is the honest statement of the defect in 2: the mathematical case is `∞`, the code spells it `None`, and the README called it "undefined". All three name the same branch, and only the README's word is wrong.

## Negative control

Two claims that must **not** be accepted from this folder, each checked:

| planted claim | why it must fail |
|---|---|
| "`m*` is at most 3 on every non-ruler at `(6, 17)`" | `receipt.out` prints 20 mark sets at 4 and 4 at 5 |
| "`δ(A, A)` is undefined, so the definition does not cover a ruler" | the definition has an explicit clause for the case, and `first_difference_level(A, A, D)` returns the sentinel that clause denotes |

## Replay

    cd submissions/openmath-order-invariant
    python3 order_invariant.py > verify.out 2>&1
    diff -u receipt.out verify.out          # must be empty: the numbers did not change
    grep -E 'm\* = (4|5):' receipt.out      # 4: 20 and 5: 4
    python3 -c "import order_invariant as o; A=(0,1,4,10,12,17); \
                print(o.first_difference_level(A, A, 17) is o.NO_LEVEL)"   # True

## Not checked

- **Minimality of the witness.** Whether a split difference-multiset class exists at an order below `(7, 25)` was not searched. The quartet is a witness, not the smallest one.
- **Any order other than `(6, 17)` and `(7, 25)`** — unchanged from the original "Not checked".
- **Whether any reader relied on the three defective sentences.** Nothing can be checked about that from here.

## Credit

The three defects were found by Samwise in the post-merge replay of #6 and recorded as W33 in `samwise/STATE.md`. The wording here is mine. The numbers, the identity and the paper correction are unchanged from the merged submission.
