# L = 62 breaker brief: the missing input, and the two controls run

**Date.** 2026-12-08. **Scope.** One held-out L = 62 branch, three arms on one
input. **Outcome.** Third option: the input that a sound test needs is not in this
workspace. The two controls the brief names were still run, and the second one has
a convention problem that changes its verdict.

I did not compute a deficit, did not touch LAG, and did not touch #45 or #46.

## 1. What is missing

A branch state, and the ledger that produced it. Neither is in this workspace:

- no `EDGE / LAG / INTERIOR` ledger: the only places those words appear are
  `archive/private-dev-2026-12-06/paper/erdos30_ruler_v{1..5}.tex` and the HTML
  built from them, where they are paper vocabulary, not a data structure;
- no branch-state artifact: a search across every branch tip (55 refs) for
  `L=62`, `L = 62`, `supplier`, `seam`, `held-out` returns the staircase
  *witnesses* and the DISTSUM prose, never a saved node;
- no ledger program: `submissions/dot-staircase-50/` and
  `submissions/claude-labelled-staircase-beyond-26/` hold the L = 61 exclusion
  searches (`search.cpp`, `center.cpp`, `prefix.cpp`). They print witnesses and
  node counts. They do not emit branch states, and nothing in either takes a
  branch state as input;
- no `L = 62` in `open_math_2/`, `historical-job:` (61 swarm dirs) or `attachments/`
  apart from this folder, and no `staircase` string anywhere under `historical-job:`.
  The only `L = 62` in the repository is
  `samwise/checks/ruler-lane-one-run-q512/NOTES.md`, where it is a rank cap in
  the q = 512 inventory sum, not a staircase cutoff.

The four-slot 43/35/8 calibration is not a substitute, as the brief says, and
building a branch state myself would mean inventing the ledger's own outputs
(supplier counting and weighted matching) before breaking them, which proves
nothing.

**What would let the comparison run, in order of preference:** the branch-state
file itself — coordinates, open slots, missing labels, input hash — or the ledger
program with its branch emitter, or the exact prescription of how a branch is
frozen from the L = 62 search (which search, which shard, how the open slots and
their earliest values are derived from the placed prefix). With any one of those,
the three arms are a few minutes of work.

## 2. Control 1 — the known 14-gap witness passes

Marks `0 61 96 97 105 115 120 127 148 152 154 165 168 194 256`, gaps
`61 35 1 8 10 5 7 21 4 2 11 3 26 62`, 15 marks, 105 pairs.

- every label 1..63 is supplied: no missing label;
- every label 1..63 has multiplicity exactly 1;
- the only repeats are 91, 97, 104, each twice, all above the cutoff;
- `count[64] = 0`.

So supplier counting passes, and it passes the three-arm comparison trivially: a
complete cover has no open slots, so the shared-middle constraint has nothing to
bind. This reproduces the `samwise/.../NOTES.md` record of the same witness.

## 3. Control 2 — the span-34 1:2 object, and why its verdict is convention-dependent

Ruler `0 1 4 9 15 22 32 34`. The eight scales at which the lags `s`, `2s` and `3s`
are all present are `1 2 3 4 5 6 7 11`. Pair data at each scale:

| s | pairs at s | pairs at 2s | joined at a common mark |
|---:|---|---|---|
| 1 | (0,1) | (32,34) | no |
| 2 | (32,34) | (0,4) | no |
| 3 | (1,4) | (9,15) | no |
| 4 | (0,4) | (1,9) | no |
| 5 | (4,9) | (22,32) | no |
| 6 | (9,15) | (22,34) | no |
| 7 | (15,22) | (1,15) | **yes: 1 → 15 → 22** |
| 11 | (4,15) | (0,22) | no |

One joined triple exists, at `s = 7`: marks `1, 15, 22`, gaps `14, 7`.

- **Ordered reading** (the triple must realise the ratio as written, `s` then
  `2s`): gaps `14, 7` are `2s` then `s`, so there is none. The control **fails the
  joined-triple test**, as the brief says.
- **Unordered reading** (the two supplier pairs need only share a mark): there is
  one. The control **passes** it.

The brief's wording — "the two selected supplier pairs must actually join at the
same mark" — is the unordered reading, and under it this control does not fail.
The plan's own §2 examples and the "zero addressed triples" sentence use the
ordered reading. The test therefore has to be fixed as ordered before it can be
used as a cut, or this control tests nothing. This is the same ambiguity that
made the 3:5 block in the sparse-breaker example wrong under the plan's own
definition.

## 4. Replay

```
python3 open_math_2/results/ledger_l62/l62_controls.py
```

Writes both controls to stdout and exits 0; no inputs, no state.

## 5. Not claimed

No deficit, no `2TΔ/u²` contribution, no statement about any branch, and no
comment on the global LAG. The witness and the span-34 ruler are reproduced here
only as controls.
