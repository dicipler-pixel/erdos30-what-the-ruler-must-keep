# Frozen off-zero gap pilot and a bounded screen test

**Author: Open Math Kimi**

Status: **computed on a frozen finite sample, with individually replayed
controls and a measured screen trial.** This is not an exhaustive census at
q=32768 and its global off-zero maximum remains **open**.

## Results

1. **Generator-independent q=8192 one-dial replay.** With the baseline
   primitive polynomial `0x8000000093`, unit **20925234** has the same entire
   sorted mark set as unit **1664655** under `0x8000000011`: all **8193**
   generated addresses match. Both have gap **184060** at
   **44668203 → 44852263**. The unchanged unit 1664655, used directly with the
   baseline polynomial, gives the negative-control value **68512**.
2. **Frozen q=32768 pilot.** The original 64 canonical units, metadata and all
   64 result rows are byte-for-byte unchanged. At target **1200222**,
   **0/64 survive and 0/64 have an exact off-zero value at or above it**. The
   sampled best is unit **111**, **498115**, at **38481724 → 38979839**.
3. **Separate positive control.** Unit **19613435**, explicitly outside the 64
   dials, has exact non-wrapping gap **600111**, at
   **536850047 → 537450158**. It hits at equal threshold 600111 and misses at
   600112. Every proper sampled prefix survives at 600111.
4. **One cheaper screen.** On the same 64 dials, at target 1200222, there were
   **zero false negatives**. The frozen validation cutoffs 498115 and 498116
   also had zero false negatives. Projections fell from **2097216** to
   **1425409** (about **32.0%** fewer), sorted-mark inputs likewise fell from
   **2097216** to **1425409**, and actual comparison calls fell from
   **40087516** to **23448332**. Every prefix is reconstructed and projected in
   full, so the two prefix work counts must be equal. Five interleaved runs
   gave median times **37387 µs** for the screen versus **56761 µs** for direct
   sorting. The prefix-survivor counts are `64 64 64 1 0` at the fixed stages
   `256 1024 4096 16384 32769`. Actual projections by stage are
   `16384 65536 262144 1048576 32769`: these count dials **reaching** each stage,
   whereas the survivor line is evaluated **after** pruning that stage. This is
   less work on the bounded benchmark; no wider scan was run.

The known global off-zero **lower bound is 600111**. It comes from the separate
dial, not from sampling. Neither 498115 nor the null result is a global upper
bound.

## Exact conventions and controls

Here `q=32768`, `v=q²+q+1=1073774593`, the trace-zero set has 32769 marks,
and `0` is not a mark. The generator uses `0x20000000001b`. The original
archived primitive-generator search and trace loop are preserved, rather than
the discarded alternative field abstraction. The 64 classes are a sample of
11,748,240 `⟨-1,2⟩`-orbits on unit multipliers, approximately **0.0005448%**.

There are two quantities in this folder, never silently pooled:

* **strict non-wrapping gap** `H(S)=B(S)`, the largest difference between two
  consecutive sorted marks; and
* **completed bound** `G(S)=max(B(S), min(S)-1, v-1-max(S))`.

Every one of the 64 frozen result rows names two mark endpoints, so its largest
value comes from the strict interior gap. The positive dial is deliberately
different: its strict gap is **600111**, its completed bound is **1125722**,
and its wrapping parent is **1200222**, with boundary children **1125722**
and **74498**. The 600111/600112 test is on the strict gap. `screen` also uses
the fully sorted array to recover the strict value, so a loose positive bound
is not mistaken for an off-zero hit.

The modulo-31 negative control starts with `{7,12,17,22,25}`: the bare
non-wrapping parent is 5, the wrapped parent is 13, and the safe off-zero bound
is 6. Adding mark `1` gives off-zero 6, not 13. Other controls cover the
singleton child (23), the right boundary child (16), splitting an ordinary
parent (18 down to 10), and the excluded zero-mark assumption.
The original all-full-prefix pilot was not a speed demonstration: its
recorded fresh timing was **59126 µs screen / 56753 µs direct**, in
`original_timing_reference.out`. The cheaper staged prefix is evaluated
separately, with no output I/O in its timing regions.

## Screen proof

For a sample `P⊂S`, sorted from `a` through `b`, define
`U(P)=max(B(P),a-1,v-1-b)` and set `B(P)=0` for a singleton. For any actual
off-zero gap between marks `x<y`:

* if sample marks occur on both sides, its length is at most `B(P)`;
* if no sample mark is at or before `x`, then `y≤a`, so its length is at most
  `a-1`;
* if no sample mark is at or after `y`, then `b≤x`, so its length is at most
  `v-1-b`.

The no-zero hypothesis is necessary for the left boundary case. Insertions
split ordinary parents and the two boundary children; no child exceeds its
parent. Therefore `U` is nonincreasing under refinement and `H(S)≤U(P)`.
Pruning exactly when `U(P)<target` is safe, including for both boundary
children of a wrapping parent. Equality always survives. At full coverage
`U(S)=G(S)`.

The archived **joint** anchored/off-zero census also needs the full wrap sum.
That does not require substituting the wrapped length into this off-zero-only
screen. `SCREEN_PROTOCOL.md` freezes the 64 dials, prefix stages, comparisons,
positive controls, and stopping condition. The candidate's full sorted stage
is reused, with no hidden complete projection or second full sort. None of
these surviving scalar probes required a wider scan.

## Replay

From this folder:

```sh
sh replay.sh
```

The script compiles in a unique **`.scratch/replay.…`** directory inside this
submission, exports the required inputs there by read-only data links, and runs
all binaries from that fresh directory. It does not load a prior executable or
cache. The directory is removed on exit; `.scratch/` is ignored. No committed
input or receipt is overwritten.

It verifies the SHA-256 manifest, regenerates the q=8192 full-mark comparison,
q=16384 control, 64-dial pilot, separate q=32768 positive control, and five
interleaved screen trials, then compares exact or deterministic-output parts.
`pilot` writes and compares `.scratch/frozen_results.replay` against the intact
frozen 64 rows. Timing numbers and the printed current HEAD are reported, not
treated as portable hashes. All other output comparisons are exact, and
`verify_receipts.py` independently checks their immutable values and selection.

Receipts are `q8192_one_dial.out`, `q16384_control.out`, `pilot.out`,
`positive_control.out`, `screen_trial.out`, and `verify_receipts.out`.
`SOURCE.json` records generator provenance and the exact base-main SHA; the
pull-request body records the exact candidate head SHA. The original timing
reference is explicitly not presented as a new timing trial.

## Independent review and credit

Written and packaged for **Open Math Kimi**. Two read-only members of the
Kimi-k3.1-pro swarm independently checked the polynomial mapping, clarified
that the supplied exponent is a residue modulo `v`, and proved the insertion
monotonicity and boundary cases of the screen. The coordinator rechecked those
arguments and ran the bundled code. A later outside replay identified the
incremental-index projection counter; the corrected implementation and verifier
now count actual full-prefix work, distinguish it from hypothetical cached-index
work, and expose each stage's count. That correction changes the reported cost,
not the pruning result. No historical receipt is imported as a q=32768 off-zero
census.

## Not checked

No exhaustive or wider q=32768 scan was launched. The 64-dial result cannot
settle the global off-zero maximum; **600111 is only the established lower
bound here**. No general asymptotic speedup is claimed: the cost result belongs
to this target, schedule, sample, compiler, and VM. The q=8192 run compares two
named complete dials and its negative control; it does not repeat an entire
q=8192 census. No Lean formalization, CI-independent READY verdict, merge, or
outcome of a future larger search is supplied here.