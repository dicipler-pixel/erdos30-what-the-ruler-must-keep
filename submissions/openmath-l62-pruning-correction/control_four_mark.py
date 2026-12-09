#!/usr/bin/env python3
# SCRIPT: L62_HALL_INDUCED_CONTROL_04
"""A four-mark case where committing one Hall matching discards every valid solution.

Marks 0, x, x+y, x+y+1 -- gaps x, y, 1 with x,y free in 1..4, labels 1..3.
Two labels are missing, {2,3}. The filtered relation has perfect matchings; the
greedy one is M = {3:(0,1), 2:(1,2)}, which forces x=3 and y=2. No clean
completion induces M. A different matching, {2:(1,2), 3:(1,3)}, is induced by
(x,y)=(4,2). So the failure is not that no matching works: it is that the chosen
one need not, which is why a search may not commit to it.
Run: python3 control_four_mark.py
"""
import itertools

L = 3
PAIRS = [(i, j) for i in range(4) for j in range(i + 1, 4)]

def report(x, y):
    m = [0, x, x + y, x + y + 1]
    cnt, at = {}, {}
    for (i, j) in PAIRS:
        v = m[j] - m[i]
        if v <= L:
            cnt[v] = cnt.get(v, 0) + 1
            at.setdefault(v, []).append((i, j))
    return m, cnt, at, all(c <= 1 for c in cnt.values())

print("marks: 0, x, x+y, x+y+1 ; labels 1..3 ; forced pair (2,3) has label 1")
clean = []
for x, y in itertools.product(range(1, L + 2), repeat=2):
    m, cnt, at, cl = report(x, y)
    print("  x=%d y=%d marks=%s labels=%s %s" % (x, y, m, sorted(cnt), "CLEAN" if cl else ""))
    if cl: clean.append((x, y, at))
print("\nclean completions:", [(x, y) for x, y, _ in clean])

rel = {d: set() for d in (2, 3)}
for x, y, at in clean:
    for d in (2, 3):
        for p in at.get(d, []): rel[d].add(p)
print("filtered relation:", {d: sorted(rel[d]) for d in rel})

M = {3: (0, 1), 2: (1, 2)}          # the greedy matching
M2 = {2: (1, 2), 3: (1, 3)}         # a second perfect matching, induced by (x,y)=(4,2)
for name, Mx in (("greedy M", M), ("second M2", M2)):
    ind = [(x, y) for x, y, at in clean if all(Mx[d] in at.get(d, []) for d in Mx)]
    print("%-10s %s -> induced by %s" % (name, Mx, ind))

assert clean, "the case must be completable"
assert all(M[d] in rel[d] for d in M), "M must be a matching in the filtered relation"
assert not any(all(M[d] in at.get(d, []) for d in M) for _, _, at in clean), "M must not be induced"
assert any(all(M2[d] in at.get(d, []) for d in M2) for _, _, at in clean), "M2 must be induced"
print("\nVERDICT: four marks, two matchings, one of them destroys every solution.")
print("Committing to a Hall matching is unsound; the L=62 case is the same failure at scale.")
