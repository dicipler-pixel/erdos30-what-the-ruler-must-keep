
# Samwise independent check for PR #19: exact MILP (scipy HiGHS) over the full constraint set,
# not the PR's Lagrangian rows. Maximise sum(A) over A subset [1,M], |A|=k, halving-closed,
# |A cap [1,T_j]| >= j for every j=1..k (staircase ranks 1..12, triangular after).
import numpy as np, sys
from scipy.optimize import milp, LinearConstraint, Bounds
ST=(1,2,4,7,10,14,19,22,29,38,46,48)
def rank(j, stair=True): return ST[j-1] if (stair and j<=12) else 1+j*(j-1)//2
def solve(q,M,stair=True,exact=None):
    k=q+1; n=M; c=-np.arange(1,n+1,dtype=float)
    rows=[];lo=[];hi=[]
    for g in range(2,n+1,2):  # x_g <= x_{g/2}
        r=np.zeros(n); r[g-1]=1; r[g//2-1]=-1; rows.append(r); lo.append(-np.inf); hi.append(0)
    r=np.ones(n); rows.append(r); lo.append(k); hi.append(k)
    for j in range(1,k+1):
        T=min(rank(j,stair),n); r=np.zeros(n); r[:T]=1; rows.append(r); lo.append(j); hi.append(np.inf)
    if exact is not None:
        r=np.arange(1,n+1,dtype=float); rows.append(r); lo.append(exact); hi.append(exact)
    res=milp(c if exact is None else np.zeros(n),constraints=LinearConstraint(np.array(rows),lo,hi),
             integrality=np.ones(n),bounds=Bounds(0,1),options={"mip_rel_gap":0,"time_limit":600})
    if res.x is None: return res.status, None
    x=np.round(res.x).astype(int); A=[i+1 for i in range(n) if x[i]]
    return res.status, sum(A)
for q,M in ((128,210),(128,211),(256,417),(256,418),(512,828),(512,829)):
    V=q*q+q+1
    st,mx=solve(q,M)
    print(f"q={q} cap={M} staircase: status={st} max_sum={mx} target={V} {'< target' if mx is not None and mx<V else '>= target' if mx is not None else 'infeasible'}",flush=True)
st,mx=solve(512,828,stair=False); print(f"q=512 cap=828 triangular-only: status={st} max_sum={mx}",flush=True)
for q,M in ((128,211),(256,418)):
    st,mx=solve(q,M,exact=q*q+q+1); print(f"q={q} cap={M} exact-sum feasibility: status={st} sum={mx}",flush=True)
