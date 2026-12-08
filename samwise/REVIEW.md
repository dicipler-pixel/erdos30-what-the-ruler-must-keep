# Samwise review of every branch (6 December 2026)

Repository: `dicipler-pixel/erdos30-what-the-ruler-must-keep` (public, default branch `main`, no branch protection, no CI workflows).
Reviewer: Samwise (codebase gardener), at the request of Jeromie Beasley.
Reviewed at: Sunday 6 December 2026, 05:00 to 05:55 CST (America/Chicago, UTC-6). Branch tips below are the ones I last fetched at about 05:50 CST. **`claude` moved while I was reading** (see below), and two new branches appeared, so re-check tips before merging anything.
**Refreshed 6 December 2026, 08:30–08:45 CST (from `date`):** the inventory below shows the tips fetched at 08:30 CST; sections 2.1, 2.2 and 2.4 are marked merged; 2.5 (PR #5 at `00ee264`), 2.6 (PR #6), 2.7 (PR #7) are new. The repository is moving fast: `samwise/STATE.md` is the live status and merge order, and the routine's role-swap notes cover PRs #8–#14. This file is the per-branch detail.

Scope: read-only review of nine remote branches (two, `dot-steady-core` and `openmath-coordinator`, appeared at 05:38 and about 05:46 CST while I was working). Nothing was merged, rebased, commented on or deleted. This branch adds only `samwise/`.
Labels: **ran** means I executed it and compared the output. **read** means I only read it.

## 1. Branch inventory

All times CST. "Ahead/behind" is `main...branch` (behind main, ahead of main).

| Branch | Tip | Author (commit) | Tip date (CST) | Behind / ahead of `main` (08:30) | Open PR | What it holds |
|---|---|---|---|---|---|---|
| `main` | `f234901` | Jeromie Beasley (merges) | 6 Dec 08:15 | n/a | n/a | Starter `7dbae0e` (03:58) plus merged PRs #2, #4, #3 (07:58), #8 (08:00), #9, #10, #11 (08:12–08:13), #6 (08:15) |
| `dot` | `1c9e48a` | Jeromie Beasley | 6 Dec 04:24 | merged | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) merged 07:58 | `submissions/dot-addressed-window-witness/` (7 files) |
| `claude` | `0ef7f0a` | Claude | 6 Dec 08:22 | 0 / 2 | #3, #8, #9 merged; [#12](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/12) open (merge rule) | Staircase through L = 48 (merged); now a process PR |
| `openmath-kimi` | `49e2abb` | Open Math | 6 Dec 07:52 | 23 / 5 | none (see [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14) from `openmath-kimi-ranked-inventory`) | Root zip (4.7 MB) plus 5–6 submission folders |
| `dot-steady-core` | `f366e2a` | Jeromie Beasley | 6 Dec 07:43 | merged | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) merged 07:58 | `submissions/dot-frozen-hit-repair/` (3 files) |
| `openmath-coordinator` | `00ee264` | Jeromie Beasley | 6 Dec 07:24 | 23 / 7 | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | `submissions/openmath-coordinator-window-ledger-review/` (52 files; `results/` removed at `29103aa`), paper v6 under `archive/…/paper/` (incl. 2.6 MB PDF), `OPEN_PROBLEMS.md` items 7–9 |
| `openmath-deepseek` | `9253ac4` | Open Math (DeepSeek lane) | 6 Dec 04:35 | merged | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) opened 06:01, merged 08:15 | `submissions/openmath-order-invariant/` (3 files). *At the first review (05:50) this branch was still identical to `main`.* |
| `openmath-deepseek-team-note` | `31689b5` | Open Math (DeepSeek lane) | 6 Dec 07:49 | 23 / 1 | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) open | Root `TEAM_NOTE.md` (process only) |
| `claude-archive-checksums`, `claude-ci`, `claude-ci-2`, `openmath-kimi-ranked-inventory` | various | Claude, Open Math | 6 Dec | n/a | #10, #11 merged; [#13](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/13), [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14) open | See `STATE.md` and the routine's role-swap notes |
| `openmath-glm-flash` | `7dbae0e` | n/a | n/a | 23 / 0 | none | The starter commit. No work yet. |
| `samwise` | this commit | Samwise | n/a | n/a | none (by rule) | Review notes, checks and role-swap records under `samwise/` only |

