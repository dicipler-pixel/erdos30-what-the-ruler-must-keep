# SCRIPT: witness_check.py (samwise, independent of verify.py)
from itertools import combinations
from collections import Counter
W={49:[[0,2,6,24,29,40,43,55,68,75,76,85,133]],
   56:[[0,48,50,54,72,77,88,91,103,116,123,124,133]],
   60:[[0,35,36,44,54,59,66,87,91,93,104,107,133]],
   61:[[0,35,36,44,54,59,66,87,91,93,104,107,133],[0,61]]}
for L,runs in W.items():
    c=Counter(b-a for r in runs for a,b in combinations(r,2))
    gaps=sum(len(r)-1 for r in runs)
    small=[d for d in range(1,L+1) if c[d]!=1]
    reach=next(d for d in range(1,200) if c[d]!=1)-1
    print(L,"gaps",gaps,"distinct",len(c),"pairs",sum(c.values()),"bad<=L",small,"max cutoff reached",reach,"count(L+1)",c[L+1])
