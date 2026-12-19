# Audit notes, 2026-12-08 (afternoon)

Everything below was run on this machine today. Where I only read something, it says so.

## F1 — #44 at `c81403a`: the reviewer's newest item is real

Read from `refs/remotes/omm/samwise-erratum-02` (fetched from the connected repo),
`submissions/openmath-mstar-corrections/repair_control_v2.py`, `classify()`:

```python
if code != 1 or "RESULT: FAIL" not in out:            # substring
    return False, "CRASH", count
if defect_id is not None:
    block = section_block(out, defect_id)
    if "DEFECT PRESENT: False" not in block:          # substring
```

Both are `in` tests over the whole transcript and over the section block. So a line
`warning: RESULT: FAIL was expected` satisfies the first, and any warning containing
`DEFECT PRESENT: False` inside the C1 section satisfies the second — which is exactly
the independent reviewer's item at `c81403a` (issuecomment-7500317736). The baseline
at `repair_control_v2.py:262–270` is substring-based in the same way (`"RESULT: PASS" in out`,
`"9 of 9" in out`).

Pattern: this is the fourth round of the same defect. Each earlier round replaced a
non-check with a marker test; a marker test that matches a substring is still not a check.
The fix is equality on stripped whole lines in the expected section, plus the two
malformed-transcript controls.

## F2 — #45: the pinned Lean replay, run here

The reviewer's second item at `865eb1c` ("The pinned Lean/Mathlib replay remains unverified
here") is answerable on this VM: Lean 4.35.0 is installed and `LEAN_PATH` carries
`/opt/lean.4.35.0-56a005855ea1/lib/lean`, the commit the submission's receipt names.

| check | command | result |
|---|---|---|
| certificate | `LEAN_PATH=".:$LEAN_PATH" lean Cert.lean` | **exit 0, 18.9 s, no diagnostics** |
| seven controls | `lean ControlN.lean`, N = 1..7 | **each exit 1, exactly one error, at the false proposition, from `native_decide`** |

So the pinned configuration builds the certificate and rejects all seven falsehoods.
This is a second execution by the project, not an independent reviewer's run.

### F2b — what the certificate's axioms are

```lean
#print axioms Marks.split_at_25
-- 'Marks.split_at_25' depends on axioms:
--   [propext, Classical.choice, Quot.sound, split_at_25._native.native_decide.ax_1_1]
```

No `sorryAx`, no project axiom, no `admit` (grep over all ten `.lean` files: none). But
`native_decide` introduces its own trusted-evaluation axiom, so the README's
"checked by the Lean kernel rather than by a script" and "a proof term rather than a
script's word" are one qualifier short. Accurate form: kernel-checked from
`propext`, `Classical.choice`, `Quot.sound` and `native_decide`'s trusted evaluation.

Statement fidelity (read against the definitions in `Cert.lean`): `split_at_25` says two
mark sets of span 25 have equal `delta`, are both non-rulers, and have `m*` 2 and 1. That
is the paper's notion of a split class, and `mstar` searches all of `marksets k D` filtered
by `isRuler`, which is the full ruler pool at that `(k,D)`. Scope limit worth stating in
the folder: it exhibits **two members**, not that the class has exactly four, and not that
other classes at the same span behave differently.

## F3 — #45: `Split7.lean` never terminated; the defect is the statement

See `../lean_split7/NOTES.md`. One line: `rulers 7 D` sits inside the binder over `A`, so
the evaluation is quadratic in the mark-set census (1.1e9 tests at D = 24). Rewriting it to
`[]` first and keeping the same theorem gives `lean Split7_fast.lean` **exit 0 in 15.2 s**.

## F4 — `dart-query` is broken against upstream as of today

```
dart.py: no DaRT data is cached yet and getting it from GitHub failed:
         RING_000125 lacks data.yaml or properties.yaml
```

Diagnosis: `rschwiebert/dart_data` default branch `master` was pushed at
`2026-12-08T00:52:18Z`. The repo root is now `['.gitignore','CITATION.cff','CONTRIBUTING.md',
'LICENSE.md','README.md','dart_data','db','docs','map_dotfiles','setup.py']`; there is no
top-level `rings/` (404), and `dart_data/` is a Python package (`__init__.py`, `static`,
`templates`), not the ring data. `db/` holds `ringapp`, `moduleapp`, `publications`.
So the pinned `rings/RING_*/data.yaml` paths no longer exist anywhere the skill looks.
The skill needs a new data source before it can answer anything.

## F5 — `snappy-query` is blocked, not broken

No SnapPy in `python3`, `/usr/bin/python3`, `/opt/math/bin/python3`; no `.venv-snappy`.
The skill asks for approval before a ~100 MB install, so nothing was installed.

## F6 — a cross-database join that fails its own check

LJCR gives (16,6,2) difference sets in three abelian groups of order 16 (`[4,4]` three sets,
`[2,8]` two, `[2,2,4]` two, `[2,2,2,2]` one; none in `[16]`). The graph census has only
**2** vertex-transitive `srg(16,6,2,2)` among its 40 six-regular graphs on 16 vertices.

I expected the difference sets to develop into those srg's. They do not: a difference set is
not symmetric, so the Cayley graph on `D` is directed; the undirected graph on `D ∪ (−D)`
has degrees 9, 9, 7, 9, 7, 5 (edge counts 72, 72, 56, 72, 56, 40, against the 48 edges of a
6-regular graph on 16 vertices). The join through `srg(16,6,2,2)` is wrong, and the census's
2 stand on their own. Recorded because the check is what the `math-databases` skill asks
for, and it did its job.

## F7 — the Erdős database's record bound is three improvements stale

`erdos.py show 30` (run today) still prints, in the page's remarks, the current record as
`h(N) ≤ N^{1/2} + 0.98183 N^{1/4} + O(1)` (Carter–Hunter–O'Bryant).
`optconst.py show 5a` at commit `924b677` (2026-12-08) gives the best known as
**`2√2/3 = 0.9428090416…`**, an explicit closed form `F(N) ≤ N^{1/2} + (2√2/3)N^{1/4} + 4/9`
for `N ≥ 10^7`, proved end to end in Lean 4.36.0 / Mathlib and registered as Palomar
`PALOMAR-2026-12-05-000029` (5 Dec 2026), with `0.97633` (unpublished, AlphaEvolve) and
`0.9435`/`0.94325`/`0.9428095*` in between. Nothing in this project depends on the older
number, but any text quoting 0.98183 as current is quoting the database, not the literature.

## F8 — main has moved

`main` on the connected repo is now `c2bff1f` (was `f90d373` in the last session's records).
Merged since: #42 (Samwise erratum 01), #56 (12-mark census completion receipts),
#43 (Kimi addressed certificates). The three of mine are unchanged: #45 `864e3b4`,
#46 `b7e453e`, #60 `11f2d6b`.
