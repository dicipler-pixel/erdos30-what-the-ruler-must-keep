# SCRIPT: MULTI_CENTRE_JOINT_01
# Exact small search: maximise pairs within L over runs whose every block of k marks spans >= G(k).
G=[0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177]   # G[k] for k marks (optimal Golomb lengths)
def Hof(W): return max(k for k in range(1,len(G)) if G[k]<=W)-1
def oldF(t,L):
    H=Hof(L);K=min(2*H,max(H,Hof(2*L)))
    return sum(min(K,min(i,H)+min(t-i,H)) for i in range(t+1))//2
def exact(t,L):
    best=[0,None]
    def go(x):
        n=len(x)
        if n==t+1:
            e=sum(1 for i in range(n) for j in range(i+1,n) if x[j]-x[i]<=L)
            if e>best[0]: best[0]=e;best[1]=tuple(x)
            return
        lo=max(x[i]+G[n-i+1] for i in range(n))
        for v in range(max(lo,x[-1]+1),x[-1]+L+1): go(x+[v])
    go([0]); return best
def anchored(t,L):
    x=[G[i+1] for i in range(t+1)]
    if any(b-a>L for a,b in zip(x,x[1:])): return None
    return sum(1 for i in range(t+1) for j in range(i+1,t+1) if x[j]-x[i]<=L)
if __name__=='__main__':
    for L in (6,11):
        for t in range(2,9 if L==6 else 8):
            e,w=exact(t,L); print(L,t,oldF(t,L),e,anchored(t,L),w)
