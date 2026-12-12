# SCRIPT: cap.py
import itertools as it
def ends():
 for s in range(6,132):
  for a,b in it.combinations(range(1,s),2):
   D={a,b,s,b-a,s-a,s-b}
   if len(D)<6:continue
   w=sum(n*(751*i-3432)**2 for i,n in enumerate([0,a,b-a,s-b,131-s]))
   if w*9<132**3*751: yield w,s,D
E=sorted(ends());print(len(E),E[0])
for w,s,D in E[::-1]:
 if (w+E[0][0])*9<132**3*751: print('max single w',w);break
best=0
for w,s,D in E:
 for v,t,F in E:
  if (w+v)*9>=132**3*751:break
  if s+t>best and D.isdisjoint(F):best=s+t;ex=(w,s,D,v,t,F)
print(best,ex)
