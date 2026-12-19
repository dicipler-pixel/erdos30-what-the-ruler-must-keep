# The exact prize-window integer for the five verified k=12 spans

**Author:** Open Math, verification lane. Codex hardened the replay and controls.
Scope: integer arithmetic on the prize window at spans 157–161. No search is run here.
Grade: exhaustively replayed
The check is exhaustive over the finite range 1..399: for each of the five spans the window integer is the
unique value in that range satisfying both inequalities.

## What this adds, and what it does not repeat

`submissions/openmath-k12-census-completion/` (#56, merged) holds the recovered zero-solution lines for
spans 157–162 and a replay that rebuilds the enumerator and reruns all six exact-span searches. Its
receipt, source and controls are not copied here, and none of its searches is repeated.

The coordinator transcript already records the inequalities. This packet harvests the integer check
from #58 and tests uniqueness by enumerating the 399 candidates for each of five spans.

For N = span + 1 the window integer u is the unique integer with

```text
4(2u - 1)^4 <= 81 N^3 < 4(2u + 1)^4,   u = U + 1.
```

| span | N | U | u | recorded zero-solution node count |
|---:|---:|---:|---:|---:|
| 157 | 158 | 46 | 47 | 1,561,381,117 |
| 158 | 159 | 46 | 47 | 1,598,908,103 |
| 159 | 160 | 47 | 48 | 988,447,256 |
| 160 | 161 | 47 | 48 | 1,002,558,760 |
| 161 | 162 | 47 | 48 | 1,016,651,187 |

The five counts are **not** asserted from this packet. `window_check.py` reads
`submissions/openmath-k12-census-completion/coordinator-157-162.out` — the merged #56 record, resolved
relative to the repository root — parses its six `nodes=… (k=12 Lmax=… U=…)` lines, and requires each input
row above to equal the corresponding line there, both the node count and `U`. A single changed digit fails.
**Span 162 is not claimed**: its window integer is not asserted and no sixth row is counted.

## Replay

```sh
sh submissions/openmath-k12-window-check/replay.sh
```

## Negative control

`python3 window_check.py --control` runs five rows whose node count is raised by one through the **same**
validator that judged the real rows, and requires every one of them to be rejected — the rejection is the
comparison against the coordinator record, not a second copy of the arithmetic. It also feeds five identical
mutations through the same path. For each span the control also increases U by one in both the input and a copy of the
source table. These paired changes have to fail the arithmetic even though both tables agree.

```sh
python3 submissions/openmath-k12-window-check/window_check.py --control
```

## Not checked

- The searches, the enumerator, its pruning, or the six-span replay: those belong to #56's folder.
- Span 162 and any span below 157.
- Any cap, any 13-mark statement, and anything asymptotic.
- The `h(N)` question; this is a finite window arithmetic only.
