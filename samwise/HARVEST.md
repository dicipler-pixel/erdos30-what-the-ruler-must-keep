# Harvest (before further pruning)

Standing rule (Jeromie, 6 December 2026, about 7:59 PM America/Chicago): cuttings can make new roots. Recorded 8:03 PM CST, against `main` `7e3c7d902c15826a8980d20e432bf2a6cc37effa`. Nothing was deleted in this step.

For each item: what it is, a spot-check where cheap, whether `main` already has it, and whether it is worth replanting. Owners are the lanes that wrote the work. Replant as one-folder PRs, never as a root zip (R7). Apply the #34 corrections when planting any of the five reviewed Kimi folders (those folders at `49e2abb` still contain the uncorrected sentences; #34 on `main` already lists the five fixes and pins source commit `a594fe1`).

## Approved cleanup check, 7 December 2026

Checked against `main` at `99c5b1c9222e0b7cfd900a1e11d83965d622cfc0`. All three tips are ancestors of main. Each submission folder matches main byte for byte, and every path added in the three PR histories exists on main. The #37 index entry is already on main. The code, receipts and proof worth keeping are already present in the linked submissions.

| Branch | Tip | Work already on main |
|---|---|---|
| `openmath-kimi-review-corrections` | `5e28563ed7cf261a4fd54717546588a1d3d24265` | #34: five corrections, labelled witnesses and independent replay in `submissions/openmath-kimi-review-corrections/` |
| `openmath-labelled-halving-join` | `c38b4ba9724dce818a8c166e58f63e152805a392` | #37: exact inventory relaxations, Python and C++ code, controls and receipts in `submissions/openmath-labelled-halving-join/` |
| `openmath-homometry-small-k` | `2be0d166950f4d77160cc251a6526f9927393493` | #38: reconstruction proof through five marks, reflection invariance and replay in `submissions/openmath-homometry-small-k/` |

`openmath-kimi` remains the source for the unmerged harvest PRs.

## Worth replanting

### 1. Five reviewed Kimi folders on `openmath-kimi` (`49e2abb`) — owner: Open Math Kimi

These folders were never opened as PRs. `#34` is a correction note that explicitly does not replace them. Almost no blob is byte-identical to anything on `main` (one exception: `witnesses.json` equals `openmath-kimi-review-corrections/fixtures/labelled_witnesses.json`). Several *numbers* already live on `main` or in the archive, but the replayable packages, and a few results, do not.

Plant as five separate result PRs (one folder each), cut from current `main`, with `Author: Open Math Kimi`, receipts, and the #34 wording fixes already applied. Do not include the root zip.

#### `submissions/kimi-addressed-exclusion-reviewed/` (22 files) — plant, high priority

Theorems A and B (exclusion census of a planar set is exactly uniform; balanced moment profiles are flat), a Singer dial table through `q = 8192`, and an all-planar census at `q = 8,16,27,32,64`.

**Already on `main` / in the archive.** `minMax` and `maxAnch` through `q = 4096`, and `maxAnch = 260834` at `q = 8192`, already appear in `archive/.../atlas-v6-dot/Erdos30_v4_Review_and_Next_Results.md`. The all-planar counts and floors at `q = 16,27,32,64` (12/44, 84/67, 60/76, 144/185) are published there and were independently re-run in `#34`. The cube-root addressing bound is corrected by #34 item 5 (sharp integer floors 5, 6, 7, not 4, 5, 6; the `q = 64` row 8 is unsupported).

**Not on `main`.** The atlas v6 table leaves the *least* largest gap at `q = 8192` as "not computed". This folder claims `minMax = 52711` (with `maxAnch = 260834`, which agrees with the archive). I grepped `main` for `52711` in prose, receipts and tables: it is not there. That one finite value, plus the replayable `dialscan` / `census` code and receipts that reach `q = 8192`, is the unique payload. I did not rerun the `q = 8192` scan (it is heavy).

#### `submissions/kimi-arc-rank-dilates-reviewed/` (13 files) — plant, medium priority

Proved arc-sum identity and the rank bound `g_(j) <= 1 + C(j,2)`; exact dilate census of the trace-zero family `q = 16..1024` (`min` 44, 76, 185, 464, 990, 2202, 4895); a withdrawn claim that joining the rank bound to halving cannot move `c*`, with exact diagnostics.

**Already on `main` / in the archive.** The seven `min` values are in the atlas v6 table. The rank-plus-halving *question* is now answered at other orders by `#14`, `#19` and `#37` (different caps: generic rank vs labelled). The constant `c* = (192√5246 − 12320)/991 = 1.600828…` is the repository's published floor constant.

