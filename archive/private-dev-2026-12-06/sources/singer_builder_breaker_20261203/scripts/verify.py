# SCRIPT: INDEPENDENT_NO_SOLVER_VERIFIER_01
# No solver. Exact rational acceptance, certified log bounds, independent small-field and raw window checks.
import json,math,csv,time,pathlib
from fractions import Fraction as F
from collections import defaultdict
import numpy as np
R=pathlib.Path('results')
def C(j,i):return math.comb(j,i) if j>=i else 0
def log_bounds(x,n=48):
    z=2*sum((x**(2*i+1)/F(2*i+1) for i in range(n)),F(0));tail=2*x**(2*n+1)/((2*n+1)*(1-x*x));return z,z+tail
def certify(c,mu,K):
    m=c['order'];y=list(map(F,c['dual']));p={int(j):F(a) for j,a in c['primal'].items()};z={int(j):F(a) for j,a in c['zero_free'].items()}
    assert len(y)==m+1 and c['zero_free_order']==m-1
    assert all(0<=j<=K and a>=0 for j,a in p.items());assert all(1<=j<=K and a>=0 for j,a in z.items())
    for j in range(K+1):assert sum(y[i]*C(j,i) for i in range(m+1))<=int(j==0)
    for i in range(m+1):assert sum(a*C(j,i) for j,a in p.items())==mu[i]
    for i in range(m):assert sum(a*C(j,i) for j,a in z.items())==mu[i]
    assert F(c['bound'])==p.get(0,0)==sum(a*b for a,b in zip(y,mu))>0

def rawbase(m,p):
    # independent exhaustive power table, no trace linear functional
    q=2**m;v=q*q+q+1;N=q**3-1;L=[];x=1
    for _ in range(N):L.append(x);x*=2;x^=p if x>=N+1 else 0
    assert x==1 and len(set(L))==N
    return [i for i in range(v) if L[i]^L[i*q%N]^L[i*q*q%N]==0]
def raw_hist(A,v,r):
    x=np.zeros(v,dtype=np.int64);x[A]=1;y=np.r_[x,x[:r]];p=np.r_[0,np.cumsum(y)];J=p[r:r+v]-p[:v];return x,J,np.bincount(J,minlength=len(A)+1)
def anchor(A,v,d):
    S=set(map(int,A));a=[x for x in S if (x+d)%v in S];assert len(a)==1;return tuple(sorted((x-a[0])%v for x in S))
def gap_lb(q):
    k=q+1;v=q*q+q+1;bounds=[(F(v-s-C(s+1,3),k-s)+F(k-s-1,2),s) for s in range(1,k)];b,s=max(bounds);return math.ceil(b),s
