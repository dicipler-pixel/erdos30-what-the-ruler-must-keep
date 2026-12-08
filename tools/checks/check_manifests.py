# SCRIPT: check_manifests.py
# Written by Samwise (samwise/checks/check_manifests.py, samwise branch at aa1f4aa). Copied unchanged.
"""Check every SHA256SUMS in the tree at one git ref (REVIEW.md W25, W26).

Usage: python3 check_manifests.py <ref>        e.g. origin/main

For each SHA256SUMS, every listed path must exist relative to that manifest's own
folder and match its hash. Prints OK/FAIL per manifest; exit 1 if any line fails.
A manifest is any file named SHA256SUMS or SHA256SUMS.<suffix> (W27). An archived
SHA256SUMS that may not be overwritten is reported SUPERSEDED, not FAIL, when a sibling
SHA256SUMS.relative passes in full and carries exactly the same multiset of hashes, with
each failing original path ending in the sibling's relative name.
This is what a required CI step should run on every PR (sha256sum -c in each folder).
"""
import hashlib, subprocess, sys

ref = sys.argv[1]

def blob(path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], check=True, capture_output=True).stdout

paths = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref], check=True,
                       capture_output=True, text=True).stdout.splitlines()
def is_manifest(path):
    b = path.split("/")[-1]
    return b == "SHA256SUMS" or b.startswith("SHA256SUMS.")

def entries(man):
    out = []
    try:
        text = blob(man).decode("utf-8")
    except UnicodeDecodeError as exc:
        return [(None, f"invalid UTF-8 at byte {exc.start}")]
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split(None, 1)
        if len(parts) < 2:
            out.append((None, line.strip()))
            continue
        h, name = parts
        name = name.strip().lstrip("*")
        if name.startswith("./"):
            name = name[2:]
        out.append((h, name))
    return out

def check(man):
    d = man[: len(man) - len(man.split("/")[-1])]
    ok, failed = 0, []
    for h, name in entries(man):
        if h is None:
            failed.append((name[:40], "malformed line; each line must be '<sha256>  <name>', regenerate with sha256sum"))
            continue
        try:
            good = hashlib.sha256(blob(d + name)).hexdigest() == h
            why = "hash differs"
        except subprocess.CalledProcessError:
            good, why = False, "not found relative to manifest folder"
        if good:
            ok += 1
        else:
            failed.append((name, why))
    return ok, failed

results = {m: check(m) for m in sorted(p for p in paths if is_manifest(p))}
bad = 0
for man, (ok, failed) in results.items():
    side = man + ".relative"
    if failed and man.split("/")[-1] == "SHA256SUMS" and side in results and not results[side][1]:
        orig, rel = entries(man), entries(side)
        if None not in [h for h, _ in orig + rel] and sorted(h for h, _ in orig) == sorted(h for h, _ in rel) and all(
            any(n == r or n.endswith("/" + r) for hh, r in rel if hh == h) for h, n in orig
        ):
            print(f"SUPR {man}: {ok}/{ok + len(failed)} from its folder; superseded by {side} (same hashes, relative paths)")
            continue
    for name, why in failed:
        print(f"FAIL {man}: {name} ({why})")
    print(f"{'OK  ' if not failed else 'FAIL'} {man}: {ok}/{ok + len(failed)}")
    bad += len(failed)
sys.exit(1 if bad else 0)
