from mpmath import mp, mpf, sqrt, power
from fractions import Fraction
from math import isqrt
mp.dps=50
f=lambda m:(3+2*sqrt(2))*power(m,mpf(5)/3)-2*m+2
g=lambda q:mpf('0.78')*q*(q-1)/2
first=[q for q in range(2,20000) if f(q)<g(q)]
print("first q with f<0.78C:",first[0], "contiguous after?", first==list(range(first[0],20000)))
print("f(3325)-g:",f(3325)-g(3325)," f(3326)-g:",f(3326)-g(3326))
print("18*2^-5/3 =", 18*power(2,mpf(-5)/3))
L={4:6,5:9,6:13,7:18,8:21,9:28,10:37,11:45,12:47}
r=[f(m)/L[m] for m in L]; print("dominance ratios", [float(x) for x in r], float(min(r)),float(max(r)))
# exact u via integer inequality 4w^4 <= 81 N^3 < 4(w+2)^4, w=2u-1
def u_exact(N):
    # find u with (2u-1)^4*4 <= 81N^3 < 4(2u+1)^4
    u=int(float(3/8**0.5*(N)**0.75)+0.5)
    for c in (u-1,u,u+1):
        w=2*c-1
        if 4*w**4<=81*N**3<4*(w+2)**4: return c
    raise Exception(N)
bad=0
for N in range(2,2_000_00):
    uf=int(3/8**0.5*N**0.75+0.5)
    if uf!=u_exact(N): bad+=1
print("float round vs exact window, N<2e5 mismatches:",bad)
# algebra identity (8u^2-8u+2)^2 = 4w^4
print(all((8*u*u-8*u+2)**2==4*(2*u-1)**4 and (8*u*u+8*u+2)**2==4*(2*u+1)**4 for u in range(1,1000)))
Lm={8:21,9:28,10:37,11:45,12:47}
for k,l in Lm.items():
    cap=max(s for s in range(1,2000) if u_exact(s+1)<=l+1)
    print(k,"cap",cap,"u(cap+1)-1=",u_exact(cap+1)-1)
# k=13 bounds: L in [49,78]
for l in (49,78):
    lo=min(s for s in range(1,4000) if u_exact(s+1)-1>=12*13//2*0+0 and s>=0) 
    print("k13 L=",l,"cap",max(s for s in range(1,4000) if u_exact(s+1)<=l+1))
