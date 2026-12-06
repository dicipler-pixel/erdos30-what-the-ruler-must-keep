from math import isqrt,comb
from functools import lru_cache
from fractions import Fraction

C2=lambda a:a*(a-1)//2
@lru_cache(None)
def hbound(L):
    n=(1+isqrt(1+8*L))//2
    for t in range(1,min(n,2*isqrt(isqrt(L))+4)):
        m=(isqrt(1+4*L*t*(t+1))-1)//2
        n=min(n,max(t,(m+t*(t+1)//2)//t))
    return n-1

def twice(t,H,K):
    if t<=H:return t*(t+1)
    if t<=K:return 2*H*t-H*(H-1)
    d=K-H
    return (t+1)*K-d*(d+1)

def cannot(s,H,K,L):
    if not s:return True
    # Maximum over t<=s of F(t)/t occurs at min(s,K) or at s.
    front=min(s,K)
    return (s*twice(front,H,K)<2*L*front and
            twice(s,H,K)<2*L)

def floors(q):
    k=q+1;v=q*q+q+1
    M=min(k-1,3*isqrt(q)+10)
    new=[0]*(M+1);one=[0]*(M+1)
    for L in range(1,min(1+C2(M),v-1)+1):
        H=hbound(L);K=min(2*H,max(H,hbound(2*L)))
        for f,B in [(lambda s:cannot(s,H,K,L),new),
                    (lambda s:(min(s,H)*s-C2(min(s,H)))<L,one)]:
            lo,hi=0,M
            while lo<hi:
                m=(lo+hi)//2
                if f(m):lo=m+1
                else:hi=m
            # L forces at least lo gaps of length <= L.
            for j in range(1,lo+1):
                if not B[j]: B[j]=L
        if new[M] and one[M]:break
    vals=[]
    for A in [[0]+[1+C2(j) for j in range(1,M+1)],one,new]:
        t=0;best=(0,0)
        for j in range(1,M+1):
            t+=min(A[j] or 1+C2(j),1+C2(j))
            b=k-j
            bound=(v-t+C2(b)+b-1)//b
            best=max(best,(bound,j))
        vals.append(best)
    return vals
def test():
    c=0
    for H in range(1,25):
        for K in range(H,2*H+1):
            for s in range(1,80):
                assert twice(s,H,K)==sum(min(K,min(i,H)+min(s-i,H)) for i in range(s+1))
                want=max(Fraction(twice(t,H,K),t) for t in range(1,s+1))
                assert want==max(Fraction(twice(min(s,K),H,K),min(s,K)),Fraction(twice(s,H,K),s))
                c+=1
    print("exact cap and envelope controls",c,flush=True)
if __name__=='__main__':
    test()
    for q in (16,32,64,128,256,512,1024,2048,4096,8192,16384,32768):
        print(q,*floors(q),flush=True)
