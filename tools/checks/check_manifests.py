# SCRIPT: check_manifests.py
# Written by Samwise (samwise/checks/check_manifests.py on the samwise branch). Copied for CI with one
# added rule: where a folder holds SHA256SUMS.relative beside SHA256SUMS, the .relative copy is checked
# in place of the original. That is how a folder keeps an untouched original whose paths no longer resolve.
"""Check every SHA256SUMS in the tree at one git ref (REVIEW.md W25, W26).

Usage: python3 check_manifests.py <ref>        e.g. origin/main

For each SHA256SUMS, every listed path must exist relative to that manifest's own
folder and match its hash. Prints OK/FAIL per manifest; exit 1 if any line fails.
This is what a required CI step should run on every PR (sha256sum -c in each folder).
"""
import hashlib, subprocess, sys

ref = sys.argv[1]

def blob(path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], check=True, capture_output=True).stdout

paths = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref], check=True,
                       capture_output=True, text=True).stdout.splitlines()
bad = 0
have = set(paths)
mans = [p for p in paths if p.split("/")[-1] == "SHA256SUMS" and p + ".relative" not in have]
mans += [p for p in paths if p.split("/")[-1] == "SHA256SUMS.relative"]
for man in sorted(mans):
    d = man[: man.rindex("/") + 1] if "/" in man else ""
    ok = fails = 0
    for line in blob(man).decode("utf8", "replace").splitlines():
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        name = name.strip().lstrip("*")
        if name.startswith("./"):
            name = name[2:]
        try:
            good = hashlib.sha256(blob(d + name)).hexdigest() == h
            why = "hash differs"
        except subprocess.CalledProcessError:
            good, why = False, "not found relative to manifest folder"
        if good:
            ok += 1
        else:
            fails += 1
            print(f"FAIL {man}: {name} ({why})")
    print(f"{'OK  ' if not fails else 'FAIL'} {man}: {ok}/{ok + fails}")
    bad += fails
sys.exit(1 if bad else 0)
