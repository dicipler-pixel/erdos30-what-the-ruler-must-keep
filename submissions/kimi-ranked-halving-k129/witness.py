# SCRIPT: witness.py -- turn an exact LP vertex into a literal integer inventory
"""Materialise the support of a stored exact LP vertex as a set of integers and
re-check the *integer* inventory axioms from the raw set: distinct, positive,
<= M, halving-closed, every rank condition, and the sum.

An all-integral vertex (all x in {0,1}) IS an integer inventory, so this is a
lower-bound witness, not an LP statement.
"""
import json
import sys
from fractions import Fraction

import verify_dual as vd


def build_witness(k, M, xs):
    vals = []
    for key, val in xs.items():
        a, b = key.strip("()").split(",")
        u, s = int(a), int(b)
        v = Fraction(val)
        assert v.denominator == 1, ("fractional vertex component", key, val)
        if v == 0:
            continue
        assert v == 1
        vals.extend(vd.prefix(u, s))
    return sorted(vals)


def check_inventory(k, M, vals, verbose=True):
    V = vd.V_of(k)
    assert len(vals) == len(set(vals)), "not distinct"
    assert len(vals) == k, ("cardinality", len(vals), k)
    assert all(1 <= v <= M for v in vals), "out of range"
    S = set(vals)
    for v in vals:                     # halving closure
        assert v % 2 or v // 2 in S, ("not halving closed", v)
    T = vd.threshold_list(M)
    for j, t in enumerate(T, start=1):
        c = sum(1 for v in vals if v <= t)
        assert c >= j, ("rank condition", j, t, c)
    tot = sum(vals)
    if verbose:
        print("k=%d M=%d  INTEGER INVENTORY: %d values, sum=%d, V=%d, V-sum=%d" %
              (k, M, len(vals), tot, V, V - tot))
        print("  values: %s" % vals)
        for j, t in enumerate(T, start=1):
            c = sum(1 for v in vals if v <= t)
            if j >= len(T) - 2:
                print("  rank j=%2d T=%3d count=%3d (need >=%d)  slack=%d" % (j, t, c, j, c - j))
    return tot


def main():
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 129
    Ms = [int(a) for a in sys.argv[2:]] or [212]
    fn = "lpvalues.json" if k == 129 else "lpvalues_small.json"
    data = json.load(open(fn))
    for M in Ms:
        c = data["%d:%d" % (k, M)]
        vals = build_witness(k, M, c["x"])
        tot = check_inventory(k, M, vals)
        assert tot == Fraction(c["obj"]), ("sum != LP value", tot, c["obj"])


if __name__ == "__main__":
    main()
