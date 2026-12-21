# SCRIPT: rule_folder_manifest.py
"""R13 folder-manifest (REVIEW.md W9, W44, W49): preserve manifest coverage.

A new submissions/<name>-<topic>/ folder must carry a primary SHA256SUMS and list
all non-manifest files. A manifest is SHA256SUMS or SHA256SUMS.<suffix>; their
names form the folder's effective coverage (so SHA256SUMS.followup is supported).
For an existing folder, every newly added file must be covered when the base had
a manifest, growth is WARNed, and no previously covered file that survives at the
head may lose coverage. Added, modified and deleted manifests are all in scope.
R6--R9 validate hashes and path resolution; this rule compares normalized names.
"""
import re
from _lib import run

MANIFEST = re.compile(r"SHA256SUMS(?:\..*)?")


def direct_manifest(path):
    name = path.rsplit("/", 1)[-1]
    return "/" not in path and bool(MANIFEST.fullmatch(name))


def scoped_manifest(path):
    m = re.match(r"(submissions/[^/]+/)([^/]+)$", path)
    return m if m and MANIFEST.fullmatch(m.group(2)) else None


def listed(c, folder, ref):
    paths = [p for p in c.tree(folder, ref)
             if direct_manifest(p[len(folder):])]
    names = set()
    for path in paths:
        for line in (c.text(path, ref) or "").splitlines():
            parts = line.split(None, 1)
            if len(parts) == 2:
                names.add(parts[1].strip().lstrip("*").removeprefix("./"))
    return paths, names


def rule(c):
    folders = {m.group(1) for p in c.added()
               if (m := re.match(r"(submissions/[^/]+/)", p))}
    folders.update(m.group(1) for status, p in c.changes
                   if status in ("A", "M", "D") and (m := scoped_manifest(p)))
    for f in sorted(folders):
        at_base = c.tree(f, c.base)
        rel = {p[len(f):] for p in c.tree(f)}
        others = sorted(r for r in rel if not direct_manifest(r))
        base_paths, base_names = listed(c, f, c.base)
        head_paths, head_names = listed(c, f, c.head)
        if not at_base:
            if f + "SHA256SUMS" not in head_paths:
                yield "FAIL", (f"{f} has no SHA256SUMS. Fix: from inside the folder run "
                               "`sha256sum $(ls | grep -v '^SHA256SUMS$') > SHA256SUMS` "
                               "(add subfolder files by path) and commit it.")
                continue
            miss = [r for r in others if r not in head_names]
            if miss:
                yield "FAIL", (f"{f} effective SHA256SUMS coverage does not list: {', '.join(miss)}. "
                               "Fix: add their sha256sum lines to SHA256SUMS or a SHA256SUMS.<suffix> sidecar.")
            continue

        new = [p[len(f):] for p in c.added() if p.startswith(f) and not direct_manifest(p[len(f):])]
        if base_paths:
            miss = [r for r in new if r not in head_names]
            if miss:
                yield "FAIL", (f"{f} already had manifest coverage on the base; added file(s) not listed: "
                               f"{', '.join(miss)}. Fix: append their sha256sum lines to SHA256SUMS or a sidecar.")
        lost = sorted(r for r in base_names - head_names if r in rel)
        if lost:
            yield "FAIL", (f"{f} previously covered surviving file(s) lost effective head coverage: "
                           f"{', '.join(lost)}. Fix: restore their lines in SHA256SUMS or a "
                           "SHA256SUMS.<suffix> sidecar (deleting the file and its line together is allowed).")
        if new:
            yield "WARN", f"{f} existed on the base and grew by {len(new)} file(s): {', '.join(new)}"


run("R13 folder-manifest", rule)