out={}
for q in (16,32,64,128,256,512,1024,2048):
    t=time.monotonic();o=json.loads((R/f'q{q}_pool.json').read_text());b=json.loads((R/f'q{q}_base.json').read_text());c=json.loads((R/f'q{q}_certificate.json').read_text());D=np.array(b['D'],dtype=np.int64);v=b['v'];r=b['r'];k=q+1;m=q.bit_length()-1;H=o['hist'];T=sum(H)
    mu=[F(sum(h*C(j,i) for j,h in enumerate(H)),T) for i in range(len(H))];assert list(map(F,c['moments']))==mu;certify(c['full_support'],mu,k);assert c['proved_cap']==min(k,(1+math.isqrt(1+8*(r-1)))//2)
    if c['cap_certificate']:certify(c['cap_certificate'],mu,c['proved_cap'])
    bonf=c['bonferroni'];assert sum((-1)**i*mu[i] for i in range(bonf+1))>0 and all(sum((-1)**i*mu[i] for i in range(j+1))<=0 for j in range(1,bonf,2))
    a1,a2=log_bounds(F(1,3));b1,b2=log_bounds(F(1,2*q+1));lo=(m*a1+b1)*F(v,k);hi=(m*a2+b2)*F(v,k);assert r-1<lo<=hi<r
    rows=[{k:int(v) for k,v in x.items()} for x in csv.DictReader((R/f'q{q}_rows.csv').open())];gmin=min(x['G'] for x in rows);lb,s=gap_lb(q);assert gmin>=lb
    # Cubic optimum test: if positive, an optimal vertex has roots 1,a,a+1. All possible a evaluated exactly.
    s3=min(x['S3'] for x in rows);s2=C(r,2);n=[(v-k*r)*a*(a+1)+(4*a-2)*s2-6*s3 for a in range(2,k)];assert max(n)<=0
    checks=0;twochecks=0
    for u in [x['u'] for x in (rows if q<=64 else rows[::max(1,len(rows)//12)])]:
        A=np.sort(D*u%v);g=np.sort(np.diff(np.r_[A,A[0]+v]));assert all(int(x)<=1+j*(j-1)//2 for j,x in enumerate(g,1));assert len(set(g))==k
        B=anchor(A,v,1);assert B[:2]==(0,1) and B==anchor((A+17)%v,v,1)
        # weighted raw T sum: each ordered starting mark contributes (r-t) times number of intermediate positive offsets.
        theta=0
        for a in A:
            offsets=np.sort((A-a)%v);off=offsets[(offsets>0)&(offsets<r)];theta+=sum(i*(r-int(x)) for i,x in enumerate(off))
        row=next(z for z in rows if z['u']==u);assert theta==row['S3'];checks+=1
        if q<=32:
            f,J,hist=raw_hist(A,v,r);s0=r//2;_,K,_=raw_hist(A,v,s0)
            for h in [0,1,-1,7,r]:
                a=sum((h+l)%v<r for l in range(s0));assert int(J@np.roll(K,-h))==r*s0+q*a;twochecks+=1
    small=None
    if q<=32:
        assert rawbase(m,b['poly'])==list(D);hist=np.zeros(k+1,dtype=np.int64);cls=set();refl=set()
        for u in range(1,v):
            if math.gcd(u,v)!=1:continue
            A=np.sort(D*u%v);_,_,h=raw_hist(A,v,r);hist+=h;P=anchor(A,v,1);M=anchor((-A)%v,v,1);cls.add(P);refl.add(min(P,M));assert P!=M
        assert list(hist[:len(H)])==H and not hist[len(H):].any() and len(cls)==o['classes'] and 2*len(refl)==len(cls)
        small={'all_units':o['units'],'translation_classes':len(cls),'reflection_classes':len(refl),'full_direct_histogram_match':True}
    U=o['max_u'];A=np.sort(D*U%v);g=np.diff(np.r_[A,A[0]+v]);i=int(g.argmax());cut=np.sort((A-A[(i+1)%k])%v);N=v-o['max_gap']+1;assert cut[-1]==N-1 and cut[0]==0
    # Direct integer cut verification, not only modular planarity.
    ds=set();
    for i,a in enumerate(cut):
        for z in cut[:i]:
            d=int(a-z);assert d not in ds;ds.add(d)
    assert len(ds)==C(k,2)
    row=dict(q=q,certified_r=r,rounding_lower=str(lo),rounding_upper=str(hi),full_and_cap_verified=True,cubic_positive_vertex_impossible=True,max_cubic_numerator=max(n),universal_gap_lb=lb,best_s=s,min_observed_gap=gmin,short_gap_and_theta_tests=checks,two_window_tests=twochecks,small_independent=small,cut={'u':U,'G':o['max_gap'],'N':N,'k':k,'excess':k-math.sqrt(N),'marks':cut.tolist()},seconds=time.monotonic()-t);out[str(q)]=row
    (R/'verification.json').write_text(json.dumps(out,indent=2));print(q,'certified r',r,'gap lower bound',lb,'observed min',gmin,'cut N',N,'excess',row['cut']['excess'],'seconds',row['seconds'],flush=True)
# controls where raw reconstruction hypothesis fails
S={0,1,2};v=7
for d,count in [(1,2),(3,0)]:
    t=[sum(x in S and (x+d)%v in S and (x+e)%v in S for x in range(v)) for e in range(v)];assert t[0]==count
print('raw decoder repeated/missing controls passed')
