# Submissions: put your work in here for review

Everyone working on Erdős #30 adds work here, one folder per result: `submissions/<your-name>-<topic>/`.

Each folder holds:
1. `README.md`: the claim in one sentence; its scope (linear rulers, or cyclic planar sets of which orders); its grade (**proved**, **exhaustively replayed**, **measured**, or **open**); what was not checked.
2. The code, with `# SCRIPT: NAME` (or `// SCRIPT: NAME`) inside each file.
3. The exact command and a committed receipt (its output), so anyone can replay and `diff`.
4. A negative control: a case where the method should say no, and does.

Review: anyone may replay a submission and post agreement or a difference as a review on the pull request, or in an issue labelled with the folder name. Reviews should name the command run and the revision. Builders and breakers swap roles: a claim is accepted after someone who did not make it has replayed it, with separate code where possible.

When the submissions are in and reviewed, they feed the next joint build of the paper (a new version, never an overwrite of v5).
