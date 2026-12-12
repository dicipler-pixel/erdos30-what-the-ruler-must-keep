# SCRIPT: test.py
import numpy as np
from scipy.optimize import linprog
for K,L,S,E in [(26,131,318,34),(18,101,317,52)]:
 d=np.arange(1,S+1)
 a=np.arange(1,501)/1000/10
 A=2*np.cos(2*np.pi*a[:,None]*d)
 r=linprog(np.ones(S-L),-A[:,L:],K+A[:,:L].sum(axis=1),bounds=(0,1))
 print(K,r.message,r.fun, E)
 if r.success:print([(a[i],round(-x,4)) for i,x in enumerate(r.ineqlin.marginals) if x])
