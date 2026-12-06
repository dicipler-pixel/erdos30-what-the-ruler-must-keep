# SCRIPT: INDEPENDENT_RATIONAL_LP_01
# Exact acceptance only. Numerical LP locates candidate supports, never certifies them.
import json, math, pathlib, sys, time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from math import comb
from decimal import Decimal, localcontext
R=pathlib.Path('results')
known={16:([0,1,2,3,5,6],[1,2,4,6,7]),32:([0,1,3,4,6,7],[1,2,5,8,33]),64:([0,1,3,4,6,7,9,10],[1,2,4,6,8,12,14]),128:([0,1,3,4,6,7,9,10,13,14],[1,3,4,6,8,10,12,13,129]),256:([0,1,3,4,6,7,9,10,12,13,17,18],[1,2,4,5,7,10,11,15,16,85,93])}
expected={16:[1632,6264,9264,8760,6696,5424,1272],32:[32580,75360,175290,226080,178920,134190,82380,33270,10650,2580],64:[129996,584748,1463580,2104956,2173644,1666512,1280736,744804,404100,174312,41292,14472,1116,1044],128:[2127216,7920444,20445348,34069266,42440790,41328672,34196232,23630712,14067060,7545384,3251724,1289232,460278,187404,60564,8022,3108],256:[8798016,43331760,129877104,253735584,355952160,395448288,360084912,284488176,197563056,121191600,66519936,32185728,14120112,6209424,2380224,1192416,440064,167520,85536,25584,6720,2160]}
bounds={16:F(19,630),32:F(8,6795),64:F(23353,14155722),128:F(18685057,3670245432),256:F(356441999,195689435760)}
def C(j,i): return comb(j,i) if j>=i else 0
def solve(A,b):
    # exact overdetermined solve, full column rank; reject inconsistent candidate
    a=[[F(x) for x in row]+[F(y)] for row,y in zip(A,b)]; n=len(A[0]); l=len(a)
    for i in range(n):
        p=next((j for j in range(i,l) if a[j][i]),None)
        if p is None:return None
        a[i],a[p]=a[p],a[i]; f=a[i][i];a[i]=[x/f for x in a[i]]
        for j in range(l):
            if i!=j and a[j][i]:
                f=a[j][i];a[j]=[x-f*y for x,y in zip(a[j],a[i])]
    if any(row[-1] for row in a[n:]):return None
    return [row[-1] for row in a[:n]]
def primal(mu,s):
    w=solve([[C(j,i) for j in s] for i in range(len(mu))],mu)
    return w if w is not None and min(w)>=0 else None
def dual(s,k):
    y=solve([[C(j,i) for i in range(len(s))] for j in s],[int(j==0) for j in s])
    return y if y and all(sum(y[i]*C(j,i) for i in range(len(y)))<=int(j==0) for j in range(k+1)) else None
def candidate(mu,cap,zero=False):
    j=np.arange(1 if zero else 0,cap+1); a=np.array([[float(C(int(x),i)) for x in j] for i in range(len(mu))]); b=np.array([float(x) for x in mu]);
    # scale rows by moment magnitude; additionally scale variables to tame remote high-support columns
    scale=np.maximum(abs(b),1e-15);a/=scale[:,None];b/=scale
    col=np.maximum(np.max(np.abs(a),axis=0),1);a/=col
    c=np.zeros(len(j));
    if not zero:c[0]=1/col[0]
    opt=linprog(c,A_eq=a,b_eq=b,bounds=(0,None),method='highs-ds',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not opt.success:return None
    s=[int(x) for x,t in zip(j,opt.x) if t>1e-10]
    if len(s)>len(mu):return None
    w=primal(mu,s)
    return (s,w) if w is not None else None
def zeros(mu,k,obs):
    for cap in sorted(set([obs,min(k,obs+1),min(k,obs+5),min(k,2*obs),min(k,4*obs),k])):
        x=candidate(mu,cap,True)
        if x:return x
    return None
def stringify(s,w):return {str(j):str(x) for j,x in zip(s,w)}
def certificate(mu,s,z,k):
    m=len(s)-1; w=primal(mu[:m+1],s);y=dual(s,k);wz=primal(mu[:m],z)
    assert w is not None and y is not None and wz is not None and 0 not in z
    obj=sum(a*b for a,b in zip(y,mu));assert obj==w[s.index(0)]>0
    return dict(order=m,bound=str(obj),dual=[str(a) for a in y],primal=stringify(s,w),zero_free_order=m-1,zero_free=stringify(z,wz))
def run(q):
    start=time.monotonic();o=json.loads((R/f'q{q}_pool.json').read_text());h=o['hist'];k=q+1;v=o['v'];r=o['r'];obs=len(h)-1;T=sum(h); assert T==o['units']*v
    if q in expected:assert h==expected[q]
    with localcontext() as ctx:
        ctx.prec=60;a=Decimal(v)/Decimal(k)*Decimal(k).ln();ctx.prec=55;b=Decimal(v)/Decimal(k)*Decimal(k).ln()
    assert math.ceil(a)==r==math.ceil(b)
    mu=[F(sum(n*C(j,i) for j,n in enumerate(h)),T) for i in range(obs+1)];assert mu[:3]==[1,F(k*r,v),F(C(r,2),v)]
    bonf=next(i for i in range(1,len(mu),2) if sum((-1)**j*mu[j] for j in range(i+1))>0) if any(sum((-1)**j*mu[j] for j in range(i+1))>0 for i in range(1,len(mu),2)) else (obs+1 if obs%2==0 else None)
    ans=None; attempts=[]
    if q in known:
        ans=certificate(mu,*known[q],k);assert F(ans['bound'])==bounds[q]
    else:
        for m in range(3,min(obs+2,25),2):
            if m>=len(mu):break
            # a globally valid positive dual and matching primal suffice; no cap assumed
            for cap in sorted(set([obs,min(k,obs+5),min(k,2*obs),min(k,4*obs),k])):
                x=candidate(mu[:m+1],cap)
                if x is None:continue
                s,w=x
                if 0 not in s or w[s.index(0)]<=0 or len(s)!=m+1:continue
                y=dual(s,k)
                if y is None:continue
                z=zeros(mu[:m],k,obs)
                if z is None:attempts.append([m,'positive dual but no previous zero law',s]);continue
                ans=certificate(mu,s,z[0],k);break
            if ans:break
    # support cap proved by distinct positive differences inside interval
    cap=min(k,(1+math.isqrt(1+8*(r-1)))//2)
    cap_result=None
    if ans:
        for m in range(1,ans['order']+1):
            x=candidate(mu[:m+1],cap)
            if not x:continue
            s,w=x
            if 0 in s and w[s.index(0)]>0 and len(s)==m+1 and dual(s,cap):
                z=candidate(mu[:m],cap,True)
                if z:
                    cap_result=certificate(mu,s,z[0],cap);break
    out=dict(q=q,r=r,observed_max=obs,total=T,empty=h[0],moments=[str(x) for x in mu],bonferroni=bonf,full_support=ans,proved_cap=cap,cap_certificate=cap_result,rounding_check=str(a),rounding_note='60 and 55 decimal digits agreement; not a formal interval',attempts=attempts,seconds=time.monotonic()-start)
    (R/f'q{q}_certificate.json').write_text(json.dumps(out,indent=2));print(q, 'full',None if not ans else (ans['order'],ans['bound']), 'bonf',bonf,'cap',cap,'cap order',None if not cap_result else cap_result['order'],'seconds',out['seconds'],flush=True)
for q in map(int,sys.argv[1:]):run(q)
