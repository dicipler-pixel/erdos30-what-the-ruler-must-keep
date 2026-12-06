"""Record largest gap over all unit dilates for large q=2^m using the doubling symmetry (u and 2u give the same set):
only one unit per class is evaluated. Used to check Hotel's q=2048 'one source, out of line' record (59,724)."""
import sys, math, numpy as np, singer_windows as sw
from sympy import totient
m=int(sys.argv[1]); q=1<<m; deg=3*m; v=q*q+q+1
poly=sw.find_primitive(deg)
basis=[]
for j in range(deg):
    e=1<<j; basis.append(e^sw.ppow(e,q,poly,deg)^sw.ppow(e,q*q,poly,deg))
# table-driven trace of x (GF(2)-linear)
c=11; chunks=(deg+c-1)//c; T=[]
for ch in range(chunks):
    tab=[0]*(1<<c)
    for x in range(1<<c):
        t=0
        for b in range(c):
            if x>>b&1 and ch*c+b<deg: t^=basis[ch*c+b]
        tab[x]=t
    T.append(tab)
D=[]; x=1; mask=(1<<c)-1; top=1<<deg
for i in range(v):
    t=0; y=x
    for ch in range(chunks):
        t^=T[ch][y&mask]; y>>=c
    if t==0: D.append(i)
    x<<=1
    if x&top: x^=poly
D=np.array(D,dtype=np.int64); assert len(D)==q+1 and sw.check_pds(D,v)
# class representatives: smallest unit in the orbit of 2
seen=np.zeros(v,dtype=bool); reps=[]
for u in range(1,v):
    if seen[u] or math.gcd(u,v)!=1: continue
    reps.append(u); w=u
    for _ in range(3*m): seen[w]=True; w=(2*w)%v
reps=np.array(reps,dtype=np.int64)
best=0;bu=None
for s in range(0,len(reps),400):
    u=reps[s:s+400]; pts=np.sort((u[:,None]*D[None,:])%v,axis=1)
    g=np.diff(np.concatenate([pts,pts[:,:1]+v],axis=1),axis=1).max(axis=1)
    i=int(g.argmax())
    if g[i]>best: best=int(g[i]); bu=int(u[i])
ph=int(totient(v)); M=ph/(6*m); model=(v/(q+1))*(math.log(q+1)+math.log(M)+0.5772156649015329)
print(f'q={q} classes={len(reps)} (phi/3m={ph//(3*m)}) record G={best} unit {bu} model={model:.0f} ratio={best/model:.3f}')
