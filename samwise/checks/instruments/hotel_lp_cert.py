"""Verify Hotel Erdos exact LP certificates with Fractions, using window counts recomputed independently
(singer_windows.py output) -- not the instrument's own counts."""
import json
from fractions import Fraction as F
from math import comb
D=json.load(open('/tmp/singer_data.json'))
mine={}
for fn in ('singer_windows.out',):
    for l in open(fn):
        if l.startswith('{'):
            d=json.loads(l)
            if 'counts' in d: mine[str(d['q'])]=d
def fr(s): return F(s)
allok=True
for q in ('16','32','64','128','256'):
    d=D[q]; c=mine[q]['counts']; T=sum(c)
    ok=[]
    ok.append(('counts+T match', c==d['counts'] and T==d['T']))
    mu=[F(sum(c[j]*comb(j,i) for j in range(len(c))),T) for i in range(len(d['mu']))]
    ok.append(('mu_i = E[C(J,i)] from recomputed counts', [str(x) for x in mu]==d['mu']))
    P0=F(c[0],T); ok.append(('P0 = N0/T', str(P0)==d['P0']))
    y=[fr(s) for s in d['y']]; k=d['k']
    dual_ok=all(sum(y[i]*comb(j,i) for i in range(len(y)))<=(1 if j==0 else 0) for j in range(k+1))
    ok.append(('dual feasible p(j)<=[j=0], j=0..k', dual_ok))
    bound=sum(yi*mi for yi,mi in zip(y,mu)); ok.append(('dual value == bound', str(bound)==d['bound']))
    ok.append(('bound <= P0 (true value)', bound<=P0))
    pr={int(j):fr(w) for j,w in d['primal']['weights'].items()}
    prim_ok=all(w>=0 for w in pr.values()) and all(sum(w*comb(j,i) for j,w in pr.items())==mu[i] for i in range(len(y)))
    ok.append(('primal feasible, moments 0..m', prim_ok)); ok.append(('primal p0 == dual value (LP optimal)', pr.get(0)==bound))
    zf=d['zerofree']; zw={int(j):fr(w) for j,w in zf['weights'].items()}
    zok=all(w>=0 for w in zw.values()) and 0 not in zw and all(sum(w*comb(j,i) for j,w in zw.items())==mu[i] for i in range(zf['order']+1))
    ok.append((f"zero-free law matching moments 0..{zf['order']} exists (order {zf['order']} cannot certify)", zok))
    ok.append(('least order = m = len(y)-1', d['least']==len(y)-1))
    print('q',q,'; '.join(f"{n}:{'OK' if v else 'FAIL'}" for n,v in ok)); allok&=all(v for n,v in ok)
print('ALL OK' if allok else 'SOME FAIL')
