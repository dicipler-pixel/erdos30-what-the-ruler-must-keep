# SCRIPT: alt.py
from seams import *
def alt(L,o,t,p,depth=99,extra=False):
 h=o-1-len(t)
 m=sum(sum(min(j,depth) for j in range(a)) for a in t)
 # triangular seam count by counting ordered edges of ranks i,j with a>=i, b>=j
 m+=sum(max(0,sum(a>=i for a in t)+sum(a>=j for a in t)-o) for i in range(1,p+1) for j in range(1,p+2-i))
 w=sorted([min(j,depth)-min(a-j-1,depth)+2*max(0,p-j) for a in t for j in range(a)]*2+[0]*(L-2*sum(t)))
 cap=sum(x*y for x,y in zip(w,range(1,2*L,2)))//2
 return cap-budget(L,m)
if __name__=='__main__':
 for n in [41,42,43]:
  a=list(cases(62,n))
  for p in range(5):
   a=[(e,o,t) for e,o,t in a if min(alt(62,o,t,p,d) for d in range(1,9))>=0]
   print(n,p,len(a),a[:1])
