# SCRIPT: replay-round2.py
"""Reassemble the archived HTML and replay selected finite claims."""
import argparse
import hashlib
import json
import math
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
ap = argparse.ArgumentParser()
ap.add_argument('--repo-root', type=Path, default=root)
ap.add_argument('--reconstruct', type=Path, required=True)
args = ap.parse_args()
def digest(data):
    return hashlib.sha256(data).hexdigest()
target = b''.join(p.read_bytes() for p in sorted((here/'illustrated_parts').glob('part-*.txt')))
assert len(target) == 4103604
assert digest(target) == '1bd29425f0b4bda3e2161386947970a075b70bfd851919b825ea32d199f4540b'
p = args.reconstruct
with p.open('xb') as out:
    out.write(target)
print('Illustrated HTML: 4103604 bytes; original SHA-256 verified')
archive = args.repo_root/'archive/private-dev-2026-12-06'
v3 = archive/'paper/erdos30_ruler_v3.html'
assert digest(v3.read_bytes()) == '10eaed4ced200ee754e1a86b444f6bb927cdeadafd8dd6fd22563f787488e17d'
assert digest((here/'originals/Sidon_Four_Methods(1).html').read_bytes()) == 'e1973a10761d85cc3ba87557cb1e09e953545fcfbb01bb35c3193d68858ca0e2'
print('Erdos paper v3 and Sidon Four Methods: original SHA-256 verified')
def sidon(a):
    return len({y-x for x,y in combinations(a,2)}) == math.comb(len(a),2)
A=(0,27,33,71,88,91,99,100)
B=(0,14,36,46,70,77,93,95)
g=[t for t in range(101,217) if sidon(A+tuple(t+x for x in B))]
assert (len(g),g[0],101 in g)==(21,139,False)
r4=[(0,)+a+(11,) for a in combinations(range(1,11),2) if sidon((0,)+a+(11,))]
r5=[a for a in combinations(range(1,11),3) if sidon((0,)+a+(11,))]
ext=Counter(sum(sidon(tuple(sorted(a+(x,)))) for x in range(1,11) if x not in a) for a in r4)
assert (len(r4),len(r5),dict(ext))==(30,4,{0:20,1:8,2:2})
assert all(len({a,tuple(11-x for x in reversed(a))})==2 for a in r4)
A=(5,76,121,125,139,140,169,179,205,226,239,246,248,251,301,307)
N=(0,125,139,156,161,169,179,190,239,245,246,248,272,287,291,307)
def mgrades(a,m):
    return {(x-y)%m:(x,y) for x,y in permutations(a,2)}
D=mgrades(A,319)
assert len(D)==240
total=live=0
for a,(x,y) in D.items():
    for b,(z,w) in D.items():
        if (a+b)%319 in D:
            total+=1
            live+=int(y==z or w==x)
assert (total,live)==(43362,6720)
ok=0
for bits in range(1<<16):
    u=[x+319*((bits>>i)&1) for i,x in enumerate(N)]
    ok+=int(len(mgrades(u,638))==240)
assert ok==32768
drops=[x for x in N if len(mgrades([a for a in N if a!=x],319))==210]
assert drops==[139,156,307]
print('Four Methods: 21/116 shifts (min 139); D=11: 30 and 4 rulers; 43362/6720 graded/bracket pairs; 32768 lifts; deletions 139,156,307')
data=archive/'sources/singer_builder_breaker_20261203/results'
def read(stem):
    return json.loads((data/(stem+'.json')).read_text())
P=read('q1024_pool'); B=read('q1024_base'); C=read('q1024_certificate')
v=B['v']; r=B['r']; D=sorted(18079*x%v for x in B['D']); k=len(D)
d=bytearray(v)
for x,y in permutations(D,2):
    i=(y-x)%v
    assert d[i]==0
    d[i]=1
assert sum(d)==v-1
g=[b-a for a,b in zip(D,D[1:]+[D[0]+v])]
assert (v,r,k,max(g))==(1049601,7099,1025,22134)
H=P['hist']; T=sum(H)
assert (T,H[0],max(i for i,h in enumerate(H) if h))==(623462994000,652225200,31)
comb=lambda j,i:math.comb(j,i) if j>=i else 0
M=[F(sum(h*comb(j,i) for j,h in enumerate(H)),T) for i in range(28)]
assert M==list(map(F,C['moments'][:28]))
cert=C['full_support']; e=cert['order']
y=list(map(F,cert['dual']))
def measure(w):
    return {int(j):F(x) for j,x in cert[w].items()}
P=measure('primal'); Z=measure('zero_free')
assert (e,len(y),cert['zero_free_order'])==(15,16,14)
assert all(0<=j<=k and a>=0 for j,a in P.items())
assert all(1<=j<=k and a>=0 for j,a in Z.items())
assert all(sum(y[i]*comb(j,i) for i in range(e+1))<=int(j==0) for j in range(k+1))
for mu,l in ((P,e+1),(Z,e)):
    assert [sum(a*comb(j,i) for j,a in mu.items()) for i in range(l)]==M[:l]
assert F(cert['bound'])==P[0]==sum(a*b for a,b in zip(y,M))==F(1706112659211193,3011876903536300800)
bf=[sum((-1)**i*M[i] for i in range(j+1)) for j in range(1,28,2)]
assert max(bf[:-1])<=0 and bf[-1]==F(10277083,10391049900)
print('Singer q=1024: one full directed-difference witness; gap 22134 at unit 18079; rational least order 15 and Bonferroni order 27 verified against stored histogram')
