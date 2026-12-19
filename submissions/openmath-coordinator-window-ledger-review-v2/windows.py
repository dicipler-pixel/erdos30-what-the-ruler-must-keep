# SCRIPT: windows.py
"""Exact cutoff checks and four reconstructed examples. No census is executed."""
from itertools import combinations
from math import isqrt
from pathlib import Path

LEFT = (0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85)
RIGHT = tuple(85 - m for m in reversed(LEFT))


def cutoff(span):
    return (isqrt(isqrt(81 * (span + 1)**3 // 4)) - 1) // 2


def valid(marks):
    ds = {y - x for x, y in combinations(marks, 2)}
    return (len(marks) == len(set(marks)) == 13 and marks[0] == 0
            and tuple(sorted(marks)) == marks and len(ds) == 78
            and set(range(1, cutoff(marks[-1]) + 1)) <= ds)


def check_table(rows):
    if [row[0] for row in rows] != list(range(106, 224)):
        raise ValueError("expected ordered consecutive spans 106..223")
    for span, u, count in rows:
        t = 81 * (span + 1)**3
        if cutoff(span) != u or not 4 * (2*u + 1)**4 <= t < 4 * (2*u + 3)**4:
            raise ValueError("wrong cutoff")
        if span in (142, 143) and count != 2:
            raise ValueError("witness rows changed")


path = Path(__file__).resolve().parent / "negative-controls/census_output_k13.txt"
rows = [tuple(map(int, line.split()[:3])) for line in path.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")]
check_table(rows)
print("118 cutoff checks passed, spans 106..223")
for label, core in (("original", LEFT), ("reflected", RIGHT)):
    tops = [s for s in range(106, 224) if valid(core + (s,))]
    print(label, "admissible single tops", *tops)
for span in (142, 143):
    a = RIGHT + (span,)
    b = tuple(span - m for m in reversed(a))
    if a == b or cutoff(span) != 43:
        raise ValueError("wrong orientation or coverage")
    for marks in (a, b):
        if not valid(marks):
            raise ValueError("invalid witness")
        ds = sorted(y-x for x,y in combinations(marks,2))
        if ds[:47] != list(range(1, 48)) or 48 in ds:
            raise ValueError("wrong first missing difference")
        print("span", span, "marks", *marks, "78 distinct differences, first gap 48")
    if valid(LEFT + (span,)) or valid(RIGHT + (85,)):
        raise ValueError("negative control accepted")
    print("rejected wrong core orientation and repeated endpoint")
for bad in (rows[1:], rows + [rows[0]], [(106,35,0)] + rows[1:]):
    try:
        check_table(bad)
    except ValueError:
        continue
    raise ValueError("bad table accepted")
print("rejected missing row, duplicate and changed cutoff")
