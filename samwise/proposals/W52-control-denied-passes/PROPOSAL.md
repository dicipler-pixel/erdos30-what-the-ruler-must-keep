# W52: A denied control, or `## Version control`, passes R10 (R16)

**Weed.** R10 matches the phrase "negative control" anywhere or any heading containing "control" (W38). Synthetic only: no real README has done this yet, so there is no historical bite.

**Rule / change.** R16 `rule_control_section.py`: a control section (heading plus 2+ lines) or a 60+ character sentence naming a negative/failing control, with no denial ("no negative control", "not run", "none"); `version control` and `control flow` headings do not count.

**Proof it bites.** `proof/results/synthetic_layout_*.out`: S1 ("No negative control was run.") and S2 ("## Version control") FAIL R16 and PASS the current layout. History: passes every merged head (no false positive on #2, which states its control in a paragraph); FAILS `9eac104` and `5e736f9` (no control then; R10 also caught those).

**Caveat.** Text heuristics: a determined author can write a fake control sentence. The receipt must show the refusal; that stays the replayer's job.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
