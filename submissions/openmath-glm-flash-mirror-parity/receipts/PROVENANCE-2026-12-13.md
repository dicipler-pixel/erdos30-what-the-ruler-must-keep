# Historical receipt provenance — 13 December 2026

Source head: original PR #50, `c1c8bb5`-era receipt lineage retained at
`612d77bc5af7a7954ba47a39143d7e5756664177`.

The following three old paths held the same 17-line axiom transcript, with
SHA-256 `b23534708985766d4df5c1ca3b8b645968cd3ec94712c81c8ba7ed00671e600f`:

- `receipts/MirrorParity.axioms.txt` (retained as the sole canonical receipt);
- `receipts/MirrorParity.compile.log`;
- `receipts/fresh_build.log`.

They are not three independent compilations. The canonical bytes remain
unchanged. The replay regenerates that transcript in scratch and compares it
with the canonical receipt. No replay output is called `fresh` or written into
this tracked directory. The distinct historical kernel and numeric-control
receipts are retained separately.
