# SCRIPT: SAMWISE_PR6_SPLIT_SWEEP
# Which small orders (k, D) with at least one ruler have a difference-multiset class split by m*?
import sys; sys.path.insert(0, 'samwise/checks')
from pr6_order_invariant_samwise import sets_of, dvec, is_ruler, delta_fast, mstar_literal
from collections import defaultdict
for k in range(4, 8):
    for D in range(k, 26):
        S = list(sets_of(k, D)); R = [A for A in S if is_ruler(A)]
        if not R: continue
        dR = [dvec(B) for B in R]
        ms = {A: max(delta_fast(dvec(A), d) for d in dR) for A in S}
        cls = defaultdict(list)
        for A in S: cls[tuple(sorted(dvec(A)))].append(A)
        split = [c for c in cls.values() if len({ms[A] for A in c}) > 1]
        if split: print(k, D, "rulers", len(R), "split classes", len(split), "first", [(A, ms[A]) for A in split[0]])
print("sweep done")
