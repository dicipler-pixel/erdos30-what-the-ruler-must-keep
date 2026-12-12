# SCRIPT: ruler_faces.py
from fractions import Fraction as F
from itertools import combinations as C, accumulate
from math import gcd,atan2
from pathlib import Path
import json
A=[0,35,36,44,54,59,66,87,91,93,104,107,133]
seeds=[('Five-mark calibration',[[0,1,4,9,11]],None),('Eight-mark clear triple',[[0,2,11,12,18,32,37,40]],None),('Twelve gaps through 60',[A],None),('Thirteen gaps through 61',[[0,61,96,97,105,115,120,127,148,152,154,165,168,194]],61),('Fourteen gaps through 63',[A,[0,61,123]],63)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))
def shape(runs,axes,L):
    marks=sum(runs,[]); ends=list(accumulate(map(len,runs),initial=0)); planes={}
    def pair(i,j):return marks[j]-marks[i],(i+1,j+1),tuple(int(j==k)-int(i==k) for k in axes)
    def keep(n,h,label):
        d=gcd(*n)
        if not d:return
        n=tuple(v//d for v in n);h=F(h,d)
        if n not in planes or h<planes[n][0]:planes[n]=(h,[label])
        elif h==planes[n][0]:planes[n][1].append(label)
    ds=[]
    for a,b in zip(ends,ends[1:]):
        ds.extend(pair(i,j) for i,j in C(range(a,b),2))
        for i in range(a,b-1):
            d,p,n=pair(i,i+1);keep(tuple(-x for x in n),d,f'Gap {p} closes')
    ds.sort()
    short=[p for p in ds if L is None or p[0]<=L]
    if L is not None:assert [d for d,_,_ in short]==list(range(1,L+1))
    for (d,p,n),(e,q,m) in zip(short,short[1:]):
        assert e>d
        keep(sub(n,m),e-d,f'Pairs {p} and {q} tie (seed lengths {d}, {e})')
    if L:
        d,p,n=short[-1];keep(n,F(1,2),f'Pair {p} reaches {L}½')
        for d,p,n in ds[len(short):]:keep(tuple(-x for x in n),d-F(2*L+1,2),f'Pair {p} reaches {L}½')
    ps=[(tuple(v*h.denominator for v in n),h.numerator) for n,(h,_) in planes.items()]
    vs=set()
    for (a,h),(b,i),(c,j) in C(ps,3):
        p,q,r=cross(b,c),cross(c,a),cross(a,b);d=dot(a,p)
        if not d:continue
        x=tuple(h*v+i*w+j*z for v,w,z in zip(p,q,r))
        if d<0:d,x=-d,tuple(-v for v in x)
        if all(dot(n,x)<=k*d for n,k in ps):vs.add(tuple(F(v,d) for v in x))
    vs=sorted(vs);faces=[]
    for n,(h,labels) in planes.items():
        ids=[i for i,v in enumerate(vs) if dot(n,v)==h]
        if len(ids)<3:continue
        a=vs[ids[0]]
        if not any(any(cross(sub(vs[i],a),sub(vs[j],a))) for i,j in C(ids[1:],2)):continue
        u=sub(vs[ids[1]],a);w=cross(n,u);mid=tuple(sum(vs[i][k] for i in ids)/len(ids) for k in range(3))
        ids.sort(key=lambda i:atan2(dot(w,sub(vs[i],mid)),dot(u,sub(vs[i],mid))))
        faces.append(dict(ring=ids,wall=labels,normal=n,support=str(h)))
    from collections import Counter
    edges=Counter(tuple(sorted((i,j))) for f in faces for i,j in zip(f['ring'],f['ring'][1:]+f['ring'][:1]))
    assert all(k==2 for k in edges.values()) and len(vs)-len(edges)+len(faces)==2
    return dict(axes=[i+1 for i in axes],vertices=[[str(v) for v in x] for x in vs],faces=faces,edges=len(edges))
def build():
    out=[]
    for name,runs,L in seeds:
        ends=list(accumulate(map(len,runs),initial=0))
        free=[i for a,b in zip(ends,ends[1:]) for i in range(a+1,b-1)]
        out.append(dict(name=name,runs=runs,solids=[shape(runs,axes,L) for axes in C(free,3)]))
    assert sum(len(r['solids']) for r in out)==626
    assert sum(len(s['faces']) for r in out for s in r['solids'])==5813
    return out
if __name__=='__main__':
    import sys
    Path(sys.argv[1]).write_text(json.dumps(build(),separators=(',',':')))
