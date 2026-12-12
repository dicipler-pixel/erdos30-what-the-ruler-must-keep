# SCRIPT: CompareCuts.py
from itertools import combinations
from collections import defaultdict,Counter
from math import sqrt
import json
def price(A,j):return sum(t[-1]-t[0] for t in combinations(A,j))
for A in [(0,1,4,10,12,17),(0,1,8,11,13,17)]:
 print(A,[price(A,j) for j in range(2,7)])
groups=defaultdict(list)
for t in combinations(range(1,41),5):
 A=(0,)+t
 if A>tuple(A[-1]-x for x in reversed(A)):continue
 D=tuple(sorted(y-x for x,y in combinations(A,2)))
 if len(set(D))==15:groups[D].append(A)
pairs=[(A,B) for g in groups.values() for A,B in combinations(g,2)]
print('pairs, split by price4',len(pairs),sum(price(A,4)!=price(B,4) for A,B in pairs))
data=json.load(open('all.json'))
W=[v for row in data for v in row.values()]
def curve(W):
 events=sorted((w,len(A),q,r,u) for w,q,r,u,A in W)
 best=(1,0,0,0)
 for n in range(1,127**2+1):
  while events and events[0][0]<=n:
   w,k,q,r,u=events.pop(0)
   if k>best[0] or k==best[0] and r<best[2]:best=k,q,r,u
  yield best
full=list(curve([x for x in W if x[2]==0]))
cut=list(curve(W))
L=[(b[0]-a[0],n,a,b) for n,(a,b) in enumerate(zip(full,cut),1) if b[0]>a[0]]
print('gain frequencies',Counter(x[0] for x in L),'maximum',max(L))
for C in [full,cut]:print('worst deficit',max((sqrt(n)-a[0],n,a) for n,a in enumerate(C,1)))
for k in [14,24,48,96,100,114,120,124]:
 a=min(x for x in W if len(x[-1])>=k and not x[2])
 b=min(x for x in W if len(x[-1])>=k)
 print(k,a[:4],b[:4])
peak=max(L)[0]
print('largest absolute gain first',next(x for x in L if x[0]==peak))
print('improved',len(L),'of',len(full),'orders',len(data))
for n in [14679,14959,16129]:
 print(n,full[n-1],cut[n-1])
for n,(k,q,r,u) in enumerate(cut,1):
 assert k*k>=n
print('Coverage verified')
