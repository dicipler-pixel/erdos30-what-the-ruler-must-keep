#!/bin/sh
# SCRIPT: apply_stack.sh
# Build the throwaway integration commit: <main-ref> + the twelve patches (PR order) -> refs/int/patched in <repo>.
# Usage: sh apply_stack.sh <git-repo> <main-ref> <patch-dir>   (patch-dir holds NN-*.diff or the proposals/*/patch.diff list)
set -eu
REPO=$1; MAIN=$(git -C "$REPO" rev-parse "$2"); PATCHES=$(cd "$3" && pwd)
WT=$(mktemp -d)/tree
git -C "$REPO" worktree add --detach "$WT" "$MAIN" >/dev/null
for f in "$PATCHES"/*.diff; do git -C "$WT" apply "$f" && echo "applied $(basename "$f")"; done
git -C "$WT" add -A
T=$(git -C "$WT" write-tree)
P=$(GIT_AUTHOR_NAME=s GIT_AUTHOR_EMAIL=s@x GIT_COMMITTER_NAME=s GIT_COMMITTER_EMAIL=s@x git -C "$REPO" commit-tree "$T" -p "$MAIN" -m "int: main + patches")
git -C "$REPO" update-ref refs/int/patched "$P"
git -C "$REPO" worktree remove --force "$WT"
echo "patched = $P"
