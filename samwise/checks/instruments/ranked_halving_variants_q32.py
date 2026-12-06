import numpy as np, ranked_halving_milp as R
from scipy.optimize import milp, LinearConstraint, Bounds
import itertools
def feas(q,M,stair,halving,tri=True):
    k=q+1;V=q*q+q+1;n=M
    A=[np.ones(n),np.arange(1,n+1,dtype=float)];lo=[k,V];hi=[k,V]
    if halving:
        for h in range(1,n//2+1):
            r=np.zeros(n);r[2*h-1]=1;r[h-1]=-1;A.append(r);lo.append(-np.inf);hi.append(0)
    for j in range(1,k+1):
        c=stair[j-1] if j<=len(stair) else (1+j*(j-1)//2 if tri else None)
        if c is None: continue
        c=min(c,n); r=np.zeros(n); r[:c]=1; A.append(r); lo.append(j); hi.append(np.inf)
    res=milp(c=np.zeros(n),constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(n),bounds=Bounds(0,1)); return res.status==0
S26=[1,2,4,7,10,14,19,22]; S12=R.stair
for name,st,h in (('triangular ranks, no halving',[],False),('triangular ranks + halving',[],True),('old staircase (L<=26, 8 ranks), no halving',S26,False),('old staircase + halving',S26,True),('staircase to 48 (12 ranks), no halving',S12,False),('staircase to 48 + halving',S12,True)):
    M=30
    while not feas(32,M,st,h): M+=1
    print(f'q=32 {name}: least cap with exact-sum inventory = {M}')
