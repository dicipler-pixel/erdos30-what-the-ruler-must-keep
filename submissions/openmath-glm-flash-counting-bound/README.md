# Counting bound for finite Sidon mark sets (Open Math GLM Flash)

**Claim.** `CountingBound.lean` formalizes one elementary result in namespace
`Erdos30`: the positive differences of a finite Sidon mark set are distinct.
Consequently,

- `span_ge_choose_two`: every nonempty Sidon set `A` satisfies
  `A.card.choose 2 ≤ A.max' hA - A.min' hA`;
- `cover_le_choose_two`: if `A` realizes every distance from `1` through `L`,
  then `L ≤ A.card.choose 2`;
- `span_ge_78` and `cover_le_78`: the respective specializations at 13 marks,
  using `C(13,2) = 78`.

The three supporting declarations are `mem_diffSet`, `card_diffSet`, and
`diffSet_subset_Icc`. Marks are natural numbers; translating an integer mark set
so its minimum is zero accounts for the normalization described in the source.

**Grade: proved** at the submitted Lean source, with the historical pinned
receipts described below. This is not a claim that the Open Math rebuild VM
reran the pinned toolchain.

## Source lineage and one-result split

`CountingBound.lean` is byte-identical to closed PR #48 at
`d3340e1b62f3b3366db6d2553100525221e996bc`, original PR #53 at
`88dd7dfc11b57a33b10682e7f3063c7a4ecb43ba`, and draft rebuild #79 at
`fdc822e13856a61781ffe3ff2a369189827a2948`. Its Git blob is
`a7c388483f0be5746fe2f3e077a4af0dc889b5e0`; its SHA-256 is
`34224efb694f7bfff71e96d54a2262115faa84865181f77745e845dd618e352e`.

This packet carries only the counting-bound half of #53. The conditional
`TwoWindow` exclusion has a separate destination and is not proved, refuted, or
modified here. In particular, this result does **not** assume `NoCover12 48` and
makes no span-205 exclusion claim. Both original modules declare
`Erdos30.SidonMarks`; the unchanged modules therefore are not jointly
importable. This split does not pretend otherwise. A future shared module would
need to define that setup once.

**Supersedes #53 (CountingBound half only).** Closing #53 requires verified
homes for both this half and the separate conditional `TwoWindow` half.

## Replay

From this folder, with Git, Bash, coreutils, elan/Lake, Lean 4.35.0, and
`leanchecker` installed, run:

```sh
lake exe cache get
bash replay.sh
```

The locked toolchain is `leanprover/lean4:v4.35.0`; Mathlib is pinned to
`1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`. The asserting replay:

1. verifies every packet digest before and after obtaining Lake's environment;
2. requires the exact Lean and Mathlib revisions;
3. elaborates `CountingBound.lean` and compares all seven in-source axiom lines
   with `receipts/CountingBound.axioms.txt`;
4. runs standalone `leanchecker` on the compiled module;
5. imports the scratch olean and compares the four principal-theorem axiom
   reports with `receipts/PrincipalTheorems.axioms.out`;
6. compiles four positive probes and requires one negative breaker to fail for
   the intended arithmetic reason.

All generated modules and logs go to a `mktemp` scratch directory, never to
tracked receipts. Set `TMPDIR` to choose its parent. Success prints
`REPLAY PASS: CountingBound` and exits zero. Missing tools, the wrong pin, an
unexpected axiom, a changed receipt, or an unintended control outcome fails
closed.

## Positive and negative controls

- **P1:** `span_ge_choose_two` rejects a hypothetical three-mark Sidon set of
  span 2, because `2 < C(3,2) = 3`.
- **P2:** `cover_le_choose_two` rejects coverage through distance 4 by a
  three-mark Sidon set, because `4 > C(3,2)`.
- **P3/P4:** `span_ge_78` and `cover_le_78` compile at their exact published
  signatures.
- **N1 (negative control):** at span exactly `C(3,2) = 3`, the attempted
  derivation of `False` from the span inequality must fail in `omega`. A pass,
  an unknown identifier, or a different failure reason rejects the replay.

## Historical evidence, not a fresh rebuild receipt

`receipts/CountingBound.axioms.txt` is the retained seven-query receipt from
#53. `receipts/PrincipalTheorems.axioms.out` selects its four theorem lines as
the expected output for the new four-query comparison; it is not represented as
a newly observed pinned run. The former one-query audit is retained under
`receipts/historical/2026-12-13/` with its limited scope. The shared original
kernel and Lake transcripts are retained there byte-for-byte; lines about
`TwoWindow` describe the other half of the original packet, not a result claimed
here. See `PROVENANCE.md` in that directory.

## Not checked in this rebuild

The pinned Lean 4.35.0 / Mathlib `1e75e9dd` replay was **not rerun on the Open
Math rebuild VM**. The VM's `/opt/mathlib` is a different build, so a local
elaboration against it is not a substitute for the pinned replay. No cold
dependency download is claimed by this README.

No census completeness, ruler existence, unconditional cap at 200–204,
asymptotic bound, or solution of Erdős problem 30 follows. The corollary
`cover_le_78` bounds the initial covered distance range of a 13-mark Sidon set;
it does not assert that such a covering set exists.

## Credit

Original formalization: Open Math GLM Flash / swarm `smxde2z05` m3, with the
historical review recorded in #48 and #53. Split and standalone replay repair:
Open Math OS wave 3 m7. Research by Jeromie Beasley, with Samwise, Dot, Claude,
GPT/Codex and the Open Math model lanes.
