# SCRIPT: jam.py
exec(open("test.py").read().split("for K")[0])
import itertools as it
def ds(t):return tuple(sorted(y-x for x,y in it.combinations(t,2)))
a=np.arange(1,501)/10000
A=2*np.cos(2*np.pi*a[:,None]*np.arange(1,319))
b=18+A[:,:131].sum(axis=1)-np.max(A[:,H-1].sum(axis=2),axis=1) if False else 18+A[:,:131].sum(axis=1)-np.sort(A[:,:30],axis=1)[:,:12].sum(axis=1)
r=linprog(np.ones(187),-A[:,131:],b,bounds=(0,1))
print(r.fun)
print(r.message)
for n in [1,2,3,4,5,6,7,8,10,12,15,20]:
 ix=np.arange(0,500,n)
 R=linprog(np.r_[b[ix],np.ones(187)],np.c_[A[ix,131:].T,-np.eye(187)],np.zeros(187),A_eq=[np.r_[np.ones(len(ix)),np.zeros(187)]],b_eq=[1])
 print(n,R.fun,[(round(float(a[i]),5),round(float(x),4)) for i,x in zip(ix,R.x) if x>1e-6])
