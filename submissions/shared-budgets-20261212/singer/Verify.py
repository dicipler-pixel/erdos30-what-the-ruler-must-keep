# SCRIPT: Verify.py
import json
data=json.load(open('all.json'))
from math import isqrt
orders={p**r for p in range(2,128) if all(p%i for i in range(2,isqrt(p)+1)) for r in range(1,7) if p**r<=127}
assert len(data)==len(orders) and {next(iter(row.values()))[1] for row in data}==orders
for k in range(2,128):
 n=(k-1)**2+1
 w,q,r,u,A=min(v for row in data for v in row.values() if len(v[-1])>=k)
 assert 0==min(A) and max(A)<n and len(set(A))>=k
 assert len({a-b for a in A for b in A if a>b})==len(A)*(len(A)-1)//2
print('Direct witnesses pass every threshold through 127 squared')
