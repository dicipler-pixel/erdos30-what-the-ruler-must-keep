# SCRIPT: samwise_ranked_inventory.py
# Samwise independent replay of PR #14 (k=129 rank-relaxed halving inventory).
# Written from the definition only; imports nothing from the submission.
# (a) value-indexed integer program solved by HiGHS MIP via scipy.optimize.milp
#     (binary b_v, v=1..M; b_v <= b_{v/2}; sum b = k; #{chosen <= T_j} >= j for T_j <= M),
#     every returned optimum re-checked in exact integers from the raw set;
# (b) root-class LP relaxation (x_{u,s}) by scipy linprog, float, for comparison;
# (c) exact Fraction check of the uniform dual certificate for M <= 209 (Theorem A).
import sys
from fractions import Fraction as F
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog

K = 129
V = K*(K-1)+1
def T(j): return 1 + j*(j-1)//2
def rows(M): 
    J=[]; j=1
    while T(j) <= M: J.append(j); j+=1
    return J

def check_set(S, M, k=K):
    S = sorted(S)
    assert len(S) == len(set(S)) == k
    assert all(1 <= v <= M for v in S)
    assert all(v % 2 or v//2 in S for v in S), "halving"
    for j in rows(M):
        assert sum(1 for v in S if v <= T(j)) >= j, ("rank", j)
    return sum(S)

def mip(M, k=K, atleast=None):
    n = M
    c = -np.arange(1, M+1, dtype=float)
    A=[]; lb=[]; ub=[]
    A.append(np.ones(n)); lb.append(k); ub.append(k)
    for v in range(2, M+1, 2):
        r=np.zeros(n); r[v-1]=1; r[v//2-1]=-1; A.append(r); lb.append(-np.inf); ub.append(0)
    for j in rows(M):
        r=np.zeros(n); r[:T(j)]=1; A.append(r); lb.append(j); ub.append(np.inf)
    if atleast is not None:
        A.append(np.arange(1,M+1,dtype=float)); lb.append(atleast); ub.append(np.inf)
    res = milp(c, constraints=LinearConstraint(np.array(A), lb, ub), integrality=np.ones(n),
               bounds=Bounds(0,1), options={"mip_rel_gap":0, "presolve":True})
    if res.status != 0:
        return None, res.status, res.message
    S=[v for v in range(1,M+1) if res.x[v-1] > 0.5]
    return check_set(S, M, k), res.status, S

def options(M):
    opts=[]
    for u in range(1, M+1, 2):
        s=1
        while u*2**(s-1) <= M:
            vals=[u*2**i for i in range(s)]
            opts.append((u,s,sum(vals),vals)); s+=1
    return opts

def lp(M, k=K):
    opts=options(M); us=sorted({o[0] for o in opts}); J=rows(M)
    c=-np.array([o[2] for o in opts],float)
    Aub=[]; bub=[]
    for u in us:
        Aub.append([1.0 if o[0]==u else 0 for o in opts]); bub.append(1)
    for j in J:
        Aub.append([-float(sum(1 for x in o[3] if x<=T(j))) for o in opts]); bub.append(-j)
    Aeq=[[float(o[1]) for o in opts]]
    r=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=[k],bounds=(0,None),method="highs")
    return -r.fun

def uniform_dual(M, mu, nu, k=K):
    lam_total=F(0)
    for u in range(1, M+1, 2):
        best=F(0)
        s=1
        while u*2**(s-1) <= M:
            vals=[u*2**i for i in range(s)]
            val=F(sum(vals)) - mu*s + sum(nu[j-1]*sum(1 for x in vals if x<=T(j)) for j in range(1,len(nu)+1) if T(j)<=M)
            best=max(best,val); s+=1
        lam_total+=best
    # rank rows with T_j > M are absent; nu_j for them must be 0 for the bound to be valid as written
    return lam_total + k*mu - sum(j*nu[j-1] for j in range(1,len(nu)+1) if T(j)<=M)

if __name__=="__main__":
    print("k=%d V=%d rank thresholds T_1..T_21:"%(K,V), [T(j) for j in range(1,22)])
    mu=F(287,3); nu=[F(2),F(0),F(3),F(3),F(6),F(13),F(42),F(0),F(77,3)]+[F(0)]*11
    worst=max((uniform_dual(M,mu,nu),M) for M in range(129,210))
    print("(c) uniform dual mu=287/3, nu=(2,0,3,3,6,13,42,0,77/3,0..): bound at M=209 =", uniform_dual(209,mu,nu),
          "; max over M=129..209 =", worst, "; < V:", worst[0] < V, "; at M=210 =", uniform_dual(210,mu,nu))
    for M in range(203,213):
        val, st, S = mip(M)
        print("M=%d  MIP max (exact re-check) = %s   root-class LP (float) = %.6f" % (M, val, lp(M)))
    for M,t in [(209,16513),(209,16427),(210,16539),(210,16538),(210,16513)]:
        val, st, S = mip(M, atleast=t)
        print("M=%d sum>=%d : %s" % (M, t, "feasible, found %d"%val if val else "infeasible (%s)"%S))
    val, st, S = mip(210)
    print("M=210 optimal set:", " ".join(map(str,S)))
    # small orders from the reviewed package
    for k,M in [(17,26),(17,27),(17,28),(33,53),(33,54),(65,106),(65,107)]:
        print("k=%d M=%d MIP max = %s" % (k,M,mip(M,k)[0]))
    # Samwise negative controls: each corrupted witness must be rejected by check_set
    W = S
    bad = {"drop 1 (cardinality)": W[1:],
           "210 -> 211 (cap)": W[:-1]+[211],
           "remove 2, add 192 (halving: 4 without 2)": [v for v in W if v!=2]+[192],
           "7 -> 9 (rank row j=4: only 3 values <= T_4=7)": [9 if v==7 else v for v in W]}
    for name, X in bad.items():
        try:
            check_set(X, 210); print("NEG CONTROL FAILED TO REJECT:", name)
        except AssertionError as e:
            print("[ok] rejected:", name, "->", e.args[0] if e.args else "assert")
    print("README witness == MIP optimum at 210:", W == [int(t) for t in open(sys.argv[1]).read().split()] if len(sys.argv)>1 else "n/a")
