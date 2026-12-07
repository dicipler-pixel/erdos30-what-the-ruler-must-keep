#!/usr/bin/env python3
# SCRIPT: verify_corrections.py -- exact counterexamples and Singer-orbit scope controls.
from fractions import Fraction
from math import comb, gcd
from singer_dial import singer_set, dial_gaps, check_planar

GAPS16 = [20, 19, 5, 6, 2, 27, 7, 31, 10, 12, 3, 1, 17, 28, 9, 14, 62]
GAPS32 = [1, 2, 4, 8, 16, 23, 9, 46, 18, 11, 81, 36, 22, 21, 40, 10, 91,
          13, 59, 17, 27, 42, 80, 20, 5, 52, 38, 87, 26, 19, 66, 33, 34]
A11 = [1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46]


def arc_count(gaps, threshold):
    total = 0
    for i in range(len(gaps)):
        partial = 0
        for step in range(1, len(gaps)):
            partial += gaps[(i+step-1) % len(gaps)]
            if partial > threshold:
                break
            total += 1
    return total


def maximal_runs(gaps, threshold):
    if all(g <= threshold for g in gaps):
        return [len(gaps)]
    runs, current = [], 0
    start = next(i for i, g in enumerate(gaps) if g > threshold)
    for step in range(1, len(gaps)+1):
        if gaps[(start+step) % len(gaps)] <= threshold:
            current += 1
        else:
            if current:
                runs.append(current)
            current = 0
    return runs


for q, gaps, pass_total, fail_total in [(16, GAPS16, 153, 154), (32, GAPS32, 561, 562)]:
    q, v, marks = singer_set(q.bit_length()-1)
    assert [length for _, length in dial_gaps(marks, v)] == gaps
    assert sum(gaps) == v and len(set(gaps)) == len(gaps)
    arc_sums = [partial for i in range(len(gaps)) for partial in
                [sum(gaps[(i+s) % len(gaps)] for s in range(step))
                for step in range(1, len(gaps))]]
    assert sorted(arc_sums) == list(range(1, v))
    assert max(gaps) < pass_total < fail_total <= v-1
    assert comb(len(gaps)+1, 2) == pass_total
    fails = []
    for threshold in range(1, v):
        runs = maximal_runs(gaps, threshold)
        bound = sum(comb(run+1, 2) for run in runs)
        arcs = arc_count(gaps, threshold)
        if threshold < max(gaps):
            assert threshold <= bound <= comb(sum(g <= threshold for g in gaps)+1, 2)
        if threshold > bound:
            fails.append((threshold, arcs, bound))
    assert fails[0] == (fail_total, fail_total, pass_total)
    assert all(threshold >= fail_total for threshold, _, _ in fails)
    assert arc_count(gaps, pass_total) == pass_total
    print(f"FULL RUN q={q}: T={pass_total} gives cap={pass_total}=arc_count; "
          f"T={fail_total} gives cap={pass_total}<arc_count={fail_total}; "
          f"{len(fails)} failures through T={v-1}")
print("PROPER-RUN RANGE: if T<max(gaps), the original run proof handles every maximal run; "
      "if all gaps<=T, r=k>=j directly, preserving the triangular rank corollary")

# Law 2 bounds j-1 gaps by all arcs among their j marks, so these generic caps
# are an UPPER bound, not a lower bound, on the actual small-cover thresholds.
generic = lambda j: 1 + comb(j, 2)
assert all(actual <= generic(j) for j, actual in enumerate(A11, 1))
labelled = lambda j: A11[j-1] if j <= len(A11) else generic(j)

def bound(q, caps, m):
    k, v = q+1, q*q+q+1
    b = k-m
    numerator = v - sum(caps(j) for j in range(1, m+1)) + comb(b, 2)
    return Fraction(numerator, b)


def bound_ceiling(q, caps, m):
    value = bound(q, caps, m)
    return (value.numerator + value.denominator - 1) // value.denominator


def panel(q, caps):
    return max((bound_ceiling(q, caps, m), -m) for m in range(1, q+1))

best_generic, neg_arg_generic = panel(25, generic)
best_actual, neg_arg_actual = panel(25, labelled)
assert best_generic == 40 and neg_arg_generic == -4
assert best_actual == 41 and neg_arg_actual == -6
assert bound(25, generic, 6) == 40 and bound(25, labelled, 6) == Fraction(803, 20)
assert A11[4] == 10 < generic(5) == 11
print(f"CAP MONOTONICITY: A_j<=1+C(j,2); at q=25 max-ceiling(generic)={best_generic}, "
      f"max-ceiling(actual)={best_actual}")
print("CAP EXACT FRACTIONS: at M=6 exact B(generic)=800/20=40 and "
      f"B(actual)={bound(25, labelled, 6)}, with exact ceiling(actual)=41")
print("CONDITIONAL ONLY: Lam(h)>=c*h^2 is still sufficient for the weaker "
      "max B(M)<=1.5q+O(sqrt(q)); no unconditional 1/3 coefficient is claimed")

LEVEL_TABLE = {1:1, 2:2, 3:2, 4:3, 5:3, 6:3, 7:4, 8:4, 9:4, 10:5,
               11:5, 12:5, 13:5, 14:6, 15:6, 16:6, 17:6, 18:6, 19:7,
               20:7, 21:7, 22:8, 23:8, 24:8, 25:8, 26:8, 27:8, 28:8,
               29:9, 30:9, 31:9, 32:9, 33:9, 34:9, 35:9, 36:9, 37:9,
               38:10, 39:10, 40:10, 41:10, 42:10, 43:10, 44:10, 45:10,
               46:11, 47:11}
assert set(LEVEL_TABLE) == set(range(1, 48))
bad = [L for L, s in LEVEL_TABLE.items()
       if s*s*10000 < 141**2*L or s*s*10000 > 172**2*L]
assert bad == [1, 3, 5, 6, 9, 13]
assert [L for L, s in LEVEL_TABLE.items() if s*s*10000 < 141**2*L] == bad
for L in range(14, 48):
    s = LEVEL_TABLE[L]
    assert 141**2*L <= s*s*10000 <= 172**2*L
print(f"MEASURED RANGE: source integer table has ratio outside [1.41,1.72] at L={bad}; "
      "integer-square comparisons, no asymptotic claim")

# Scope: an orbit of a Singer set is computed, not a classification of every
# cyclic planar difference set.  Translation really does preserve all gaps.
for m, expected_minimum in [(2, 10), (3, 18), (4, 44), (5, 76), (6, 185), (7, 464)]:
    q, v, marks = singer_set(m)
    assert check_planar(marks, v) and len(marks) == q+1
    assert {(2*x) % v for x in marks} == set(marks)
    for offset in (1, 5, v-1, v//2):
        moved = sorted((x+offset) % v for x in marks)
        assert sorted(g for _, g in dial_gaps(moved, v)) == sorted(g for _, g in dial_gaps(marks, v))
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    minima = [max(g for _, g in dial_gaps(sorted((u*x) % v for x in marks), v)) for u in units]
    assert min(minima) == expected_minimum
    print(f"SINGER-ORBIT MINIMUM q={q}: {expected_minimum} ({len(units)} unit dilates); "
          "translation invariant; all-planar completeness NOT tested")
print("ALL INTEGER CORRECTION AND SCOPE CHECKS PASSED")
