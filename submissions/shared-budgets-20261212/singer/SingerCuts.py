# SCRIPT: SingerCuts.py
from math import gcd,isqrt
from itertools import combinations
def singer(q):
    v=q*q+q+1
    for a in range(q):
        for b in range(1,q):
            if any((x**3-a*x-b)%q==0 for x in range(q)):continue
            # Projective orbit of 1 under multiplication by X, X^3=aX+b
            x,y,z=1,0,0
            D=[]
            for j in range(v):
                if not z:D.append(j)
                x,y,z=b*z%q,(x+a*z)%q,y
                if not y and not z:break
            if j==v-1:
                assert len(D)==q+1 and len({(x-y)%v for x in D for y in D if x!=y})==v-1
                return D
    raise ValueError(q)
def scan(q):
    v=q*q+q+1
    D=singer(q)
    best={}
    # sign paired by reflection
    for u in range(1,v//2+1):
        if gcd(u,v)!=1:continue
        A=sorted(u*x%v for x in D)
        B=A+[v+x for x in A]
        for r in range(q):
            # width in sites retaining q+1-r points
            w,i=min((B[i+q-r]-B[i]+1,i) for i in range(q+1))
            k=q+1-r
            if k not in best or best[k][0]>w:
                best[k]=w,q,r,u,[x-B[i] for x in B[i:i+k]]
    for k,(w,_,r,u,A) in best.items():
        assert len(A)==k and A[-1]==w-1 and len({y-x for x,y in combinations(A,2)})==k*(k-1)//2
    return best
if __name__=='__main__':
    Q=[q for q in range(2,128) if all(q%d for d in range(2,isqrt(q)+1))]
    data=[scan(q) for q in Q]
    import json
    json.dump(data,open('cuts.json','w'))
