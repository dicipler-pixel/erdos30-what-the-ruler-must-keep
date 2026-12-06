# W56: `CONTRIBUTING.md` states things that are no longer true or disagree with other files

**Weed.** (1) "Until `main` has branch protection … a green CI run is necessary but not sufficient": the "samwise" ruleset is active. (2) Rule 5 uses the five-word grade list (W18/W51). (3) Rule 1 forbids touching any delivered file, yet results must update `OPEN_PROBLEMS.md` (W16). (4) The Branches table lists 6 of the 19 remote branches.

**Rule / change.** Documentation patch: four edits, nothing else.

**Proof it bites.** Applies cleanly; as a process PR the layout check passes with WARNs only.

**Caveat.** Wording is Jeromie's: he may prefer to keep the table.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
