# SCRIPT: check_modes.py
import csv,math,itertools
from collections import Counter
seen=set()
freq=Counter()
with open('modes.csv') as f:
 for row in list(csv.reader(f))[1:]:
  a=tuple(map(int,row[0].split()))
  assert a not in seen
  seen.add(a)
  radii=[]
  for m in range(1,7):
   v=[math.sin(i*m*math.pi/7) for i in range(8)]
   ds=[(0,0)]+[(a[j]-a[i],v[j]-v[i]) for i,j in itertools.combinations(range(8),2)]
   r=min(abs((x-y)/(s-t)) for (x,s),(y,t) in itertools.combinations(ds,2) if abs(s-t)>1e-12)*math.sqrt(sum(z*z for z in v))
   assert abs(r-float(row[m+1]))<1e-9
   radii.append(r)
  w=[str(i+1) for i,r in enumerate(radii) if max(radii)-r<1e-9]
  assert ' '.join(w)==row[1]
  freq[row[1]]+=1
assert len(seen)==1468
assert all(tuple(a[-1]-i for i in reversed(a)) in seen for a in seen)
print('All-pairs replay',len(seen),sorted(freq.items()))
