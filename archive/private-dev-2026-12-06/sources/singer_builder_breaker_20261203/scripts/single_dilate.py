# SCRIPT: SINGLE_DILATE_CERTIFICATE_01
# Direct circular event sweep from raw marks, followed by exact dual evaluation.
import json,math,pathlib,time
from fractions import Fraction as F
import numpy as np
from certify import C, candidate, dual, zeros, certificate
R=pathlib.Path('results')
out=[]
for q in (16,32,64,128,256,512,1024,2048):
    t=time.monotonic();pool=json.loads((R/f'q{q}_pool.json').read_text());b=json.loads((R/f'q{q}_base.json').read_text());cert=json.loads((R/f'q{q}_certificate.json').read_text());v=b['v'];r=b['r'];k=q+1
    for u in sorted(set([1,pool['max_u']]+([361,745] if q==256 else [349,12099,1229,515] if q==512 else []))):
        A=np.sort(np.array(b['D'],dtype=np.int64)*u%v);f=np.zeros(v,dtype=np.int8);f[A]=1
        # raw circular sliding window via prefix sums (independent of original event sweep)
        z=np.r_[f,f[:r]];s=np.r_[0,np.cumsum(z,dtype=np.int64)];J=s[r:r+v]-s[:v];hist=np.bincount(J).tolist();obs=len(hist)-1
        gap=int(np.max(np.diff(np.r_[A,A[0]+v])));assert hist[0]==sum(max(0,int(g)-r) for g in np.diff(np.r_[A,A[0]+v]));mu=[F(sum(h*C(j,i) for j,h in enumerate(hist)),v) for i in range(max(obs,cert['full_support']['order'])+1)]
        y=list(map(F,cert['full_support']['dual']));val=sum(a*b for a,b in zip(y,mu));assert val<=mu[0]
        sol=None
        if hist[0]>0:
            for d in range(1,min(len(mu),25)):
                for cap in sorted(set([max(d,obs),min(k,obs+5),min(k,2*obs),k])):
                    x=candidate(mu[:d+1],cap)
                    if x is None:continue
                    supp,w=x
                    if 0 not in supp or w[supp.index(0)]<=0 or len(supp)!=d+1 or dual(supp,k) is None:continue
                    zz=zeros(mu[:d],k,obs)
                    if zz is None:continue
                    sol=certificate(mu,supp,zz[0],k);break
                if sol:break
        out.append(dict(q=q,u=u,v=v,r=r,G=gap,N0=hist[0],hist=hist,pooled_dual_applied=str(val),pooled_dual_positive=val>0,full_support_single=sol,seconds=time.monotonic()-t))
        print(q,u,hist[0],str(val),'least',None if sol is None else sol['order'],flush=True)
    (R/'single_dilate_certificates.json').write_text(json.dumps(out,indent=2))
