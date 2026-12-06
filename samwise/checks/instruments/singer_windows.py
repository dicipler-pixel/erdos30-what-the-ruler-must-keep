#!/usr/bin/env python3
"""Independent recompute for Hotel Erdos (SINGER_DATA): for q=2^m build a trace-zero Singer set
D in Z_v (v=q^2+q+1) from scratch (primitive poly over GF(2), Tr_{q^3/q}), dilate by every unit u of Z_v,
and report: record/least largest gap over dilates, and for the instrument's window length r the number of
windows (unit x start) with exactly j points (counts) and N0 = sum over dilates of sum_gaps (g-r)^+."""
import sys, json, math, numpy as np
from sympy import factorint

def pmulmod(a,b,poly,deg):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>deg &1: a^=poly
    return r
def ppow(a,e,poly,deg):
    r=1
    while e:
        if e&1: r=pmulmod(r,a,poly,deg)
        a=pmulmod(a,a,poly,deg); e>>=1
    return r
def find_primitive(deg):
    N=(1<<deg)-1; ps=list(factorint(N))
    for low in range(1,1<<deg,2):
        poly=(1<<deg)|low
        # x must have exact order N
        if ppow(2,N,poly,deg)!=1: continue
        if all(ppow(2,N//p,poly,deg)!=1 for p in ps): return poly
def singer_set(m):
    q=1<<m; deg=3*m; poly=find_primitive(deg); v=q*q+q+1
    # linear map L(x)=x+x^q+x^(q^2) on basis theta^j (theta=x=2)
    basis=[]
    for j in range(deg):
        e=1<<j
        # x^j as element; frobenius power q
        t=e
        xq=ppow(e,q,poly,deg); xq2=ppow(e,q*q,poly,deg)
        basis.append(e^xq^xq2)
    D=[]
    x=1
    for i in range(v):
        t=0; y=x; j=0
        while y:
            if y&1: t^=basis[j]
            y>>=1; j+=1
        if t==0: D.append(i)
        x<<=1
        if x>>deg &1: x^=poly
    assert len(D)==q+1, (len(D),q+1)
    return q,v,np.array(D,dtype=np.int64)
def check_pds(D,v):
    d=(D[:,None]-D[None,:])%v; d=d[~np.eye(len(D),dtype=bool)]
    return len(np.unique(d))==v-1==len(d)
def units(v):
    return np.array([u for u in range(1,v) if math.gcd(u,v)==1],dtype=np.int64)
def analyse(m, r=None, chunk=2000):
    q,v,D=singer_set(m); assert check_pds(D,v)
    U=units(v); k=len(D)
    maxg=[];ming=[]; allgaps_max=np.zeros(len(U),dtype=np.int64)
    for s in range(0,len(U),chunk):
        u=U[s:s+chunk]
        pts=np.sort((u[:,None]*D[None,:])%v,axis=1)
        gaps=np.diff(np.concatenate([pts,pts[:,:1]+v],axis=1),axis=1)
        allgaps_max[s:s+chunk]=gaps.max(axis=1)
    res={'q':q,'v':v,'k':k,'units':len(U),'min_largest_gap':int(allgaps_max.min()),'record_largest_gap':int(allgaps_max.max()),
         'record_unit_example':int(U[allgaps_max.argmax()]),'min_unit_example':int(U[allgaps_max.argmin()])}
    if r is not None:
        counts=np.zeros(k+1,dtype=np.int64); N0=0
        for s in range(0,len(U),chunk):
            u=U[s:s+chunk]; n=len(u)
            ind=np.zeros((n,v),dtype=np.int32)
            rows=np.repeat(np.arange(n),k); cols=((u[:,None]*D[None,:])%v).ravel()
            ind[rows,cols]=1
            ext=np.concatenate([ind,ind[:,:r]],axis=1)
            P=np.concatenate([np.zeros((n,1),dtype=np.int32),np.cumsum(ext,axis=1,dtype=np.int32)],axis=1)
            w=P[:,r:r+v]-P[:,0:v]
            counts+=np.bincount(w.ravel(),minlength=k+1)[:k+1]
        res.update({'r':r,'T':int(counts.sum()),'N0':int(counts[0]),'counts':[int(c) for c in counts[:int(np.nonzero(counts)[0].max())+1]]})
    return res
if __name__=='__main__':
    m=int(sys.argv[1]); r=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='-' else None
    print(json.dumps(analyse(m,r)))
