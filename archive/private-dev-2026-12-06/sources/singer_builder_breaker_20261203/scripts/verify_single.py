# SCRIPT: INDEPENDENT_SINGLE_CERTIFICATE_CHECK_01
import json, math
from fractions import Fraction as F
from pathlib import Path
rows=json.loads(Path('results/single_dilate_certificates.json').read_text())
for r in rows:
    h=r['hist'];v=r['v'];k=r['q']+1;c=r['full_support_single']
    assert sum(h)==v and h[0]==r['N0']
    if c is None:
        assert h[0]==0, ('no certificate for positive witness',r['q'],r['u'])
        continue
    m=c['order'];mu=[F(sum(hj*math.comb(j,i) for j,hj in enumerate(h)),v) for i in range(m+1)]
    y=list(map(F,c['dual']));p={int(j):F(a) for j,a in c['primal'].items()};z={int(j):F(a) for j,a in c['zero_free'].items()}
    assert all(0<=j<=k and a>=0 for j,a in p.items()) and all(1<=j<=k and a>=0 for j,a in z.items())
    assert all(sum(a*math.comb(j,i) for i,a in enumerate(y))<=int(j==0) for j in range(k+1))
    assert all(sum(a*math.comb(j,i) for j,a in p.items())==mu[i] for i in range(m+1))
    assert all(sum(a*math.comb(j,i) for j,a in z.items())==mu[i] for i in range(m))
    assert F(c['bound'])==p[0]==sum(a*b for a,b in zip(y,mu))>0
    print(r['q'],r['u'],m,'verified')
print('All selected certificates / negative controls verified:',len(rows))
