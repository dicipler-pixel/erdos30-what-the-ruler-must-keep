"""Independent MILP (scipy/HiGHS) for the ranked-halving inventory relaxation:
a set S of k=q+1 distinct positive integers <= M, sum(S)=V=q^2+q+1, halving closed (2h in S => h in S),
j-th smallest <= c_j (staircase 1,2,4,7,10,14,19,22,29,38,46,48 for j<=12, else 1+j(j-1)/2).
Least feasible M reproduces Dot's caps 211 (q=128), 418 (q=256); here also q=32 (Atlas: >=52)."""
import sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
stair=[1,2,4,7,10,14,19,22,29,38,46,48]
def cj(j): return stair[j-1] if j<=12 else 1+j*(j-1)//2
def feasible(q,M,ranks=True):
    k=q+1; V=q*q+q+1
    n=M; A=[];lo=[];hi=[]
    A.append(np.ones(n)); lo.append(k); hi.append(k)
    A.append(np.arange(1,n+1,dtype=float)); lo.append(V); hi.append(V)
    for h in range(1,n//2+1):
        r=np.zeros(n); r[2*h-1]=1; r[h-1]=-1; A.append(r); lo.append(-np.inf); hi.append(0)
    if ranks:
        for j in range(1,k+1):
            c=min(cj(j),n); r=np.zeros(n); r[:c]=1; A.append(r); lo.append(j if cj(j)<=n or True else 0); hi.append(np.inf)
    res=milp(c=np.zeros(n),constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(n),bounds=Bounds(0,1))
    return res.status==0
if __name__=="__main__":
 for q,lo_,hi_ in ((32,30,80),(128,150,260),(256,350,470)):
     M=lo_
     while M<=hi_ and not feasible(q,M): M+=1
     print(f'q={q}: least cap M with an exact-sum ranked-halving inventory = {M}  (cap {M-1} infeasible: {not feasible(q,M-1)})',flush=True)
