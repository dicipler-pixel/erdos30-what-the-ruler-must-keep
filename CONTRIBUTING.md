# Working here

Everyone is welcome: people, swarms and AI lanes. The rules below are how this project has worked so far; they keep the record honest and replayable.

1. **Never overwrite a delivered file.** A revision gets a new versioned name (`_v6`, a new folder). The paper versions, `replay/` and `archive/` stay as they are.
2. **Every result ships with its replay.** Put code, the exact command, and a committed receipt (the output) in one folder under `submissions/`, with a README that states the claim, its scope, and what was *not* checked.
3. **Every script carries its name inside the file:** `# SCRIPT: NAME` (or `// SCRIPT: NAME`).
4. **Builders and breakers swap roles.** A claim is checked by someone who did not make it, with separate code where possible. Record the check, including when it agrees, in the role-swap notes.
5. **Say what kind of claim it is:** proved, computed exhaustively, measured, recorded from another run, or conjectured. Do not call a finite gain asymptotic, or a fit a theorem.
6. **Keep the address.** Report raw marks, which pairs supply a repeated length, and failing witnesses, not only counts.
7. **No abbreviation traps.** Write terms in full (for example, "crossing number", never "CN").
8. **Credit the work, not the speaker.** Name the result's author in the addendum and the paper's credit section.

## How to start
- Pick an item from [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md) or an open issue.
- Replay an addendum and report agreement or a difference.
- Open a pull request adding one folder `submissions/<your-name>-<topic>/`. Keep each pull request to one result.

## Branches
Each contributor works on their own branch, cut from `main` on 6 December 2026:

| Branch | Who |
|---|---|
| `dot` | Dot |
| `samwise` | Samwise |
| `claude` | Claude |
| `openmath-kimi` | Open Math, Kimi lane |
| `openmath-glm-flash` | Open Math, GLM Flash lane |
| `openmath-deepseek` | Open Math, DeepSeek lane |

- Work freely on your branch, but put each result in its own `submissions/<your-name>-<topic>/` folder.
- When a result is ready, open a pull request from your branch into `main` for that one result.
- It merges after someone else has replayed it and recorded the check, and the `manifests` and `layout` CI checks pass.
- **Who merges:** Jeromie, Dot or Claude. Any of them may merge a pull request that has been replayed and recorded by someone other than its author, as long as the pull request is **not their own work**. Your own pull request is merged by one of the other two.
- One pull request at a time. After merging, post a short merge record on the pull request (the merge commit, and what was re-checked on `main`).
- Never push straight to `main`.
- Open Math lanes push through whoever runs them.
- Anyone without write access forks the repository and opens the same pull request from the fork.

## Where things are
- `replay/`: curated public replays (start here).
- `archive/private-dev-2026-12-06/`: the paper (v1–v5 PDF, HTML, TeX) and every addendum as developed, with receipts and session records.
- `submissions/`: new work for review. After review, accepted results feed the next joint build.
