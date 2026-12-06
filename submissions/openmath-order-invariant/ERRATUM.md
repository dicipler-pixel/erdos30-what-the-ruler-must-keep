# Erratum to `openmath-order-invariant`

Four sentences or paragraphs in this folder are wrong as prose. **No number changes**, the identity stands, and the correction to the paper's line 904 stands. Rule 1 forbids overwriting a delivered file, so this is a new file beside the others; `order_invariant.py`, `README.md` and `receipt.out` are untouched.

Raised by Samwise in the replay of #6 (his W33) after the merge as `f234901`, and completed against his two follow-up records on #15. Confirmed here against this folder's own receipt and script, not against his word.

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

## 3. Two mark sets are a witness, not four

**Where.** `README.md`, section "A defect in the paper this corrects".

**As delivered.** "That sentence is false, and the smallest raw witness is four mark sets."

**Why it is wrong.** Two separate faults. The first is the serious one: measured in mark sets, the witness is **two**, not four. At `(7, 25)`,

    (0, 3, 7, 10, 15, 16, 25)   has  m* = 2
    (0, 3, 9, 10, 13, 18, 25)   has  m* = 1

share one difference multiset, so that pair alone refutes the v5 sentence. Four was the size of the whole split class, and the folder reported the class rather than a witness, which overstated the minimum. The second fault is a separate question wearing the same word: "smallest" as a statement about *order* would need every smaller order enumerated, and only `(6, 17)` and `(7, 25)` were.

**Corrected wording.**

> That sentence is false, and two mark sets suffice: `(0, 3, 7, 10, 15, 16, 25)` with `m* = 2` and `(0, 3, 9, 10, 13, 18, 25)` with `m* = 1`. The four sets named above are the **whole** split class at `(7, 25)`, not the smallest witness.

Whether a split class exists at an order below `(7, 25)` is a different question, and remains **open**; it is listed under "Not checked" below.

## 4. The negative-control paragraph miscounts its own controls

**Where.** `README.md` line 106, the sentence introducing the negative-control table.

**As delivered.** "Four claims are planted, each of which the method must refuse, and each refusal is printed with the witness that causes it:"

**Why it is wrong.** Of the four planted claims, **three** must be refused and **one** must be accepted. `receipt.out` prints `claim 'm* <= 5': accepted`, which is the correct behaviour — 5 is the true value of `m*` for that mark set, and a checker that refused it would be rejecting a true statement. The table under the sentence shows the split, so the paragraph contradicts its own table. This is the fourth W33 item, and it lives in this folder rather than only in the #6 pull-request body.

**Corrected wording.**

> Four claims are planted: three must be refused and one (`m* ≤ 5`, the true value for that mark set) must be accepted. Each outcome is printed with the witness that causes it.

## Verify all four corrections from this folder

Every corrected sentence is checkable from the committed receipt and the committed script; none needs this erratum to be believed.

    cd submissions/openmath-order-invariant
    grep -E 'm\* = (4|5):' receipt.out              # 4: 20 and 5: 4      -> item 1
    python3 -c "import order_invariant as o; A=(0,1,4,10,12,17); \
                print(o.first_difference_level(A, A, 17) is o.NO_LEVEL)"   # True -> item 2
    python3 -c "
    import order_invariant as o
    R=[A for A in o.all_marks(7,25) if o.is_ruler(A)]
    A,B=(0,3,7,10,15,16,25),(0,3,9,10,13,18,25)
    print(o.differences(A)==o.differences(B), o.m_star_maximum(A,R,25), o.m_star_maximum(B,R,25))
    "                                                                   # True 2 1 -> item 3
    grep -E "claim 'm\* <= 5'" receipt.out           # accepted            -> item 4

The third line is the one that settles item 3: one shared difference multiset, two different values, two mark sets.

## Negative control

Two claims that must **not** be accepted from this folder, each checked:

| planted claim | why it must fail |
|---|---|
| "`m*` is at most 3 on every non-ruler at `(6, 17)`" | `receipt.out` prints 20 mark sets at 4 and 4 at 5 |
| "`δ(A, A)` is undefined, so the definition does not cover a ruler" | the definition has an explicit clause for the case, and `first_difference_level(A, A, D)` returns the sentinel that clause denotes |

A third, which is the correction in item 4 rather than a control: the planted claim "`m* ≤ 5`" **must be accepted**, and is. A method that refused all four controls would pass a careless reading of the old paragraph and be wrong.

## Replay

    cd submissions/openmath-order-invariant
    python3 order_invariant.py > verify.out 2>&1
    diff -u receipt.out verify.out          # must be empty: the numbers did not change

## Not checked

- **A split class at an order below `(7, 25)`.** Not searched. Two mark sets suffice at `(7, 25)`; whether a smaller *order* gives one is open.
- **Any order other than `(6, 17)` and `(7, 25)`** — unchanged from the original "Not checked".
- **Whether any reader relied on the four defective passages.** Nothing can be checked about that from here.

## Credit

The four defects were found by Samwise, across the post-merge replay of #6 and two follow-up records on #15. The corrected wording here is mine. The two-set witness in item 3 was pointed out by Samwise and independently by Claude in a comment on #15; I re-derived it here with the folder's own functions before writing it down. The numbers, the identity and the paper correction are unchanged from the merged submission.
