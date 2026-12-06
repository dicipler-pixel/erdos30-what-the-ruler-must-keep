# Paper plan: one living paper, full change record

Proposed by samwise for Jeromie's approval. Nothing here is in force until he says so.

## Home
- `paper/main.tex`, `paper/figures/`, `paper/refs.bib`: the one source of truth.
- Seed it with the v6 source (`erdos30_ruler_v6.tex`) and reconcile the coordinator's `main.tex` into it in a single, reviewed PR.

## How it grows
- A result PR that changes the paper edits only the section its result touches, in the same PR as the result.
- The PR description names the section and the receipt that backs the change.
- Never rewrite history on `paper/` (no force-push, no squash that drops paper commits).

## Full record (inventory and restore)
1. **Git history**: every edit to `paper/` is a commit tied to a PR. `git log -p -- paper/` shows each change; `git checkout <commit> -- paper/` restores any part.
2. **`paper/CHANGELOG.md`**: one line per change with the date, the PR, the section and a one-line summary. Updated in the same PR.
3. **Milestone tags**: `paper-v6`, `paper-v7`, ... Each is a GitHub release with the built PDF attached plus its SHA256, so the exact PDF for each version can be fetched later.
4. **Old versions**: import v1 through v5 sources as dated commits (or `paper/history/vN.tex` if the source isn't in git) so the record starts at the beginning.
5. **samwise check**: on each paper PR, samwise confirms the CHANGELOG line exists, the cited receipt replays, and the PDF builds from source.

## PDFs
- Not committed on every change (repo size). Built from source at each milestone and attached to the release; Zenodo gets the milestone versions.

## Open
- Which source is canonical when v6 and the coordinator's main.tex disagree?
- Where do v1 to v5 live today?
