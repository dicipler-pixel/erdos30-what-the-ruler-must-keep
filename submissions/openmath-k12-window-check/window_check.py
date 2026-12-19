#!/usr/bin/env python3
# SCRIPT: window_check.py -- the prize-window integer and node counts for the five verified k=12 spans.
"""Two checks, both against an independent source inside this repository.

1. The five input rows (span, U, node count) must equal the merged coordinator record at
   submissions/openmath-k12-census-completion/coordinator-157-162.out (PR #56, already on main).
   That file is read relative to the repository root; the input rows below are checked against that file.
2. For each span the exact prize-window integer u = U + 1 must be the unique integer in 1..399 with
   4(2u-1)^4 <= 81N^3 < 4(2u+1)^4, where N = span + 1.

`--control` runs five rows with the node count raised by one through the SAME validator and requires every
one of them to be rejected. This script runs no search and repeats no census.

Usage: python3 window_check.py [--control]
"""
import re
import sys
from pathlib import Path

SOURCE = Path("submissions/openmath-k12-census-completion/coordinator-157-162.out")
LINE = re.compile(r"^nodes=(\d+) sols=0 \(k=12 Lmax=(\d+) U=(\d+) farLim=(\d+)\)$")

# the five rows this packet asserts: span, U, recorded zero-solution node count
ROWS = [
    (157, 46, 1561381117),
    (158, 46, 1598908103),
    (159, 47, 988447256),
    (160, 47, 1002558760),
    (161, 47, 1016651187),
]


def read_source(root):
    path = root / SOURCE
    if not path.is_file():
        raise SystemExit(f"independent source missing: {path}")
    table = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = LINE.match(line.strip())
        if line.strip().startswith("nodes=") and not m:
            raise SystemExit("malformed coordinator row")
        if m:
            nodes, span, u = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if span in table:
                raise SystemExit(f"duplicate coordinator span {span}")
            table[span] = (u, nodes)
    if set(table) != set(range(157, 163)):
        raise SystemExit("expected six coordinator rows for spans 157..162")
    return table


def holds(u, N):
    return 4 * (2 * u - 1) ** 4 <= 81 * N ** 3 < 4 * (2 * u + 1) ** 4


def windows(N):
    return [v for v in range(1, 400) if holds(v, N)]


def validate(rows, source):
    """The single validator used by both the real run and the control."""
    errors = []
    for span, U, count in rows:
        if span not in source:
            errors.append(f"span {span}: absent from the coordinator record")
            continue
        src_u, src_nodes = source[span]
        if U != src_u:
            errors.append(f"span {span}: U={U} but the coordinator record has U={src_u}")
        if count != src_nodes:
            errors.append(f"span {span}: nodes={count} but the coordinator record has nodes={src_nodes}")
        N, u = span + 1, U + 1
        if not holds(u, N):
            errors.append(f"span {span}: u={u} does not satisfy the exact window inequality")
        uniq = windows(N)
        if uniq != [u]:
            errors.append(f"span {span}: window integer is not unique in 1..399 (got {uniq})")
    return errors


def main():
    if sys.argv[1:] not in ([], ["--control"]):
        raise SystemExit("Usage: python3 window_check.py [--control]")
    source = read_source(Path(__file__).resolve().parents[2])
    print(f"# independent source: {SOURCE} ({len(source)} spans parsed)")
    if [row[0] for row in ROWS] != list(range(157, 162)):
        raise SystemExit("expected one row per span 157..161 in order")
    errors = validate(ROWS, source)
    if errors:
        for error in errors:
            print(f"FAIL {error}")
        return 1

    if sys.argv[1:]:
        for span, U, count in ROWS:
            errs = validate([(span, U, count + 1)], source)
            if len(errs) != 1 or "nodes=" not in errs[0]:
                raise SystemExit(f"FAIL span {span}: count mutation missed")
            print(f"ok   span {span}: nodes={count + 1} rejected by the same validator -> {errs[0]}")
        extra = validate([(157, 46, 1561381117 + 1)] * 5, source)
        if len(extra) != 5:
            raise SystemExit("FAIL repeated count mutation")
        print(f"ok   five identical mutations also rejected: {len(extra)} error(s)")
        for span, U, count in ROWS:
            altered = source.copy()
            altered[span] = (U + 1, count)
            errs = validate([(span, U + 1, count)], altered)
            if not any("does not satisfy" in e for e in errs):
                raise SystemExit(f"FAIL span {span}: paired window mutation missed")
            print(f"ok   span {span}: paired wrong U={U + 1} rejected by the inequality")
        print("PASS control (5 count changes, 5 repeats, 5 paired window changes)")
        return 0

    for span, U, count in ROWS:
        N, u = span + 1, U + 1
        print(f"ok   span {span} N={N} u={u} nodes={count}: count matches the coordinator record, "
              f"and u is the unique integer in 1..399 satisfying 4(2u-1)^4 <= 81N^3 < 4(2u+1)^4")
    print("PASS window check (5 verified spans, 0 failure(s)); span 162 not claimed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
