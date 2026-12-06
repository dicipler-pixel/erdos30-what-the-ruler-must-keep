"""Hotel Erdos claims: (i) observed record gap / random model (v/k)(ln k+ln M+gamma), M=phi(v)/(6m): 0.86..1.06 to q=256, 1.27/1.29 at 512/1024;
(ii) 0 (never in uD) lies inside the largest gap of the record class at every q; enrichment = share(0 in largest gap)/mean(G/v);
(iii) order of 2 mod v = 3m; classes = phi(v)/(3m)."""
import numpy as np, math, sys, singer_windows as sw
from sympy import totient, n_order
G=0.5772156649015329
rec1024=22134
for m in range(4,10):
    q,v,D=sw.singer_set(m); U=sw.units(v); k=len(D)
    mx=np.zeros(len(U),dtype=np.int64); zero_in=np.zeros(len(U),dtype=bool); rec_zero=None
    for s in range(0,len(U),3000):
        u=U[s:s+3000]; pts=np.sort((u[:,None]*D[None,:])%v,axis=1)
        nxt=np.concatenate([pts[:,1:],pts[:,:1]+v],axis=1); gaps=nxt-pts
        am=gaps.argmax(axis=1); r=np.arange(len(u))
        a=pts[r,am]; b=nxt[r,am]
        z=((0>a)&(0<b))|((v>a)&(v<b))   # 0 or v inside (a,b)
        mx[s:s+3000]=gaps[r,am]; zero_in[s:s+3000]=z
    rec=mx.max(); ph=int(totient(v)); M=ph/(6*m)
    model=(v/k)*(math.log(k)+math.log(M)+G)
    print(f'q={q} order2(v)={n_order(2,v)} (3m={3*m}) classes={ph//(3*m)} record G={rec} model={model:.1f} ratio={rec/model:.3f} | 0 in largest gap of record class(es): {bool(zero_in[mx==rec].all())} ; share 0-in-largest-gap={zero_in.mean():.4f}, mean G/v={mx.mean()/v:.4f}, enrichment={zero_in.mean()/(mx.mean()/v):.2f}')
