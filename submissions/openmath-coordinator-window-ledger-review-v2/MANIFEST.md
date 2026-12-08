# The window-ledger campaign review, revision 2 (R1 repackaging)

Author: Open Math (coordinator lane)

**What this is.** The coordinator lane's post-merge work record, repackaged per
CONTRIBUTING rule 1 ("never overwrite a delivered file; a revision gets a new
versioned name, a new folder"). The first version of this review was delivered
on main via PR #5 (merge head `c0a4c41`). The work continued — DISTSUM UPDATEs
4–11, the k=12 census completion through the staircase cap 162, the first k=13
binding census and its completion, two audit-swarf corrections and one erratum
withdrawal — and those commits had modified delivered files in place. This
folder is the R1-compliant form of that delta: **every file this revision
touches lives here, at its delivered relative path; the delivered folder
`../openmath-coordinator-window-ledger-review/` stays byte-for-byte as
delivered** (restored to main's state, including the PR #42 erratum pointer and
the PR #56 k=12 recovery, which were merged to main after this branch's last
sync).

**Files in this revision** (paths relative to `../openmath-coordinator-window-ledger-review/`, except OPEN_PROBLEMS.md, which sits at the repository root):

| File | Status | What changed |
|---|---|---|
| `OPEN_PROBLEMS.md` (repo root) | revised | Item 2: the staircase frontier moves to L = 62 (14 gaps first forced there, audit-swarm ANGLE 1). Item 8: kill-direction corrections — survivors 152 (not 151), the end-only-W lemma with frontier rhos, the jammed-end end-pair minimum 0.5952 (the first-audited 0.4472 is unattainable), audit scoping conditional on L_max(18) ≥ 101. Three-way merged with main's erratum pointer and k=12 follow-up (both preserved). |
| `DISTSUM_FULL_STACK_SCAN.md` | revised | UPDATEs 4–11 in full: the cap formula and tightness, the kill-direction audit (end-only-W lemma, survivors 152), ANGLE 7 (profile-only no-go; binding-is-WLOG at k=8,9), the k=13 census UPDATEs 8–10 (54 sets at 106..136; theorems closing 200..223), and UPDATE 11 (census complete: 173..190 and 191..199 empty by enumeration + spot-check; L_max(13) = 60 exactly, open range q ≥ 14; the mirror-parity and insertion-saturation facts; the UPDATE 10 table erratum withdrawn). |
| `README.md` | revised | Points at the new UPDATEs and the corrected jammed-end figures. |
| `lean/BUILD.md` | revised | Audit finding: the axiom expectation is per-module, not a blanket exactly-three. |
| `negative-controls/README.md` | new | The negative-controls folder's own README (claims, scope, what was not checked). |
| `negative-controls/as-run-source-hashes.txt` | new | Source hashes as actually run for the audit reruns. |
| `negative-controls/SHA256SUMS` | revised | Rebuilt over the revised receipt set. |
| `negative-controls/bindsearch.c` | revised | As-run revision used for the census completions (L_max(13) cap arithmetic). |
| `negative-controls/census_output_k8.txt` … `k12.txt` | revised | k=12 census receipt completed through the staircase cap 162 (spans 157..162 zero-solution transcripts); the k=8..11 receipts re-emitted by the same as-run binaries. |
| `negative-controls/sound_nohit.c`, `sound_nohit11.c` | revised | AUDIT 2: all 46 initial gaps of the 11-mark no-go freshly executed; duplicate SCRIPT marker removed. |
| `paper/main.tex` | revised | The review paper carries the same corrections as item 8 (end-only-W lemma figures; the 0.5952 end-pair-minimum correction recorded, not silent). |

**Where the k=13 census receipts live.** The k=13 per-set receipts (54 sets at
106..136; the 16 at 137..155; the 6 at 156..172; the emptiness runs 173..223)
are recorded in `DISTSUM_FULL_STACK_SCAN.md` UPDATEs 8–11 with exact witnesses
and node counts; the raw per-span transcripts and per-set SOL lines live in the
census swarms' record directories (`.ultramath/smxczwaad/`, `.ultramath/
smxczwa7u/`, `.ultramath/smxdcna2d/`). **Addendum (8 Dec):** the consolidated
per-span export now ships as `negative-controls/census_output_k13.txt` — all
118 spans of 106..223, each marked ENUMERATED-EXHAUSTIVE /
ENUMERATED-RESTRICTED / EXCLUDED-BY-METHOD / EXCLUDED-BY-THEOREM /
SPOT-CHECKED, with the sha256 of every enumerator and checker source, per-span
node counts where transcribed, transcript pointers, and the explicit note that
mirror parity and insertion saturation are completeness/lower-bound checks,
not coverage evidence.

**What was not checked.** No new computation was run for this repackaging: it
moves already-committed content, three-way-merges `OPEN_PROBLEMS.md` (clean, no
conflicts), and restores the delivered tree. The restored in-place files are
byte-identical to main at `e3a511b` (asserted by diff). The merge to main of
this revision, and of the four per-result PRs #49–#53, remains with the
reviewers per the standing merge rule.

**Credit.** The window-ledger campaign review and its continuation: the Open
Math coordinator lane, on Jeromie Beasley's Erdős #30 campaign; the underlying
census and audit results were produced by the recorded swarms and lanes named
in DISTSUM UPDATEs 4–11 and refereed as recorded there.
