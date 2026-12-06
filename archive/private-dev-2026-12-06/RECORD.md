# Erdős Problem 30: What the Ruler Must Keep — full paper, version 1 (5 December 2026)

Jeromie Beasley

**Ask:** "lets try to do a full paper with all you can get and have now", with the master paper *Erdos_30_What_the_Ruler_Must_Keep_Master_Paper.md* uploaded.

**Read first:** `paper/erdos30_ruler_v1.pdf` (23 pages, Type 1 fonts), then `paper/erdos30_ruler_v1.html`. `paper/erdos30_ruler_v1.tex` is the running LaTeX record (assembled from `part1.tex`, `part2.tex`, `part3.tex`).

**What it is:** the master paper's body (problem, upper side, Singer constructions, phase, construction, instruments, attribution) built out into a full paper with proofs, using the phase paper v2, the complete record v1, the Open Math ledger read, the light-ledger read and the paper_3 review. New in this version: the small-gap census theorem (one gap of 1, one of 2, k−3+Θ_u(4) gaps of at least 4), the halving lemma with proof, the record gaps recomputed through q = 1024 with the doubling fixed point inside every record gap, the q = 512 pair verified exactly, the diameter caps and Shakan's bound at the prime modulus 262657, the bridge proposition, Tao's table as checked on 5 Dec 2026 (Akwei's 0.9428095 certificate credited), and the owed v3 items.

**Recomputed here:** `scripts/paper_checks.py` (ERDOS30_PAPER_CHECKS_01, 11 s) → `outputs/paper_checks.{json,txt}`; figures by `scripts/paper_figures.py` (ERDOS30_PAPER_FIGURES_01).

**Sources:** `sources/` holds the uploaded master paper as received (with its full appendices: earlier synthesis, OpenMath Parts 1–88, Dot recovery, file inventory).

**Not done here:** the exact check of 1.885843 for every k ≥ 85; an independent rerun of the overnight m = 6 verifier; the q = 512 least order; Banakh's MathOverflow page (blocked from this machine); q = 2048 and 4096 rechecks; a mixer for this paper (the Singer gaps mixer v3 already covers the Singer side).

## Version 2 (5 December 2026)

`paper/erdos30_ruler_v2.{pdf,html,tex}` (28 pages, Type 1 fonts), built from `paper/part{1,2,3}_v2.tex`. Version 1 files are kept unchanged.

What version 2 adds:
- the Singer builder–breaker run of 3 December (full workbench in `sources/singer_builder_breaker_20261203/`, 73 files, checksums pass), role-swapped by `scripts/builder_breaker_checks.py` (SBB_ROLE_SWAP_CHECKS_01, output `outputs/builder_breaker_checks.json`);
- q = 2048 computed here in a second field (x^33 + x^13 + 1): record gap 59,724, least gap 10,749, N0 = 8,363,043,744 matching the run's own field; census, halving and fixed point graded through 2048 (`outputs/q2048_extra.json`);
- forced short gaps and a universal floor (Theorem, checked q = 16..1024 on every class);
- the orbit-tree compression (orbit counts 26 … 127,164 checked);
- indexed exclusion and the sparse certificate (random checks: 0 violations);
- the no-cubic theorem and two-window invariance;
- the run's q = 2048 order-15 LP certificate checked in exact arithmetic;
- the light-ledger d46e8be delivery replayed: m = 6 (ab ≥ 9/10) and the diameter constant 1.885843 for every k ≥ 85;
- Cycle 17 details: rank bands to 127, the all-slope family, the 14/119 support table, the 14/120 bins.

Figures redrawn by `scripts/paper_figures_v2.py` (ERDOS30_PAPER_FIGURES_02): `paper/fig_e30_*_v2.png`.

## Version 3 — final paper (5 December 2026)

`paper/erdos30_ruler_v3.pdf` (31 pages, Type 1 fonts) and `paper/erdos30_ruler_v3.html` (the full HTML edition, one self-contained file), from `paper/part{1,2,3}_v3.tex`. Versions 1 and 2 are kept unchanged.

What changed from version 2:
- Umaru's Lean-verified closed-form bound h(N) ≤ √N + (2√2/3)N^(1/4) + 4/9 for N ≥ 10^7 (Tao's table 5a, commit 6dcc4cc, 5 Dec 2026) added to the literature table, abstract, walls, constants and references. Our 0.94292 diameter certificate is now stated as the best explicit coefficient on 112 ≤ k ≤ 3216 (ERDOS30_UMA_WINDOW_01: the first k forced past N = 10^7 is 3217), not as a record.
- Open problems: the barrier as a theorem, below the floor, above zero. New paragraph "The road from here".
- Five plates, each drawn light (PDF) and dark (HTML) by `scripts/final_figures.py` (ERDOS30_FINAL_FIGURES_01): the constant, record gaps, the pairs, the floor and orbit tree, the Singer clock.
- HTML edition built by `scripts/build_final_html.py` (ERDOS30_FINAL_HTML_01) after the PDF build (it reads the .aux for numbering). In the VOTKP-edition style (fonts reused from the VOTKP v3.4A HTML). Hero art and a live Singer clock explorer driven by the real trace-zero sets q = 16..256 (`outputs/singer_sets.json`); the explorer recomputes the largest gap, window, empty starts, residue 0, small gaps, 2D = D and the Sidon check in the browser.

## Version 4 — the final paper plus rulers in motion (5 December 2026)

`paper/erdos30_ruler_v4.{pdf,html,tex}` (38 pages, Type 1 fonts), assembled from `part1_v4.tex`, `part2_v4.tex`, the new `part_locks_v4.tex` and `part3_v4.tex`. Versions 1–3 are kept unchanged; nothing from v3 was removed.

Added: Section 9 "Locks, detours and the next wall" — the wall-count theorem (walls C(k+1,4)+k−1, directions C(k+1,4)+k−3, the two end pairs; the 34-face five-mark solid), the next-wall ledger and the 11-mark matched pair, the FFT landing identity and the locking table (7–16 marks), twin and ladder probes with noise cancelling, the eight-mark whole-tick census (from The Grid and the Wall, re-run), rearrange-before-shortening (reachability piece of 3; three two-step routes from span 40 to 39 read off the addressed resolvent), the descent race, and flagged knot comparisons (Lee 2026; Brittenham–Hermiller 2025/26). Also: three open problems, credit, evidence and reproducibility rows, five references, Plate 6 (`scripts/locks_figure.py`, ERDOS30_LOCKS_FIGURE_01), abstract and reading-map sentences. HTML by `scripts/build_final_html_v4.py` (ERDOS30_FINAL_HTML_02).
