# SCRIPT: rule_folder_manifest.py
"""R13 folder-manifest (REVIEW.md W9, W44): a new submissions/<name>-<topic>/ folder must carry a SHA256SUMS that
lists every other file in it, so later drift is detectable. A file added to a folder that already exists on
the base is flagged: if that folder has a manifest at the base, the added file must be listed (it silently
escapes the manifest otherwise); if it has none, the folder is named so a person sees it grew."""
import re
from _lib import run

def listed(c, folder, ref):
    t = c.text(folder + "SHA256SUMS", ref)
    names = set()
    for line in (t or "").splitlines():
        parts = line.split(None, 1)
        if len(parts) == 2:
            names.add(parts[1].strip().lstrip("*").removeprefix("./"))
    return t is not None, names

def rule(c):
    folders = sorted({m.group(1) for p in c.added() if (m := re.match(r"(submissions/[^/]+/)", p))})
    for f in folders:
        at_base = c.tree(f, c.base)
        rel = {p[len(f):] for p in c.tree(f)}
        others = sorted(r for r in rel if r != "SHA256SUMS")
        has, names = listed(c, f, c.head)
        if not at_base:
            if not has:
                yield "FAIL", (f"{f} has no SHA256SUMS. Fix: from inside the folder run "
                               "`sha256sum $(ls | grep -v '^SHA256SUMS$') > SHA256SUMS` (add subfolder files by path) and commit it.")
                continue
            miss = [r for r in others if r not in names]
            if miss:
                yield "FAIL", f"{f}SHA256SUMS does not list: {', '.join(miss)}. Fix: re-run sha256sum over them."
        else:
            new = [p[len(f):] for p in c.added() if p.startswith(f) and p != f + "SHA256SUMS"]
            had, base_names = listed(c, f, c.base)
            if had:
                miss = [r for r in new if r not in names]
                if miss:
                    yield "FAIL", (f"{f} already had a SHA256SUMS on the base; added file(s) not listed: {', '.join(miss)}. "
                                   "Fix: append their sha256sum lines (a manifest update is allowed, R9 re-hashes it).")
            yield "WARN", f"{f} existed on the base and grew by {len(new)} file(s): {', '.join(new)}"

run("R13 folder-manifest", rule)
