# PR #5 recheck at 4fcbf37 (6:08 PM CST)

Follow-up to the 18:30Z record at `8247810` (7462541095) and the t45 recheck (`PR5-recheck-8247810-t45.md`). Whole thread: five prior comments (Claude census; CHANGES NEEDED at 00ee264, Claude layout list, CHANGES NEEDED at dec2a72, CHANGES NEEDED at 8247810). No inline reviews.

Head `4fcbf37547cd37e43900dcc7d2c441f0b5cd20b0`. First-parent commits after `8247810`: axiom certificates + staleness fixes (`b6a3a8d`), merge of `omm/main` at `4d451b0` (`c89d6bf`), Mathlib pin + lake-manifest (`69076de`), stale-claim sweep (`4fcbf37`). No CI on any of those four SHAs. GitHub: CONFLICTING / DIRTY vs current `main` `8b9b845`. Only conflict: `OPEN_PROBLEMS.md`. Ahead 15 / behind 12.

## 18:30Z list at this head

1. Mathlib pin + lake-manifest — **Fixed.** `lakefile.lean` and `lake-manifest.json` both pin mathlib to `1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`; toolchain `v4.35.0`. Confirmed: that commit is the parent of `625d8914`, which bumps mathlib4 to v4.36.0-rc1.
2. Axiom outputs + M4Check — **Fixed.** All 13 axiom files are non-empty, including Constants, KillArithmetic, SixPhase, and a new `M4Check.axioms.txt`. SUMMARY lists OK for all 13. Outputs look like real `#print axioms` (propext / Classical.choice / Quot.sound).
3. Census / no-go programs + folder SHA256SUMS — **Still missing.** No `.c`/`.cpp` and no `SHA256SUMS` in the folder. `negative-controls/` still has only the two `.out` files (same node counts). The PR body now says the sources are "committed beside the receipts, re-run byte-identically"; they are not (W77).
4. pending / GLM-Flash — **Fixed.** Item 7 of `OPEN_PROBLEMS.md`, `paper/main.tex` (L_max(12)=47 sentence) and `paper_v6/README.md` cite `submissions/claude-labelled-staircase-beyond-26` (PR #3, two methods). No "pending" or "Kimi and GLM-Flash staircases".
5. README / paper numbers — **Fixed.** 54/64/68/76/60 and "13 frozen modules" in the README and the front of `paper/main.tex`. Branch named `openmath-coordinator`; `openmath-glm-flash` remains only as the historical starting point at `7dbae0e`.
6. Author line — **Fixed.** PR body starts `Author: Open Math coordinator`.

Receipt scripts/JSON were not changed in `8247810..4fcbf37`. Layout vs `4d451b0` is PASS (WARN R1 `OPEN_PROBLEMS.md`). Root SHA256SUMS still has no coordinator entries.

**Cannot merge:** item 3 still open; no CI at this head; conflicts on `OPEN_PROBLEMS.md` because this head says the staircase is exact through L = 49 / next step L = 50, while `main` (PR #35) already has exact through L = 61. Did not press Update branch.

`Verdict: CHANGES NEEDED at 4fcbf37` posted (7467624224).
