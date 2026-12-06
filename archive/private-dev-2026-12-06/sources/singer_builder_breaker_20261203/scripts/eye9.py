# SCRIPT: FIXED_STATES_AND_LABEL_FREE_CONTROL_01
import pathlib,json,csv,math,time
import numpy as np
from scipy.stats import spearmanr
from itertools import combinations
R=pathlib.Path('results');rng=np.random.default_rng(20261203)
def rho(x,y):
    z=spearmanr(x,y).statistic;return float(z) if np.isfinite(z) else None
def norm(x):return x/np.linalg.norm(x,axis=1)[:,None]
def analyze(X,G):
    X=norm(X);n=len(X);H=X.conj()@X.T;absH=np.abs(H);th=np.arccos(np.clip(absH,0,1));np.fill_diagonal(th,0);i,j,l=np.array(list(combinations(range(n),3))).T
    b=H[i,j]*H[j,l]*H[l,i];valid=np.abs(b)>1e-14;ph=np.angle(b[valid]);ph[np.abs(b[valid].imag)<1e-9*np.abs(b[valid])]=np.where(b[valid].real[np.abs(b[valid].imag)<1e-9*np.abs(b[valid])]<0,np.pi,0)
    g=rng.uniform(-np.pi,np.pi,n);Y=X*np.exp(1j*g[:,None]);H2=Y.conj()@Y.T;b2=H2[i,j]*H2[j,l]*H2[l,i]
    assert np.max(np.abs(b-b2))<1e-10
    assert np.max(np.abs(np.diag(H)-1))<1e-10
    e=np.linalg.eigvalsh(H);assert e[0]>-1e-9
    Z=th**2;M=Z-Z.mean(0)[None,:]-Z.mean(1)[:,None]+Z.mean();ev,V=np.linalg.eigh(-.5*M);ax=V[:,-1];rec=int(np.argmax(G));other=np.arange(n)!=rec
    # triangle inequality, vectorized over middle points
    worst=max(float(np.max(th-th[:,a,None]-th[a,None,:])) for a in range(n));assert worst<1e-8
    return dict(n=n,triangles=len(i),phase_defined=int(valid.sum()),nonzero_phase=int(np.count_nonzero(ph)),mean_abs_phase=float(np.mean(np.abs(ph))),min_gram_eigen=float(e[0]),rho_axis_abs=abs(rho(ax,G)),rho_angle_vs_neg_G=rho(th[rec,other],-G[other]),rho_angle_vs_G=rho(th[rec,other],G[other]),min_triangle_product=float(np.min(np.abs(b))),gauge_error=float(np.max(np.abs(b-b2))),triangle_error=worst,mds_negative_eigenvalues=int(np.sum(ev< -1e-10)))
def anchor(A,v,d=1):
    s=set(map(int,A));a=[x for x in s if (x+d)%v in s];assert len(a)==1
    return a[0]
