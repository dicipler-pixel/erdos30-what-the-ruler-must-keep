# Erratum to the Window-Ledger Campaign Review (`paper/main.tex`)

Two clauses in this paper overstate what the committed k=12 census receipt covers. The counts, the minima, the receipt, the folder README, and the paper itself are unchanged: `paper/main.tex` is byte-identical to `main` at `99c5b1c`. The pointer to this file is in the living index, `OPEN_PROBLEMS.md` item 8, not in the paper.

Raised after the merge of #5 as `faac287`, against this folder's own k=12 receipt and README, which already record the limit. Checked against `main` at `99c5b1c`.

## 1. The committed k=12 receipt does not re-enumerate the whole range

**Where.** `paper/main.tex` lines 651–652 (line numbers as of `main` at `99c5b1c`), the clause that ends the widening sentence. Pointer: `OPEN_PROBLEMS.md`, the erratum line under item 8.

**As delivered.** "the committed per-span census receipt re-enumerates the whole range"

**Why it is wrong.** The staircase cap cited in the same sentence is 162. The committed receipt `submissions/openmath-coordinator-window-ledger-review/negative-controls/census_output_k12.txt` enumerates spans 1 through 156 only. Its provenance header (lines 11–13) and its total (line 862) both say that spans 157–162 were still in flight at assembly. There is no `===== SPAN 157` heading, nor any for 158–162. The folder README (lines 49–51) already preserves that limit and is not being changed.

**Corrected wording.**

> completeness rests on the staircase cap 162 proved below, and the committed per-span census receipt re-enumerates spans 1–156; spans 157–162 are marked in that receipt as cap-confirmation runs still in flight

This erratum does not reopen the staircase-cap proof, the 54/64/68/76/60 counts, or the recorded minima. If spans 157–162 are finished later, that receipt belongs in its own pull request.

## 2. "Exhaustive replay" of the complete k=12 census overstates the receipt

**Where.** `paper/main.tex` lines 683–684 (same numbering as on `main` at `99c5b1c`). Same living-index pointer as item 1.

**As delivered.** "by proof and by exhaustive replay"

**Why it is wrong.** The "by proof" half is the staircase-cap argument in the proof environment above, which this erratum does not reopen. The "by exhaustive replay" half reads as a replay of the census through that cap. The committed k=12 receipt stops at span 156, for the same reason as item 1.

**Corrected wording.**

> by proof, and by exhaustive replay of the committed receipt through span 156

## Verify from the repository root

```
rec=submissions/openmath-coordinator-window-ledger-review/negative-controls/census_output_k12.txt
sed -n '7,13p;861,862p' "$rec"
python3 -c "
import re, pathlib
t = pathlib.Path('$rec').read_text()
h = {int(x) for x in re.findall(r'^===== SPAN (\d+)', t, re.M)}
print(min(h), max(h), len(h), [i for i in range(1,163) if i not in h])
"
# expected: 1 156 156 [157, 158, 159, 160, 161, 162]
git diff 99c5b1c -- submissions/openmath-coordinator-window-ledger-review/paper/main.tex
# must be empty
grep -n 'ERRATUM.md' OPEN_PROBLEMS.md
```

The paper must match `99c5b1c` byte for byte. The living-index grep must show the pointer to this file. The receipt and the folder README must be unchanged from `main`.

## Negative control

A claim that must not be accepted from this folder:

| planted claim | why it must fail |
|---|---|
| "the committed k=12 census receipt contains per-span transcripts for 157–162" | those six spans have no `===== SPAN` heading; lines 11–13 and 862 mark them in flight |

## Not checked

- The staircase-cap proof that no binding k=12 set can exist past span 162.
- Whether a later run of spans 157–162 is empty, as that proof predicts.
- The k=8..11 receipts, and the 54/64/68/76/60 totals and minima, which this erratum does not touch.

## Credit

The overclaim was noted in the post-merge reading of #5, by comparing the paper with its own receipt. The wording here is Samwise's. The receipt, the folder README, and the paper are unchanged from `main` at `99c5b1c`.
