# Skill gauntlet — all 27 project skills, run on live questions

**Date.** 2026-12-08, from 15:05 UTC. **Machine.** this VM.
**Standard.** Each skill was run by its own script on a question this project actually has,
and the answer recorded. "No bearing" is recorded as such — nine of these databases have
nothing to do with Sidon sets and saying otherwise would be the lie the run is meant to catch.
Commands are written relative to the repo root.

| # | skill | run | what came back | bearing on the work |
|---|---|---|---|---|
| 1 | `erdos-problems-query` | `erdos.py show 30` | open, human-readers date 2025-08-31, $1000, OEIS A143824/A227590/A003022, statement verbatim | central. Its remark still quotes 0.98183 as the record — three improvements stale (F7) |
| 2 | `ljcr-query` | `ljcr.py ds 262657 513 1`; `ds 16 6 2 --sets` | DS(262657,513,1) **exists**, cited "(2,512) Singer", none stored. DS(16,6,2) exists in 4 abelian groups of order 16 (8 sets), not in Z16 | the lane's q=512 parameter set is a catalogued object, not an invention |
| 3 | `optimization-constants-query` | `show 5a`, `search Sidon` | best upper bound `2√2/3 = 0.9428090416`, closed form for N ≥ 10^7, Lean 4.36 / Palomar (5 Dec 2026); history 1 → 0.998 → 0.98183 → 0.97633 → 0.9435 → 0.9428090 → 2√2/3 | the constant every framing of #30 quotes |
| 4 | `oeis-query` | `search 6,11,17,25,34,44,55,72,85,106` | A003022, offset 2, single hit | L(k) still agrees with the published table, now at ten terms |
| 5 | `csplib-query` | `search golomb`, `show 6`, `files 6 data` | prob006 (van Beek); definition is the lane's genuine ruler; names *perfect* Golomb rulers | gives the object its standard name and separates perfect from non-perfect |
| 6 | `zbmath-query` | `search 'ti:Sidon py:2025-2026'` | 61 records, incl. Ruzsa's survey (JLMS 2026), Carter–O'Bryant–Tao arXiv:2610.36207, CHO25 (Acta Math. Hung. 175, 2025) | the literature set for any claim about the record bound |
| 7 | `gap-groups-query` | `identify` two generators; `transitive 7` | the affine group is 7T3 = 7:3 ([21,1]); degree 7 has seven groups, 7T5 = L(3,2) of order 168 | the Fano plan's group is 7T5, confirmed |
| 8 | `character-tables-query` | `table "L3(2)"`, `maxes "L3(2)"` | 168, classes 1A 2A 3A 4A 7A 7B, degrees 1,3,3,6,7,8; maxes S4 (two classes) and 7:3 | the 7-dimensional irreducible is the Fano action; 30·168 = 5040 |
| 9 | `lmfdb-query` | `mcp_connect` + SQL on `gps_groups` | 168.42 = PSL(2,7), 6 conjugacy classes | third leg of the join: GAP 7T5 = SmallGroup [168,42] = CTblLib L3(2) = LMFDB 168.42 |
| 10 | `graph-catalogs-query` | `count alltrans16_k=06 "srg=16,6,2,2"`; `files srg` | 2 of 40 six-regular vertex-transitive graphs on 16 vertices are srg(16,6,2,2) | used to test a join; the join failed (F6) — which is the skill doing its job |
| 11 | `polydb-query` | `count CombinatorialTypes …` | 34 combinatorial 3-polytopes on 7 vertices, 31 four-polytopes on 7 vertices, 257 on 8 | the instrument's "Face Lab 34" equals the 3-polytope count |
| 12 | `hops-query` | `relation treewidth clique-width` | treewidth ⇒ clique-width (cwd ≤ 2^(twd+1)+1, Courcelle–Olariu 2000); converse false | the Hall-versus-joint gap is a treewidth statement: the relaxation reasons at treewidth 1 |
| 13 | `knotinfo-query` | `show 3_1 alexander_polynomial signature` | Δ = 1 − t + t², σ = −2 | card B7's mechanism checked: Δ's roots e^{±iπ/3} lie on the unit circle, σ = −2 |
| 14 | `eczoo-query` | `search "difference set"`, `show difference_set` | DSC code; child = the [7,3,4] simplex code from the lines of PG(2,2); cousins include planar DSC codes from PG(2,p^s) | strongest cross-domain hit: the Singer difference sets *are* the planar difference-set cyclic codes |
| 15 | `tptp-query` | `search sidon`, `search golomb` | no TPTP v10.0.0 problem matches either | negative, and a real one: no ATP library entry to lean on |
| 16 | `busy-beaver-query` | `machine 1RB1LC_…` | not a seed id — the seed database holds only the 88,664,064 machines the 2021 enumeration left undecided | no bearing |
| 17 | `pi-base-query` | `implies compact hausdorff then "sequentially compact"` | False: [0,1]^I (S000103) and βω (S000108) | no bearing |
| 18 | `findstat-query` | `names sidon`, `names golomb` | 0 statistics each | no bearing, and a useful negative: m\* cannot be looked up in FindStat |
| 19 | `dart-query` | `rings "group ring"`, `version` | **fails**: "RING_000125 lacks data.yaml or properties.yaml" | broken upstream today (F4) |
| 20 | `snappy-query` | `version` | **blocked**: no SnapPy in any interpreter here | needs a ~100 MB install and his approval (F5) |
| 21 | `math-databases` | used as the router for the two joins above | one join held (168), one was refused after checking ((16,6,2) → srg) | the "check the objects match before joining" rule earned its keep |
| 22 | `lean-workflow` | `LEAN_PATH=".:$LEAN_PATH" lean Cert.lean` | exit 0, 18.9 s, no diagnostics, Lean 4.35.0 | the #45 certificate builds on the pinned toolchain |
| 23 | `lean-elaboration` | profiled `Split7.lean`; component timings | statement 12 s; the same proposition as `#eval` killed at 600 s; rulers alone 18.8 s; with the ruler list hoisted, `true` in 27.7 s | found the quadratic recomputation and fixed it: 15.2 s (F3) |
| 24 | `lean-statement-audit` | `#print axioms Marks.split_at_25`; grep for `sorry` | axioms `[propext, Classical.choice, Quot.sound, native_decide.ax_1_1]`; no `sorryAx`, no project axiom | the README's "checked by the kernel" needs the `native_decide` qualifier (F2b) |
| 25 | `lean-project-architecture` | read `lean/`, `run_lean.sh` | no Lake package; `lean-toolchain` is read only by the script's own version check; every file needs `LEAN_PATH=".:…"` | the folder is honest about it; a lakefile would remove both fragilities |
| 26 | `siege-workflow` | ledger on the L=62 question | 4 entries; gate says **NOT YET** for the goal | keeps the open item graded instead of remembered |
| 27 | `connect-mcp-server` | `mcp_connect` to `https://mcp.lmfdb.org/mcp` | connected; 9 tools | the only way this project reaches LMFDB |

