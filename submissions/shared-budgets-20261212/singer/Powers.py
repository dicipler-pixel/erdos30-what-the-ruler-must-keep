# SCRIPT: Powers.py
import SingerCuts as S
import json
from itertools import product
def field(p,e):
 def digits(x,n=e):return [(x//p**i)%p for i in range(n)]
 def num(a):return sum((v%p)*p**i for i,v in enumerate(a))
 q=p**e
 def add(x,y):return num([a+b for a,b in zip(digits(x),digits(y))])
 def mul(x,y):
    v=[0]*(2*e-1)
    for i,a in enumerate(digits(x)):
        for j,b in enumerate(digits(y)):v[i+j]+=a*b
    for i in range(2*e-2,e-1,-1):
        for j,b in enumerate(f):v[i-e+j]-=v[i]*b
    return num(v[:e])
 for z in range(1,q):
    f=digits(z)
    if all(len({mul(i,j) for j in range(q)})==q for i in range(1,q)):break
 else:raise ValueError()
 return [[add(i,j) for j in range(q)] for i in range(q)],[[mul(i,j) for j in range(q)] for i in range(q)]
def gen(q):
 p,e=orders[q]
 A,M=field(p,e)
 v=q*q+q+1
 for a,b,c in product(range(q),repeat=3):
    if not b:continue
    x,y,z=1,0,0
    D=[]
    for j in range(v):
        if not z:D.append(j)
        x,y,z=M[b][z],A[x][M[a][z]],A[y][M[c][z]]
        if not y and not z:break
    if j==v-1 and len(D)==q+1 and len({(x-y)%v for x in D for y in D if x!=y})==v-1:return D
 raise ValueError()
orders={p**e:(p,e) for p in [2,3,5,7,11] for e in range(2,7) if p**e<=127}
S.singer=gen
data=json.load(open('cuts.json'))
for q in sorted(orders):
 data.append(S.scan(q))
json.dump(data,open('all.json','w'))
