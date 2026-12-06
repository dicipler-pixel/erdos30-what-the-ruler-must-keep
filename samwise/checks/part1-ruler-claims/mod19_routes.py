import itertools, math
from collections import Counter, defaultdict
from fractions import Fraction
def events(S,n):
    c=defaultdict(list)
    for a,b in itertools.combinations(sorted(S),2):
        x=(b-a)%n; x=min(x,n-x); c[x].append((a,b))
    return [(d,ps) for d,ps in c.items() if len(ps)>1 or (2*d==n)]
def supp(ev): return [frozenset(x for p in ps for x in p) for d,ps in ev]
def sidon(T,n):
    c=Counter((a-b)%n for a in T for b in T if a!=b); return not c or max(c.values())<=1
def hit_number(S,n):
    for k in range(len(S)+1):
        if any(sidon(set(S)-set(D),n) for D in itertools.combinations(S,k)): return k
# ---- mod 19
S=[0,1,4,10,15,17];n=19
print("mod19 set",S,"sidon?",sidon(S,n))
ev=events(S,n);sp=supp(ev)
print("events",[(d,ps) for d,ps in ev]);print("supports",[sorted(s) for s in sp])
print("marks incidence",{m:sum(m in s for s in sp) for m in S})
pairs=list(itertools.combinations(S,2))
print("every pair of marks shares a support:",all(any(a in s and b in s for s in sp) for a,b in pairs), "(#pairs",len(pairs),")")
best=max(sum(1 for s in sp if (a in s or b in s)) for a,b in pairs);print("max coverage by 2 marks",best,"of",len(sp))
print("min deletions (brute force true Sidon-mod-19):",hit_number(S,n))
print("repair sets size3:",sorted(sorted(D) for D in itertools.combinations(S,3) if sidon(set(S)-set(D),n)))
print("{0,1,4} repair:",sidon(set(S)-{0,1,4},n))
# disjoint (packing of pairwise disjoint supports)
def maxdisj(sp):
    best=0
    for k in range(1,len(sp)+1):
        for c in itertools.combinations(sp,k):
            if all(not (a&b) for a,b in itertools.combinations(c,2)): best=max(best,k);break
    return best
print("max pairwise-disjoint supports:",maxdisj(sp))
print("necessity of each support (drop it -> hitting number of rest by supports):")
def hit_sup(S,sp):
    for k in range(len(S)+1):
        if any(all(set(D)&s for s in sp) for D in itertools.combinations(S,k)): return k
print(" full:",hit_sup(S,sp),[hit_sup(S,sp[:i]+sp[i+1:]) for i in range(len(sp))])
# LP exact
try:
    from scipy.optimize import linprog
    import numpy as np
    M=np.array([[1 if m in s else 0 for m in S] for s in sp])
    r=linprog(np.ones(len(S)),A_ub=-M,b_ub=-np.ones(len(sp)),bounds=(0,None));print("LP primal (frac hitting set) opt:",r.fun)
    r2=linprog(-np.ones(len(sp)),A_ub=M.T,b_ub=np.ones(len(S)),bounds=(0,None));print("LP dual (frac packing) opt:",-r2.fun)
except Exception as e: print("scipy unavailable",e)
print("exact: x_m=1/3 feasible primal sum",sum(Fraction(1,3) for m in S),"; y_s=1/3 dual feasible:",all(sum(Fraction(1,3) for s in sp if m in s)<=1 for m in S),"sum",sum(Fraction(1,3) for s in sp))
# ---- routes
def routes(S,n,maxd=None):
    S=tuple(S);L=len(S)
    allr=[0]*(L+1);first=[0]*(L+1);repsets=[0]*(L+1)
    for k in range(L+1):
        for D in itertools.combinations(S,k):
            if sidon(set(S)-set(D),n):
                repsets[k]+=1
                allr[k]+=math.factorial(k)
                # first-hit orderings: prefix k-1 not a repair
                f=0
                for perm in itertools.permutations(D):
                    if k==0 or not sidon(set(S)-set(perm[:-1]),n): f+=1
                first[k]+=f
    return repsets,allr,first
for name,Sx in (("A",[0,1,3,8,19,23,29]),("B",[0,1,3,10,18,23,29])):
    rs,al,fh=routes(Sx,30)
    print(name,"repair sets by size",rs);print("  all-orders (=k!*sets)",al,"\n  first-hit routes (stop at first legal)",fh)
    print("  k!*sets==all:",all(al[k]==math.factorial(k)*rs[k] for k in range(len(rs))), " first-hit==k!*sets:",[fh[k]==al[k] for k in range(len(rs))])
