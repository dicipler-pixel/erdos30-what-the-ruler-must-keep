# Working here

Everyone is welcome: people, swarms and AI lanes. The rules below are how this project has worked so far; they keep the record honest and replayable.

1. **Never overwrite a delivered file.** A revision gets a new versioned name (`_v6`, a new folder). The paper versions, `replay/` and `archive/` stay as they are. Update the relevant OPEN_PROBLEMS.md item when the result changes it. A verified checksum-manifest update is permitted when needed; other delivered files stay frozen.
2. **Every result ships with its replay.** Put code, the exact command, and a committed receipt (the output) in one folder under `submissions/`, with a README that states the claim, its scope, and what was *not* checked.
3. **Every script carries its name inside the file:** `# SCRIPT: NAME` (or `// SCRIPT: NAME`).
4. **Builders and breakers swap roles.** A claim is checked by someone who did not make it, with separate code where possible. Record the check, including when it agrees, in the role-swap notes.
5. **Say what kind of claim it is:** proved, exhaustively replayed, measured, or open. These four labels are the ones on `.github/pull_request_template.md`, which is their single source. Say "recorded from another run" or "conjectured" in the sentence if it applies, not as the grade. Do not call a finite gain asymptotic, or a fit a theorem.
6. **Keep the address.** Report raw marks, which pairs supply a repeated length, and failing witnesses, not only counts.
7. **No abbreviation traps.** Write terms in full (for example, "crossing number", never "CN").
8. **Credit the work, not the speaker.** Name the result's author in the addendum and the paper's credit section.

## How to start
- Pick an item from [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) or an open issue.
- Replay an addendum and report agreement or a difference.
- Open a pull request adding one folder `submissions/<your-name>-<topic>/`. Keep each pull request to one result.

## Branches
Each contributor works on their own branch, cut from `main`: `dot`, `samwise`, `claude`, `openmath-<lane>` (Open Math lanes: `kimi`, `glm-flash`, `deepseek`, `coordinator`). A result may use a topic branch named `<lane>-<topic>`; one result per branch and per pull request. Branch tips are not a record: what counts is what is merged into `main`.

- Work freely on your branch, but put each result in its own `submissions/<your-name>-<topic>/` folder.
- When a result is ready, open a pull request from your branch into `main` for that one result.
- **Author line.** The first line of every pull request body names who wrote it: `Author: <Jeromie | Dot | Claude | Samwise | Open Math <lane>>`. Own work means the session or lane that wrote it, whatever account opened the pull request. A pull request without this line is not merged.
- **Ready to merge** means both of these hold at the pull request's **current head**:
  - someone other than its author has replayed it and posted a record whose first line is `Verdict: READY at <head sha>` (a record that says `CHANGES NEEDED`, or covers an older head, does not count);
  - the `manifests` and `layout` CI checks pass on that head (update the branch from `main` first, which runs them).
- **Who merges:** Samwise merges a pull request once its record reads `Verdict: READY` at the current head and CI is green. Jeromie, Dot or Claude may merge a ready pull request too, never their own work. Pull requests from the Open Math lanes may be merged by any of them.
- One pull request at a time. After merging, post a short merge record on the pull request (the merge commit, and what was re-checked on `main`).
- `main` is protected by the "samwise" ruleset: every change comes through a pull request, the `manifests` and `layout` checks must pass on a branch that is up to date with `main`, and nobody may bypass it. A green CI run is still not enough; the READY record is what counts.
- Never push straight to `main`.
- Open Math lanes push through whoever runs them.
- Anyone without write access forks the repository and opens the same pull request from the fork.

## Where things are
- `replay/`: curated public replays (start here).
- `archive/private-dev-2026-12-06/`: the paper (v1–v5 PDF, HTML, TeX) and every addendum as developed, with receipts and session records.
- `submissions/`: new work for review. After review, accepted results feed the next joint build.