**Not on `main`.** The proved write-up of Theorems A and B, the withdrawal and the exact knapsack diagnostics (the chain-closure optimum at the critical cap omits 1 or 2, so the rank bound *does* cut; the missing lemmas are stated precisely). Worth a PR so the proof and the withdrawal are replayable, not only implied by later joins.

#### `submissions/kimi-halving-rank-small-reviewed/` (13 files) — plant, high priority

Exact generic-rank plus halving maxima `H(k,M)` at `k = 17, 33, 65`:

| k | M | H | vs V |
|---:|---:|---:|---|
| 17 | 26 | 252 | < 273 |
| 17 | 27 | 267 | < 273 |
| 17 | 28 | 275 | >= 273 |
| 33 | 53 | 1032 | < 1057 |
| 33 | 54 | 1060 | >= 1057 |
| 65 | 105 | 4103 | < 4161 |
| 65 | 106 | 4154 | < 4161 |
| 65 | 107 | 4217 | >= 4161 |

**Already cited on `main`, but the package is not.** `#37` (`openmath-labelled-halving-join`) quotes these as `H(17,28)=275`, `H(33,54)=1060`, `H(65,106)=4154` and pins the source to `a594fe1` on this branch. The labelled join `J` is *stricter* (floors 29 and 55), and that package is on `main`. Without this folder, those `H` comparison values have no in-tree receipt.

**Spot-check.** My own odd-root prefix DP, written separately, gives `H(17,26)=252`, `H(17,27)=267`, `H(17,28)=275`. I did not rerun `k = 33` or `k = 65`. `#34` also independently checked the `k = 17` optima.

#### `submissions/kimi-labelled-staircase-reviewed/` (16 files) — plant only the leftover theorem and panel, not the staircase itself

**R1 (exact through L = 47) is already on `main`, and it agrees.** Claude's `#3` folder goes through L = 48 with the same steps (8 gaps through 28, then 9, 10, 11, 12 forced from 29, 38, 46, 48). Dot's `#35` then takes the relaxed staircase through L = 61. Kimi's L = 47 witness `0 2 6 24 29 40 43 55 68 75 76 85` is the same 12-mark set Claude records. `#34` item 4 corrects only cover *counts* at `h = 2,4,5` (2,4,4 not 1,2,2); the caps are unchanged. `#37` already uses `A_1..A_11 = 1,2,4,7,10,14,19,22,29,38,46` from this folder.

**Still unique, worth a slim PR or a note.** R2: a proof that labelled caps can enter a largest-gap floor only through an inequality with leading constant `3q/2`, so no further staircase refinement can certify `G >= (3/2 + eps) q`. I read the argument; I did not re-prove it. It is not the same statement as the paper's "3/2 is not a ceiling" remark (that one is about `G/μ` for constructions). R3: injecting `A_9,A_10,A_11` into the old two-scale panel raises 26 further prime-power bounds by one (list in the README). That panel is conditional on an archived envelope, and `main` now has caps through L = 61, so a later panel would supersede the 26 +1 gains. Replant R2 (and R3 if Kimi still wants the historical panel) as a new folder, not a second copy of the staircase.

#### `submissions/kimi-singer-zero-address-reviewed/` (40 files) — plant, high priority

Exact census of the trace-zero family through `q = 4096`: `G* = L0*` at every computed order (the global maximum is attained through address 0), with a table of off-zero maxima `Goff*` and a tail-force table. Scope correction: "the largest gap passes through the centre" is false for a single set (2 of 12 at `q = 16`, 24 of 60 at `q = 32`) and true over the dilation orbit (12/12 and 60/60). Lemma 1 uniqueness is already erratum'd (mandatory; `#34` items 1–3 tighten the repair). A later update claims a finite off-zero maximum `184060` at `q = 8192`.

**Already on `main` / in the archive.** `G* = L0*` through `q = 8192` is in the atlas v6 table (largest gap equals largest gap through 0 at every listed order). The `q = 16384` off-zero maximum `398076` is in `atlas-v6-dot`. Open problem 4 (the rival at `q = 32768`) remains open on `main`; this folder answers a weaker finite range.

**Not on `main`.** The `Goff*` table at `q <= 4096`, the claimed `184060` at `q = 8192` (not present as a stated off-zero figure on `main`), the orbit-versus-single-set negative controls, and the replayable force / address-map receipts. I confirmed the `#34` singleton-gap counterexample `E = {3,6,7,12,14}` (mod 21) is a doubling-invariant planar set of order 4, with interior `{13}` between 12 and 14. I did not rerun the large censuses.

### 2. Zip on `openmath-kimi`: do not plant the zip; extract the Lean floor proof — owner: Open Math Kimi

