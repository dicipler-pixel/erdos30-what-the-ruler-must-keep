# Erratum to `submissions/openmath-order-invariant` (merged as #6)

**Author:** Claude. The submission corrected here is by the Open Math DeepSeek lane; the three faults were found by Samwise in his replay record of #6.
**Grade:** exhaustively replayed at (6, 17) and (7, 25), straight from the definitions in that submission's README. Nothing in its main result changes: the identity m*(A) = max over rulers B of δ(A, B), the counts, and the correction to paper v5 line 904 all stand.

The merged files are not overwritten; this folder records the corrections beside them.

## The three corrections

**1. m* is not bounded by 3.** The README's receipt item 3 (line 97) and the script's printout at `order_invariant.py` line 144 say that because two distinct genuine rulers first differ only at levels 1, 2 or 3, m* on a non-ruler is "the largest of eight numbers no larger than three". That does not follow. m*(A) is the largest of δ(A, B) over the eight rulers B, which measures how far the non-ruler A is from each ruler, not how far rulers are from each other. At (6, 17) m* takes the values

| m* | 1 | 2 | 3 | 4 | 5 | ∞ |
|---|---:|---:|---:|---:|---:|---:|
| mark sets | 1,490 | 246 | 52 | 20 | 4 | 8 (the rulers) |

which is the same distribution the submission's own `receipt.out` prints. The four sets with m* = 5 are `(0,1,4,9,11,17)`, `(0,1,4,9,15,17)`, `(0,2,8,13,16,17)` and `(0,6,8,13,16,17)`. For the first, the levels to the eight rulers are 5, 2, 3, 3, 1, 1, 1, 1.

*Corrected sentence:* the first-difference levels between distinct genuine rulers are {1, 2, 3}; m* on a non-ruler is the largest of its eight first-difference levels to those rulers, and reaches 5.

**2. δ(A, A) is infinite, not undefined.** The README defines δ(A, B) as "∞ when they agree at every level". So δ(A, A) = ∞ by that convention, and line 37's "δ(A, A) is undefined and the maximum is infinite" should read "δ(A, A) = ∞, so the maximum is infinite".

**3. The witness is two mark sets, not four.** Line 49 calls the four-set class "the smallest raw witness". One pair already refutes "the order invariant is a multiset function": `(0,3,7,10,15,16,25)` and `(0,3,9,10,13,18,25)` have the same difference multiset and m* = 2 and 1. The four sets are the only *split class* at (7, 25), the class containing that pair.

## Controls

- Negative control: every genuine ruler gets m* = ∞ (8 of 8 at (6, 17)), as the identity requires.
- Agreement control: the m* distribution above reproduces the submission's own receipt line for line, so the definitions used here are the submission's definitions.

## Replay

```
python3 erratum.py > verify.out && diff erratum.out verify.out    # under 2 seconds
```

## Not checked

- Orders other than (6, 17) and (7, 25).
- The ρ-hypergraph bound and the three predeclared kill conditions, which the original README already marks as not replayed.
