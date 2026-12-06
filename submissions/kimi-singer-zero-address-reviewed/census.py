# SCRIPT: census.py
"""Exact census of the unit-dilate family: record gaps, through-0 gaps, address classes.

For every dial class u (mod <-1,2>) and every gap we record the maximum, whether the
address 0 lies in it, the through-0 gap L0(u), the through-1 gap L1(u), and the
per-address gap lengths grouped by the address class of u (a "class" is the set of
residues {a : gcd(a,v)=d} for a fixed divisor d of v).

Output: one JSON line per q plus a compact table.
"""
import json
import sys
from singer import build_D, dial_classes, gaps, _gcd
import numpy as np


def addr_class(a, v):
    """The Z_v^*-orbit of address a, encoded as gcd(a,v) (0 for a=0)."""
    return _gcd(a, v) if a % v else 0


def census(m, verbose=True):
    q, v, D, f = build_D(m)
    k = len(D)
    reps = dial_classes(v)
    Darr = np.array(D, dtype=np.int64)
    best = -1
    rec = {"m": m, "q": q, "v": v, "k": k, "classes": len(reps),
           "phi": sum(1 for u in range(1, v) if _gcd(u, v) == 1)}
    # per-class maxima over addresses, max gap overall, through-0, through-1
    L0max = L1max = 0
    L0list, L1list = [], []
    glob = -1
    glob_addrs = set()          # address classes attaining the global max
    zero_in_globmax = None
    ties = 0
    tie_dials = 0
    bestdial = None
    for u in reps:
        marks = np.sort((Darr * u) % v)
        g = np.diff(np.concatenate([marks, [marks[0] + v]]))
        mx = int(g.max())
        L0list.append(int(g[marks > (v - 0)][0]) if False else None)  # placeholder
        # through-0 and through-1 via searchsorted
        def gap_through(x):
            i = int(np.searchsorted(marks, x))
            # marks[i-1] < x <= marks[i]  (x not a mark when 0/1 not in dial)
            if i < len(marks) and marks[i] == x:
                return 0
            return int(g[i - 1])
        L0 = gap_through(0)
        L1 = gap_through(1)
        L0list[-1] = L0
        L1list.append(L1)
        L0max = max(L0max, L0)
        L1max = max(L1max, L1)
        nmax = int((g == mx).sum())
        tie_dials += 1
        ties += nmax
        if mx > glob:
            glob, glob_addrs, bestdial = mx, set(), u
            zero_in_globmax = (L0 == mx)
            bestgaps = [(int(marks[i]), int(g[i])) for i in range(len(g)) if g[i] == mx]
        elif mx == glob:
            if L0 == mx:
                zero_in_globmax = True
            for i in range(len(g)):
                if g[i] == mx:
                    bestgaps.append((int(marks[i]), mx))
    # every address of every gap of the record dial: which classes occur?
    classes_hit = set()
    for (s, L) in bestgaps:
        # interior addresses s+1 .. s+L-1 ; only need the class of a representative
        for t in range(1, min(L, 200)):
            classes_hit.add(addr_class((s + t) % v, v))
    rec.update(dict(global_max=glob, zero_in_record_gap=zero_in_globmax,
                    record_dial=bestdial, n_record_gaps_over_family=ties,
                    addrc_classes_at_global_max=sorted(classes_hit),
                    L0_max=L0max, L1_max=L1max,
                    L0_mean=sum(L0list) / len(L0list), L1_mean=sum(L1list) / len(L1list),
                    L0_max_dial=int(np.argmax(L0list)), L1_max_dial=int(np.argmax(L1list)),
                    avg_gap=v / k))
    if verbose:
        print(json.dumps(rec))
    return rec, L0list, L1list


if __name__ == "__main__":
    for m in [int(x) for x in sys.argv[1:]] or [2, 3, 4, 5, 6, 7]:
        census(m)
