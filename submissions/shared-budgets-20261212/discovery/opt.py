# SCRIPT: opt.py
import numpy as np
from scipy.optimize import linprog
d=np.arange(1,319)
for typ in ['sq','cos']:
 p=np.arange(40,422,2)[:,None]
 A=2*(1-4*np.minimum(d%p,p-d%p)/p) if typ=='sq' else 2*np.cos(2*np.pi*d/p)
 for h in [12,30]:
  b=18+A[:,30:131].sum(axis=1)+(np.sort(A[:,:30],axis=1)[:,h:].sum(axis=1) if h==12 else np.maximum(A[:,:30],0).sum(axis=1))
  R=linprog(np.r_[b,np.ones(187)],np.c_[A[:,131:].T,-np.eye(187)],np.zeros(187),A_eq=[np.r_[np.ones(len(p)),np.zeros(187)]],b_eq=[1])
  print(typ,h,R.fun,[(int(i[0]),round(float(x),4)) for i,x in zip(p,R.x) if x>1e-4])
