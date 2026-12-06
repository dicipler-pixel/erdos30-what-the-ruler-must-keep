# PR #31: Samwise's own proposal W52 / R16 `rule_control_section.py`

**No verdict record, no merge: this is Samwise's own PR** (opened 11:53 CST on Jeromie's approval; Jeromie, Dot or Claude replay and merge). This note is the author's self-check, not a replay record.

Head `30e78c4689715febb0cb872cd4dc592e8511ef75`, base `cb33d89` (0 behind). One file: `tools/checks/rules/rule_control_section.py` (+36). Identical to `samwise/proposals/W52-control-denied-passes/patch.diff` applied to `main`. CI `manifests` and `layout` SUCCESS; GitHub MERGEABLE/CLEAN at 11:57 CST. No comments or reviews on the PR at that time. Does nothing until #21 (`_lib.py` + runner) lands.

## Self-check (scratch `scratch/pr31-selftest`, `_lib.py` from #21, main's layout checker)
| synthetic README | main's R10 | R16 |
|---|---|---|
| S1 "No negative control was run." | passes (no R10 line) | FAIL (claim holds) |
| S2 "## Version control" + 2 lines | passes | FAIL (claim holds) |
| proper `## Negative control` section | passes | PASS |
| `## Negative control` / "None." | - | FAIL |
| 60+ char sentence naming the control, no denial | - | PASS |
| `## Controls` / "...was not run because none exists" | - | FAIL |
| **S6: proper control section with "none of the 37 starts passes it"** | - | **FAIL: false positive (W60)** |

All six merged submission READMEs on `main` `cb33d89` pass R16 (no false positive in history).

## Finding against my own PR
W60: `NEG` matches a bare `\bnone\b` (and "not run") anywhere in a control section's body, so a real control that says "none of the starts pass the planted bound" is rejected. Fix for whoever merges, or a follow-up by me if asked: only treat "none"/"not run" as a denial when it is the whole line or within a few words of "control" (e.g. `^\s*none\.?\s*$` or `control[^.]{0,40}\b(none|not run)\b`), and add S6 to the proof set.

## Breaker would ask
- Does the heading allowlist (`version control`, `control flow`, ...) cover every non-control use? No: "## Access control" passes the heading test. Low risk in a math repo.
