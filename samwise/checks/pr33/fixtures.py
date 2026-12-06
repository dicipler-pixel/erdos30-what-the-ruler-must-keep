# SCRIPT: fixtures.py
# Samwise independent check of PR #33 fixture claims (mod 12, 19, 30, 22, breaker).
from itertools import combinations
from fractions import Fraction
from indep_lib import collisions, min_del, cyclic_ok
def covers(D, ev): return all(any(x in e for x in D) for e in ev)
def repairs(a, M, k): return [D for D in combinations(a, k) if cyclic_ok([x for x in a if x not in D], M)]
for a, M in [([0,1,4,9,11],12),([0,1,4,9,11],22),([0,1,4,10,15,17],19),([0,1,3,8,19,23,29],30),([0,1,3,10,18,23,29],30)]:
    ev = collisions(a, M); S = list(dict.fromkeys(ev)); r = min_del(a, M)
    print('a',a,'M',M,'rho',r,'events',len(ev),'supports',len(S),'min repairs',len(repairs(a,M,r)))
    paircov = max(sum(any(x in e for x in P) for e in ev) for P in combinations(a,2))
    print('  max pair coverage', paircov, 'of', len(ev), '; pair cut rejects budget 2:', paircov < len(ev))
    if M == 12:
        for e in ev: print('  ', sorted(e))
        ok3 = [T for T in combinations(S,3) if not any(covers([x],T) for x in a)]
        print('  3-support subsets with no single-mark cover:', len(ok3), [list(map(sorted,T)) for T in ok3][:3])
        print('  lengths 3,9 vs 4,8 supports:', sorted({0,1,4,9}))
    if M == 19:
        hits = {x: sum(x in e for e in S) for x in a}
        ov = {(x,y): sum((x in e) and (y in e) for e in S) for x,y in combinations(a,2)}
        print('  hits per mark', hits, 'pair overlaps min/max', min(ov.values()), max(ov.values()))
        print('  each support necessary:', all(min_del_support(S[:i]+S[i+1:], a) == 2 for i in range(len(S))) if False else 'see below')
        for i in range(len(S)):
            sub = S[:i]+S[i+1:]
            print('   drop', sorted(S[i]), '-> 2-cover exists:', any(covers(P, sub) for P in combinations(a,2)))
        x = Fraction(1,3)
        print('  primal 1/3: each support load', {sum(x for m in e) for e in S}, 'total', x*len(a), '; dual load per mark', {x*hits[m] for m in a}, 'total', x*len(S))
# breaker
a=[0,4,19,26,35,46,56,58,59,64]; M=78
ev = collisions(a,M); r = min_del(a,M)
I = {x: frozenset(i for i,e in enumerate(ev) if x in e) for x in a}
best=-1; pq=None
for x,y in combinations(a,2):
    h=len(I[x]|I[y])
    if h>best: best=h; pq=(x,y)
rest=[x for x in a if x not in pq]
r2 = min_del(rest, M)
print('breaker sidon-line', len({y-x for x,y in combinations(a,2)})==45, 'M',M,'rho',r,'events',len(ev),'greedy pair',pq,'covers',best,'; best completion after pair', 2+r2)
