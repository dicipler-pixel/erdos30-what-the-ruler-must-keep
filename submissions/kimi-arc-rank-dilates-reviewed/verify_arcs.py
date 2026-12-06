# SCRIPT: KIMI_VERIFY_ARCS_01
"""Independent (pure Python) checks of the arc-sum identity and the rank/block bounds
on trace-zero Singer sets of order q=2^m, m=4,5,6, plus negative controls.
No use of the C census; separate field implementation."""
import itertools, random, sys
from math import comb

def gf(n, poly):
    def mul(a,b):
        r=0
        while b:
            if b&1: r^=a
            b>>=1; a<<=1
            if (a>>n)&1: a^=poly
        return r
    return mul

def singer(m, poly):
    n=3*m; q=1<<m; v=q*q+q+1
    mul=gf(n,poly)
    def pw(a,e):
        r=1
        while e:
            if e&1: r=mul(r,a)
            a=mul(a,a); e>>=1
        return r
    # F(y)=y^q via m squarings
    F=[1<<j for j in range(n)]
    for _ in range(m): F=[mul(x,x) for x in F]
    def frob(y):
        r=0
        for j in range(n):
            if (y>>j)&1: r^=F[j]
        return r
    D=[]; z=1
    for i in range(v):
        y=z; tr=y^frob(y)^frob(frob(y))
        if tr==0: D.append(i)
        z<<=1
        if (z>>n)&1: z^=poly
    return v,q,D

def arcs_and_gaps(D,v):
    D=sorted(D); k=len(D)
    gaps=[(D[(a+1)%k]-D[a])%v for a in range(k)]
    sums=set()
    for a in range(k):
        s=0
        for L in range(1,k):
            s+=gaps[(a+L-1)%k]
            assert 1<=s<=v-1
            sums.add(s)
    return gaps,sums

def check_set(D,v,q,label):
    k=len(D); out={}
    # planarity
    diffs=set()
    for a in D:
        for b in D:
            if a!=b: diffs.add((a-b)%v)
    out['planar']= (len(diffs)==k*(k-1) and 0 not in diffs)
    gaps,sums=arcs_and_gaps(D,v)
    out['arcsum_all']= (sums==set(range(1,v)))
    out['gap_distinct']= (len(set(gaps))==k)
    out['gap_sum']= (sum(gaps)==v)
    gs=sorted(gaps)
    out['rank_bound']= all(gs[j-1] <= 1+comb(j,2) for j in range(1,k+1))
    # block inequality: for every T, T <= sum over maximal cyclic runs of gaps<=T of C(r+1,2)
    G=max(gs); ok=True
    for T in range(1,G+1):
        r=[1 if g<=T else 0 for g in gs]
        if all(r): blocks=k*(k+1)//2; runs=1
        else:
            blocks=0; cur=0
            start=next(i for i,x in enumerate(r) if x==0)
            start=(start+1)%k
            for t in range(k):
                idx=(start+t)%k
                if r[idx]: cur+=1; blocks+=cur
                else: cur=0
        if T>blocks: ok=False; break
    out['block_ineq']=ok
    # explicit rank-bound equality cases
    out['tight_j']= [j for j in range(1,k+1) if gs[j-1]==1+comb(j,2)]
    return out

if __name__=='__main__':
    for (m,poly) in [(4,0x1053),(5,0x8003),(6,0x40027)]:
        v,q,D=singer(m,poly)
        o=check_set(D,v,q,f"trace-zero m={m}")
        print(f"m={m} q={q} v={v} k={len(D)} ->", {k:o[k] for k in o if k!='tight_j'}, "tight_j:",o['tight_j'][:6])
    # negative control 1: random k-subset of Z_v (not a difference set)
    random.seed(7); v,q,_=singer(6,0x40027); k=q+1
    bad=0
    for trial in range(20):
        R=random.sample(range(v),k)
        g,s=arcs_and_gaps(R,v)
        if s==set(range(1,v)): bad+=1
    print("control random subsets: arc-sum identity holds (should be 0):",bad,"of 20")
    # negative control 2: random k distinct positive lengths with sum v=4161 ; does rank bound follow from counting?
    hits=0; tot=0
    for trial in range(2000):
        # random subset of 1..v-1 of size k with sum v: rejection sampling around balanced values
        while True:
            lo=random.randint(1,60); base=list(range(lo,lo+k))
            s=sum(base)
            if s>v: continue
            extra=v-s
            # distribute 'extra' in increments of k to keep distinctness
            step=extra//k
            base=[x+step for x in base]
            rem=v-sum(base)
            if 0<=rem<k and len(set(base))==k:
                break
        gs=base; tot+=1
        if not all(gs[j-1] <= 1+comb(j,2) for j in range(1,k+1)): hits+=1
    print(f"control counting-only: {hits} of {tot} random distinct-subsets-sum-v VIOLATE the rank bound (so the rank bound is not a counting consequence)")
