# SCRIPT: FROBENIUS_COMPRESSED_ROW_EXACT_01
import json,csv,math,time,pathlib
from collections import deque,defaultdict
import numpy as np
import sympy as sp
R=pathlib.Path('results')
def orbits(v):
    ids=np.full(v,-1,dtype=np.int64); reps=[]
    for a in range(1,v):
        if ids[a]>=0:continue
        z=a; c=len(reps);reps.append(a)
        while ids[z]<0:ids[z]=c;z=2*z%v
        assert z==a
    return ids,reps
def tree(v):
    ids,reps=orbits(v);adj=[[] for _ in reps]
    for i in range(1,v-1):
        a,b=int(ids[i]),int(ids[i+1])
        if a!=b:adj[a].append((b,i,1));adj[b].append((a,i,-1))
    root=int(ids[1]);seen={root};queue=deque([root]);edges=[]
    while queue:
        a=queue.popleft()
        for b,i,sgn in adj[a]:
            if b in seen:continue
            seen.add(b);queue.append(b);edges.append((a,b,i,sgn))
    assert len(seen)==len(reps)
    return ids,reps,root,edges

def dftmod(x,p,omega,inv=False):
    v=x.shape[-1]; powers=np.array([pow(omega,i,p) for i in range(v)],dtype=np.int64)
    factors=list(sp.factorint(v))
    def rec(a,n):
        if n==1:return a
        l=next(f for f in factors if n%f==0);m=n//l
        # array shape (...,m,l) -> (...,l,m), recursively transform final dimension
        t=rec(a.reshape(*a.shape[:-1],m,l).swapaxes(-1,-2),m)
        j=np.arange(n); e=np.arange(l)[:,None]*j[None,:]*(v//n)
        if not inv:e=-e
        return np.sum(t[...,j%m]*powers[e%v],axis=-2)%p
    y=rec(np.asarray(x,dtype=np.int64),v)
    return y*pow(v,-1,p)%p if inv else y

def anchor(A,v,d=1):
    S=set(map(int,A));starts=[a for a in S if (a+d)%v in S];assert len(starts)==1
    return tuple(sorted((a-starts[0])%v for a in S))

def recover(v,q,p,ids,reps,root,edges,B):
    vals=np.zeros(len(reps),dtype=np.int64);vals[root]=int(B[1])*pow(q,-1,p)%p
    for a,b,i,sgn in edges:
        ratio=int(B[i])*pow(q*int(vals[root])%p,-1,p)%p
        # B_i/(q F1)=F_i/F_{i+1}
        vals[b]=int(vals[a])*(pow(ratio,-1,p) if sgn==1 else ratio)%p
    assert np.all(vals)
    return np.r_[q+1,vals[ids[1:]]]

def raw_decoder(A,v,d):
    f=np.zeros(v,dtype=np.int64);f[A]=1
    start=np.flatnonzero(f*np.roll(f,-d));assert len(start)==1
    return tuple(np.flatnonzero(np.roll(f,-int(start[0]))))

out={}
for q in (16,32,64,128,256,512,1024,2048):
    t=time.monotonic();b=json.loads((R/f'q{q}_base.json').read_text());v=b['v'];D=np.array(b['D'],dtype=np.int64);m=q.bit_length()-1
    # compute orbit count by Burnside even when not allocating large tree
    M=sum(math.gcd(pow(2,j,v)-1,v)-1 for j in range(3*m))//(3*m)
    row=dict(q=q,v=v,full_row=v-2,compressed_entries=M,compression_ratio=(v-2)/M)
    if q<=64:
        ids,reps,root,edges=tree(v);assert len(reps)==M
        (R/f'q{q}_tree.json').write_text(json.dumps(dict(v=v,root=root,reps=reps,edges=edges,indices=[1]+[e[2] for e in edges]),indent=2))
        rows=list(csv.DictReader((R/f'q{q}_rows.csv').open()));units=np.array([int(a['u']) for a in rows]);n=len(units)
        ps=[];p=v+1
        while len(ps)<2:
            if sp.isprime(p):ps.append(p)
            p+=v
        checks=[]
        for p in ps:
            omega=pow(int(sp.primitive_root(p)),(p-1)//v,p);idx=np.arange(v);pw=np.array([pow(omega,i,p) for i in range(v)],dtype=np.int64)
            base=np.sum(pw[(-idx[:,None]*D[None,:])%v],axis=1)%p
            f=base[(units[:,None]*idx)%v];assert np.all((f[:,1:]*f[:,:0:-1])%p==q)
            B=np.zeros_like(f);B[:,1:-1]=f[:,1:-1]*f[:,1,None]%p*f[:,-2:0:-1]%p # -i-1: v-2 ... 1
            # compare to independently constructed DFT for every class and exact row reconstruction
            FF=[];full=[]
            for u,x,y in zip(units,f,B):
                A=np.sort(D*u%v);expected=np.zeros(v,dtype=np.int64);expected[A]=1
                assert np.array_equal(dftmod(expected,p,omega),x)
                got=recover(v,q,p,ids,reps,root,edges,y);assert np.array_equal(got,x)
                # full row recurrence, with root chosen by explicit enumeration (not original F1)
                g=[0,1]
                for i in range(1,v-1):g.append(g[-1]*q*pow(int(y[i]),-1,p)%p)
                rhs=q*pow(g[-1],-1,p)%p;root_choices=[z for z in range(1,p) if pow(z,v,p)==rhs];assert len(root_choices)==v
                z=root_choices[0];F0=np.array([q+1]+[g[i]*pow(z,i,p)%p for i in range(1,v)],dtype=np.int64)
                FF.append(got);full.append(F0)
            FF=np.array(FF);full=np.array(full)
            rec=dftmod(FF,p,omega,True);other=dftmod(full,p,omega,True)
            for u,x,y in zip(units,rec,other):
                A=np.sort(D*u%v);assert set(np.unique(x))<= {0,1} and np.array_equal(np.flatnonzero(x),A)
                assert set(np.unique(y))<={0,1} and anchor(np.flatnonzero(y),v)==raw_decoder(A,v,1)
            # frozen tree prefixes, compared with signed raw bits budget. Lookup only; label not used in signature.
            indices=[1]+[e[2] for e in edges];sigs={};labels=[int(a['N0'])>0 for a in rows]
            for count in sorted(set([1,min(4,M),min(16,M),M])):
                groups=defaultdict(set); raw=defaultdict(set);bits=count*math.ceil(math.log2(p));h=min(v//2,(bits-1)//2)
                for u,bb,lab in zip(units,B,labels):
                    groups[tuple(map(int,bb[indices[:count]]))].add(lab);a=anchor(np.sort(D*u%v),v);a=[x if x<=v//2 else x-v for x in a];raw[tuple(sorted(x for x in a if abs(x)<=h))].add(lab)
                sigs[str(count)]=dict(bits=bits,phase_groups=len(groups),phase_mixed=sum(len(x)>1 for x in groups.values()),raw_groups=len(raw),raw_mixed=sum(len(x)>1 for x in raw.values()),raw_halfwidth=h)
            checks.append(dict(prime=p,root=omega,classes=n,all_tree_recovered=True,all_full_recovered=True,prefix_controls=sigs))
        row['checks']=checks
    row['seconds']=time.monotonic()-t;out[str(q)]=row
    (R/'fourier_results.json').write_text(json.dumps(out,indent=2));print(q,'row',v-2,'tree',M,'seconds',row['seconds'],flush=True)
