# SCRIPT: check.py
from fractions import Fraction
from itertools import combinations
from collections import Counter
from math import comb
def profiles(n,s,b=11):
    if n==0:
        yield ()
        return
    if s<1 or n>b*s:return
    for i in range(1,min(b,n)+1):
        for t in profiles(n-i,s-1,i):yield t+(i,)
def costs(t):
    m=sum(comb(a,2) for a in t)
    coeff=sorted([Fraction(8,a) for a in t for _ in combinations(range(a),2)], reverse=True)
    var=sum(c*i*i for i,c in enumerate(coeff,1))
    weights=sorted([2*j-a+1 for a in t for j in range(a)]*2+[0]*(62-2*sum(t)))
    cap=sum(x*y for x,y in zip(range(1,124,2),weights))//2
    return var,cap-m*(m+1)
odd=list(range(1,124,2))
assert sum(odd)==3844 and sum((d-62)**2 for d in odd)==79422
assert 31*126>3844
assert 2*sum(d*d for d in range(2,121,2))//5==118096
survive=[]
for n in range(32,41):
 for e in range(31,n):
    for r in range(max(0,62-e),32):
        if 126*r+(62-2*r)**2>3844:continue
        for t in profiles(r,n-e-1):
            if sum(comb(a,2) for a in t)>60:continue
            v,slack=costs(t)
            if n<=39:print('Before variance',n,e,n-e,t,v)
            if v>79422 or slack<0:continue
            print('Relaxed survivor',n,e,n-e,t,'linear slack',slack)
            survive.append((n,e,t))
            # Distinct long Q gaps only in the globally Sidon case
            assert sum(a*(126+2*j) for j,a in enumerate(reversed(t)))+(62-2*r)**2>3844
assert len(survive)==4 and all((n,e)==(40,32) for n,e,t in survive)
for k in range(2,10):
 x=[i*i+2*i for i in range(k)]
 assert sum((y-z)**2 for y,z in combinations(x,2))==k*sum(y*y for y in x)-sum(x)**2
A=[0,35,36,44,54,59,66,87,91,93,104,107,133]
C=Counter(y-x for a in [A,[0,61,123]] for x,y in combinations(a,2))
assert all(C[i]==1 for i in range(1,64))
print('14 gaps, short labels 1..63 exactly once. Counts for labels 61 to 63',[(d,C[d]) for d in range(61,64)])
