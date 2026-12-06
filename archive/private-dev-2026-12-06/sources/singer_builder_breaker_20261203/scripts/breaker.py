# SCRIPT: SINGER_SIGNED_ANCHOR_BREAKER_01
# Frozen signatures: S3; S3,S4; S3 at r/2,r,2r; four pair anchors d=1,3,5,7.
import numpy as np, json, csv, math, pathlib, time, sys
from collections import defaultdict
from itertools import combinations
R=pathlib.Path('results')
def load(q):
    b=json.loads((R/f'q{q}_base.json').read_text()); d=np.array(b['D'],dtype=np.int64);v=b['v'];r=b['r'];rows=list(csv.DictReader((R/f'q{q}_rows.csv').open())); rows=[{k:int(x) for k,x in a.items()} for a in rows];return d,v,r,rows
def orbit(u,v):
    z=u;a=[]
    while True:
        a.append(z);z=2*z%v
        if z==u:return a
def anchor(A,v,d):
    # exact unique-pair raw decoder, not nearest-neighbor pairing
    ix=np.searchsorted(A,(A+d)%v);j=np.flatnonzero(A[np.minimum(ix,len(A)-1)]==(A+d)%v);assert len(j)==1
    return np.sort((A-A[j[0]])%v),int(A[j[0]])
