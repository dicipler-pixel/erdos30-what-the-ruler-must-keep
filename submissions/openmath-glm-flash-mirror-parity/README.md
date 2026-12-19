# Mirror parity (Open Math GLM Flash)

**Claim.** No Sidon set with `3 ≤ #S` equals its own span mirror `x ↦ s − x`
(`not_isSidon_of_self_mirror`); consequently the mirror is a fixed-point-free
involution on the k-mark Sidon sets of span s (`card_mirror`,
`mirror_mirror`), so **complete per-span Sidon and binding counts are even**
(`even_card_sidonFamily`, `even_card_sidonCoveredFamily`). Includes
`posDiff_mirror` — the mirror preserves the positive difference set exactly,
the formal content of the end-pair correction in DISTSUM UPDATE 5 (both ends
of one Sidon set cannot carry mirror-image blocks).

Grade: proved

**Scope.** Finite Sidon sets of integers (Golomb-ruler form: distinct
positive differences). The k ≥ 3 bound is sharp: k = 2 has the self-mirror
set {0, s}. The numeric control is committed, not cited from memory:
`receipts/MirrorParity_check.py` enumerates every normalized mirror-symmetric
set of 2..8 marks with span at most 40 (13,740 candidates) and prints
`Sidon hits k=2..8 [40, 0, 0, 0, 0, 0, 0]`; its output is
`receipts/MirrorParity_check.out`, reproduced 2026-12-13 with exit status 0.
That is 40 self-mirror sets at k = 2 and none at k = 3..8. It is a finite
numeric check, separate from the Lean replay.

## Replay

Use a clean checkout with Bash, Git, GNU coreutils, Python 3.9+ and Lean 4.35.0
including Lake and leanchecker. From this folder run

```sh
lake exe cache get
./replay.sh
```

Mathlib is pinned to `1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`.
The wrapper verifies checksums, builds a temporary module, runs leanchecker,
and checks 17 axiom reports against `receipts/MirrorParity.axioms.txt`.
It also compares the exact output of `python3 receipts/MirrorParity_check.py`
with `receipts/MirrorParity_check.out`. A successful run finishes with
`REPLAY PASS` and exits zero. Generated logs stay in scratch.
`receipts/MirrorParity.axioms.txt` is the sole canonical axiom transcript;
the two former byte-identical log paths and their digest are recorded in
`receipts/PROVENANCE-2026-12-13.md`, not presented as separate builds.

## Negative control

The typechecker must reject using the proof that {0, 1, 2} is not Sidon
as a proof that it is Sidon. At k = 2 the conclusion changes, as the
40 reflected endpoint pairs demonstrate.

## Not checked

The [recorded kernel run](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/50#issuecomment-7671029855) in `receipts/kernel.txt` used Lean's in-memory
kernel replay on this unchanged source and trusted Mathlib imports. Its
counts include generated declarations. The full revised shell wrapper
and standalone leanchecker run still need independent reproduction.
The numeric check covers only its stated range.

**Credit.** Formalization: swarm `smxde2z05` m1 (deepseek-v4.1-flash). The
underlying lemma: swarm `smxdcna2d` d7/d3 (mirror-parity, even counts),
refereed by the Open Math coordinator lane. No solution or prize claim is
made.
