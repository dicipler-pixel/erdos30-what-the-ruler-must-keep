# SCRIPT: check_inventory.py
"""Offline index integrity by default. --history compares actual pinned Git objects."""
import argparse
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ORIGINAL = "f759c963f014d3f20da44a14fdd0a7512498a05c"
PACKET = "submissions/openmath-deepseek-session-2026-12-08"


def check(rows):
    if len(rows) != 49 or len({r["original"] for r in rows}) != 49:
        raise ValueError("expected 49 distinct paths")
    if Counter(r["pr"] for r in rows) != Counter({"63":4, "64":1, "65":24, "66":20}):
        raise ValueError("preservation distribution changed")
    counts = Counter()
    for row in rows:
        path = Path(row["original"])
        status = row["status"]
        if path.is_absolute() or ".." in path.parts or not path.parts:
            raise ValueError("invalid path")
        if not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]):
            raise ValueError("invalid digest")
        for key in ("preserved_at", "comparison"):
            if not re.fullmatch(r"[0-9a-f]{40}", row[key]):
                raise ValueError("invalid revision")
        if not row["source_path"].startswith("submissions/") or ".." in Path(row["source_path"]).parts:
            raise ValueError("invalid source")
        if status == "unique":
            if row["pr"] != "66" or row["preserved_at"] != ORIGINAL or row["source_path"] != f"{PACKET}/{path}":
                raise ValueError("lost provenance")
            if str(path) != "reproduction/main.tex" and not (HERE/path).is_file():
                raise ValueError(f"missing {path}")
            if str(path) == "reproduction/main.tex" and (HERE/path).exists():
                raise ValueError("third-party source must remain outside packet")
        else:
            local = HERE / path
            if row["pr"] == "66" or local.is_symlink() or not local.is_file():
                raise ValueError(f"missing retained copy {path}")
            if sha256(local.read_bytes()).hexdigest() != row["sha256"]:
                raise ValueError(f"retained copy changed {path}")
        counts[status] += 1
    if counts != Counter(unique=20, identical=25, revised=4):
        raise ValueError("unexpected inventory counts")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def history(rows):
    paths = set(git("ls-tree", "-r", "--name-only", ORIGINAL + ":" + PACKET).decode().splitlines())
    if paths != {r["original"] for r in rows}:
        raise ValueError("source inventory mismatch")
    for row in rows:
        for rev, path, equal in [(ORIGINAL, PACKET + "/" + row["original"], True),
                                 (row["preserved_at"], row["source_path"], True),
                                 (row["comparison"], row["source_path"], row["status"] != "revised")]:
            actual = sha256(git("cat-file", "blob", rev + ":" + path)).hexdigest()
            if (actual == row["sha256"]) != equal:
                raise ValueError(f"unexpected hash comparison {rev} {path}")
    print("PASS 49 original, 49 preservation and 49 comparison hashes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--history", action="store_true")
    args = parser.parse_args()
    rows = list(csv.DictReader((HERE/"inventory.tsv").read_text().splitlines(), delimiter="\t"))
    check(rows)
    print("49 original paths, 20 unique, 29 historical matches (25 identical, 4 revised)")
    for bad in ([], rows[:-1], rows[:-1] + rows[:1], [dict(rows[0], sha256="bad")] + rows[1:]):
        try:
            check(bad)
        except ValueError:
            continue
        raise ValueError("bad index accepted")
    print("rejected empty inventory, missing row, duplicate and malformed digest")
    corrupt = [dict(r) for r in rows]
    next(r for r in corrupt if r["pr"] != "66")["sha256"] = "0" * 64
    try:
        check(corrupt)
    except ValueError as exc:
        if not str(exc).startswith("retained copy changed "):
            raise
    else:
        raise ValueError("incorrect retained digest accepted")
    print("PASS 29 retained copies, rejected incorrect retained digest")
    if args.history:
        history(rows)
