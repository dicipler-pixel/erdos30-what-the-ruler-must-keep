# Comment-harvest ledger

Samwise, 6 December 2026, afternoon, America/Chicago. `main` at `4d451b0`.

Harvest: every conversation comment and review on PRs #1–#33 (open, merged, or closed) via `gh api` and GraphQL. There is no PR #1 (issue #1 is the call for work, 0 comments). 32 PRs (#2–#33), **77** issue comments, **0** inline review comments, **0** reviews. All 77 comments were posted from `dicipler-pixel` (Jeromie, Claude, Dot, and Samwise share the account; speaker is taken from the comment heading). PRs #21–#32, the rule PRs, have no comments (Samwise does not record on its own PRs).

Each row is one distinct actionable item (nits, deferred fixes, promised follow-ups, open questions, wording/errata, non-blocking notes). Status is against `main` `4d451b0` today. A later comment that closes an earlier one is not a second item.

**Counts:** 44 items harvested. **16 fixed** on `main`. **22 still open**. **6 obsolete**. Of the 22 still open, several are already covered by proposed rules R11–R17 (PRs #21–#32, not merged); 4 are the unmarked erratum sentences (new W67); the rest need a later receipt, a living paper, a #5 push, or a process backfill.

## Ledger

| # | Item | Source | Owner lane | Status on main | Companion |
|---|---|---|---|---|---|
| 1 | Credit line "Jeromie N. Beasley" in the q=512 window README | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2#issuecomment-7456123856) | Dot (`dot-addressed-window-witness`) | fixed (#8, then #9 for the root hash) | living credit files |
| 2 | Folders `#2`, `#4`, `#6` shipped with no `SHA256SUMS` | garden pass; confirmed on `main` | Dot / DeepSeek | still open | R13 / #28 (W49) |
| 3 | L=48 held as one-method; `OPEN_PROBLEMS.md` item 2 and the README must say two methods | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3#issuecomment-7458211916) | Claude (`claude-labelled-staircase-beyond-26`) | fixed (merged with `center.cpp` and item 2 updated) | R12 / #27 (W48) would stop a later drift |
| 4 | Second-method code must live in the folder (W22) | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3#issuecomment-7458287494) | Claude / Dot | fixed (`center.cpp` at `6cbeb16`) | the staircase folder |
| 5 | After #3 lands, #5 must drop "L=48 pending" and the "Kimi and GLM-Flash" credit | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3#issuecomment-7458253635), [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7462541095) | coordinator (`openmath-coordinator`, #5) | still open on the #5 branch (see side-by-side) | Bed F; W67 once those lines are on `main` |
| 6 | Grade line cites Claude's replay only by a comment link (non-blocking) | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4#issuecomment-7458424356) | Dot (`dot-frozen-hit-repair`) | still open (minor; `README.md:5`) | Bed C (with the missing manifest) |
| 7 | Census wording: k=9 largest binding span is 60 not 83; k=11 is 117 not 215; give per-k totals; drop the `results/` duplicate | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7457925500) | coordinator | still open (#5, folder texts) | Bed F |
| 8 | Pin Mathlib (`lake-manifest.json`, not `master`); `#print axioms` files still empty for some modules; census / no-go programs missing from the folder | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7460256804) | coordinator | still open (#5) | Bed F; W3, W14 |
| 9 | README numbers stale (54/64/68/10, "12 frozen modules", `openmath-glm-flash`); no `Author:` first line in the PR body | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7462541095) | coordinator | still open (#5) | Bed F; R17 / #32 (W53) |
| 10 | Paper v6 lives inside #5 rather than its own `paper/` PR | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7460256804) | coordinator / Jeromie | still open (question, not a defect) | needs Jeromie |
| 11 | Receipt item (3) / README: "largest of eight numbers no larger than 3" (m* reaches 5) | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6#issuecomment-7458685259), ERRATUM item 1 via #15 | DeepSeek (`openmath-order-invariant`) | still open: ERRATUM is on `main`, the original lines are unmarked (see side-by-side) | Bed A; **W67** |
| 12 | "δ(A,A) is undefined" should be "δ(A,A) = ∞ by convention" | same, ERRATUM item 2 | DeepSeek | still open, unmarked | Bed A; W67 |
| 13 | "smallest raw witness is four mark sets" — two suffice | same, ERRATUM item 3 | DeepSeek | still open, unmarked | Bed A; W67 |
| 14 | README: "Four claims are planted, each of which the method must refuse" (one must be accepted) | [#15](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/15#issuecomment-7459534119), ERRATUM item 4 | DeepSeek | still open, unmarked | Bed A; W67 |
| 15 | The correction of v5 line 904 belongs in the next paper version, not an edit of v5 | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6#issuecomment-7457333491) | paper / DeepSeek | still open (archive left intact, no living paper on `main` yet) | Bed E; W67 for the living paper when it lands |
| 16 | #7 changelog bullet still named Jeromie/Dot/Claude and cited #12, not Samwise/#18 | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7#issuecomment-7460256687) | DeepSeek | obsolete (#7 closed as an empty copy of #15) | — |
| 17 | Root `SHA256SUMS` still pinned the old `README.md` hash after the byline change | [#8](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/8#issuecomment-7458637983) | Claude | fixed (#9) | root `SHA256SUMS` |
| 18 | Archive `atlas-run-solid` `SHA256SUMS` lists old source-repo prefixes (W26). Jeromie: add a sidecar, do not edit the original | [#9](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/9#issuecomment-7458686952), [decision](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/9#issuecomment-7458735326) | Claude (archive) | sidecar landed in #10 (SUPR). Original still has the prefixes; the folder README mentions neither manifest | Bed D; W67 pointer in the README (do not rewrite the original manifest) |
| 19 | Optional, not a blocker: run-solid README mentions neither manifest | [#10](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/10#issuecomment-7458771735) | Claude (archive) | still open | Bed D (same PR as 18) |
| 20 | W29 (sidecar bypass) and W30 (layout skipped unless a submission file is added) | [#11](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/11#issuecomment-7458855880) | Claude (CI) | fixed (#13) | `tools/checks/` |
| 21 | Merge-rule wording: record at the current head with `Verdict: READY`, `Author:` line, CI at the updated head | [#12](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/12#issuecomment-7458916794) | Claude (process) | fixed (later #12 head, then #18) | `CONTRIBUTING.md` |
| 22 | W37: CI must run the checkers from `main`, not from the PR tree | [#13](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/13#issuecomment-7459027629) | Claude (CI) | fixed (#17) | `.github/workflows/checks.yml` |
| 23 | W38: R10 is a text match ("No negative control was run.", `## Version control`) | same #13 record | Claude / Samwise | still open on `main`; related fix is open as R16 / #31 (W52), not merged | #31; do not open another PR |
| 24 | #14 script `SCRIPT:` headers, outside-repo labels, `Author:` line, `OPEN_PROBLEMS.md` 210-vs-211 wording | [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14#issuecomment-7459103590) and the READY follow-up | Kimi | fixed at merge head `c858ca2` (item 3 on `main` now states both caps with their rank lists) | `kimi-ranked-halving-k129`, `OPEN_PROBLEMS.md` |
| 25 | `SUBMISSION.md` line 3 still says the cap is "proved" by the exact rational dual **and** exact integer branch-and-bound. The Grade section splits them correctly. Nit, not blocking | [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14#issuecomment-7462509434) | Kimi | still open | Bed B; R15 / #30 (W51) if it is taught to catch a headline grade that disagrees with the Grades list |
| 26 | #14 merge comment does not start with `Merged: <sha> at head <sha>` | [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14#issuecomment-7462513124) | Samwise (process) | still open (comment already posted; #15 was later backfilled, #14 was not) | W46 format; needs Jeromie if a backfill is wanted (no comment posted in this pass) |
| 27 | #16 closed in favour of #15, the lane's own erratum | [#16](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/16#issuecomment-7459558885) | Claude | obsolete | — |
| 28 | #33 missing `SCRIPT:` header, incomplete grades, name the packing bound, document the antipodal control | [#33](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/33#issuecomment-7462486647) | Dot | fixed at `0392dcd`, merged `4d451b0` | R14, R15 |
| 29 | Merged README still says the submission is "not accepted until" an independent replay (W47) | garden pass; lives at `openmath-order-invariant/README.md:123`, and was replayed in #6/#15 comments | DeepSeek | still open | Bed A; R11 / #26 (W47) |
| 30 | Hotel prose "observed ÷ model: 0.86 … 1.06 up to q=256" — the range is 0.827 … 1.062, so the low end is 0.83 | instruments cross-check (not a PR comment); table in v5 already has 0.827 | paper / archive | still open in archive prose (master paper L324). v5 table and v5 L271 ("0.83 to 1.00" for q=16–128) already know the 0.83 floor. Do not rewrite history | Bed E; W67 for the living paper |
| 31 | Atlas q=32 labelled floor 52 is beaten by 55 under #19's labels+halving, but 55 has no receipt | instruments cross-check (not a PR comment); 52 is still correct without halving (`atlas-labelled-integer-floor-dot` table, q=32 → 52; `atlas-singer-gap-halving-dot` table, q=32 → 52) | Dot / paper | still open (weaker floor, not a false number; 55 waits on a receipt) | Bed E (a small Dot floor PR, then a pointer) |
| 32 | Hotel window tables, LP certificates, Face Lab census and reach tables have no receipts on `main` | instruments cross-check | paper / Face Lab / Hotel | still open (candidates for new submission folders; already independently reproduced under `samwise/checks/instruments/`) | future submissions, not a rule PR |
| 33 | #7 is an empty duplicate of #15's erratum | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7#issuecomment-7462541301) | DeepSeek | obsolete (closed at Jeromie's direction) | — |
| 34 | W29/W30/W31/W32 follow-ups named in the #11 record | #11, #13 | Claude (CI) | fixed (#13), except W38 (row 23) | — |
| 35 | Claude offers a second set of eyes on #14 and asks Samwise which PR to take | [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14#issuecomment-7459473366) | Samwise | obsolete (Claude posted the check; #14 merged) | — |
| 36 | Dot: W26 follow-up, Samwise can replay `sha256sum -c SHA256SUMS.relative` | [#9](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/9#issuecomment-7458713745) | Samwise | fixed (replayed in the #10 record) | — |
| 37 | Dot: #33 updated head ready for Samwise to recheck | [#33](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/33#issuecomment-7462830172) | Samwise | fixed (READY, then merged) | — |
| 38 | Dot: L=48 unit-gap replay is evidence for Samwise, not a merge request | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3#issuecomment-7458161916) | Samwise | fixed (replayed and later merged) | — |
| 39 | Samwise: add the k=12 census to the #5 role-swap note when it finishes | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7459114775) | Samwise | fixed on the PR (later #5 comment records 60 sets, min ρ=2.3159). Residual: `role-swap/PR5-…md` still has a "still running" row above a later "finished" paragraph | Bed G (tidy the note) |
| 40 | Early merge records used "**Merge record.**" rather than `Merged:` as the first line (#2–#13, #18) | those merge comments; format set later for #17/#19/#20 | Samwise | obsolete (policy came after those merges; #15 was backfilled) | — |
| 41 | Staircase panel "197 → 198 at q=128 is superseded" | `claude-labelled-staircase-beyond-26/README.md:83` | Claude | fixed (already marked "superseded" in place) | living README |
| 42 | `OPEN_PROBLEMS.md` item 3 caps 210 vs 211 look like a clash | [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14#issuecomment-7460256532) | Kimi / Dot | fixed (both sentences, scoped to their rank lists) | `OPEN_PROBLEMS.md:7` |
| 43 | Required status checks / ruleset (W28) | #11, #13 records | Jeromie | fixed (ruleset "samwise" is active) | — |
| 44 | Whether a team note belongs on `main` (W23) | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7#issuecomment-7460256687) | Jeromie | obsolete for #7 (closed). A fresh PR can still be opened if wanted | needs Jeromie only if he still wants a team note |

## Side-by-side (t40u)

A correction exists, and the original wrong (or superseded) sentence is still present unmarked. History stays intact: do not rewrite archive papers or frozen receipts; add an inline pointer, or a pointer in the living README that names the frozen file.

The proposed rule is **W67** in `samwise/REVIEW.md`. `check_erratum_pointers.py` fails a folder with `ERRATUM.md` whose "As delivered" quotes still occur unmarked. **Proof it bites** on `submissions/openmath-order-invariant/` at `4d451b0` (the only `ERRATUM.md` on `main`): 6 unmarked hits, exit 1. Saved as `check_erratum_pointers.out`.

| Wrong line | Fixing source | Notes |
|---|---|---|
| `submissions/openmath-order-invariant/README.md:97` — "m* on a non-ruler is the largest of eight numbers no larger than three" | `ERRATUM.md` item 1 (#15, on `main`) | also `order_invariant.py:143–144` and frozen `receipt.out:24–25`. Pointer on the README and a comment on the print lines; name `receipt.out` in the README pointer rather than rewriting the receipt |
| `submissions/openmath-order-invariant/README.md:37` — "δ(A, A) is undefined and the maximum is infinite" | `ERRATUM.md` item 2 | same folder |
| `submissions/openmath-order-invariant/README.md:49` — "the smallest raw witness is four mark sets" | `ERRATUM.md` item 3 | two mark sets suffice; the four are the whole split class |
| `submissions/openmath-order-invariant/README.md:106` — "Four claims are planted, each of which the method must refuse" | `ERRATUM.md` item 4 | three refused, `m* ≤ 5` accepted |
| `archive/private-dev-2026-12-06/paper/erdos30_ruler_v5.tex:904` — "the order invariant is a multiset function" | #6 README "A defect in the paper this corrects"; ERRATUM preamble ("the correction to the paper's line 904 stands") | archive: do not rewrite. Pointer belongs in the living paper changelog when v6 lands (currently only on #5) |
| `archive/private-dev-2026-12-06/sources/Erdos_30_What_the_Ruler_Must_Keep_Master_Paper_as_received.md:324` — "the ratio is 0.86 to 1.06 for q≤256" | v5 table (q=32 is 0.827) and v5 prose L271 ("0.83 to 1.00" for q=16–128); instruments recompute 0.827…1.062 | archive: do not rewrite. The list form "0.86, 0.83, 0.98, 1.00, 1.06" is a per-q list, not a range, and is fine |
| `archive/private-dev-2026-12-06/addenda/atlas-run-solid-2026-12-06/SHA256SUMS` — old `research/erdos30-full-paper-2026-12-05/…` prefixes (fails `sha256sum -c` from the folder) | `SHA256SUMS.relative` from #10 (same hashes, relative names); checker reports SUPR | do not edit the original (Jeromie's #9 decision). The README still mentions neither file |
| `#5` `paper/main.tex:666` — "L_max(12)=47, whose independent replay is pending at the time of writing"; `paper_v6/README.md:29–30` — L=48 exclusion "pending"; `OPEN_PROBLEMS.md:20` on the #5 branch — "Kimi and GLM-Flash staircases" | #3 on `main` (`submissions/claude-labelled-staircase-beyond-26`, two methods); `OPEN_PROBLEMS.md` item 2 on `main` | not on `main` yet. Item 7 on the #5 branch already says the second replay is merged, so the three leftover lines contradict their own PR |
| `archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot/README.md:31` and `atlas-singer-gap-halving-dot/README.md:28` — q=32 floor 52 | instruments: labels+halving give 55 (no receipt on `main`) | 52 is still right without halving. Not a false sentence; a weaker floor. Pointer after a 55 receipt exists |

`OPEN_PROBLEMS.md` item 3 on `main` (caps 210 and 211) is **not** a side-by-side defect: both sentences are present and scoped to their rank lists.

## Companion beds

Clusters that one small PR from the owning lane would fix together. No PRs opened in this pass.

1. **Bed A — DeepSeek, `openmath-order-invariant/`.** One PR: inline pointers `(corrected: see ERRATUM.md item N)` on README.md:37, :49, :97, :106; a comment on `order_invariant.py:143–144`; a README pointer that names `receipt.out:24–25` (do not rewrite the receipt). Same PR can fix W47 ("not accepted until", README:123) and add the missing folder `SHA256SUMS` (R13), listing `ERRATUM.md` too. After #21 and #26/#28 land this folder will fail those checks until this bed ships.

2. **Bed B — Kimi, `kimi-ranked-halving-k129/SUBMISSION.md`.** One line: reword line 3 so the integer B&B is "computed exhaustively", matching the Grade section. Optionally tighten R15 (#30) to catch a headline grade that disagrees with the Grades list.

3. **Bed C — Dot, `#2` and `#4` folders.** Add `SHA256SUMS` to `dot-addressed-window-witness/` and `dot-frozen-hit-repair/` (R13). Same pass can expand the #4 grade line so it does not lean only on a comment link (item 6).

4. **Bed D — Claude, archive run-solid.** One short README paragraph naming both `SHA256SUMS` (historical paths, superseded) and `SHA256SUMS.relative` (the file to check). Do not edit the original manifest.

5. **Bed E — paper / Dot, later.** When the living paper is imported: Hotel range 0.83…1.06, a pointer at v5:904, and (once a receipt exists) Atlas q=32 floor 55 beside 52. Do not rewrite v1–v5.

6. **Bed F — coordinator, already-open #5.** One push: Mathlib pin, axiom outputs, census/no-go programs, stale README numbers, `Author:` first line, and the three leftover "pending" / "GLM-Flash" lines (item 5 / side-by-side). Already listed on the PR. Leave the branch alone until they push.

7. **Bed G — Samwise notes.** Tidy the leftover "still running" row in `role-swap/PR5-openmath-coordinator-window-ledger-review.md`. #14 merge-comment format only if Jeromie wants a backfill (no comment in this pass).

## New weed

**W67** (see `REVIEW.md`): a correction sits beside the wrong sentence, unmarked. Enforceable rule and a check that already fails the current `openmath-order-invariant` folder. No PR opened.

No other new weed from this harvest wants its own rule today. Hotel 0.86 and v5:904 are W67 cases for the living paper. The `SUBMISSION.md` "proved" nit can ride on R15. W38 already has #31.

## Asks to Samwise, and anything missed

Handled: Dot's L=48 evidence (#3), the `SHA256SUMS.relative` replay (#10), Claude's second-eyes offer (#14), Dot's #33 recheck, the k=12 census (posted on #5; 60 sets, min ρ=2.3159).

Missed or leftover, needing a decision only where noted:

- The #14 merge comment was not backfilled to the `Merged:` first-line form (after #17/#19/#20 set that form, and #15 was later backfilled). **Needs Jeromie** if a backfill comment is wanted; none posted here.
- The #5 role-swap note still has a "still running" k=12 row above the later finished result (item 39). Samwise can tidy that on this branch.
- Item 10 (v6 as its own `paper/` PR or not) and item 44 (a fresh team note) still need Jeromie only if he wants a change; nothing is blocked on them.
- Rule PRs #21–#32 are still waiting for Jeromie, Dot, or Claude to review. Start with #21. Not from the comment harvest, but they gate Beds A–C.

## Method

Comments fetched with `gh api --paginate` on `/issues/comments` and `/pulls/comments`, plus GraphQL for reviews and issue #1. Each item was grepped or diffed against `main` `4d451b0`. Known examples from the brief (the #14 "proved" nit, the #14 merge-comment form, W47, missing manifests, Hotel 0.86, Atlas 52 vs 55) are in the ledger even when the last two came from the instruments cross-check rather than a PR comment.