res={}
for q in (16,32,64):
    t=time.monotonic();b=json.loads((R/f'q{q}_base.json').read_text());D=np.array(b['D'],dtype=int);v=b['v'];r=b['r'];rows=list(csv.DictReader((R/f'q{q}_rows.csv').open()));U=np.array([int(a['u']) for a in rows]);G=np.array([int(a['G']) for a in rows]);A=np.sort(U[:,None]*D%v,axis=1);n=len(U);f=np.zeros((n,v));f[np.arange(n)[:,None],A]=1;F=np.fft.fft(f,axis=1)
    assert np.max(np.abs(np.abs(F[:,1:])**2-q))<1e-8
    B=F[:,1:-1]*F[:,1,None]*F[:,-2:0:-1]/q**1.5;gap=np.diff(np.c_[A,A[:,0]+v],axis=1);gapstart=A[np.arange(n),(np.argmax(gap,axis=1)+1)%(q+1)];pa=np.array([anchor(a,v) for a in A]);ix=np.arange(1,(v+1)//2);w=np.exp(-.5*(2*np.pi*ix*(r/2)/v)**2)
    smooth=lambda starts:F[:,ix]*np.exp(2j*np.pi*starts[:,None]*ix/v)*w
    # translation/reflection controls for the exact bispectral embedding
    shift=19%v;F2=np.fft.fft(np.roll(f,shift,axis=1),axis=1);B2=F2[:,1:-1]*F2[:,1,None]*F2[:,-2:0:-1]/q**1.5;assert np.max(np.abs(B-B2))<1e-10
    Fr=np.fft.fft(f[:,(-np.arange(v))%v],axis=1);Br=Fr[:,1:-1]*Fr[:,1,None]*Fr[:,-2:0:-1]/q**1.5;assert np.max(np.abs(Br-B.conj()))<1e-10
    # native raw ordered-pair anchored rank-one projector candidates: actual fixed vectors, positive overlaps
    raw=np.array([np.roll(x,-a) for x,a in zip(f,pa)]);assert np.all(raw[:,:2]==1);assert len({tuple(np.flatnonzero(x)) for x in raw})==n
    # verify affine transport composition on a deterministic subset, all shifts derived from signed pair
    cases=0
    for a in A[:min(12,n)]:
        a0=anchor(a,v);P=np.sort((a-a0)%v);s=int(U[1]);t0=int(U[-1]);Q=np.sort(P*s%v);c=anchor(Q,v);Q=np.sort((Q-c)%v);T=np.sort(Q*t0%v);d=anchor(T,v);T=np.sort((T-d)%v);V=np.sort(P*s*t0%v);e=anchor(V,v);V=np.sort((V-e)%v);assert np.array_equal(T,V) and (t0*c+d-e)%v==0;cases+=1
    # same smoothed magnitudes, independently shuffled phases; fixed seeded negative control
    X=smooth(pa);sh=X.copy()
    for j in range(n):sh[j]=np.abs(X[j])*np.exp(1j*rng.permutation(np.angle(X[j])))
    # label-free reference: fixed smallest representative u, not record-selected; signed axis exploratory only
    def ref_read(X):
        Z=norm(X);H=Z.conj()@Z.T;angle=np.arccos(np.clip(np.abs(H[0,1:]),0,1));return rho(angle,-G[1:])
    entry={'bispectrum':analyze(B,G),'largest_gap_alignment':analyze(smooth(gapstart),G),'ordered_pair_alignment':analyze(X,G),'phase_shuffle':analyze(sh,G),'raw_projector':analyze(raw,G),'fixed_reference_rho':{k:ref_read(x) for k,x in [('bispectrum',B),('largest_gap_alignment',smooth(gapstart)),('ordered_pair_alignment',X),('phase_shuffle',sh),('raw_projector',raw)]},'transport_cases':cases,'translation_error':float(np.max(np.abs(B-B2))),'reflection_error':float(np.max(np.abs(Br-B.conj()))),'seconds':time.monotonic()-t}
    # independent low-frequency eye, translation+reflection representatives, frozen paper cut-offs
    rep=[];seen=set()
    for j,u in enumerate(U):
        if int(u) in seen:continue
        rep.append(j);z=-int(u)%v
        for _ in range(3*(q.bit_length()-1)):seen.add(z);z=2*z%v
    cut={16:8,32:9,64:16}[q];W=np.fft.fft(np.r_[np.ones(r),np.zeros(v-r)]);C=F[rep]*W.conj();C[:,cut+1:v-cut]=0;mins=np.fft.ifft(C,axis=1).real.min(axis=1);entry['eye7_paper_cutoff']=cut;entry['eye7_rho']=rho(-mins,G[rep]);res[str(q)]=entry
    (R/'eye9_results.json').write_text(json.dumps(res,indent=2));print(q,entry['bispectrum']['mean_abs_phase'],entry['largest_gap_alignment']['rho_axis_abs'],entry['ordered_pair_alignment']['rho_axis_abs'],entry['eye7_rho'],flush=True)