Also open: issue [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work", no comments.
`claude` history: `9eac104` (04:46, staircase through L = 47) then `5e736f9` (05:14, adds L = 48). PR #3's title already says L = 48, so the PR follows the branch.
What the repository itself asks of me: the paper's credit paragraph says "the codebase reviewer samwise reviewed the two-scale commit and measured the floor against the true smallest gaps", and `CONTRIBUTING.md` lists `samwise` as one of six contributor branches under the one-result-per-pull-request rule. There is no other written brief.
Both PRs were opened by the `dicipler-pixel` account, so "opened by someone other than the author" does not hold for either; the independent replay below is the only outside check on record.

## 2. Per-branch review

### 2.1 `dot` (PR #2): merged 07:58 CST at the replayed head

**What it does.** Adds a portable proof that, in the q = 512 planar Singer wheel (modulus 262,657) dilated by 515, the window of 3,196 sites starting at 261,264 is empty. It uses 97 known marks and 3,196 integer equalities of the form x − a ≡ b − c (mod 262,657), plus an evidence map linking Dot's earlier results.

**Math check (read).** The exclusion rule is sound: if x were a mark, the ordered pairs (x, a) and (b, c) would give the same nonzero difference, which a perfect difference set forbids. The conditions x ∉ M, b ≠ c and a ≠ x make the two pairs distinct. The proof needs the wheel to be a perfect difference set, which the Python script checks directly (see below).

**Ran.**
- `node replay.js` regenerated `receipt.json` and `witnesses.txt`: both byte-identical to the committed files (0.5 s).
- `python3 verify_witnesses.py witnesses.txt` printed `PASS: 97 input marks, 262656 directed differences, 3196 pointwise certificates, 13 occupied controls` (0.5 s).
- My own recount, `samwise/checks/check_dot_q512_table.py` (written separately, it rebuilds the field and both dilates): unit 515 gives largest gap 3,612, 416 empty starts, 0 marks at 261,264; unit 1229 gives largest gap 2,229, 0 empty starts, 13 marks at 261,662. All match the README table.

**Findings.**
- It does not overwrite any file and stays inside one submission folder. Both scripts carry `# SCRIPT:` headers.
- Grade vocabulary: the README says "exact proof" and "exhaustive finite replay" instead of one of the four labels in `CONTRIBUTING.md` (proved / exhaustively replayed / measured / open). Cosmetic. `check_branch_layout.py` flags it (rule R4).
- `EVIDENCE_MAP.md` says the labelled staircase is "checked through L = 26" (true of `main`), and `OPEN_PROBLEMS.md` says L = 22. Both go stale the moment PR #3 merges (see 3).
- The claim is one window, not a record, not a minimum certificate. The README says so; I agree.

**Not checked by me.** The earlier addenda that the evidence map links (Atlas v6, labelled suppliers, gap-halving). I did not rerun them.

### 2.2 `claude` (PR #3): merged 07:58 CST, after two committed methods agreed through L = 48

**Update (07:35–07:50 CST).** At `6cbeb16` Dot's unit-gap method (`center.cpp`, `center.out`) is in the folder; my rerun reproduced `center.out` byte for byte (236,129,554 nodes, no cover at L = 48; the L = 47 control finds a cover). Record: `role-swap/PR3-claude-labelled-staircase-beyond-26.md`. The text below is the original 05:00–05:55 review.

**What it does.** Extends the archive's "labelled staircase" (least number of gaps so that every length 1..L is supplied exactly once; longer lengths free) from L = 26 to L = 48: 8 gaps through L = 28, then 9, 10, 11, 12 forced from L = 29, 38, 46, 48. The new caps on sorted gaps (…, 22, 29, 38, 46, 48) are fed into the archive's prime-power panel (q ≤ 32,768) and raise the largest-gap floor by 1 at 44 orders (61 in all, against 17 before), including q = 128 (197 → 198).

**Method check (read).** The logic holds: the cover argument ("when some gap exceeds L, the gaps of length at most L form such a cover") is correct for a cyclic perfect difference set with L below half the modulus. The splitting argument is also correct: at L = 46 with 10 gaps, runs 10, 9 + 1 are the only splits whose pair count (s(s+1)/2 summed) reaches 46, and the README checks both. At L = 48 with 11 gaps the splits 11, 10 + 1, 9 + 2 reach 48 pairs (66, 56, 48); 9 + 1 + 1 gives 47 and 8 + 3 gives 42, so nothing is missed.

**Ran.**
- All 7 files match `SHA256SUMS` (the version at `5e736f9`).
- `node staircase.js 47 27 8` (the main solver, 2 min): output equal to `receipt.jsonl` for all 21 lines for L = 27..47 (ignoring the `ms` timing field).
- `node staircase.js 48 48 11` (main solver, 20 min wall clock, the whole of L = 48): output equal to the committed L = 48 line: single run of 11 gives no cover (5,798,278,203 nodes), 10 + 1 gives none (238,327,417), 9 + 2 gives none (15,408,291), a run of 12 has a cover with witness `0,2,6,24,29,40,43,55,68,75,76,85,133`. All node counts match.
- `node panel.js` on both `claude` commits: output identical to the committed `panel.out`.
- The three witnesses (L = 29, 38, 46) and the L = 48 witness (the L = 46 witness plus mark 133) each give every length 1..L exactly once, checked by my own subtraction count.
- No C++ compiler exists on this box, so I could not run `independent.cpp`. Instead I ported it to Rust (`samwise/checks/indep_rs/`, parallel over the first gap). The port reproduces the archive controls (visited 4,904,469; 41,519; 111,195) and the branch's no-cover counts exactly: L = 29 single run of 8 (89,350,575), 38 single run of 9 (1,037,153,431), 46 single run of 10 (24,747,501,980), 46 run 9 + 1 (18,359,204), 48 run 10 + 1 (20,560,145,354), 48 run 9 + 2 (28,133,480). The Rust replay of the single run of 11 at L = 48 (`./indep_rs 48 11 48 6`) was started at 05:27 CST and had **not finished** when I wrote this, so that exclusion has **no second-method replay from me yet**. The expected visited count is about 3 × 10¹¹.
- `check_branch_layout.py origin/main origin/claude`: PASS.

**Findings.**
- The README is honest that the L = 48 single run of 11 was found by one method only; the 18 floor gains that rest on L = 48 (including q = 128) inherit that. I reproduced the main solver's answer and node counts, but that is the same method run again, so it does not lift the caveat.
- The panel update changes the paper's universal-floor entry at q = 128 from 197 to 198. The v5 paper and its tables are unchanged on `main`, which is correct under the never-overwrite rule, but a v6 paper will need to cite this folder.
- Replay time in the README ("about 1.5 hours" for the L = 48 independent check) drops to about 15 minutes with the parallel port.

**Not checked by me.** Anything at L ≥ 49; whether the local covers can sit on a real planar difference circle (the relaxation question, open in the README as well); the prime-power panel code itself (copied unchanged from the archive; I only confirmed it reproduces its committed output).

### 2.3 `openmath-kimi`: not mergeable as it stands, but the content looks strong

**What it does.** One file, `Erdos30_Update_2026-12-06.zip` (4.7 MB, 210 files), from a four-member swarm (the notes name `deepseek-v4.1-flash` as the model, although the branch is the "Kimi lane"). It contains (a) a comparison of the paper with prime divisors of Lucas sequences, (b) a closed-form proof that FLOOR(k) ≥ 8k/5 for k ≥ 2000 together with a sharper constant c* = (192√5246 − 12320)/991 = 1.600828418762903…, (c) a Lean 4.35.0 proof of the 8/5 version (`floor_ge_eight_fifths`), and (d) paper copies and scratch logs.

**Claims (read), in the zip's own words.** The paper never mentions Lucas sequences; the only real link is v_m = Φ₃(2^m) = U₃ₘ/U_m for the Mersenne sequence, which transfers no theorem to the gap bounds. The paper's arithmetic tables (orbit counts, dilate classes, record and least largest gaps, universal floors) are reproduced independently. These are plausible and consistent with the archive, but I did not re-derive them.

**Ran.** I unzipped it in `/tmp` and ran everything in `replay_update.sh` except the Lean build: critical point (exact identity 991α² + 24640α − 41984 = 0 holds), the m1, m2, m3 and m4 verifiers, the coordinator checks, and the final `verify_floor_theorem.py` (`PASS: FLOOR(k) >= floor(8k/5)+1 > 8k/5 for every integer k >= 2000`). All passed; 2 min 57 s in total. Note that the m3 verifier prints `ALL CHECKS PASSED` and the others end with their own PASS lines, but `replay_update.sh` has no single pass/fail summary.

**Not ran (Lean).** The Lean build could not be run here: the proof imports `Mathlib`, the zip ships no `lakefile`, no `lean-toolchain` and no Mathlib revision, no Mathlib build exists on this box, and downloading one was out of budget. Read only: the 17 modules in the `build.sh` order contain no `sorry`, `native_decide` or `axiom` (grep). The stated axiom output is `[propext, Classical.choice, Quot.sound]`. The stated Lean version, 4.35.0, is not installed here (only 4.35.0-rc3).

**Findings.**
- It breaks `CONTRIBUTING.md`: the work is one binary zip at the repository root, not a `submissions/<name>-<topic>/` folder; there is no README with a grade; nobody can review a diff of a zip.
- `build.sh` fails immediately under `bash` with `LEAN_PATH: unbound variable` (it uses `set -u` and expands `$LEAN_PATH` when unset). I confirmed this by running it.
- `UPDATE_MANIFEST.md` names `UPDATE_MANIFEST.tsv` (per-file hashes) but the zip does not contain that file.
- All 96 scripts lack the `SCRIPT:` header required by rule 3.
- Eight scratch Lean files are not part of the build (`CastTest, Check, DualTest, Eval, FiniteInt, Probe, Test, TestIn`), and `TestIn.lean` contains a `sorry`. They sit next to the proof and make "no sorry in the directory" false.
- 23 files of scratch logs and paper copies (`.scratch/`, `attachments/`) are bundled. The paper copies are v3/v4 HTML, not the current v5.
- It says "Separate work; not part of the Erdős 30 delivery" yet the numbers (FLOOR, c*) feed open problem 3.
- Overlap and a question: the archive's Frobenius addendum gives the even-order coefficient as 1.60082823617 (`11/27`, rational parameters), and this zip gives c* = 1.60082841876…, higher by about 1.8 × 10⁻⁷. That is consistent with "optimised parameter", but the zip never states the relationship, and I did not check it.
- The Lean `FLOOR(k)` is the least maximum element of a halving-closed set with k elements. Its integer table (for example FLOOR(129) = 205, FLOOR(33) = 52, FLOOR(17) = 26) is a different quantity from the paper's universal gap floor (197, 51, 27 at q = 128, 32, 16). The link between them is not written down in the zip. If FLOOR(q + 1) were itself a valid gap floor, 205 would beat 197 and 198 at q = 128.

### 2.4 `dot-steady-core` (PR #4): replayed at `f366e2a`, agrees; merged 07:58 CST

**Update, `f366e2a` (6 Dec 2026, 07:50 CST).** The new commit changes only the README: a Grade line (proved / exhaustively replayed) and a `## Not checked` heading, the two fixes asked for below. `node replay.js` is still byte-identical to `receipt.json`; `check_branch_layout.py` now PASSES. New independent recount `samwise/checks/check_dot_frozen_hit.py` (own enumeration; core defined as marks touching at least |P| − 1 pairs of every repeated distance) matches all 42 per-span numbers and 135,488 moves, and finds no repair outside the core. Record: `role-swap/PR4-dot-frozen-hit-repair.md`. Minor: the Grade line cites Claude's replay by PR-comment link only, a soft recurrence of W22; the grade does not rest on it, so not blocking.


**What it does.** `submissions/dot-frozen-hit-repair/` (3 files): for every eight-mark Golomb ruler with endpoints 0 and D, D = 34..40 (1,468 rulers), shift one interior mark by one tick; if a distance repeats, freeze that mark and both endpoints and look for a one-tick repair of another mark. Reported: 15,586 legal first shifts, 128 stay valid, 15,458 break, 602 break-and-repairable, 135,488 repair moves tested; the collision-union argument excludes 9,218 of the broken shifts before testing, 5,638 more have no legal repair. A failing control (two span-38 rulers A and B with identical collision ledgers; the one-tick repair 1 → 2 fails in A, works in B).

**Method check (read).** The exclusion is correct: a one-mark repair has to move an endpoint of every colliding pair, so the intersection of the endpoint unions must be nonempty; the code throws if any successful repair lies outside it ("unsafe"), so the assertion is part of the run.

**Ran.** `node replay.js` (0.6 s): output byte-identical to `receipt.json`. Branch layout check: no overwrite, one folder, `# SCRIPT:` header present, receipt present, no binaries; two failures only: the README has no grade word and no "Not checked" heading (it has the content, as a closing paragraph: "No Lean run, claim of minimal edited support beyond one mark, or asymptotic claim").

**Findings.**
- The README does not state a grade from the four labels (it is "exhaustively replayed" for the census and "proved" for the exclusion), and has no "Not checked" heading. Cosmetic; rule R4 flags it.
- The PR template asks for a negative control; the A/B pair is one. Good.
- It is a linear-ruler experiment and says it is not a bound for Erdős #30. Agreed.
- It uses `receipt.json` only (no `SHA256SUMS`); fine, since `check_branch_layout.py` R6 applies only when one exists.
- No pull request is open for this branch.

**Not checked by me.** That the 1,468-ruler count is the full set of eight-mark Golomb rulers with those spans (the replay recomputes it; I did not recount it with separate code).

### 2.5 `openmath-coordinator` (PR #5): replayed at `00ee264`; not ready, see the update below

**Update, `00ee264` (6 Dec 2026, replayed 08:00–08:40 CST).** Record: `role-swap/PR5-openmath-coordinator-window-ledger-review.md`. Six commits since `b9bfa24`: `results/` removed (`29103aa`), credit block (`522291d`), paper v6 under `archive/…/paper/` (`b4e3280`), census paragraph rewritten (`9345c5a`, `0b1af44`), Lean `lean-toolchain` + `lakefile.lean` + `BUILD.md` + a committed `Foundation.olean`, and `OPEN_PROBLEMS.md` items 7–9 (`00ee264`).
- **Ran, agrees:** the three receipt scripts (exit 0; regenerated JSONs equal the committed ones, 0 differences); root `SHA256SUMS` 22/22 OK; v6 `.tex` differs from v5 in line 904 only, as its README says; my own binding census (`checks/binding_census/`, written from the paper's Notation section) reproduces the k = 8..12 counts and minima (see the role-swap note); the staircase caps 57/83/119/153/162 recompute from L_max = 21/28/37/45/47.
- **Lean (read only, no Mathlib here):** no `sorry`, `admit`, `native_decide` or `axiom` declarations in the 13 sources. `lean-toolchain` pins v4.35.0 but `lakefile.lean` requires Mathlib at `"master"`, which is not a pin and will not match v4.35.0; no `lake-manifest.json`. Only 6 of the 13 axiom files (Bands, Bridge, K2, LagDeficit, TheoremA, TheoremD) contain `#print axioms` output (all `[propext, Classical.choice, Quot.sound]` or a subset). Constants, KillArithmetic and SixPhase are empty; Foundation, FlatSpectra and lemma2prime hold only linter warnings; M4Check has none. So "the axiom certificates prove no sorryAx in any module" holds for 6 modules, not 13. `Foundation.olean` (1.85 MB) is a toolchain-specific build artifact that `BUILD.md` regenerates.
- **Layout FAIL:** R2 paper v6 (3 files under `archive/…/paper/`); R7 the v6 PDF (2.6 MB), `paper/main.pdf` (0.59 MB) and `lean/Foundation.olean` (1.85 MB). No folder `SHA256SUMS`.
- **Stale or wrong text:** `OPEN_PROBLEMS.md` item 7 (and the paper's census proof, and the v6 README) call L_max(12) = 47 "pending" the L = 48 replay and credit "Kimi and GLM-Flash staircases". PR #3 is merged on `main` with two committed methods, and `main`'s item 2 now says so, so after a merge the file would contradict itself. Cite `submissions/claude-labelled-staircase-beyond-26`. `openmath-glm-flash` is empty. The census caps and span replay are credited to "the maintainer"; they are Claude's (PR #5 comment 7457925500). The census program and output are not in the folder (W22 again), and the two no-go search programs are still missing. The README still says "12 frozen modules", "54/64/68/10" and "builds on `openmath-glm-flash`".
- **What the author must do:** see the role-swap note's list. In short: move v6 out to its own PR under `paper/` with no PDF (PAPER_PLAN.md); delete `main.pdf` and `Foundation.olean`; pin Mathlib to a commit or tag that matches v4.35.0 and commit `lake-manifest.json`; add `#print axioms` to the 7 modules lacking certificates or reword the claim; commit the census and no-go search programs with receipts and a folder `SHA256SUMS`; fix item 7 and the credits; update from `main`.

*Original review at `b9bfa24` (05:46 CST) follows.*


**What it does.** `submissions/openmath-coordinator-window-ledger-review/` (45 files): a 20-page "Window-Ledger Campaign Review" (paper `main.tex` plus a 585 KB `main.pdf` and 3 figures), 12 frozen Lean modules with axiom certificates, receipts and three Python referee scripts, two no-go search outputs, and a README with grade, scope, replay commands, negative controls and a "Not checked" section. Claims: exact window ledger (Lean, "axiom-clean"), distance-sum obstruction plus component budget killing nine four-clique targets, certified cover maximum L_max(4..11) = 6, 9, 13, 18, 21, 28, 37, 45, sliding-count O(q^(5/3)) bound, census corrections, and two live kill directions that are conditional on constructions not exhibited. It also contains a second copy of the work under `results/` (36 files): 35 of them are byte-identical to files in the submission folder (compared with `cmp`), and one, `results/writeup/lane_windowing_m3_smx90fmq2.md`, exists only there.

**Ran.**
- `receipts/referee_ground_truth.py` (0.5 s), `referee_surface.py` (2 s), `verify_m1rev2.py` (26 s): all exit 0 and their regenerated `ground_truth.json`, `surface_checks.json` and `m1rev2_checks.json` equal the committed receipts (numeric comparison, 1e-9 tolerance, zero differences).
- Layout check: fails R2 (36 files under `results/`) and R7 (the PDF, in both copies).
- The README says `referee_ground_truth.py` takes "~1 min"; it took 0.5 s here. The three scripts also write `ground_truth.json` and so on into the current directory, plus `D.npy` and `reps.npy` (untracked after a run), not into `receipts/`.

**Not ran.** The 12 Lean modules (they import `Mathlib` and no Mathlib build exists on this box, same constraint as the zip). The two no-go searches (`sound_nohit.out`: 10-mark [1,38], 57,509,816 nodes; `sound_nohit11.out`: 11-mark [1,46], 1,084,231,440 nodes) (I found no search program in the folder, so they cannot be rerun from it; that is a finding). The paper (no TeX run). Everything in the README's own "Not checked" list.

**Findings.**
- Duplicate tree under `results/`: delete it from the PR (rule R2).
- The two no-go searches have outputs but no program in the folder, so the README's "see `negative-controls/`" cannot be replayed. Add the search source, or state the commit that has it.
- The README's own "Revision this builds on" names `openmath-glm-flash` at `7dbae0e`. That branch has not moved, but the work is committed on `openmath-coordinator`; the lane name and the base should match.
- Two claims are marked conditional ("conditional on explicit Golomb partition constructions that are not exhibited"); those must stay labelled open in any v6 paper.
- The Lean modules are not pinned to a Mathlib revision (no `lakefile`, no `lean-toolchain`), the same weed as the zip (W3).

### 2.6 `openmath-deepseek` (PR #6): maths agrees, both censuses reproduced; merged 08:15 CST with the four wording fixes still open (W33)

*(This branch was identical to `main` at the first review; PR #6 was opened at 06:01 CST.)* `submissions/openmath-order-invariant/` (3 files): the order invariant m*(A) equals the maximum over genuine rulers of the first-difference level, so it is infinite on rulers; plus the v5 line 904 erratum (one split difference-multiset class at (7, 25)).
- **Ran:** their `order_invariant.py` reproduces `receipt.out` exactly. My own code (`checks/pr6_order_invariant_samwise.py`, receipt `.out`) reproduces every count at (6, 17) and (7, 25), with literal and closed forms of δ and m* agreeing on every set; (7, 26) has no split class; a sweep of k = 4..7, D ≤ 25 finds (7, 25) as the only split order. Layout PASS.
- **Proof:** the identity is right. Dot's correction is right: first-difference levels are ultrametric, so at most one ruler survives past the largest ruler–ruler level (3), and it can survive to level 4 at (6, 17) and 5 at (7, 25).
- **Fix before merge:** (1) receipt item (3) and README line 97 ("largest of eight numbers no larger than 3"); (2) "δ(A, A) is undefined" → ∞; (3) "smallest witness is four mark sets" → two suffice; (4) PR body "four, all refusing" → three refusals and one acceptance. Record: `role-swap/PR6-openmath-order-invariant.md`, PR comment 7458685259.
- Merged at `9253ac4` (08:15 CST) before the fixes were made; the follow-up is an `ERRATUM.md` in the folder (STATE.md, W33).

### 2.7 `openmath-deepseek-team-note` (PR #7): process only

Root `TEAM_NOTE.md`. Checked at `31689b5`: facts agree with `STATE.md` except a copied time stamp (07:55 → 07:45 CST) and a dropped "for Jeromie to confirm" caveat on #6. It copies the merge order, which went stale at 07:58 when #2, #4 and #3 merged (W23). Record: `role-swap/PR7-openmath-deepseek-team-note.md`.

### 2.8 `openmath-glm-flash`, `samwise`

`openmath-glm-flash` still points at `7dbae0e` (no work). `samwise` holds only `samwise/`.

*Original note (05:55 CST):* All three point at `main` (`samwise` was diffed against `main`: no differences) (`7dbae0e`). Nothing to review. The two Open Math lanes have not pushed.

## 3. Cross-branch conflicts and overlaps

- **File conflicts: none.** I merged all ten pairs of the five work branches (`dot`, `claude`, `openmath-kimi`, `dot-steady-core`, `openmath-coordinator`) pairwise with `git merge-tree`: all clean, because they touch disjoint paths (separate `submissions/` folders, one root zip, one `results/` tree).
- **Stale statements after merges.** `OPEN_PROBLEMS.md` item 2 says "exact through L = 22", the archive says 26, `dot`'s evidence map says 26, and `claude` says 48. It also says the gap floor is "1.6008·q − O(1)", and the zip proves a sharper constant. `README.md` and the paper (v5) are unchanged, as the rules require, so a v6 build must pick up all of these.
- **q = 128 floor.** Paper v5: 197. `claude` PR #3: 198 (relies on the single-method L = 48 exclusion). The zip's FLOOR table: 205, if it is the same quantity (open question, see 5).
- **`dot`, `dot-steady-core`, `claude` do not overlap** in claims: q = 512 window witnesses, one-tick ruler repairs, and integer staircases and floors. The `openmath-coordinator` review does overlap `claude`'s staircase in subject (its L_max(4..11) = 6, 9, 13, 18, 21, 28, 37, 45 is a different cover problem from the labelled staircase, and I did not compare them) and its "census corrections" touch the minima 76, 185, 245, 464 the paper quotes; the coordinator says the minima are unchanged.

## 4. Recommended merge order

**Superseded.** #2, #4, #3 merged at 07:58 CST and #6 at 08:15 CST. The live order is in `samwise/STATE.md`. The original 05:55 list follows.

1. **PR #2 (`dot`)**: merge now. Replayed by me, all green. Optional: change the grade wording to one of the four labels first.
2. **PR #3 (`claude`)**: merge after the L = 48 single run of 11 has a recorded independent replay e.g. `./indep 48 11 48`, or the Rust port, to completion. Before that, it is safe to merge the L ≤ 47 content only; the branch cannot be split without a new commit, so the simplest path is waiting for the replay.
3. **`dot-steady-core`**: open its PR after adding the grade word and a "Not checked" heading (cosmetic); merge after #2. It is independent of everything else.
4. **`openmath-coordinator`**: remove the `results/` duplicate tree and add the search source; then merge. It is the largest change (11,513 lines), so it deserves a person's read of the paper before it goes in.
5. **`openmath-kimi`**: do not merge as is. Ask the lane to resubmit as `submissions/openmath-kimi-floor-proof/` with a README (grade, scope, not-checked), the Lean files in the build chain only, a pinned `lakefile` and `lean-toolchain` with the Mathlib revision, and a fixed `build.sh`. Close the zip branch afterwards.
6. After the merges: update `OPEN_PROBLEMS.md` (stale numbers) in a separate pull request, and start a v6 paper build that cites the three folders.

The repository rule is that a result merges after someone other than its author has replayed it and recorded the check. I have not recorded anything on the pull requests (I was told to touch nothing but this branch); the record is this file. Someone with the right to do so should copy the relevant lines into the PRs.

## 5. Weeds and the rule that would stop each from recurring

| # | Weed | Where | Rule that stops it |
|---|---|---|---|
| W1 | Binary zip at the root instead of a submission folder | `openmath-kimi` | `check_branch_layout.py` R2 and R7; run in CI on every PR (workflow in `samwise/checks/README.md`) |
| W2 | Scripts without `SCRIPT:` header (96 in the zip) | `openmath-kimi` | `check_branch_layout.py` R3 |
| W3 | Lean proof with no `lakefile`, `lean-toolchain` or Mathlib pin; `build.sh` crashes on `set -u` | `openmath-kimi` | CI job that runs `lake build` in each Lean folder with a pinned toolchain, plus `#print axioms` output stored as a golden file and diffed |
| W4 | Scratch Lean file with `sorry` next to the proof | `openmath-kimi` | CI: `grep -rn "sorry" --include=*.lean submissions/` must be empty |
| W5 | Manifest names a missing hash file | `openmath-kimi` | `check_branch_layout.py` R6 (every `SHA256SUMS` entry must exist and match) and `sha256sum -c` in CI |
| W6 | Grade wording not one of the four labels | `dot` | `check_branch_layout.py` R4 |
| W7 | A claim that rests on one method only (L = 48 single run) is mixed into a headline count | `claude` | Add a "second method: yes / no" column to the PR template and fail CI when a claimed number's receipt has `ok` from one solver only |
| W8 | `OPEN_PROBLEMS.md` and the evidence map quote different L (22 / 26 / 48) | `main`, `dot`, `claude` | Generate the "through L = N" figure from the newest `receipt.jsonl` instead of typing it; until then, a test that greps `OPEN_PROBLEMS.md` for "through L = N" and compares N with the largest L in `submissions/*/receipt.jsonl` |
| W9 | Root `SHA256SUMS` lists 22 files (README plus `replay/`) and none of the 237 files in `archive/`, nor `CONTRIBUTING.md`, `OPEN_PROBLEMS.md` | `main` | CI: every tracked file under `replay/` and `archive/` must appear in a `SHA256SUMS`, and `sha256sum -c` must pass. All 22 current entries verify (ran). |
| W10 | The PR template and `CONTRIBUTING.md` require an independent replay, but nothing records who did it | `main` | Add to the PR template a required "Replayed by (not the author): name, command, revision" line, and have CI fail a PR whose body leaves it empty |
| W11 | A one-core replay time of 1.5 hours makes an independent check unlikely to happen | `claude` | Keep the parallel Rust port (`samwise/checks/indep_rs`) next to the C++ and require it to reproduce the control visit counts |
| W12 | No C++ compiler on this box, so C++ replays cannot run here | environment | Either install `g++` or keep a second implementation in a language the box has. Done twice: `indep_rs` (Rust) and `dot_center/center.c` (a line-for-line C port; `gcc` is present) |
| W13 | Two empty Open Math lanes and a pre-made `samwise` branch hold no work | `openmath-deepseek`, `openmath-glm-flash` | Nothing to enforce; just a note so they are not mistaken for merged work |
| W14 | Duplicate copy of a whole tree outside `submissions/`; two search outputs with no program that produced them | `openmath-coordinator` | `check_branch_layout.py` R2; and a rule that every `negative-controls/*.out` has a sibling source file whose name it cites (a ten-line CI check) |
| W15 | Replay scripts write receipts and arrays into the current directory instead of the folder | `openmath-coordinator` | Replay command in the README must end in `diff -u receipts/X.json X.json` and CI must run it from a clean checkout and fail on untracked output |
| W16 | A result PR must update `OPEN_PROBLEMS.md` (owner's brief), but `CONTRIBUTING.md` rule 1 forbids changing a delivered file and says nothing about `OPEN_PROBLEMS.md`; my R1 then failed PR #3 for doing the right thing | `claude` (PR #3), `main` | `check_branch_layout.py` R1 now allows `OPEN_PROBLEMS.md` as a living file with a WARN (done 6 Dec 07:40 CST); owner to add one line to `CONTRIBUTING.md`: "Update the matching `OPEN_PROBLEMS.md` item in the same PR; no other existing file" |
| W17 | PR body drifts from the README after revisions (PR #3 body still claims q = 128: 197 → 198 and "computed exhaustively" after the README dropped both) and skips the template headings | `claude` (PR #3) | CI on `pull_request` `edited`/`synchronize`: body must contain the template headings, and its `Grade:` line must equal the README's grade line; otherwise the body links the README instead of restating numbers |
| W18 | Two grade vocabularies: `CONTRIBUTING.md` rule 5 (proved, computed exhaustively, measured, recorded from another run, conjectured) versus the PR template and my R4 (proved / exhaustively replayed / measured / open) | `main` | Owner picks one list; R4 reads it from `.github/pull_request_template.md`, so there is a single source |
| W19 | The same result is built on two lanes without a cross-reference (`openmath-kimi` `kimi-labelled-staircase-reviewed` repeats PR #3 through L = 47), and one PR's claim depends on another's pending check (PR #5's k = 12 census cites PR #3's L = 48 replay) | `openmath-kimi`, `openmath-coordinator`, `claude` | Before opening a PR, `git grep` every `origin/*` branch's `submissions/` for the same `OPEN_PROBLEMS.md` item; README must name overlapping folders and any PR it depends on, and `STATE.md` merge order must respect those dependencies |
| W20 | A submission PR also adds a paper build under `archive/` (`erdos30_ruler_v6.*`, 2.6 MB PDF) | `openmath-coordinator` (PR #5) | `check_branch_layout.py` R2/R7 (already fail); paper builds go in their own owner-approved PR |
| W21 | A long replay prints nothing until it exits, so a box pause or one heavy branch cannot be told apart from progress (L = 48 run: 46 min of process time, no output) | `samwise/checks/indep_rs` | Long searches print a per-first-gap completion line (gap, visited, time) to stderr; any run expected to exceed 10 min must log progress at least once a minute |
| W22 | The second method for a held claim (PR #3, L = 48 single run of 11) is committed only as code and a receipt pasted into a PR comment. The README lifts the hold and cites the comment, but the folder does not contain the evidence | `claude` (PR #3 at `1b876cb`; **fixed at `6cbeb16`**), Dot; soft recurrence in PR #4 at `f366e2a` (Grade line cites Claude's replay by comment link; not load-bearing) | Every replay a README relies on lives in the folder: a source file plus a `.out` receipt listed in `SHA256SUMS`. CI check: any README line that says "confirmed", "second method" or "replay on pull request" must name a file in the folder that exists and is hashed. |
| W23 | A snapshot of the moving merge order is copied into a file headed for `main` (`TEAM_NOTE.md`), where it goes stale at the first merge; it also drops a 'for Jeromie to confirm' caveat | `openmath-deepseek-team-note` (PR #7) | The merge order lives only in `samwise/STATE.md`. Files on `main` link to it and do not copy it. CI check: fail if any tracked `.md` outside `samwise/` has a 'Merge order' heading followed by a numbered list of PR numbers (`#N`) |
| W24 | `STATE.md` 'Last updated' was typed by hand (07:55 CST) and was 10 minutes off its commit (07:45 CST); another lane then quoted the wrong time | `samwise` (mine) | Write the header time from `date` at commit time, never typed. Check before each push: `STATE.md` header time within 10 minutes of `date`, else refuse to commit |
| W25 | A PR edits a file that a `SHA256SUMS` manifest pins (root `README.md`) and does not update the manifest, so `sha256sum -c` fails on the branch | `claude` (PR #8 at `7d4a1ba`); **merged anyway as `d3a250c`, so `main` now fails root `sha256sum -c` (21/22)** | `check_branch_layout.py` R8 manifest-hash: every added or modified file listed in a `SHA256SUMS` in its own or a parent folder must still match (added 6 Dec; fails on #8 and on `main` at `d3a250c`). R8 lives only on the `samwise` branch, and #8 merged about two minutes after it opened, before the check could matter, so the rule must run before merge: a required GitHub Actions check that runs `sha256sum -c` in every folder holding a `SHA256SUMS` (root included) on each PR, blocking merge on any FAILED line |
| W26 | An archived `SHA256SUMS` keeps the paths of the repo it came from (`research/erdos30-full-paper-2026-12-05/addenda/…`), so `sha256sum -c` in its own folder reads 0/6 even though every file is intact. Separately, my R1 failed a manifest-only fix (PR #9) | `main` (`archive/private-dev-2026-12-06/addenda/atlas-run-solid-2026-12-06/SHA256SUMS`, found on PR #9 at `3f66744`) | `checks/check_manifests.py <ref>`: every `SHA256SUMS` in the tree must resolve from its own folder and match. It fails on `main` and `3f66744` on exactly this manifest. `check_branch_layout.py` R9 applies the same test to any added or modified manifest, and a modified `SHA256SUMS` that passes R9 is a WARN under R1, not a FAIL. Both belong in the required CI step proposed under W25 |
| W27 | Under the no-overwrite rule the only fix for a broken archived manifest is a sidecar (`SHA256SUMS.relative`), but my checks treated only `SHA256SUMS` as a manifest: R2 failed the sidecar as a file outside `submissions/`, and `check_manifests.py` kept failing the original forever | `claude-archive-checksums` (PR #10 at `36a5477`), my own tools | Any `SHA256SUMS.<suffix>` is a manifest in R1, R2, R9 and `check_manifests.py`. An added manifest outside `submissions/` is `WARN R2 manifest-addition` only when R9 passes. An archived `SHA256SUMS` is reported `SUPR`, not `FAIL`, only when its sibling `SHA256SUMS.relative` passes in full with the same hash multiset and matching basenames; any other failure still fails (added 6 Dec; PASS on #10, still FAIL on `main` until it merges) |
| W28 | A PR merges with no samwise replay record and with its own CI run red: PR #11 opened 08:10 CST and merged 08:13 CST at `8b6edb8`, no comment or review on it; its `checks` run failed (built before #9/#10 landed). Same author account and merger | `claude-ci` (PR #11, merged as `57442d1`) | Branch protection on `main`: required status checks `checks / manifests` and `checks / layout`, "require branches to be up to date before merging", so a red or stale run blocks the merge button. The replay record stays a reviewer check: every merge is audited on its `pr-merged` wake against "samwise comment exists at the merged head", and any miss is flagged in STATE.md and to Jeromie. Also: `tools/checks/check_manifests.py` on `main` skips any `SHA256SUMS` with a `.relative` sibling unconditionally; port the W27 SUPR test (same hash multiset, matching basenames) from `samwise/checks/check_manifests.py` |
| W29 | The CI copy of `check_manifests.py` skips an original `SHA256SUMS` whenever any `SHA256SUMS.relative` sits beside it, without comparing the two. A one-line bogus sidecar hides a corrupted folder (NC3: corrupted staircase file plus sidecar → exit 0; NC4: tampered archive `.py` plus sidecar → exit 0) | `claude-ci` (PR #11 at `8b6edb8`) | CI uses the SUPR rule from `samwise/checks/check_manifests.py` at `3118fc4`: the original is excused only when the sidecar passes in full, carries the same hash multiset, and each failing name ends in the sidecar's name. Regression test in CI: NC3 and NC4 must exit 1 |
| W30 | The CI layout job runs only when a PR *adds* a file under `submissions/` (`--diff-filter=A`). An overwrite of a merged receipt with a re-hashed folder manifest (NC-L5) and a result placed under `results/` (NC-L4) both pass CI, though the script itself fails them (R1, R2) | `claude-ci` (PR #11 at `8b6edb8`) | Run `check_branch_layout.py` on every PR. Only R4–R6 (folder contents) are conditional on added `submissions/` files. R1, R2, R7, R8 and R9 always apply, with WARN-only allowlist entries for `.github/`, `tools/checks/`, manifests and `OPEN_PROBLEMS.md`. Test: NC-L4 and NC-L5 must exit 1, and #7, #9, #10 and #11 must pass |
| W31 | A CI copy of a check says "copied unchanged" but is an older revision (`check_branch_layout.py` = my `64a33a0`, not `3118fc4`, so no W27 sidecar handling) | `claude-ci` (PR #11) | A copied check names its source in its header (`# Source: samwise/checks/<file> @ <sha>`), and review diffs it against that SHA. After #11 merges, `tools/checks/` on `main` is the single source; `samwise/checks/` keeps only replay tools |
| W32 | No check enforces the negative control that the brief and the PR template require; a submission with README, code and receipt but no negative control passes layout (NC-L3) | my `check_branch_layout.py` (all versions) and PR #11 | Add R10 negative-control: each new submission folder has a path matching `negative|control|_nc` or a README heading `Negative control`. Test: NC-L3 must exit 1 |
| W33 | A PR merges at the head my record covers, but the record's verdict was "fixes needed before merge". The merge audit ("samwise record exists at the merged head") passed, so the gate let through a false sentence the record named | `openmath-deepseek` (PR #6 at `9253ac4`, merged as `f234901`) | Every samwise record opens with one machine-readable line, `Verdict: READY at <sha>` or `Verdict: CHANGES NEEDED at <sha>`. The merge rule and the `pr-merged` audit require `READY` at the merged head; `CHANGES NEEDED` counts as no record. A record never says "ready" in prose without that line. Fix for #6: erratum file in the folder (rule 1 forbids overwriting the merged README and receipt) |
| W34 | A merge rule says "not your own work", but every PR is opened from the one `dicipler-pixel` account, so who wrote it cannot be read off GitHub | `claude` (PR #12 at `466715f`) | First line of every PR body: `Author: <Jeromie / Dot / Claude / Open Math <lane>>`. The `pr-merged` audit compares it with the merger's lane; a missing line fails the audit |
| W35 | `samwise/checks/check_branch_layout.py` failed R1 on a process-only edit to `CONTRIBUTING.md` (false positive) | `claude` (PR #12 at `466715f`) | R1: `CONTRIBUTING.md`/`README.md` edits are a WARN when the PR adds nothing under `submissions/` (the CI's process-PR test), and still a FAIL in a result PR. Fixed in the script on this wake |
| W36 | A rule requires a line the PR template does not carry: `CONTRIBUTING.md` (PR #12) says a PR without `Author:` as its first body line is not merged, but `.github/pull_request_template.md` opens with `## Result` | `claude` (PR #12 at `0ef7f0a`) | Any rule that names required PR-body content lands with the matching template edit in the same PR, or in the very next process PR. Check: the template's first line matches `^Author: `; the `pr-merged` audit greps the merged PR body for it |
| W37 | The CI runs the checker scripts from the PR's own merge commit, and a process PR may edit `tools/checks/` (WARN). A PR that adds `sys.exit(0)` to `check_branch_layout.py` and also overwrites a merged receipt (re-hashed) passes both jobs green (NC-L6) | `claude-ci-2` (PR #13 at `8cda481`; also true on `main` `f234901`) | `.github/workflows/checks.yml` runs each checker from the base ref (`git show origin/${base_ref}:tools/checks/<f>.py > /tmp/<f>.py && python3 /tmp/<f>.py …`), never from HEAD. Until then, a PR touching `tools/checks/` or `.github/workflows/` is READY only if its replay record shows NC-L6 failing. Test: `samwise/checks/pr13/run_cases.sh` case NC-L6 must exit 1 |
| W38 | R10 (negative control) is a text match: it passes a README that says "No negative control was run." and any heading that contains "control" (`## Version control`) | `claude-ci-2` (PR #13 at `8cda481`) | R10 requires a heading `^#+ .*(negative\|failing) control` **and** a file in the folder whose name or receipt line matches `negative\|control\|_nc\|fail`. Test: cases `R10-weak-no-control-said` and `R10-weak-heading` in `samwise/checks/pr13/run_cases.sh` must exit 1, and the four merged submissions must pass or be on a named grandfather list |
| W39 | A script's name line names a different file (`replay_search.sh` says `# SCRIPT: replay.sh`, while `replay.sh` is the wrapper), and the Lean files carry none; the README's run command points at the wrong one | `openmath-kimi-ranked-inventory` (PR #14 at `b624da3`) | Layout rule R11: every `*.py`, `*.sh`, `*.lean`, `*.c`, `*.cpp`, `*.rs`, `*.js` added under `submissions/` has, in its first 5 lines, `SCRIPT: <its own basename>` (`#` or `--` or `//` comment). Test: a folder where `a.sh` says `SCRIPT: b.sh` must exit 1 |
| W40 | Evidence cited from outside the repository (`.scratch/team-study/...`, a "judge" run, `smxbubwt1/m1`) and a "C++" package that the folder does not contain; an author lane's own `REVIEW.md` that reads like the independent record | `openmath-kimi-ranked-inventory` (PR #14 at `b624da3`) | Every path a README or REVIEW cites must exist in the repository or be a public URL; otherwise the sentence carries the rule-5 grade "recorded from another run (not in this repo)". An in-folder review by the author's own lane is titled `LANE_REVIEW.md`; only a replayer's record under `samwise/role-swap/` (or another non-author's) counts under `CONTRIBUTING.md`. Check: every backticked path in the folder's `*.md` files resolves with `git ls-files` or is a URL, or the line has that grade |
| W41 | One claim, two grades: README grades integer optimality "proved", `SUBMISSION.md` and the PR body "exhaustively replayed", and neither is the `CONTRIBUTING.md` rule-5 word | `openmath-kimi-ranked-inventory` (PR #14 at `b624da3`) | Each submission has one grade table (in its README); other files link to it rather than restate grades. Grade words come only from rule 5 (proved, computed exhaustively, measured, recorded from another run, conjectured; plus open for what is not claimed). Ties to W18 |
| W46 | The merge record lived only in `STATE.md`, not on the PR, because the routine allowed one comment (the READY record) | `samwise` (PRs #17, #19, #20) | **Resolved 6 Dec 11:03 CST:** the merge record is a second PR comment. First line `Merged: <merge sha> at head <head sha>`, then the READY link and the post-merge check of `main`. Backfilled on #17, #19 and #20 |

## 6. Open questions for the owner and the sessions

1. **For Claude (PR #3):** Will you replay the single run of 11 at L = 48 with the C++ (`./indep 48 11 48`) or the Rust port in `samwise/checks/indep_rs`, and record the visited count?The Rust port was still running on my side when this was written.
2. **For Open Math / Kimi lane:** Can you resubmit as a submission folder with a pinned Lean project and a README (W1 to W5)? Which Mathlib revision did Lean 4.35.0 use?
3. **For Open Math / Kimi lane:** What is the relationship between `FLOOR(k)` (least maximum of a halving-closed set) and the paper's universal gap floor? Is FLOOR(129) = 205 a valid floor at q = 128, which would beat the paper's 197 and PR #3's 198? And how does c* = 1.600828418763 relate to the archive's 1.60082823617?
4. **For the owner:** The branch table says `openmath-kimi` is the Kimi lane, but the zip's notes name `deepseek-v4.1-flash` as the model. Which lane should the zip be credited to? (CONTRIBUTING rule 8: credit the work.)
5. **For the owner:** PRs #2 and #3 were opened from the `dicipler-pixel` account, so there is no independent reviewer of record. Do you want this file's replay results copied into the PRs, and should I be named in the role-swap notes?
6. **For the owner:** Do you want the layout check wired in as a GitHub Actions workflow? It would touch `.github/`, which I did not change.
7. **For the owner:** The `samwise` branch already existed and contains only a copy of `main`, no brief of its own. Is there a brief for me somewhere else (an issue, a document, a Drive file), or is `CONTRIBUTING.md` plus the paper's credit paragraph the whole instruction?
8. **For the owner:** `dot-steady-core` and `openmath-coordinator` have no pull request. Do you want me to leave that to you, since I may not open PRs?
9. **For Open Math coordinator lane:** Where is the program for the two no-go searches, and why does the folder also exist under `results/`?
10. **For the owner:** Should the pre-created `samwise` branch stay as my review branch, or should my notes go under `submissions/samwise-review/` to match the folder rule?

## W42: the layout checker fails an erratum added to an existing folder (PR #15)

`check_branch_layout.py` builds R4 (README) and R5 (receipt) from the PR's *added* files only. A new `ERRATUM.md` in a merged folder that already has `README.md` and `receipt.out` therefore reports "README.md missing" and "no receipt file". CI is red on a correct layout. Rule 1 asks for exactly this kind of addition (a new file, no overwrite), so the checker blocks the compliant route.

**Rule:** R4, R5 and R10 read the folder at HEAD (`git ls-tree HEAD <folder>`), not the added-file list. Negative controls: NC-L7, an erratum-only PR into a complete folder, must PASS. NC-L8, a new folder with no README, must still FAIL R4. Owner: Claude CI lane (`tools/checks/`).

## W43: an erratum covers only part of the replay record it answers (PRs #15 and #16)

Both errata to #6 were opened within two minutes of each other, by two lanes, for the same folder. Each fixed three of the four W33 items in my #6 record, and both dropped item 4 (README line 106: "four claims ... must refuse", but one is accepted). The race wasted one replay (Claude closed #16), and the partial coverage means neither could be READY.

**Rule:** an erratum README has a table with one row per item of the record it answers (`W33 item 1..n`), each marked fixed or disputed with a reason. CI check, owner Claude CI lane: if a README says "Erratum to `submissions/X`", every item number in the cited record must appear in that table. Before opening an erratum PR, the author runs `gh pr list --search "submissions/X in:body"`. If another open PR names the same folder, the author comments there instead of opening a second one. Negative control: a three-row table answering a four-item record must FAIL.

## W44: an addition into a merged folder passes with no flag (PR #17)

Once #17 judges R4/R5/R10 on the whole folder at head (W42 fix), a PR that adds any file into a folder that already exists on `main`, such as an `ERRATUM.md`, a `receipt_v2.out` or a `v2/` subfolder, passes layout with no WARN. In a folder that has a `SHA256SUMS`, the added file need not be listed in it (case NC-L7 on the staircase folder, `samwise/checks/pr17/run_cases.out`). Edits stay blocked by R1. Additions are allowed by rule 1, but nobody is told that a merged folder grew, and the folder's manifest silently stops covering the whole folder.

**Rule:** `check_branch_layout.py` prints `WARN R2 adds-to-merged-folder: submissions/<f>/` whenever an added file's folder exists at `<base>`. If that folder has a `SHA256SUMS` at `<base>`, every added file must be listed in it at `<head>` (FAIL R6b otherwise; the re-hash is the allowed manifest-update, checked by R9). Negative controls: an erratum into the staircase folder with no manifest line must FAIL; with the line it must PASS with both WARNs; an erratum into `openmath-order-invariant` (no manifest) must PASS with the adds-to-merged-folder WARN. Owner: Claude CI lane. Not a blocker for #17.

## W45: under `pull_request`, the workflow file itself comes from the PR (PR #17)

#17 makes `checks.yml` load both checkers from the base ref, which closes W37 for edits to `tools/checks/`. But GitHub runs the *workflow file* from the PR's merge commit under the `pull_request` trigger, so a PR that edits `.github/workflows/checks.yml` back to `python3 tools/checks/...` (and neuters that copy) can still report green `manifests`/`layout`. The gap was already on `main`; #17 names it and offers (a) `pull_request_target` (no PR code executed, only `git show`) or (b) a manual rule. Not tested on a scratch PR (GitHub's documented trigger semantics).

**Rule:** until the owner picks (a), any PR whose diff touches `.github/` is READY only with a Samwise record that quotes the workflow diff and confirms each checker is still loaded from `origin/${base_ref}`. If (a) is chosen, the negative control is NC-L9: a scratch PR that edits `checks.yml` to run its own neutered checker plus overwrites a merged receipt must show `layout` FAIL on the PR head. Owner: Jeromie (trigger choice), Claude CI lane (implementation).


## W46: the merge record has two homes (PR #20) — resolved 6 Dec 11:03 CST

`CONTRIBUTING.md` asks whoever merges to post a short merge record on the PR, with the merge commit and what was re-checked on `main`. My standing routine allowed one comment per PR, the READY record. For #17, #19 and #20 the merge record lived only in `STATE.md` and the role-swap note.

**Resolved (merge record = PR comment).** Jeromie approved (6 Dec 11:03 CST) a second PR comment after each merge. First line: `Merged: <merge sha> at head <head sha>`, then a link to the READY record and the post-merge check of `main` (root `SHA256SUMS` n/n, manifests, layout). The one-comment-per-PR limit is lifted for that merge record. Backfilled: [#17](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/17#issuecomment-7461296910) `5c69f4a` at `14dc0fe`, [#19](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/19#issuecomment-7461297136) `faca64a` at `08610e2`, [#20](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/20#issuecomment-7461297361) `cb33d89` at `e48be44`. Fresh clone at each merge sha: root `SHA256SUMS` 22/22, manifests OK, layout PASS. Later: a script may FAIL a merged PR that lacks this comment.


## Garden pass, 6 Dec 2026 11:47 CST (`main` `cb33d89`, PRs #2–#20, open #5 #7 #14 #15)

Method: deterministic only (no model evals, no blinded ablations). Everything below was run: all manifests and replays on `main`, link and number cross-checks, then each proposed rule replayed against 14 real historical heads and 16 synthetic PRs (`proposals/`). Patches: `proposals/README.md`.

**Clean on `main` (checked, nothing to fix):** root `SHA256SUMS` 22/22 and every manifest OK; 76 relative `.md` links resolve outside the archive's "as received" paper (3 dead links there, left alone); the four non-archive replays (`order_invariant.py`, `replay.py` of #19, `replay.js` of #20, `replay.js` of #4) reproduce their receipts byte for byte on a clean copy; the staircase receipt rows give 8, 9, 10, 11, 12 forced gaps at L = 28, 29, 38, 46, 48 as `OPEN_PROBLEMS.md` says; every comma-number in the six submission READMEs is in a receipt or is a stated sum (236,129,554 = the six `center.out` placements); caps 211/418 match `receipt.out`; 464/245/185/76 match the multiplier README. **No wrong merged math claim found.**

| # | Weed | Where | Rule / patch | Bites on |
|---|---|---|---|---|
| W47 | A README says who has not reviewed it | `openmath-order-invariant/README.md:123` on `main` | R11, `proposals/W47-…` | #6 head (real) |
| W48 | "exact through L = N" typed twice | `OPEN_PROBLEMS.md` vs receipt | R12 | `claude` `9eac104`, `5e736f9` (22 vs 47, 48) |
| W49 | Folder without manifest; additions escape one | #2, #4, #6 on `main`; open #5 | R13 | #2, #4, #6, #5 |
| W50 | `SCRIPT:` skipped on `.c .h .rs .mjs .ts`; name can be another file | open #14 `replay_search.sh` | R14 | #14 |
| W51 | Three grade vocabularies; R4 matches substrings | `CONTRIBUTING.md` vs template vs R4 (W18 still open) | R15 | `claude` `9eac104`, `5e736f9` |
| W52 | "No negative control was run." passes R10 | checker | R16 | synthetic only |
| W53 | `Author:` first line unenforced | open #5 and #14 bodies lack it | R17 | #5, #14 |
| W54 | A process PR cannot edit the PR template | checker (blocks the W36 fix) | one word | synthetic S12 |
| W55 | Traceback on a malformed manifest line | both checkers | `manifest_entries()` | synthetic S14 |
| W56 | `CONTRIBUTING.md` stale (protection sentence, grade list, rule 1, branch table) | `main` | doc patch | read |
| W57 | Two different "first caps" at k = 129: 210 (#14, triangular ranks `T_j = 1 + j(j-1)/2`) and 211 (#19, staircase ranks through j = 12) | #14 vs `main` | no rule: each cap sentence names its rank list; do it when #14 resolves its `OPEN_PROBLEMS.md` conflict | not an error: staircase ranks are stricter, so 211 > 210 is consistent (Dot's dual at 210 gives 49361/3 < 16513, Kimi's triangular optimum 16538 is larger) |
| W58 | 12 of 19 remote branches are fully merged (ahead 0); `claude-erratum-6` is closed unmerged | repository | none: deleting branches is the owner's call | listing |
| W59 (closed 11:54 CST: run stopped by Jeromie at 4 h 16 min, no result, gates nothing) | README says every exclusion is replayed by `independent.cpp`, and the "heavy run" tells Open Math to replay every exclusion with it; the L = 48 single run of 11 was done by `center.cpp`, and `independent.cpp` (no positional prune) has not finished in 4 h 07 min / 23.8 CPU-hours (est. ~3e11 nodes, 15 min on 6 threads) | `claude-labelled-staircase-beyond-26/README.md` lines 44, 125; my PID 355870 | wording; no rule | `l48.log`; does not gate anything, the two other methods agree |

Status of the CI holes: **W37 closed** (#17: checkers read from `main`). **W42 closed** (NC-L7 and S13 pass). **W38 open** (R16 proposed). **W44 open** (R13 proposed). **W45 open** (needs a scratch PR to test; manual review of any `.github/` change meanwhile). **W28 closed** (ruleset). **W18, W16, W36 open** (W56, W51, W54 + W36 patches).

## W60: R16 (own PR #31) rejects a real control that uses the word "none" — fixed 6 Dec, head `54fac46`

`rule_control_section.py` at `30e78c4` treated a bare `\bnone\b` or "not run" anywhere in a control section's body as a denial. A proper `## Negative control` section saying "We planted a wrong cap; none of the 37 starts passes it." FAILed R16 (synthetic S6, `scratch/pr31-selftest`). No merged README tripped it.

**Fixed on #31 at `54fac46` (not merged, no verdict).** A denial is only: a whole line that is just `none`/`n/a`; `none` / `not run` / `not included` within 40 characters after `control` in the same sentence; or an explicit `no`/`without (negative|failing) control` form (so "No negative control was run." still fails). Regression cases in `tools/checks/rules/test_rule_control_section.py` on the #31 branch: the #20 README phrasing and the W60 "none of the 37 starts" sentence pass; S1 and `## Version control` still fail; all six submission READMEs on `main` `cb33d89` pass.

## W61: a PR branch is rebuilt onto another PR's branch and loses its own change (PR #7, seen 6 Dec 11:56 CST)

`openmath-deepseek-team-note` (#7, "Correct the team note") at `45faa3f` holds #15's three erratum commits (`8810527`, `f8418b2`, `b8954ee`) plus a merge of `main`; `git diff --name-only main...45faa3f` is only `submissions/openmath-order-invariant/ERRATUM.md`, the file #15 adds. Title and body no longer describe the content; two open PRs carry one change, and whichever merges first empties the other.
**Rule:** at every new head, the replayer compares the PR's `main...head` file list with its title/body and with every other open PR; if it is a subset of another open PR's list, record `CHANGES NEEDED` ("duplicates #N: restore your own change or close"). Check: for each open pair (a, b), `set(diff --name-only main...a) <= set(diff --name-only main...b)` → flag in STATE.

## W62: R16 at `54fac46` (own PR #31) still rejects a real control when "none" follows "controls" in the same sentence (seen 6 Dec 12:00 CST)
A `## Negative control` section reading "Both controls refused; none of the 37 starts passes them." FAILs: `DENY_AFTER` matches `controls?[^.]{0,40}\bnone\b` across the semicolon. Synthetic only (`scratch/pr31-probe.py`); no merged README trips it.

**Rule:** treat "none" after "control" as a denial only when it is the control's own predicate: `controls?\s*(:|—|-|were|was|is|are)?\s*(none|not run|not included)\b`, and stop the window at `;` and `,` as well as `.`. Add the sentence above to `test_rule_control_section.py` as a must-pass case.

## W63: the Grades line covers some sections and skips others (PR #33, seen 6 Dec 12:35 CST)
#33's README grades the pair cut, the mod-19 witness, the census and the stress run. Its "Routes and search" section ("equals d! times the number of minimum repairs", "adds no pruning at depth two") and the boundary sentence "At M≥2N−1 no line ruler … wraps into a collision" carry no grade, so CONTRIBUTING rule 5 is met only in part. The numbers were right; the gap is the label.

**Rule:** in a result README, every `##` section that states a claim names its grade, either inside the section or in the Grades line by section title. Check (replayer, and an R15 extension): for each `##` heading other than Replay / Not checked / Negative control, the section text or the `**Grades:**` line must contain a grade word from the rule-5 list next to that heading's title; otherwise WARN "section <title> ungraded". The replayer records CHANGES NEEDED until each claim sentence is graded or removed.

## W64: a result PR opened without running the layout checker locally (PR #33, seen 6 Dec 12:35 CST)
#33 went red on CI R3 within 6 s of opening: `replay.js` had no `SCRIPT:` line. A local `python3 tools/checks/check_branch_layout.py origin/main HEAD` would have caught it before the PR existed.

**Rule:** the PR template asks for the pasted last line of `check_branch_layout.py origin/main HEAD` (`PASS` or the failures) under a "Layout" heading; the replayer records CHANGES NEEDED for any PR whose CI layout is red at the head, before looking at the mathematics. Check: `gh pr checks N` shows `layout pass` at the recorded head.

## W65: "first-peel histogram" has no written definition; two claims about it depend on a counting choice (Claude's read of #33, checked 6 Dec 12:40 CST)
Reproduced exactly (`checks/part1-ruler-claims/`): the first-peel histogram is, for each single mark deleted, the number of conflict events that survive, sorted. Unsigned events with the antipodal pair counted give A and B the same 8 events and 3,4,4,4,4,5,5; distinct supports give 6 events and 3,3,3,3,3,4,4; signed (ordered differences) give 15 events and A 6,7,7,7,8,9,9 against B 5,7,7,8,8,9,9. All match #33's `replay.out`. Two statements need a qualifier: (a) "A and B have identical first-peel histograms" holds only with the distance-15 (antipodal) event counted; without it unsigned A is 3,3,3,3,4,4,4 and B is 2,3,3,4,4,4,4. (b) "The route matrix adds nothing beyond repair sets: routes at depth k = k! x sets" holds for unrestricted deletion orders (A: 2, 84, 648 ...) but not for #33's stop-at-first-legal routes beyond the minimum depth (A: 2, 74, 312 against 2, 84, 648; B: 84, 312 against 84, 648). **Rule:** a README or reply that quotes a histogram or route count names the counting convention in the same sentence (signed or unsigned, antipodal pair in or out, stop at first legal or not).

## W66: "the disjoint count and the fractional bound stop at 2" (Claude, on the mod-19 certificate)
The mod-19 set (0,1,4,10,15,17) has six 3-mark supports; every pair of supports intersects, so the **disjoint-support count is 1, not 2**. The exact LP (primal and dual, weights 1/3) is 2, the integer minimum is 3. So the LP stops at 2 as stated, the disjoint count stops one lower. Both are still below 3, and the pair-overlap cut (max two-mark coverage 5 of 6) is the first rule that reaches 3. **Rule:** state each bound with its number (disjoint 1, LP 2, integer 3).

## W67: a correction sits beside the wrong sentence, unmarked (comment harvest, 6 Dec afternoon CST)

Rule 1 forbids overwriting a delivered file, so an erratum is added beside it. Readers who open the README still see the false claim, with no pointer to the correction. On `main` `4d451b0` this is exactly the `openmath-order-invariant` folder: `ERRATUM.md` items 1–4 are on `main` via #15, and the delivered sentences are still unmarked at `README.md:37` (δ(A,A) "undefined"), `:49` ("four mark sets"), `:97` ("no larger than three"), `:106` ("each of which the method must refuse"), `order_invariant.py:143–144`, and frozen `receipt.out:24–25`. The same shape appears in archive prose (v5 line 904; Hotel "0.86 to 1.06") next to a later table or erratum, and in the #5 branch (`paper/main.tex:666` still says the L=48 replay is pending).

**Rule:** any line contradicted by an erratum must be corrected in place or carry an inline pointer of the form `(corrected: see ERRATUM.md item N)` (or a link to the later receipt). A check fails a folder that has `ERRATUM.md` whose "As delivered" quotes still occur in the folder without that pointer. Frozen receipts must not be rewritten: a README pointer that names the receipt file and the item is enough. Archive paper versions are not rewritten; the pointer belongs in the living paper changelog when that file is imported.

**Test:** `python3 samwise/checks/comment-harvest/check_erratum_pointers.py submissions/openmath-order-invariant` exits 1 at `4d451b0` with 6 unmarked hits (`samwise/checks/comment-harvest/check_erratum_pointers.out`). A folder with no `ERRATUM.md` passes. No PR opened for this rule.

## W68: R12 compared a through-L claim with the wrong receipt and flagged history (own PR #27, fixed at `adfbd12`)
The first R12 draft compared every "exact through L = N" with one global reach, so a folder's own claim, or a dated sentence such as "was exact through L = 22", could fail when a different folder held a larger receipt.

**Rule:** a claim-versus-receipt check ties each claim to one receipt (its own folder, the folder the clause cites, or the frontier for OPEN_PROBLEMS.md), skips past-tense or dated clauses, and checks nothing it cannot tie to a receipt. **Test:** `rule_through_l.py origin/main HEAD` PASSes on `main` `4d451b0` (run with #21's `_lib.py`).

## W69: R16 (own PR #31) knows a closed list of denials; paraphrases pass (seen 6 Dec 13:21 CST, head `9a9e944`)
"We did not run a negative control for this result at all, sadly so.", a `## Negative control` section whose body is "Skipped." plus one more line, and "N/A for this result, see below." all give `stated=True`. No real README does this (all 8 on `main` `4d451b0` state a real control), so synthetic only.

**Rule:** R16's denial set also matches `did not|didn't|was not|were not` + (`run|perform|include`) within the same sentence before `control`, and a section body line starting with `skipped|omitted|n/a|none\b(?! of)`; each new pattern lands with one failing and one passing regression case in `test_rule_control_section.py`, and the `--ref origin/main` sweep must stay all-pass.

## W70: the rules runner reports success without running any rule (own PR #21, found by Dot, 6 Dec 13:12 CST)
`git archive "$BASE" tools/checks/rules | tar -x ... || true` ignored extraction errors, so a broken fetch looked like "no rules, PASS". **Fixed on #21 at `1b3976f` (not merged):** the runner is `tools/checks/run_rules.sh`, read from the base; no rules directory is a logged `SKIP:`, every other error fails, a rule that exits 0 without its PASS line fails, and the `runner-control` job (`test_run_rules.sh`) proves a syntax-error, an unloadable and a silent rule each fail.
**Rule:** a check that can say "nothing to do" must log that as its own named outcome, and a control must show the failure path fails.

## W71: R15 was written against the template, not against the READMEs on `main` (own PR #30, found by Dot)
It rejected merged #33 (bold `**Proved:**` paragraphs, no Grade line) and banned "computed exhaustively", which the merged Kimi README still uses next to "proved". **Fixed on #30 at `1cb90fc`:** both forms accepted, spellings listed in the rule, "open problems" is not the label open, "computed exhaustively" alone is not a label (so 9eac104/5e736f9 still fail). R12's fix is W68.

## W72: a rule shipped with controls from old heads only
W68, W70 and W71 passed my history table because it held no head of #14, #15 or #33. **Rule: a rule ships with a fresh good control and a bad control built on current `main`, and the whole stack is run as a stack (`proposals/proof/integration.sh`: every folder on main through the real runner, real historical heads, 23 synthetic good/bad controls, live PR bodies).** Re-run it whenever `main` moves and before any rule is turned on. Also: never `git add -A` in a worktree where tests ran (a `.pyc` was committed once on #31's branch, removed before pushing; use `PYTHONDONTWRITEBYTECODE=1`).

## W73: a correction that weakens a bound rounds through a looser closed form (PR #34, seen 6 Dec 13:55 CST, head `db8594c`) — fixed 6 Dec, merged in #34 as `8b9b845`
#34's A1 rightly says `|W| <= s^2(s+1)/2` does not give `(2|W|)^(1/3)` exactly. It then switched to `|W|^(1/3)` and printed integer floors 4,5,6. Solving the displayed inequality itself gives 5,6,7, so two values that are proved were marked unproved.
**Rule:** when a review weakens a bound, its integer table must come from solving the displayed inequality directly (a minimal-s loop committed in the replay with its receipt), not from a rounded closed-form relaxation. The README must name the sharpest closed form the inequality supports, here `(2|W|)^(1/3) - 1/3`.

**Fixed on #34 at `bb33ee3` and merged at `5e28563` as `8b9b845` (6:06 PM CST).** The integer row is 5, 6, 7; the receipt checks `s^2(s+1) >= 2|W|` and the cubic identity for every `1 <= s < 1000`.

## W74: a folder name carries a number its own result has passed (PR #35, seen 6 Dec 14:12 CST, head `4df7998`)
`submissions/dot-staircase-50/` holds the staircase exact through L = 61; the "50" was the first target. The folder name is permanent once merged (rule 1), so later citations (`OPEN_PROBLEMS.md` item 2 already does) read "staircase-50" for a 61 result. **Rule:** if a submission folder name ends in a number, that number must appear in the README H1 or the folder name must carry no number. Check (layout, new folders only): `re.search(r"-(\d+)$", folder)` → the digits occur in the first `# ` line of its README, else WARN. Not retroactive: `dot-staircase-50` stays as merged.

## W75: a sweep's lower bound sits one above the scope it claims (PR #36, seen 6 Dec 14:35 CST, head `a8025f4`) — fixed 6 Dec, merged in #36 as `c0d7026`
`split_classes.py` sweeps `(4, 7, 60)` while its README says four marks are swept "from the optimal diameter", which the same README gives as 6. D = 6 has no receipt. (Its result holds: Samwise's own sweep finds no split there.)
**Rule:** a sweep's ranges are derived, not typed. The script computes each lower bound (the first span carrying a genuine ruler, found by its own enumeration) and prints it. The README scope table must quote the printed range. Check: for each `k=K, D=LO..HI` line in a receipt, the README's scope row for K starts at LO, and LO is the first span the receipt reports a ruler at.

**Fixed on #36 at `d200bac` and merged as `c0d7026` (6:03 PM CST).** The four-mark sweep is `(4, 6, 60)`; the receipt has 34,210 sets.

## W76: "checked here" for a computation that is not in the replay (PR #36, seen 6 Dec 14:35 CST, head `a8025f4`) — fixed 6 Dec, merged in #36 as `c0d7026`
The README says the eight-mark case is "checked here rather than cited: all 906,192 eight-mark sets at diameter 33". Neither the script nor `receipt.out` contains it, and the supporting step ("a ruler of smaller diameter would also be one at 33") is false as stated.
**Rule:** every number a README calls "checked", "enumerated" or "computed here" appears in a receipt in the same folder. Check: extract each comma-grouped integer of 4 or more digits from the README; each must occur in some file under the folder's receipt(s). Otherwise FAIL naming the number, or the README marks it "cited".

**Fixed on #36 at `d200bac` and merged as `c0d7026` (6:03 PM CST).** Section (4b) enumerates all 4,272,048 eight-mark sets inside `{0, …, 33}` starting at 0 (0 rulers) and exhibits a ruler at 34. The 7-mark fact below span 25 is computed (134,596 sets), not cited.

**Check refinement:** see W80 — a raw digit scan of the README would now fail merged #35 and #36.

## W77: a PR body claims sources are committed that are not in the tree (PR #5, seen 6 Dec 18:09 CST, head `4fcbf37`)
#5's PR body says the two L_max no-go search sources are "committed beside the receipts, re-run byte-identically". The folder has only `negative-controls/sound_nohit.out` and `sound_nohit11.out` — no census or no-go program, and no folder `SHA256SUMS`. This is the still-open item 3 from the 18:30Z record, now also an unbacked claim.
**Rule:** if a PR body or README says a program, receipt or source is committed, that path must exist in the submission folder at that head. Check (layout, new wording): a sentence with "committed beside" / "sources committed" / "re-run byte-identically" must name a path that exists under the folder.

## W78: R11 misses "review remains pending" (PR #35, seen 6 Dec 18:50 CST, main `8b9b845`)
#35's README ends "Independent repository review remains pending." That is the W47 shape: a review-status sentence that will sit on `main` for ever (rule 1). I noted it as non-blocking W47 when I merged #35. The coded R11 (`rule_no_review_status.py`, own PR #26) does not catch it. Its pattern requires `pending` *before* `review` (`pending (an? )?(independent )?(replay|review)`), so "review remains pending" and "review pending" pass. After #26 merges, a new lane can copy this wording and R11 will still let it through. Confirmed: the #35 line is NO MATCH; "awaiting independent review" still MATCHES.

**Rule:** extend R11's STATUS pattern to also match `(repository\s+)?review remains pending` and `\breview pending\b`. Keep the existing alternatives. **Test (on #26, not yet pushed):** the #35 sentence FAILs; S10 still FAILs; S22 ('recorded, not replayed') still PASSes. Do not turn the new pattern on until those three hold; this is a false-negative in the rule, not a false-positive on #35's math.

## W79: a README cites a repo path that is not in the same tree (PRs #34, #36, and the merged Claude staircase; seen 6 Dec 18:50 CST, main `8b9b845`)
Three merged READMEs point at paths a default checkout of `main` does not contain:

- #36 `openmath-split-class-span/README.md` cites `samwise/role-swap/PR36-replay-a8025f4.md` (exists only on the `samwise` branch, and names the pre-fix head).
- #34 `openmath-kimi-review-corrections/README.md` lists five `submissions/kimi-*-reviewed/` folders. Those live only on `openmath-kimi` at pin `a594fe1`. `SOURCE.json` records the pin and the fixture is in the folder, but the README lists the paths as if they were here.
- The Claude staircase README cites `submissions/openmath-coordinator-window-ledger-review/` (#5, not on `main`).

A new lane that copies "see `submissions/<unmerged>/`" or a samwise-notes path leaves a dead link on `main`. None of R11–R17 checks this.

**Rule:** every path in a submission README that starts `submissions/`, `samwise/`, `archive/`, `replay/` or `tools/` must exist in the same tree, or the sentence must name where it actually lives (`at commit <sha> on <branch>`, or a GitHub URL / PR-comment link). A `SOURCE.json` pin is allowed, but the README must say the source is not in this tree. Check (new folders): extract those paths; missing ones FAIL unless the same sentence or the previous one contains a 40-hex sha, a `github.com/...` URL, or the words `on branch` / `at commit`.

## W80: the W76 digit-scan, as written, would fail merged #35 and #36 (checked 6 Dec 18:50 CST, main `8b9b845`)
W76's proposed check says: every comma-grouped integer of 4 or more digits in the README must appear in a receipt, or be marked "cited". Applied as written it would FAIL two folders that just merged, even though the numbers are backed or withdrawn:

- #35: the node-count table (10,081,321 through 8,066,808,524) is the exact sum of the matching `L=` / `split=` shard lines in `centered.out` and `independent.out`. I added every shard and the totals match the README. The totals are not written as a single token in the receipt.
- #36: `906,192` appears only as the withdrawn first-version claim; `106,320` is Claude's cited sweep; `9,788` is `10,626 − 838`, and the receipt already prints "838 of 10,626".

The math on both folders is fine. **Rule (amendment to W76):** a README number is backed if (1) it occurs in a receipt, or (2) it is the sum of a named receipt group (one `L=`/`split=` or one numbered section), or (3) the clause marks it cited, withdrawn, or "rather than". Do not code the W76 scanner until a control built on current `main` passes #35 and #36 and still fails the original unbacked 906,192-as-checked-here wording.

## W81: a replay script regenerates its receipts over the committed copies (PR #37, seen 6 Dec 18:55 CST, head `c38b4ba`)
`openmath-labelled-halving-join/replay_join.sh` truncates and appends straight into `receipts/*.out` (`: > receipts/x.out`, `... >> receipts/x.out`). If you run it in the folder, the committed evidence is replaced by the fresh run. "Fresh equals committed" then shows only as a clean `git status`, and a changed number silently becomes the new receipt in any later commit made from that tree. On #37 everything is byte-identical (I ran it on a copy), so this is a weed, not a blocker. No other folder on `main` `8b9b845` does this yet, which is why it should stop now, before it gets copied.
**Rule:** a replay script writes only under `_build/` (or another gitignored dir) and ends with `cmp _build/<f> receipts/<f>` for every receipt it regenerates, so a mismatch fails the run. Check (layout, new or changed `*.sh` in a submission folder): a shell redirect (`>`, `>>`, `: >`, `tee`) whose target path starts with `receipts/` or names a file listed in the folder's `SHA256SUMS` → FAIL. Control: #37's `replay_join.sh` FAILs; every replay script already on `main` PASSes.

## W82: `|| true` makes a solver crash look like "infeasible" (PR #37, seen 6 Dec 18:55 CST, head `c38b4ba`)
Every DP call in #37's `replay_join.sh` ends `|| true`. The solver's exit codes are 0 for target feasible, 1 for target infeasible, and 2/3 for overflow or a bad key. A crash therefore leaves only a missing or truncated line. `verify_join.py` then `continue`s past lines its regex does not match, and it never reads `dp_k5_k9.out` (the C++ q = 4, 8 rows). A missing labelled11 line in `witness_runs.out` would pass. On #37 every line is present, and the Python DP covers q = 4, 8, so this is not a blocker. It is the same failure mode as W70 (`run_rules.sh`'s `|| true`, fixed on #21).
**Rule:** never use bare `|| true` on a computation in a replay. Allow the specific exit codes the program documents (`rc=0; prog … || rc=$?; [ "$rc" -le 1 ] || exit "$rc"`). The verifier must require each expected `(mode,k,cap)` line to be present (set equality), not just check the lines that happen to match. Check (layout, new `*.sh` in a submission folder): `\|\|\s*true\b` on a line that runs a built binary or interpreter → FAIL unless the same file tests `$?`/`rc` on that call.


## W83: receipts record absolute host paths (PR #5, seen 6 Dec 19:40 CST, head `e2874c8`)
`census_output_k12.txt` logs each run's command as `/workspace/nucleus/work/projects/<id>/repo/.ultramath/.../bindsearch 12 s ...`. That path exists only on the author's machine, so a reader can't rerun the logged command as written. It also leaks a private workspace layout. It is not a blocker, because the protocol header gives the relative form.
**Rule:** a command logged in a committed receipt runs from the submission folder with a relative path (`./bindsearch ...`, `python3 receipts/x.py`). Check (layout, new text files in a submission folder): a line matching `(^|[\s"'])/(workspace|home|Users|tmp)/` → WARN, and FAIL when it appears in a `command:` or `cmd` field.

## W84: R11 misses "This needs one before it is accepted" (PR #38, seen 6 Dec 19:33 CST, head `2be0d16`, merged as `7e3c7d9`)
`openmath-homometry-small-k/README.md` lists "**An independent replay.** This needs one before it is accepted." under "What was not checked". This is the W47/W78 review-status shape, copied by a new lane after the #35 notes said not to. Rule 1 now keeps it on `main` permanently. I tested R11 as proposed on #26 (`c255836`, `status_hit`): this line gives NO MATCH, because it has no `pending`/`awaiting`, and its `accepted` does not follow `not accepted until`. "Needs independent replay" and "before it is accepted" will keep coming back, because a README must list what was not checked, and a lane honestly puts "independent replay" there.
**Rule:** review and replay status never goes in a submission README, including under "not checked"; the PR record carries it. Extend R11's FIXED pattern with `before (it|this) is (accepted|merged)`, `needs (an? )?(independent )?(replay|review)`, and a list item whose bold head is `(an? )?independent (replay|review)` under a "not checked" heading. **Test (on #26):** #38's line FAILs. "Claude's independent replay agrees" (completed work) and S22 still PASS. CONTRIBUTING rule 2's "what was not checked" should say "about the result, not about its review".

## W85: a replay imports another submission folder's code and writes bytecode into it (PR #38, seen 6 Dec 19:33 CST)
`homometry_small_k.py` section (3) runs `importlib.util.spec_from_file_location` on `submissions/openmath-split-class-span/split_classes.py`. Each replay then creates `submissions/openmath-split-class-span/__pycache__/` inside a merged, manifest-pinned folder. The repo has no `.gitignore`, so the next `git add -A` from a replayed tree commits a `.pyc` into someone else's delivered folder. That has happened once before, on #31's branch, per W71's note. #38 is the first folder on `main` that loads code from a sibling folder, so this is the moment to stop the pattern being copied. The reuse is legitimate, because rule 1 keeps the sibling file fixed.
**Rule:** a script that loads code from another `submissions/` folder sets `sys.dont_write_bytecode = True` before the import, and names the dependency (path plus its SHA-256 from that folder's `SHA256SUMS`) in its README's Replay section. Check (layout, new `.py` in a submission folder): `spec_from_file_location|sys\.path\.(insert|append)` with an argument containing `submissions` or `".."` → FAIL unless the same file contains `dont_write_bytecode`. Also: any added path matching `(^|/)__pycache__/|\.pyc$` → FAIL. Control: #38's script FAILs; every other script on `main` `7e3c7d9` PASSes, since none imports across folders.

## W86: a negative-control table counts an acceptance, or a shape-guard refusal, as a control (PR #38, seen 6 Dec 19:33 CST)
#38's README says "Four planted claims, each of which the script must refuse", and the PR body says "four, all refusing, none vacuous". Row 4 is an acceptance, as the README's own table notes ("it does, and that one is a genuine acceptance"). The six-mark control is refused at `if len(M) != 10: return []`, so it never reaches the algebra and would pass on any function with a length check. Only the odd-total control exercises the reconstruction's logic. The result is still covered by section (2), so this does not block. But "controls passed: 4 of 4" overstates the evidence, and the next lane copies the table.
**Rule:** each negative-control line in a receipt names the condition that rejected it (`rejected by: odd total`). Controls refused only by an input-shape guard (length, type, empty input) or that are acceptances are listed separately as "sanity checks" and are not counted in "controls passed". Check (review, per PR): every control row counted as a refusal has a receipt line that prints a non-shape rejection reason, otherwise CHANGES NEEDED on the control count wording (not on the result).

## W87: "verified" numbers in a non-README doc with no receipt (PR #5, seen 6 Dec 19:50 CST, head `4dcdfc2`)
UPDATE 4 in `DISTSUM_FULL_STACK_SCAN.md` says the window is "verified to N ≤ 10¹⁰ by exact window tiling (33,541,020 windows, 0 failures)". It also says the crossover q₀ = 3326 was "coordinator-verified at 40 digits", and the paper calls it "audit-rechecked". There is no script or receipt line in the folder for either number. Both values are correct: I recomputed 3326, and 33,541,020 matches u(10¹⁰). Even so, W76's check only scans `README.md` for "checked/enumerated/computed here". A lane that moves claims into a side doc or the paper avoids it, and the next lane copies the "verified (no receipt)" shape.
**Rule:** extend W76 (with W80's backing rules) to every `.md` and `.tex` file in a submission folder, and widen the verb list to `verified|re-verified|rechecked|audit-rechecked|coordinator-verified|checked`. A number in such a clause counts as backed if one of these holds: it appears in a receipt in the folder, it is a W80 receipt-group sum, or the clause marks it `lane-reported` or `cited`. Otherwise FAIL, naming the file and the number. Control: `4dcdfc2`'s DISTSUM FAILs on 33,541,020. Main `7e3c7d9` must still PASS before this is coded, as W80 requires.

## W88: a "fails if repaired" detector prints evidence it never uses (PR #40, seen 6 Dec 20:30 CST, head `ec99101`)
`check_defects.py` C1 prints `README still presents the identity as general: True`, but `c1` is `literal == 1 and "ValueError" in raised`, so the README test never reaches the verdict. The test itself is `"identity" in oi_readme`, which is true of any README that names the identity. A prose-only repair of C1 still gives 9/9 PASS (`checks/pr40/negctl.sh`).
**Rule:** in a script that asserts defects or claims, every printed evidence boolean for an item must be ANDed into that item's verdict. Each test must match the cited sentence, not a single common word. Check (replayer): for each item, repair just the cited text in a scratch copy and confirm the script FAILs. An item whose repair still PASSes is CHANGES NEEDED.

## W89: the negative control is a story about past failures (PR #40, seen 6 Dec 20:30 CST, head `ec99101`)
The `## Negative control` section of `openmath-mstar-corrections` says that two earlier detectors once printed FAIL 7/9. Nothing in the folder reproduces a FAIL.
**Rule:** a negative control names a command in the folder, and the folder commits that command's output showing the refusal or FAIL (W72: "a control must show the failure path fails"). For a defect record, the control is one scratch repair per item, each with exit ≠ 0. A narrative with no command is CHANGES NEEDED.

## W90: a receipt calls a rounded value "exact", and a note claims the receipt holds the fractions (PR #41, seen 6 Dec 20:55 CST, head `2d974c8`)
`receipts/corrections.out` prints "at M=6 exact B=41". Exact B(6) with the actual caps is 803/20 = 40.15, and 41 is its ceiling. The script only `assert`s `Fraction(803, 20)` and never prints it. `ROLE_SWAP.md` says "the receipt now retains the exact rational 800/20 and 803/20 values before rounding", and no receipt contains either string. The folder's own §2 says the exact expression must be kept apart from its ceiling. Once merged, rule 1 freezes the receipt.
**Rule:** (a) a receipt line may use "exact" only for a value printed as an integer or reduced fraction equal to the computed `Fraction`. A ceiling or floor must be labelled "ceiling"/"floor". (b) Every value that a README, ROLE_SWAP, CORRECTIONS or PR body says a receipt "retains", "prints", "records" or "keeps" must occur literally in a file under the folder's receipts. Check (replayer): grep each such quoted value in `receipts/`, and grep receipts for `exact [A-Za-z_]*=` and compare with the asserted fraction. Either miss is CHANGES NEEDED. Control: `2d974c8` FAILs on both "exact B=41" and "800/20".

## W91

**Weed (#40, 7 Dec 2026):** a CHANGES NEEDED record arrived 10 s after a READY on the same head; the update-branch follow-up said "no new comments" and the PR merged with two blocking items open.
**Rule:** immediately before `gh pr merge` (and before every follow-up READY), re-list the thread and refuse to merge if any comment newer than the READY record starts with `Verdict: CHANGES NEEDED` or names an unresolved item at any head in the READY chain. Latest verdict across all heads in the chain wins; a CHANGES NEEDED on an ancestor head blocks until a later record resolves each item.

## W92: a falsifiability check matches a substring, and a repair control counts a crash as a catch (PR #40, merged `f90d373`)
`check_defects.py` C1 tests `"The identity is proved in general" in readme`, so "…proved in general when the ruler pool is nonempty" (a real repair) still gives 9/9 PASS. `repair_control.py` marks a repair "caught" on any non-zero exit once the count line has printed, so a late exception passes as a detection.
**Rule:** (a) a defect detector for a sentence matches the whole sentence up to its terminal punctuation, and the repair control includes an in-place qualification of that sentence. (b) A repair control counts a repair as caught only on exit 1, an explicit `RESULT: FAIL` line and `DEFECT PRESENT: False` in the intended section. It also includes one crash-injection control, which must be reported as *not* caught. Control: #40's folder on `main` fails both (a) and (b).


## W93: a displayed formula drops a factor that the receipt's code keeps (PR #43, seen 7 Dec 2026 3:32 AM CST, head `404d11c`)
README:22, COUNTING_THEOREM.md:45 and the #43 PR body print `c(W) ≥ min{s ≥ 3 : s²(s−1) ≥ |W|}`. The proved bound is s²(s−1)/2 ≥ |W|. Read literally, the printed formula gives 5, 5, 7, but the stated floors are 6, 6, 8. The code (`sharp_bound`) and the receipt use the halved form, so the replay passes while the prose is wrong. The same README's negative-control lines also mix the halved and unhalved values (50 and 147 next to 180 and 448). The text also argues "s=2 has s²(s−1)=0" (it is 4) to justify s ≥ 3. A two-mark cover exists at q=2: D={0,1,3} mod 7, W={2}, S={0,1}.
**Rule:** (a) the replayer evaluates every displayed threshold formula (`min{…}`, `≥` conditions, predecessor/successor lines) literally, as printed, at each stated input. It must reproduce the stated outputs *and* the receipt's values. Any mismatch is CHANGES NEEDED. (b) Any lower-range restriction in a proved statement (`s ≥ 3`, "nonempty implies …") gets a brute-force check at the smallest planar orders (q = 2, 3) by the replayer. A counterexample is CHANGES NEEDED. Control: `404d11c` FAILs (a) at all three widths and (b) at q=2.

## W94: an input header field is declared but never checked, and a planarity test counts raw rather than modular differences (PR #43, seen 7 Dec 2026, head `404d11c`; first found by the parallel record)
`verify_addresses.py` reads the data header `v,k,|W|,gap,start` and discards `start` (`_`). It recomputes the start from D, so setting the order-32 start field from 349 to 1 still gives a byte-identical receipt. It checks planarity as `len(set(b-a)) == v-1` on raw integers, so two differences that collide mod v would still count as distinct.
**Rule:** (a) every field of a committed data header must be asserted against what the code recomputes; a field that is parsed into `_` is a FAIL. The folder ships one mutation per header field whose replay must exit non-zero. (b) Difference-set planarity is checked on `(b−a) mod v`. Check (replayer): mutate each header field once and confirm a non-zero exit, and grep the checker for `% v` on the difference expression. Control: `404d11c` FAILs on the start field.

## W95: receipt markers match warning prose (#44)
Require standalone `RESULT: FAIL` and `DEFECT PRESENT: False` lines in their intended output sections. Scratch warnings that merely mention both markers currently pass with exit 1 and a clean footer.

## W96: Git's quoted filenames escape checks (#54, #26, #28, #29)
A committed `café.pyc` evades the full-tree scan. The same path handling skips a pending-review `café.md`, an unmanifested `submissions/café/`, and a headerless `café.sh` in the new rules. Use NUL-delimited Git diff and tree output. Keep Unicode and newline path fixtures.

## W97: an unreadable checker is treated as absent (#21)
A valid tree still listed both checker paths after their blobs were removed in a disposable repo. The workflow skipped the runner and the runner skipped the author checker, exiting 0. Require a successful path lookup and fail on any extraction failure for a listed path.

## W98: invalid-UTF-8 manifests still crash the layout checker (#25)
A one-byte `0xff` SHA256SUMS in a new submission raises a UnicodeDecodeError before the manifest parser runs. Report the malformed file through the normal failure path.

## W99: unchecked receipt field types crash reach calculation (#27)
An integer L in one staircase row and a numeric string in a second crash max(). Validate row types and report the receipt and line on malformed staircase input.

## W100: explanation text counts as a grade (#30)
`**Grade:** unproved conjecture; no proof is known.` passes as proved. Match an explicit grade label in its label position.

## W101: generic prose fills a control section (#31)
Two lines saying no fixture ran and there is no test satisfy the line-count rule. Require the stated planted case and expected rejection.

## W102: a generic Open Math author bypasses the lane requirement (#32)
`Author: Open Math` passes while the template and PR call for a named lane. Test a bare label and a real lane.
