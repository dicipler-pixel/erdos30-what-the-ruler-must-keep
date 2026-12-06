from itertools import combinations
from collections import Counter

def probe_masks(k):
 edges=list(combinations(range(k),2));bit={e:1<<i for i,e in enumerate(edges)}
 triples=[bit[a,b]|bit[b,c] for a,b,c in combinations(range(k),3)]
 fours=[bit[a,b]|bit[c,d]|bit[a,c]|bit[b,d] for a,b,c,d in combinations(range(k),4)]
 # mask is the set of suppliers NOT inspected. A surviving collision needs all of its
 # licensed suppliers to be uninspected, including both tied differences of a 4-mark collision.
 good=[u for u in range(1<<len(edges)) if not any(u&w==w for w in triples+fours)]
 assert all(not any(u&w==w for w in fours) for u in range(1<<len(edges))
            if not any(u&w==w for w in triples))
 return len(edges)-max(u.bit_count() for u in good),sum(u.bit_count()==k*k//4 for u in good)

for k in range(3,7):
 m,w=probe_masks(k)
 assert m==k*(k-1)//2-k*k//4
 print(k,m,w)

checks=0
for k in range(3,8):
 m=k//2
 for X in combinations(range(1,15),k-2):
  a=(0,*X,15)
  d=Counter(a[j]-a[i] for i,j in combinations(range(k),2))
  baseline=max(d.values())==1
  split=all(d[a[j]-a[i]]==1 for i,j in combinations(range(k),2) if (i<m)==(j<m))
  assert baseline==split
  checks+=1
print('raw ordered rulers at fixed span 15:',checks)

A=(0,2,6,8); B=(0,1,5,8)
def counts(X):return Counter(y-x for x,y in combinations(X,2))
ca,cb=map(counts,(A,B))
assert A[2]-A[1]==B[2]-B[1]==4
assert A[2]+A[1]==8 and B[2]+B[1]==6
assert all(ca[d]+cb[d]<=2 for d in ca.keys()|cb.keys())
assert ca[2]==2 and max(cb.values())==1
print('matched midpoint demo preserved')
