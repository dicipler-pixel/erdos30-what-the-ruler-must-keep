# SCRIPT: modes.py
import csv, math, statistics
from itertools import combinations
from collections import Counter
def rulers(D,a=(0,),used=frozenset()):
 if len(a)==7:
  if not any(D-i in used for i in a):yield a+(D,)
  return
 for j in range(a[-1]+1,D):
  ds={j-i for i in a}
  if ds.isdisjoint(used):yield from rulers(D,a+(j,),used|ds)
V=[[0]+[math.sqrt(2/7)*math.sin(math.pi*i*m/7) for i in range(1,7)]+[0] for m in range(1,7)]
def radius(a,v):
 ds=sorted([(a[j]-a[i],v[j]-v[i],str(i)+str(j)) for i,j in combinations(range(8),2)])
 assert len({x for x,_,_ in ds})==28
 ds.insert(0,(0,0,'zero'))
 # An order change first occurs between consecutive entries.
 return min(((y-x)/abs(t-s),i+'='+j) for (x,s,i),(y,t,j) in zip(ds,ds[1:]) if abs(s-t)>1e-12)
tot=Counter()
vals=[]
with open('modes.csv','w',newline='') as out:
 w=csv.writer(out,lineterminator='\n')
 w.writerow(['marks','winner']+['radius'+str(i) for i in range(1,7)]+['one limiting equality '+str(i) for i in range(1,7)])
 for D,N in zip(range(34,41),[2,18,28,96,182,384,758]):
  freq=Counter()
  for a in rulers(D):
   r,h=zip(*(radius(a,v) for v in V))
   vals.append(r)
   win=[i+1 for i,z in enumerate(r) if max(r)-z<1e-10]
   key=win[0] if len(win)==1 else 0
   freq[key]+=1
   w.writerow([' '.join(map(str,a)),' '.join(map(str,win)),*['%.12g'%x for x in r],*h])
   if D==34:print(a,r,win)
  assert sum(freq.values())==N
  print(D,sorted(freq.items()))
  tot.update(freq)
print('Total',len(vals),'unique winners (0 means tie)',sorted(tot.items()))
print('Median radii',list(map(statistics.median,zip(*vals))))
