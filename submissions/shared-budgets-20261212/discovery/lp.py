# SCRIPT: lp.py
import numpy as np
from scipy.optimize import linprog
# minimize o/L at r/L=1/2. For given p,alpha, maximize (A/2 -alpha^2/2 -int phi/2)/(B+alpha*C)
# variable A,B, f(w) s.t. sum f(w) <= alpha*(m+2C)-At+B ; phi(x)>=w*x-f(w)
for p in [0,1,2]:
 for alpha in [.85,1]:
  N=60;K=10;C=p*(p+1)//2
  # charnes cooper scale u. 
  u,A,B,*rest=np.eye(3+2*K+1+N);f=np.array(rest[:2*K+1]);Y=np.array(rest[2*K+1:]);rows=[]
  for t in range(1,K+1):
   w=[2*j-t+1+2*max(0,p-j)*(t>=p) for j in range(t)]
   rows.append(A*t-B+sum(f[i+K] for i in w)-alpha*(t*(t-1)/2+2*C*(t>=p))*u)
  for i in range(-K,K+1):
   for j in range(N):rows.append(i*(j+.5)/N*u-f[i+K]-Y[j])
  res=linprog((-A+alpha**2*u+sum(Y)/N)/2,rows,[0]*len(rows),A_eq=[B+alpha*C*u,f[K]],b_eq=[1,0],bounds=[(0,None),(0,None),(0,None)]+[(None,None)]*len(rest))
  print(p,alpha,-res.fun, (res.x/res.x[0])[:3], (res.x/res.x[0])[K-2:K+9].round(3))