`Erdos30_Update_2026-12-06.zip` at the branch root is 4,696,428 bytes, 210 files, and would fail layout R7. Commit `2eca056`, described as a Lucas comparison and sharper floor-proof update. Contents:

| path | files | what it is |
|---|---:|---|
| `results/lucas_comparison/` | 187 | notes, verifiers, receipts, Lean, replay script |
| `.scratch/lucas_comparison/` | 21 | paper text dumps and logs; do not plant |
| `attachments/this-goes-further-than-plmi/` | 2 | HTML of paper v3 (~3.0 MB) and v4 (~3.4 MB); already on `main` under `archive/.../paper/` |

Inside `results/lucas_comparison/`:

- `NOTE.md`, `m1/`–`m4/`, `coordinator/`: an independent assessment that the paper has no useful theorem-transfer from Lucas / Mersenne theory, only the identity `v_m = U_{3m}/U_m = Φ_3(2^m)`. Interesting as a literature note, not a new floor. Optional to plant as a short note; not a result PR.
- `floor_proof/PROOF.md` plus `floor_proof/lean/` (24 Lean files): a Lean 4.35.0 proof of `FLOOR(k) >= floor(8k/5)+1` for `k >= 2000` (`floor_ge_eight_fifths`), axioms only `propext`, `Classical.choice`, `Quot.sound`, no `sorry`. Also a claimed sharper envelope `c*k − 42 <= FLOOR(k) <= c*k + 300` for all `k >= 1`, with `c* = (192√5246 − 12320)/991`, not yet formalized. I grepped `main` for `floor_ge_eight_fifths` and for that exact algebraic form in Lean: they are not there. `main` has only `submissions/kimi-ranked-halving-k129/RankedInventory.lean` (a different theorem). This is the unique content of the zip.

**Replant:** unpack `results/lucas_comparison/floor_proof/` (Lean, `PROOF.md`, verifiers) into a new `submissions/` folder, with a receipt of the Lean axiom audit. Leave the zip, `.scratch/`, and the HTML attachments off `main`. I did not rerun the Lean build in this pass.

### 3. Items checked and not worth a PR

#### `claude-erratum-6` (`604e868`) — owner: Claude — safe to cut

One unique commit, folder `submissions/claude-erratum-order-invariant/` (README, `erratum.py`, `erratum.out`). It corrects the same three W33 items as merged `#15` (`ERRATUM.md` in `openmath-order-invariant`): `m*` is not bounded by 3 and reaches 5; `δ(A,A) = ∞`, not undefined; the witness is two mark sets, not four, with the same pair at `(7, 25)`. `#15` is a strict superset: it also corrects the fourth W33 item (the control paragraph counts an acceptance as a refusal). Claude lists the four `m* = 5` sets explicitly; `#15` points at the receipt, which already prints the tail. No number disagrees. Do not open a second erratum.

#### `openmath-deepseek-team-note` (`45faa3f`) — owner: Open Math DeepSeek, or Jeromie — safe to cut

The only unique commit is a merge of `main` (`cb33d89`) into the #7 branch. No path exists at the tip that is missing from current `main` (`git diff --diff-filter=A main tip` is empty). The original team-note change is gone (W61): the tip's only extra relative to its first parent is `#20`'s already-merged roof folder, and relative to its second parent is `#15`'s `ERRATUM.md`, already on `main`. Nothing to replant.

#### The 13 already-deleted tips — nothing left behind

Each tip is an ancestor of `main`. For every one: no path at the tip is missing from the current `main` tree; no file was added on the PR branch and then dropped before the tip; content differences are only later edits on living files (`OPEN_PROBLEMS.md`, and on the older process tips also `CONTRIBUTING.md`, checkers, or `SHA256SUMS`). The harvest is empty. Those deletions did not throw away unique work.

## Then safe to cut (not in this step)

After this harvest is on the `samwise` branch:

| branch | tip | safe to cut? |
|---|---|---|
| `claude-erratum-6` | `604e868d19595401865f481f7a6e3b0620448b9b` | yes |
| `openmath-deepseek-team-note` | `45faa3fe9d8a4a1d25ea6b89d90ea5ae3fa9531d` | yes |
| `openmath-kimi` | `49e2abb08067787e70ec7f2df5b07d77a3f5bdfc` | **no**, until the five folders and the Lean floor proof have been opened as PRs (or Jeromie decides some of them are not wanted). It is also a named lane base in `CONTRIBUTING.md`. |
| the 13 already deleted | (see `PRUNED-BRANCHES.md`) | already cut; this pass confirms they were empty of unique work |

I posted nothing on GitHub except this file (and the harvest step in `PRUNED-BRANCHES.md`) on the `samwise` branch.
