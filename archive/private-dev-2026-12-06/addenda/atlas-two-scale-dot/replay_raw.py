import json,math
from two_scale import hbound,twice,cannot
from fractions import Fraction
S=json.load(open('singer_sets.json'))
n=0
for q in (16,32,64,128,256):
 x=S[str(q)];v=x['v'];seen=set()
 for u in range(1,v):
  if math.gcd(u,v)!=1 or u in seen:continue
  w=u
  while w not in seen:
   seen.update((w,v-w));w=2*w%v
  a=sorted(u*d%v for d in x['D'])
  g=[y-x for x,y in zip(a,a[1:]+[a[0]+v])]
  for L in {1,2,3,4,q//4,q//2,q,2*q,3*q}:
   if max(g)<=L:continue
   j=next(i for i,d in enumerate(g) if d>L)
   runs=[];t=0
   for d in g[j+1:]+g[:j+1]:
    if d<=L:t+=1
    elif t:runs.append(t);t=0
   s=sum(runs);H=hbound(L);K=min(2*H,max(H,hbound(2*L)))
   assert L<=sum(twice(t,H,K)//2 for t in runs)
   assert not cannot(s,H,K,L)
   # Count the short positive directed supplier arcs directly.
   aa=a+[d+v for d in a];tail=0;pairs=0
   for i,value in enumerate(a):
    tail=max(tail,i+1)
    while aa[tail]-value<=L:tail+=1
    pairs+=tail-i-1
   assert pairs==L
   n+=1
print("exact raw (dilate, L) checks:",n)
