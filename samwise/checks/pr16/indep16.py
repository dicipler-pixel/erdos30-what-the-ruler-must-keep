# SCRIPT: SAMWISE_INDEP_PR16
# Independent of erratum.py: delta via closed form min over pairs whose lengths differ of min(dA,dB).
from itertools import combinations
from collections import Counter, defaultdict
INF=float('inf')
def run(k,D):
    P=list(combinations(range(k),2))
    S=[(0,)+c+(D,) for c in combinations(range(1,D),k-2)]
    d={A:tuple(A[j]-A[i] for i,j in P) for A in S}
    R=[A for A in S if len(set(d[A]))==len(P)]
    def delta(A,B):
        v=[min(x,y) for x,y in zip(d[A],d[B]) if x!=y]
        return min(v) if v else INF
    ms={A:max(delta(A,B) for B in R) for A in S}
    return S,R,d,delta,ms
S,R,d,delta,ms=run(6,17)
print('rulers',len(R),R)
print('dist',sorted(Counter(ms.values()).items()))
print('m*=5',[A for A in S if ms[A]==5])
print('between',sorted({delta(A,B) for A in R for B in R if A!=B}))
print('rulers m*',[ms[A] for A in R])
A=(0,1,4,9,11,17); print('levels',[delta(A,B) for B in R])
# survival loop second method
def surv(A):
    for m in range(1,18):
        if not any(all((x<=j)==(y<=j) for j in range(1,m+1) for x,y in zip(d[A],d[B])) for B in R): return m
    return INF
print('survival agrees on all', all(surv(A)==ms[A] for A in S))
S7,R7,d7,delta7,ms7=run(7,25)
a,b=(0,3,7,10,15,16,25),(0,3,9,10,13,18,25)
print('pair',sorted(d7[a])==sorted(d7[b]),ms7[a],ms7[b])
cl=defaultdict(list)
for X in S7: cl[tuple(sorted(d7[X]))].append(X)
split=[v for v in cl.values() if len({ms7[x] for x in v})>1]
print('split classes',len(split),[(x,ms7[x]) for v in split for x in v])
