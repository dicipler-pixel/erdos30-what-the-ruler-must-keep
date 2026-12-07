# SCRIPT: verify.py
"""Rebuild the addressed suppliers and check the rank-13 inventory controls."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path

from sweep import pairs, viable


def check(name, cutoff, runs, first_failure=None, golomb=False, repeat=None):
    suppliers = defaultdict(list)
    for r, marks in enumerate(runs):
        assert marks[0] == 0
        assert all(0 < y - x <= cutoff for x, y in zip(marks, marks[1:]))
        for j, y in enumerate(marks):
            for i, x in enumerate(marks[:j]):
                suppliers[y - x].append((r, i, j, x, y))
    assert all(len(suppliers[d]) == 1 for d in range(1, cutoff + 1))
    if first_failure is not None:
        assert not suppliers.get(first_failure)
        assert first_failure == cutoff + 1
    if golomb:
        assert len(suppliers) == 78 and all(len(xs) == 1 for xs in suppliers.values())
    if repeat is not None:
        assert repeat > cutoff and len(suppliers[repeat]) == 2
    print(f"{name}: L={cutoff}, gaps={sum(len(a)-1 for a in runs)}, "
          f"pairs={sum(map(len, suppliers.values()))}, "
          f"first_missing={first_failure}, runs={runs}")
    for d in range(1, cutoff + 1):
        r, i, j, x, y = suppliers[d][0]
        print(f"{d}: run={r} indices={i},{j} marks={x},{y}")


def main():
    old = (0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85, 133)
    fifty = (0, 48, 50, 54, 72, 77, 88, 91, 103, 116, 123, 124, 133)
    sixty = (0, 35, 36, 44, 54, 59, 66, 87, 91, 93, 104, 107, 133)
    check("supplied positive control", 49, (old,), 50, golomb=True)
    check("50 through 56", 56, (fifty,), 57, golomb=True)
    check("57 through 60", 60, (sixty,), 61, golomb=True)
    check("13-gap cover", 61, (sixty, (0, 61)))
    check("repeats above cutoff control", 4, ((0, 1, 5, 7, 10),), repeat=5)
    for limit, total in ((48, 10), (48, 11), (50, 12), (61, 12)):
        split_caps = [(split, sum(map(pairs, split))) for split in viable(limit, total)]
        print(f"L={limit}, gaps={total}, capacity survivors={split_caps}")

    source = Path(__file__).resolve().parent.parent / "dot-ranked-gap-halving" / "replay.py"
    baseline = run_path(str(source))
    baseline["main"]()
    for k, old_cap, _, _, _, encoded in baseline["CASES"]:
        mask = int(encoded, 16)
        inventory = [i + 1 for i in range(mask.bit_length()) if mask >> i & 1]
        assert baseline["witness_ok"](inventory, k, old_cap + 1)
        assert inventory[12] <= 61
        print(f"q={k-1}: rank 13 is {inventory[12]} <= 61 at cap {old_cap+1}, "
              f"sum={sum(inventory)}")


if __name__ == "__main__":
    main()