def sign(A,v):return np.where(A<=v//2,A,A-v)
def sparse(A,v):
    x=sign(A,v);return tuple(sorted((2*abs(int(a))+(a<0) for a in x)))
def firstdiff(a,b):
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
    if i==len(a)==len(b):return None
    return min(a[i] if i<len(a) else 10**18,b[i] if i<len(b) else 10**18)//2
# same prefix => consecutive in lexicographic sparse tuple order; dense order is reversed, but prefix blocks preserved.
def threshold(items,label):
    items.sort(key=lambda a:a[0]); w=0; witness=None
    for a,b in zip(items,items[1:]):
        if label(a[1])==label(b[1]):continue
        x=firstdiff(a[0],b[0]);assert x is not None
        if x>w:w=x;witness=[a[1]['u'],b[1]['u']]
    return w,witness
def groupstats(rows,keys):
    g=defaultdict(list)
    for a in rows:g[tuple(a[k] for k in keys)].append(a)
    tie=[z for z in g.values() if len(z)>1]; mixed=[z for z in tie if len({a['N0']>0 for a in z})>1];gap=[z for z in tie if len({a['G'] for a in z})>1]
    return dict(groups=len(g),ties=len(tie),mixed_emptiness=len(mixed),different_gap=len(gap),mixed_witnesses=mixed[:10],gap_witnesses=gap[:5])
def direct(A,v,r):
    f=np.zeros(v,dtype=np.int64);f[A]=1;z=np.r_[f,f[:r]];s=np.r_[0,np.cumsum(z)];h=np.bincount(s[r:r+v]-s[:v]);return [int(x) for x in h]
def moments(h):return [sum(x*math.comb(j,i) for j,x in enumerate(h) if j>=i) for i in range(5)]
selected=tuple(map(int,sys.argv[1:])) or (16,32,64,128,256,512,1024,2048)
allout=json.loads((R/"breaker_results.json").read_text()) if sys.argv[1:] and (R/"breaker_results.json").exists() else {}
for q in selected:
    t=time.monotonic();D,v,r,rows=load(q);ref=[a for a in rows if a['u']<min(orbit(-a['u']%v,v))];assert 2*len(ref)==len(rows)
    result={'classes_translation':len(rows),'classes_reflection':len(ref),'S3':groupstats(ref,['S3']),'S3S4':groupstats(ref,['S3','S4']),'three_S3_windows':groupstats(ref,['S3half','S3','S3double']),'two_S3_windows':groupstats(ref,['S3half','S3double'])}
    # independent proof-backed cubic certificate: maximize over possible adjacent integer roots  a,a+1.
    # odd degree 3 extreme positive dual => roots (1,a,a+1).
    a=np.arange(2,q+1,dtype=np.int64); S1=(q+1)*r; S2=math.comb(r,2); num=(v-S1)*a*(a+1)+(4*a-2)*S2-6*min(x['S3'] for x in rows)
    result['cubic_positive_any']=bool(np.any(num>0));result['best_cubic_bound_counts']=float(np.max(num/(a*(a+1))))
    if q in (256,512):
        pairs=[(361,745)] if q==256 else [(349,12099),(1229,515)];result['direct_witnesses']=[]
        for uu in pairs:
            for u in uu:
                A=np.sort(D*u%v);h=direct(A,v,r);B,shift=anchor(A,v,1);off=sorted(map(int,sign(B,v)));g=np.diff(np.r_[A,A[0]+v]);S=moments(h)
                result['direct_witnesses'].append(dict(u=u,raw=A.tolist(),anchor=shift,signed_offsets=off,hist=h,S=S,G=int(max(g)),N0=h[0],clip2011=[x for x in off if abs(x)<=2011],clip2012=[x for x in off if abs(x)<=2012]))
    if q==512:
        items=[]
        for a0 in rows:
            A=np.sort(D*a0['u']%v);B,_=anchor(A,v,1);items.append((sparse(B,v),a0))
        result['threshold_label'],result['threshold_label_witness']=threshold(items,lambda a:a['N0']>0)
        result['threshold_class'],result['threshold_class_witness']=threshold(items,lambda a:a['u'])
        # explicit previous and current width verification
        for key,w,lab in [('label',result['threshold_label'],lambda a:a['N0']>0),('class',result['threshold_class'],lambda a:a['u'])]:
            for ww in [w-1,w]:
                g=defaultdict(set)
                for codes,a0 in items:g[tuple(c for c in codes if c//2<=ww)].add(lab(a0))
                result[f'{key}_width_{ww}_ambiguous_groups']=sum(len(x)>1 for x in g.values())
    # Matched binary observation budgets: exactly 4*(2w+1) T entries versus single anchor 8w+3 halfwidth gives 8w+? choose symmetric width 4w+1 plus one extra entry on + side => same.
    if q in (512,1024):
        controls={}
        for w in (16,64,256):
            multi=defaultdict(set);single=defaultdict(set);raw=defaultdict(set)
            for a0 in rows:
                A=np.sort(D*a0['u']%v); B,_=anchor(A,v,1); signed=sign(B,v); lab=a0['N0']>0
                sig=[]
                for d in (1,3,5,7):
                    B1,_=anchor(A,v,d); t1=sign(B1,v);sig.append(tuple(sorted(map(int,t1[abs(t1)<=w]))))
                multi[tuple(sig)].add(lab);single[tuple(sorted(map(int,signed[(signed>=-(4*w+1))&(signed<=4*w+2)])))].add(lab)
                # label-free control: four equally spaced raw windows in the canonical unit Frobenius-fixed representation; same total bits
                inds=[]
                for center in (0,v//4,v//2,3*v//4):
                    off=sign((A-center)%v,v);inds.append(tuple(sorted(map(int,off[abs(off)<=w]))))
                raw[tuple(inds)].add(lab)
            controls[str(4*(2*w+1))]={k:dict(groups=len(g),mixed=sum(len(z)>1 for z in g.values())) for k,g in [('multi',multi),('single',single),('raw',raw)]}
        result['budget_controls']=controls
    result['seconds']=time.monotonic()-t;allout[str(q)]=result
    (R/'breaker_results.json').write_text(json.dumps(allout,indent=2,default=lambda x:x.item()));print(q,len(ref),'S3 ties/mixed',result['S3']['ties'],result['S3']['mixed_emptiness'],'S3S4 ties',result['S3S4']['ties'],'cubic',result['cubic_positive_any'],'thresholds',result.get('threshold_label'),result.get('threshold_class'),'s',round(result['seconds'],3),flush=True)
