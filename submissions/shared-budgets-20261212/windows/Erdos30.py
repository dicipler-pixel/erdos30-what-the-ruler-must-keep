# SCRIPT: Erdos30.py
from itertools import combinations
def dif(A):
    return [y-x for x,y in combinations(A,2)]
def corr(v,d):
    return sum(x*v[(i+d)%len(v)] for i,x in enumerate(v))
p=1224
v=[1]*612+[-1]*612
assert all(corr(v,d)==p-4*min(d,p-d) for d in range(p))
print('five blocks',92*p+2*sum(corr(v,d) for d in range(1,919)))
q=[(751*i-3432)**2 for i in range(5)]
cap=(132**3*751//9-262*q[4]-9*(q[2]-q[3])-3*(q[1]-q[2]))//(q[3]-q[4])
print('end span cap',cap)
waves=[]
for p,w in [(132,3),(186,5),(310,2)]:
    v=[int(6*min(i,p-i)<p)-int(3*min(i,p-i)>p) for i in range(p)]
    waves.append((w,v))
K=[sum(w*corr(v,d) for w,v in waves) for d in range(356)]
def energy(A):
    return len(A)*K[0]+2*sum(K[d] for d in dif(A))
def direct(A):
    return sum(w*sum(sum(v[(i+a)%len(v)] for a in A)**2 for i in range(len(v))) for w,v in waves)
base=18*K[0]+2*sum(K[1:132])
def tail(s):
    return 2*sum(sorted(K[132:356-s],reverse=True)[:34])
B={s:max(-2*sum(K[d] for d in dif([0,a,b,s])) for a,b in combinations(range(1,s),2)) for s in range(6,cap+1)}
scores=[(base+B[s]+B[t]+tail(s+t),s,t) for s in B for t in B if s+t<=cap]
print('K(0), base, count, max (upper bound,s,t)',K[0],base,len(scores),max(scores))
assert max(scores)[0]<0
for A,F in [([0,1,3,7],[0,9,19,30]),([0,1,4,10],[0,2,7,15])]:
    H=dif(A)+dif(F)
    assert len(set(H))==12
    print('ends',A,F,base-2*sum(K[d] for d in H)+tail(A[-1]+F[-1]))
G=[0,39,52,58,62,76,92,117,143,146,148,155,163,190,191,212,223,273]
assert len(set(dif(G)))==153 and set(range(1,102))-set(dif(G))=={89,100}
assert direct(G)==energy(G)>=0
print('G2 energy, coverage through 131',energy(G),sum(d<=131 for d in dif(G)))
assert sum(corr([1,1,-1,-1],d) for d in dif([0,1,3]))*2+12>=0
# Second calculation with all compatible low-cost end pairs, no cap lemma.
def ends():
    for s in range(6,132):
        for a,b in combinations(range(1,s),2):
            D=set(dif([0,a,b,s]))
            if len(D)!=6: continue
            cost=a*q[1]+(b-a)*q[2]+(s-b)*q[3]+(131-s)*q[4]
            if 9*cost<132**3*751:
                yield cost,s,D,-2*sum(K[i] for i in D)
E=sorted(ends())
T={i:tail(i) for i in range(12,263)}
count=peak=0
worst=-10**9
for w,s,D,x in E:
    for z,t,F,y in E:
        if 9*(w+z)>=132**3*751: break
        if not D.isdisjoint(F):continue
        count+=1
        peak=max(peak,s+t)
        worst=max(worst,base+x+y+T[s+t])
print('ordered end pairs, max total span, max score',count,peak,worst)
assert count and peak<=cap and worst<0
# Third-order wall test. Sum choose(window count,3) over all integer starts.
def wall(A,u):
    return sum((j-i-1)*max(0,u-(y-x)) for i,x in enumerate(A) for j,y in enumerate(A) if i<j)
def windows(A,u):
    from math import comb
    return sum(comb(sum(t<=a<t+u for a in A),3) for t in range(1-u,A[-1]+1))
A=[0,1,4,10,12,17]
F=[0,1,8,11,13,17]
assert sorted(dif(A))==sorted(dif(F)) and len(set(dif(A)))==15
for u in range(1,20):
    for X in [A,F]: assert wall(X,u)==windows(X,u)
print('different triple counts',[(u,wall(A,u),wall(F,u)) for u in range(1,20) if wall(A,u)!=wall(F,u)])
