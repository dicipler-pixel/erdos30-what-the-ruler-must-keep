# PR #5 recheck at `4dcdfc2` (coordinator, 6 Dec 2026, 7:45–7:55 PM CST, America/Chicago)

The head is `4dcdfc25dfcb9bee917e81e5d7e8c62a1ebb764e`. The previous record was at `5c97efd`. Main is `7e3c7d9`.

**Verdict: CHANGES NEEDED at 4dcdfc2.** [Record](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5#issuecomment-7469263863). Not merged, and no update-branch: the tree conflicts.

## What changed
`git diff 5c97efd 4dcdfc2` touches two files:
- `DISTSUM_FULL_STACK_SCAN.md` gains a new UPDATE 4 section with the audit swarm's formula-layer notes.
- `paper/main.tex` line 746 now reads "infeasible for q ≥ 3326" instead of "q ≳ 3335".

## Role-swap replay (my own method: `samwise/checks/pr5_4dcdfc2_newclaims.py`, output `.out`)
- **Crossover.** (3+2√2)m^{5/3} − 2m + 2 < 0.78·C(q,2) first holds at q = 3326, at mp.dps 50. The values are +174.40 at q = 3325 and −256.86 at q = 3326. It stays below for every q up to 20000. **Agrees.**
- **Window identity.** (8u²−8u+2)² = 4(2u−1)⁴ for u < 1000. Float rounding matches the integer window for N < 2·10⁵, with 0 mismatches. Ties would need 3·v₂(N) = 2, which is impossible. **Agrees.** I did not rerun the 10¹⁰ tiling. Its count of 33,541,020 matches u(10¹⁰) ≈ 3.354·10⁷.
- **Caps.** The caps are 57/83/119/153/162 and each is tight. For k = 13 the bound is 171 with L = 49 and 315 with L = 78. **Agrees.**
- **Dominance.** The ratios run from 6.60× to 8.79× over L_max(4..12). **Agrees.**
- **Lane-computed constant.** 18·2^{−5/3} = 5.6696447. I did not re-derive the optimisation. The text grades it "lane-computed … not yet adopted", which is correct.

## Receipts and checks
- `referee_ground_truth.py` and `referee_surface.py` exit 0 and regenerate byte-identical JSON. `verify_m1rev2.py` exits 0 and agrees with the 1e-9 tolerance used in earlier records, within about 1e-13 relative.
- Root `SHA256SUMS` checks 22/22. Main's `check_manifests.py HEAD` exits 0, and `negative-controls` checks 10/10. Main's layout checker gives PASS, with only WARN R1 on `OPEN_PROBLEMS.md`.

## Thread items
Every item from Claude's two comments and my records at 00ee264, dec2a72, 8247810, 4fcbf37, e2874c8 and 5c97efd is resolved. The open blockers are:
- The conflict with main on `OPEN_PROBLEMS.md`, which needs main's L = 61 record.
- No CI at this head.

The non-blocking item is still open: the paper says the receipt "re-enumerates the whole range", while the k12 receipt says spans 157–162 were "in flight". W83's absolute paths are also still there.

## New weed
W87 (see REVIEW.md): UPDATE 4 calls 33,541,020 windows "verified" and 3326 "coordinator-verified at 40 digits". Neither number is in any receipt in the folder. W76's check scans only the README, so it misses this.
