# SCRIPT: check_pr20_fourier_roof.py
# Samwise independent check of PR #20 (arb ball arithmetic via python-flint; own field generator)
import sys, json, time
from flint import arb, acb, ctx
ctx.prec = 160
q=512; v=q*q+q+1; r=3196; POLY=0x8000027; DEG=27
def gmul(a,b):
    p=0
    for i in range(DEG):
        if b>>i&1: p^=a<<i
    for i in range(2*DEG-2,DEG-1,-1):
        if p>>i&1: p^=POLY<<(i-DEG)
    return p
def gpow(a,e):
    y=1
    while e:
        if e&1: y=gmul(y,a)
        a=gmul(a,a); e>>=1
    return y
o=2**DEG-1
for p in (7,73,262657): assert gpow(2,o//p)!=1
aq=gpow(2,q); aqq=gpow(2,q*q)
def table(c):
    return [[gmul(c,i<<(8*j)) for i in range(256)] for j in range(4)]
Tq=table(aq); Tqq=table(aqq)
def tm(T,x): return T[0][x&255]^T[1][x>>8&255]^T[2][x>>16&255]^T[3][x>>24]
base=[]; x=y=z=1
for i in range(v):
    if x^y^z==0: base.append(i)
    x<<=1
    if x>>DEG: x^=POLY
    y=tm(Tq,y); z=tm(Tqq,z)
assert len(base)==q+1
# Singer check: all nonzero differences distinct
seen=bytearray(v)
for a in base:
    for b in base:
        if a!=b:
            d=(a-b)%v; assert not seen[d]; seen[d]=1
assert sum(seen)==v-1
print("field ok, 513 marks, perfect difference set", flush=True)
K=466; n=len(base)
pi=arb.pi()
def sums(u,a,K):
    S=[acb(0)]*(K+1)
    S=[acb(0) for _ in range(K+1)]
    for m in base:
        t=2*((u*m)%v - a)+1
        for th in (-t, t-2*r):
            for k in range(1,K+1):
                S[k]+=acb(arb(th*k)/v).exp_pi_i()
    return S
def roof(S,K):
    H=K+1
    tot=n*(arb(r)/v+arb(1)/H)
    for k in range(1,K+1):
        A=1/(pi*H)+arb(H-k)*(arb(k)/H).cot_pi()/(H*H)
        B=arb(H-k)/(H*H)
        tot+= B*S[k].real - A*S[k].imag
    return tot
out={}
for u,a,occ in ((515,261264,0),(1229,261662,13)):
    c=sum(1 for m in base if ((u*m)%v - a)%v < r); assert c==occ,(c,occ)
    S=sums(u,a,K)
    R=[roof(S,k) for k in range(K+1)]
    lt1=[k for k in range(K+1) if R[k]<1]
    undec=[k for k in range(K+1) if not (R[k]<1 or R[k]>1)]
    assert all(R[k]>=occ or not R[k]<occ for k in range(K+1))
    print(u,a,"occ",c,"passing degrees",lt1,"undecided",undec, flush=True)
    print(" deg465",R[465].str(30,radius=True),R[465].rad()," deg466",R[466].str(30,radius=True),R[466].rad())
    mn=min(range(466),key=lambda k:float(R[k].mid()))
    print(" min degree<466 by midpoint:",mn,R[mn].str(20))
    out[u]=dict(S=S,R=R)
# sweep: own sliding count, roof at degree 466 for every empty start via exact phase shift of the target sums
u=515;a0=261264
pos=bytearray(v)
for m in base: pos[(u*m)%v]=1
cnt=sum(pos[:r]); empty=[]
for a in range(v):
    if cnt==0: empty.append(a)
    cnt+=pos[(a+r)%v]-pos[a]
print("empty starts",len(empty), flush=True)
# separate the two endpoint sums at target
S1=[acb(0) for _ in range(K+1)]; S2=[acb(0) for _ in range(K+1)]
for m in base:
    t=2*((u*m)%v - a0)+1
    for k in range(1,K+1):
        S1[k]+=acb(arb(-t*k)/v).exp_pi_i(); S2[k]+=acb(arb((t-2*r)*k)/v).exp_pi_i()
H=K+1
AB=[(1/(pi*H)+arb(H-k)*(arb(k)/H).cot_pi()/(H*H), arb(H-k)/(H*H)) for k in range(K+1)]
def roofshift(a):
    d=a-a0  # t -> t-2d : endpoint1 phase -t -> -t+2d ; endpoint2 t-2r -> t-2r-2d
    tot=n*(arb(r)/v+arb(1)/H)
    for k in range(1,K+1):
        e1=acb(arb(2*d*k)/v).exp_pi_i(); e2=acb(arb(-2*d*k)/v).exp_pi_i()
        s=S1[k]*e1+S2[k]*e2
        A,B=AB[k]; tot+=B*s.real-A*s.imag
    return tot
passes=[];und=[]
for a in empty:
    R=roofshift(a)
    if R<1: passes.append(a)
    elif not R>1: und.append(a)
print("certified",len(passes),passes[0],passes[-1],"contiguous",passes==list(range(passes[0],passes[-1]+1)),"undecided",und, flush=True)
for a in (261246,261247,261283,261284):
    Rd=roof(sums(515,a,K),K); Rs=roofshift(a)
    print("boundary",a,Rd.str(25),"overlap",Rd.overlaps(Rs),"<1" if Rd<1 else (">1" if Rd>1 else "?"), flush=True)
