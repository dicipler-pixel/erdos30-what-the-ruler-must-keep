#!/usr/bin/env python3
# SCRIPT: verify_address_census.py -- full-unit and sign-reduced record-gap counts.
from math import gcd
from singer_dial import singer_set, dial_gaps, interior_interval, check_planar

EXPECTED = [
    (2, 4, 10, 5, (13, 9), ((-6, 2), (-2, 6))),
    (3, 8, 28, 18, (49, 27), ((-24, 2), (-2, 24))),
    (4, 16, 72, 45, (133, 71), ((-66, 4), (-4, 66))),
    (5, 32, 198, 178, (301, 197), ((-150, 46), (-46, 150))),
    (6, 64, 568, 455, (673, 567), ((-336, 230), (-230, 336))),
]


def analyze(m):
    q, v, marks = singer_set(m)
    assert len(marks) == q + 1 and 0 not in marks
    assert {(2*x) % v for x in marks} == set(marks)
    assert check_planar(marks, v)
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    reduced, seen = [], set()
    for u in units:
        if u in seen:
            continue
        reduced.append(u)
        stack = [u]
        while stack:
            z = stack.pop()
            if z not in seen:
                seen.add(z)
                stack.extend(((2*z) % v, (-z) % v))
    assert len(seen) == len(units)

    records = []
    for u in units:
        current = sorted((u*x) % v for x in marks)
        for start, length in dial_gaps(current, v):
            inside, wrapped = interior_interval(start, length, v)
            assert wrapped == (0 in inside)
            records.append((u, start, length, inside))
    best = max(row[2] for row in records)
    record_interiors = sorted({row[3] for row in records if row[2] == best})
    assert len(record_interiors) == 2
    union = set().union(*map(set, record_interiors))
    off_zero = max(length for _, _, length, inside in records if 0 not in inside)

    def support(selected_units):
        maximum = [0]*v
        for u, start, length, inside in records:
            if u not in selected_units:
                continue
            for y in inside:
                maximum[y % v] = max(maximum[y % v], length)
        return maximum

    all_units = support(set(units))
    reduced_units = support(set(reduced))
    full_support = {a for a in range(v) if all_units[a] == best}
    reduced_support = {a for a in range(v) if reduced_units[a] == best}
    assert full_support == {y % v for y in union}
    assert len(full_support) == len(union) == 2*(best-1)-len(set(record_interiors[0]) & set(record_interiors[1]))
    assert max(all_units[a] for a in range(1, v)) == best
    assert max(all_units) == best
    assert any(0 in interval for interval in record_interiors)
    assert best != off_zero
    intervals = tuple((r[0], r[-1]) for r in record_interiors)
    return dict(q=q, G_star=best, Goff_star=off_zero,
                full_and_reduced_support=(len(full_support), len(reduced_support)),
                record_interval_endpoints=intervals,
                intersection_size=len(set(record_interiors[0]) & set(record_interiors[1])),
                dial_orbits=len(reduced))

for m, q, best, off_zero, support_counts, endpoints in EXPECTED:
    got = analyze(m)
    assert got["q"] == q and got["G_star"] == best and got["Goff_star"] == off_zero
    assert got["full_and_reduced_support"] == support_counts
    assert got["record_interval_endpoints"] == endpoints
    print(got)
print("PASS: exact full-unit/sign-reduced support, Gstar_nonzero and Goff_star at q=4,8,16,32,64")
