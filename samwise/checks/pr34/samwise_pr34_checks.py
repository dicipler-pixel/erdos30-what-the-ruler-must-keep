# SCRIPT: samwise_pr34_checks.py -- samwise's own independent checks for PR #34
from itertools import product
from fractions import Fraction
import math

def planar(v,E):
    d=[(a-b)%v for a in E for b in E if a!=b]
    return len(d)==len(set(d))==v-1

def gaps(v,E):
    s=sorted(E); return [s[i+1]-s[i] for i in range(len(s)-1)]+[s[0]+v-s[-1]]

# S1/S3 example {1,2,4} mod 7
v,E=7,[1,2,4]
print('S1 planar', planar(v,E), 'doubling-inv', sorted(2*x%v for x in E)==sorted(E))
# through-zero gap: from 4 to 1+7 -> interior 5,6,7 i.e. -2,-1,0
inter=[x-7 for x in range(5,8)]; print('S1 interior',inter,'odd',[x for x in inter if x%2])
ok=all(len([x for x in range(-B+1,A) if x%2])==(A+B)//2-1 for A in range(1,40,2) for B in range(1,40,2))
print('S1 L0/2-1 formula A,B odd <40:',ok)
g=gaps(v,E); print('S3 gaps',g,'sum g^2/v',Fraction(sum(x*x for x in g),v),'strict all',Fraction(sum(x*(x-1) for x in g),v),'strict nonmark',Fraction(sum(x*(x-1) for x in g),v-len(E)))
# S2
v,E=21,[3,6,7,12,14]
print('S2 planar',planar(v,E),'doubling-inv',sorted(2*x%v for x in E)==sorted(E),'0 not in E',0 not in E)
# A1
for w in (61,90,184):
    c=lambda x: next(s for s in range(1,100) if s**3>=x)
    print('A1 W=%d weak=%d strong=%d'%(w,c(w),c(2*w)))
# L1: labelled covers, single run (capacity rules out multi-run at these h), gaps in [1,L]
def covers(L,h):
    out=[]
    for gv in product(range(1,L+1),repeat=h):
        sums=[sum(gv[i:j]) for i in range(h) for j in range(i+1,h+1)]
        sm=sorted(x for x in sums if x<=L)
        if sm==list(range(1,L+1)): out.append(gv)
    return out
for L,h in [(1,1),(3,2),(4,2),(6,3),(7,3),(9,4),(10,4),(13,5),(14,5)]:
    cv=covers(L,h); print('L1 L=%d h=%d covers=%d'%(L,h,len(cv)), cv if len(cv)<=4 else '')
# multi-run capacity check: any partition with >1 part reaching L at these h?
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in parts(n-k,k): yield (k,)+p
for L,h in [(3,2),(9,4),(13,5)]:
    print('L1 multi-run partitions with capacity>=L at h=%d:'%h,[p for p in parts(h) if len(p)>1 and sum(k*(k+1)//2 for k in p)>=L])
