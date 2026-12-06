import numpy as np, itertools, sympy as sp
def rows(x):
    sp_=[(x[j]-x[i],i,j) for i in range(len(x)) for j in range(i+1,len(x))]
    R=[]
    for a in range(len(sp_)):
        for b in range(a+1,len(sp_)):
            if sp_[a][0]==sp_[b][0]:
                v,i,j=sp_[a];_,p,k=sp_[b]; w=[0]*len(x); w[i]-=1;w[j]+=1;w[p]+=1;w[k]-=1; R.append((v,w))
    return R
for name,x in (('A',[0,1,4,13,28,33,47,54,64,70,72]),('B',[0,1,9,19,24,31,52,56,58,69,72])):
    y=x[:-1]+[x[-1]-1]
    R=rows(y); W=sp.Matrix([w[1:-1] for v,w in R])   # restrict to interior marks (head and pulled tail fixed)
    distinct=set(tuple(w) if tuple(w)>tuple(-t for t in w) else tuple(-t for t in w) for v,w in R)
    G=W.T*W; ev=G.eigenvals()
    P=(12*G-G**2)/32
    print(name,'ruler after pull',y,'ties',len(R),'distinct normals up to sign',len(distinct),'eigs',ev,'P^2=P',P*P==P,'PG=G',P*G==G,'P22',P[0,0] if False else P[1-1,1-1],'(mark-2 entry)')
    # mark 2 = physical index 2 -> matrix index 1 (marks 1..9 -> idx 0..8)
    print('   P entry for physical mark 2 (matrix idx 1):',P[1,1],' mark1 idx0:',P[0,0])
