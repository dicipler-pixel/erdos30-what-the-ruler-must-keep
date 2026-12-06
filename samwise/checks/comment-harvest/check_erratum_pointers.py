#!/usr/bin/env python3
"""Fail a submission folder whose ERRATUM.md quotes a delivered sentence
that still appears in the folder unmarked.

A line is marked if it, or the line immediately before or after it, contains
a pointer of the form "(corrected: see ERRATUM.md item N)", or if the folder
README names that file together with "ERRATUM.md item N".

Usage:
    python3 check_erratum_pointers.py [folder ...]
    python3 check_erratum_pointers.py --tree <repo-root>

Exit 1 if any unmarked hit is found. No folder / no ERRATUM.md is a pass.
Proposed as REVIEW.md W67; not wired into CI.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

POINTER_RE = re.compile(
    r"\(corrected:\s*see\s*ERRATUM\.md(?:\s+item\s+(\d+))?\)",
    re.I,
)
ITEM_HEAD = re.compile(r"^##\s+(\d+)\.\s+", re.M)
DELIVERED = re.compile(
    r"\*\*As delivered\.\*\*\s*\"(.+?)\"",
    re.S,
)
SKIP_NAMES = {"ERRATUM.md", "SHA256SUMS", "SHA256SUMS.relative"}
TEXT_SUFFIX = {
    ".md", ".txt", ".out", ".py", ".js", ".c", ".cpp", ".h", ".lean",
    ".tex", ".json", ".jsonl", ".sh", ".yml", ".yaml",
}


def normalize(s: str) -> str:
    s = s.replace("`", "")
    s = s.replace("'", "'").replace("'", "'")
    s = re.sub(r"\s+", " ", s)
    s = s.strip().lower()
    # so "no larger than three" matches a quote that used "3"
    s = re.sub(r"\bthree\b", "3", s)
    return s


def parse_erratum(text: str) -> list[tuple[int, str]]:
    """Return (item_number, delivered_quote) pairs."""
    items: list[tuple[int, str]] = []
    parts = ITEM_HEAD.split(text)
    # parts: preamble, num, body, num, body, ...
    for i in range(1, len(parts), 2):
        num = int(parts[i])
        body = parts[i + 1] if i + 1 < len(parts) else ""
        m = DELIVERED.search(body)
        if not m:
            continue
        quote = m.group(1).strip().rstrip(".")
        items.append((num, quote))
    return items


def cores(quote: str) -> list[str]:
    """Exact quote plus a distinctive mid-span, so a paraphrased README line still hits."""
    n = normalize(quote)
    out = [n]
    words = n.split()
    if len(words) >= 8:
        # last 8 words often survive a paraphrase ("largest of eight numbers no larger than 3")
        out.append(" ".join(words[-8:]))
        out.append(" ".join(words[:8]))
    return out


def readme_covers(readme: str, filename: str, item: int) -> bool:
    if not readme:
        return False
    low = readme.lower()
    return (
        filename.lower() in low
        and f"erratum.md item {item}" in low
    )


def iter_text_files(folder: Path) -> list[Path]:
    files = []
    for p in folder.rglob("*"):
        if not p.is_file():
            continue
        if p.name in SKIP_NAMES or p.name.startswith("."):
            continue
        if p.suffix.lower() in TEXT_SUFFIX or p.suffix == "":
            files.append(p)
    return files


def check_folder(folder: Path) -> list[str]:
    erratum = folder / "ERRATUM.md"
    if not erratum.is_file():
        return []
    items = parse_erratum(erratum.read_text(encoding="utf-8", errors="replace"))
    if not items:
        return [f"{folder}: ERRATUM.md has no parseable 'As delivered' quotes"]
    readme_text = ""
    for name in ("README.md", "readme.md"):
        rp = folder / name
        if rp.is_file():
            readme_text = rp.read_text(encoding="utf-8", errors="replace")
            break
    hits: list[str] = []
    for path in iter_text_files(folder):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        lines = text.splitlines()
        # two-line windows catch a quote split across a print() pair.
        # Attribute the hit to the first line that is needed: skip a lead-in
        # line when the core already lives entirely on the next line.
        for i, line in enumerate(lines):
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            nl = normalize(line)
            nn = normalize(nxt)
            nw = normalize(line + " " + nxt) if nxt else nl
            if not nw:
                continue
            span = []
            if i > 0:
                span.append(lines[i - 1])
            span.append(line)
            if nxt:
                span.append(nxt)
            if i + 2 < len(lines):
                span.append(lines[i + 2])
            span_text = "\n".join(span)
            rel = path.relative_to(folder)
            for num, quote in items:
                matched = None
                for c in cores(quote):
                    if not c:
                        continue
                    if c in nl:
                        matched = c
                        break
                    if c in nw and c not in nn:
                        matched = c
                        break
                if not matched:
                    continue
                ptr = POINTER_RE.search(span_text)
                covered = bool(ptr) or readme_covers(readme_text, path.name, num)
                if not covered:
                    hits.append(
                        f"{folder}/{rel}:{i+1}: unmarked erratum item {num}: {line.strip()[:160]}"
                    )
                    break  # one report per starting line
    # unique, stable
    seen = set()
    uniq = []
    for h in hits:
        if h not in seen:
            seen.add(h)
            uniq.append(h)
    return uniq


def find_folders(root: Path) -> list[Path]:
    return sorted({p.parent for p in root.rglob("ERRATUM.md") if p.is_file()})


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folders", nargs="*", type=Path)
    ap.add_argument("--tree", type=Path, help="scan a repo tree for ERRATUM.md")
    args = ap.parse_args(argv)
    folders: list[Path] = []
    if args.tree:
        folders.extend(find_folders(args.tree))
    folders.extend(p for p in args.folders)
    if not folders:
        ap.print_help()
        return 2
    all_hits: list[str] = []
    for f in folders:
        all_hits.extend(check_folder(f.resolve()))
    if all_hits:
        print(f"FAIL: {len(all_hits)} unmarked erratum line(s)")
        for h in all_hits:
            print(h)
        return 1
    print(f"PASS: {len(folders)} folder(s) with every delivered quote marked or gone")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
