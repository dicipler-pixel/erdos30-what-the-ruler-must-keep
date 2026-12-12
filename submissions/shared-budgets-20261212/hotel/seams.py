# SCRIPT: seams.py
from math import comb,isqrt
from functools import lru_cache
def partitions(n,s,b):
 if not n:
  yield ()
  return
 if s<1 or n>s*b:return
 for i in range(min(b,n),0,-1):
  for t in partitions(n-i,s-1,i):yield t+(i,)
def budget(L,m):
 h=min(m,L)
 return h*(h+1)+max(0,m-L)*(2*L+2)
def bound(L,o,t,p=1):
 # choose first p triangular diagonals on both sides of a seam
 m=sum(comb(a,2) for a in t)
 h=sum(a>=p for a in t)
 seams=max(0,2*h-o)
 c=m+seams*comb(p+1,2)
 w=sorted([2*j-a+1+2*max(0,p-j)*(a>=p) for a in t for j in range(a)]*2+[0]*(L-2*sum(t)))
 cap=sum(x*y for x,y in zip(w,range(1,2*L,2)))//2
 return cap,budget(L,c)
def cases(L,n):
 for e in range((L+1)//2,n):
  o=n-e
  for r in range(max(0,L-e),L//2+1):
   if (2*L+2)*r+(L-2*r)**2>L*L:continue
   for t in partitions(r,o-1,(1+isqrt(1+8*(L-2)))//2):
    if sum(comb(a,2) for a in t)<=L-2:yield e,o,t
if __name__=='__main__':
 for n in range(38,45):
  a=list(cases(62,n));print(n,len(a))
  for p in range(6):
   a=[(e,o,t) for e,o,t in a if (lambda x,y:x>=y)(*bound(62,o,t,p))]
   print(p,len(a),a[:1])
   if not a:break
