# SCRIPT: tight.py
from check import *
for _,_,t in survive:
 w=sorted([2*j-a+1 for a in t for j in range(a)]*2)
 m=sum(comb(a,2) for a in t)
 slack=max(sum(x*y for x,y in zip(sorted(set(odd)-{a,b}),w))//2-m*(m+1) for a,b in combinations(odd,2) if a+b<=64)
 print(t,slack)
 if slack<0:continue
