# SCRIPT: slot.py
# SCRIPT: slot.py
from fractions import Fraction as F
def parts(n,s,b=11):
 if n==0:yield ();return
 if s==0 or n>b*s:return
 for i in range(1,min(b,n)+1):
  for t in parts(n-i,s-1,i):yield t+(i,)
def test(e,o):
 for R in range(max(0,62-e),32):
  if 126*R+(62-2*R)**2>3844:continue
  for t in parts(R,o-1):
   h=0;c=0
   for i in t:
    k=i*(i-1)//2
    c+=F(8*sum(j*j for j in range(h+1,h+k+1)),i)
    h+=k
   if h<=60:yield c,t
for n in range(38,45):
 for e in range(31,n):
  a=list(test(e,n-e))
  if a:print(n,e,n-e,len(a),min(a),sum(c<=79422 for c,t in a))
for c,t in test(32,8):
 if c>79422:continue
 w=sorted([2*j-i+1 for i in t for j in range(i)]+[0])
 h=sum(i*(i-1)//2 for i in t)
 print(t,h,int(c),sum(a*b for a,b in zip(w,range(1,124,4)))-h*(h+1))
