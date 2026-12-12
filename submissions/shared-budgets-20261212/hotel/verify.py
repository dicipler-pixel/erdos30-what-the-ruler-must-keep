# SCRIPT: verify.py
from itertools import combinations,combinations_with_replacement
from collections import Counter
from math import comb
from seams import cases,bound

def floor_marks(L):
    r=L*L//(2*L+2)
    return (543*L-300*r+360+609)//610

# Independent generation of sorted slot lists by adding one occupancy at a time.
def profiles(o):
    def step(t,r,m):
        if r>30 or m>60:return
        if r>=62-(41-o):yield t
        if len(t)<o-1:
            for a in range(t[-1] if t else 1,12):
                yield from step(t+(a,),r+a,m+a*(a-1)//2)
    yield from step((),0,0)
def independent(o,t,p):
    # Reconstruct the coefficients by visiting actual pairs of indices.
    weights=[0]*(62-2*sum(t))
    m=0
    for a in t:
        w=[0]*a
        for i,j in combinations(range(a),2):
            w[i]-=1;w[j]+=1;m+=1
        if a>=p:
            for i in range(p):
                for j in range(p-i):w[i]+=2
        weights.extend(w+w)
    h=len([a for a in t if a>=p])
    edges=max(0,h-((o-1)-h+1))
    m+=edges*sum(range(1,p+1))
    bottom=sum(min(2*i,126) for i in range(1,m+1))
    top=sum((123-2*j)*v for j,v in enumerate(sorted(weights,reverse=True)))//2
    return top,bottom

for n in range(32,43):
    entries=list(cases(62,n))
    if n<=41:
        other={(n-o,o,t) for o in range(1,n-31) for t in profiles(o) if sum(t)>=62-n+o}
        assert len(entries)==len(other) and set(entries)==other
    sizes=[len(entries)]
    for p in range(3):
        for _,o,t in entries:assert bound(62,o,t,p)==independent(o,t,p)
        entries=[(e,o,t) for e,o,t in entries if (lambda a,b:a>=b)(*bound(62,o,t,p))]
        sizes.append(len(entries))
    print('marks, before and after p=0,1,2:',n,sizes)
    if n<=41:assert not entries
    else:assert len(entries)==199
for t in [(4,4,4,4,4,5,5),(3,4,4,4,5,5,5)]:
    print('single cross pair',t,bound(62,8,t,1))
def F(w):return -1 if w<0 else [0,5,14][w] if w<3 else 15*w-20
def margin(t):
    w=[2*j-t+1+(2*max(2-j,0) if t>=2 else 0) for j in range(t)]
    return 30*(comb(t,2)+6*(t>=2))-2*sum(map(F,w))-93*(t-1)
print('slot margins',list(map(margin,range(1,11))))
assert min(map(margin,range(1,301)))==0
# Piecewise linear envelope at all its breakpoints, in fifteenths.
for z in [0,1,5,9,11,15]:
    phi=max(1-z,0)+max(z-5,0)+max(z-9,0)+max(z-11,0)
    assert max(w*z-F(w) for w in range(-200,201))==phi
for L in [4,8,16,31,32,60,61,62,63,64,100,124,128,256,512,1000]:
    print('cutoff, guaranteed marks',2*L,floor_marks(L))
# All subsets of sites 0..16 with first mark 0, both choices of P.
hits=Counter();nonempty=Counter()
for mask in range(1<<16):
    A=[0]+[j+1 for j in range(16) if (mask>>j)&1]
    D=Counter(y-x for x,y in combinations(A,2))
    for L in range(1,9):
        if D[2*L]!=1 or D[2*L-1]!=1:break
        for parity in (0,1):
            P=[x for x in A if x%2==parity];Q=[x for x in A if x%2!=parity]
            if any(y-x<=2*L for x,y in zip(Q,Q[1:])):continue
            hits[L]+=1
            t=[sum(y-(2*L-1)<=x<=z+2*L-1 for x in P) for z,y in zip(Q,Q[1:])]
            if any(t):nonempty[L]+=1
            assert len(A)>=floor_marks(L)
            for p in range(3):
                a,b=bound(L,len(Q),tuple(i for i in t if i),p)
                assert a>=b
print('valid oriented small cases',sum(hits.values()),dict(hits),'with doubles',sum(nonempty.values()))
print('PASS')
# Nonvacuous controls with occupied adjacent slots. Spaced blocks finish
# the missing labels without creating any extra short distances.
stress=Counter()
for L in range(7,21):
    g=2*L+2
    Q=[0,g,2*g]
    for a,b in combinations(range(3,2*L,2),2):
        for c,d in combinations(range(3,2*L,2),2):
            P=[a,b,g+c,g+d]
            D=[y-x for x,y in combinations(sorted(P+Q),2) if y-x<=2*L]
            if len(set(D))!=len(D):continue
            if not all(y-x<=2*L for x,y in [(b,g+c),(a,g+c),(b,g+d)]):continue
            A=P+Q
            for j in range(1,2*L+1):
                if j not in D:
                    last=max(A)+g
                    start=last+1-last%2
                    A.extend([start,start+j])
            D=Counter(y-x for x,y in combinations(sorted(A),2))
            assert all(D[i]==1 for i in range(1,2*L+1))
            assert all(x%2==y%2==1 for x,y in combinations(sorted(A),2) if (y-x)%2==0 and y-x<=2*L)
            assert len(A)>=floor_marks(L)
            for p in range(3):
                top,bot=bound(L,3+L-8,(2,2),p)
                assert top>=bot
            stress[L]+=1
            if sum(stress.values())==1:print('first actual test',L,sorted(A))
print('adjacent two-mark slots with all three tested cross distances short',sum(stress.values()))
assert sum(stress.values())>0
print('COMPLETE')
