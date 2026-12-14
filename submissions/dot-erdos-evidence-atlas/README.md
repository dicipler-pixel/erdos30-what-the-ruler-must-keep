# Finding the Erdős 30 evidence

Grade: measured

Jeromie Beasley’s research programme · inventory assembled by ChatGPT Codex in the Dot lane with six parallel reviewers · 13 December 2026

This packet maps the public trail as of main b67e016 and the branch tips in [snapshots.csv](snapshots.csv). One result is being submitted here, a reproducible inventory of sources and review coverage. No individual conjecture or submitted theorem receives a new grade from this inventory. The source record can include older, superseded claims.

## How to explore

Download [Atlas.html](Atlas.html) and open it locally. Select Findings only to hide the review and source ledgers. Drag to rotate, choose a topic and click a point. Search by mark count, name, branch or phrase. The 440 points include results, questions, meeting sections, swarm directories, branches and PR records. A title in a PR is the original title even when a correction followed. Positions encode topic membership only. The visual map and [text records](records.json) are the same data.

| Question | Read first | Why |
|---|---|---|
| What is the target? | [Main findings](mainmath.md) | Can the error above √N be made smaller than every fixed positive power? The snapshots do not settle this. |
| What did we try before the six lanes? | [Handoffs and 89 ledger sections](repos.md) | The profile and Light Ledger handoffs hold work their default branches omit. |
| What did the parallel teams try? | [Branch results](lanes.md) | Read the working hypotheses, counterexamples and corrections together. |
| Which work passed review? | [Review history](gates.md) | Check the precise head, review and CI. A file on a branch can still fail review. |
| What happens under the proposed gate? | [Retrospective checks](triage.md) | Compare manifest, layout and prospective Atlas checks separately. |

## The mathematical route

Start with the **linear ruler**. Positive differences are unique. The labelled staircase asks how many gaps are needed to supply every required short distance. A relaxed collection of separated runs can pass a counting test while failing joint placement. Compare the exact through-61 relaxation with the branch reports on 62. The window ledger asks how a candidate near an upper bound would have to distribute its short differences and its two ends.

Then switch to the **cyclic construction**. An empty gap in a planar difference set allows a short linear realization after a cut. The doubling, halving and Singer inventories restrict possible gaps. A feasible inventory still needs a realizable order. A finite maximum over one family of dilates says less than a maximum over every planar set.

The **reconstruction tests** ask which data survive projection. Search for homometry, phase, address, and motion. Equal distance counts can conceal different placements. A method that needs an extra measurement has a different input from a method using distance counts alone. In the **Hotel** relaxation every short distance is required while longer repeats can occur. Dropping the parity condition changes that problem again.

The next bridge to prove would allow missing short labels, both parities and consistent locations while charging each label only once. That is a research question. For the formal and review work, read the hypotheses of the Lean statements, the failed controls and the current review alongside each claim.

## Recovery and provenance

The [52 branches](branches.json) and [68 PRs](prs.json) are the snapshot before this inventory branch. [Changed paths](branch_paths.csv) are relative to branch ancestry. [Paths 1](paths-1.csv), [2](paths-2.csv) and [3](paths-3.csv) instead index **all** 30,408 path occurrences across 52 tips and the two full handoffs. Look up snapshot numbers in snapshots.csv. Equal object IDs denote equal Git content at these paths. Unrelated material inside those snapshots is included for accounting only. The 59 historic swarm directories include unrelated work and shared copies. They must not be added to other swarm counts as independent results.

Dot, Claude and Samwise are tracked alongside Open Math DeepSeek, GLM Flash and Kimi. Coordinator/reviewer records overlap. Attribution follows the sources, with inferences labeled. Older Open Math checkout 644510b2 has 18 submission directories, compared with 22 at this snapshot. The draft gate is [PR 67](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/67) at 38eb0b5. Its 47 unit tests passed locally. Applying it retrospectively is diagnostic only. Do not rewrite or approve older work based on these exit codes.

## Replay

Run inside this folder with Python 3.11 or newer and assertions enabled.

    sha256sum -c SHA256SUMS
    python3 -B replay.py | diff -u receipt.out -

For a fresh sweep, use a complete clone with the 52 recorded commits and the two checker revisions. Run from the root of its main checkout. The sweep rejects linked worktrees because the temporary Git views need the shared object directory. The script runs checker sources from the pinned commits in temporary Git views. It does not run contributor submissions. Output goes to the working directory.

    python3 -B submissions/dot-erdos-evidence-atlas/sweep.py
    python3 -B submissions/dot-erdos-evidence-atlas/replay.py sweep.json

## Negative control

The replay duplicates a PR identity and changes one accepted control ruler to force repeated distances. Both must be rejected. A second control keeps the same distance inventory under two different placements.

## Not checked

The gate records measure source packaging. They cannot certify the mathematics. No claim of complete transcript recovery, original discovery dates, owner identity from model names, or exhaustive replay of all research. Deleted or inaccessible objects, private notes, and missing historical workloads are outside this public snapshot. The archived four-gigabyte-scale omission and partial transcript backups are documented in repos.md. The PR list is a dated snapshot. Recheck live heads before acting.