## Published skills the catalog offers

- `math-paper-reproduction` — not run. It maps a paper's results and Lean-checks its proofs;
  the candidate sources here are the attached `01_Singer_Gaps_Review (1).pdf` and
  arXiv:2610.36207, and it is a multi-hour job. Say the word and it runs on one of them.
- `tauceti-contribute` — not run. It claims a roadmap target and opens a PR on someone
  else's repository, which is a decision for him, not for me.

## What the sweep says

- **Working, and useful here:** erdos, ljcr, optimization-constants, oeis, csplib, zbmath,
  gap, character-tables, lmfdb, graph-catalogs, polydb, hops, knotinfo, eczoo, tptp,
  busy-beaver, pi-base, findstat, math-databases, siege-workflow, connect-mcp-server and all
  four Lean skills — **25 of 27** produced a run and an answer.
- **Broken:** `dart-query`, upstream, today.
- **Blocked:** `snappy-query`, on an install that is his call.
- **Bearing:** kept per row rather than summarised into a count. The rows that carry the lane
  forward are 1–6, 14, 19 (as a negative), 22–26; the rows that carry the instruments or the
  Fano/168 plan are 7–9, 11, 13; the rest say "no bearing" and mean it.

## Replay

Each row is one command. The database skills keep a cache under
`~/.cache/open-math-skills/`; nothing else is written outside the repo.
