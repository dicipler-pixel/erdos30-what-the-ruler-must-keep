# SCRIPT: referee_surface
"""Verify m1's closed-form surface cells, the K* table, the family ablation,
m5's Dirichlet-envelope correction, and the L1 crossings. float64 where marked."""
import json, math
import numpy as np

V, Q, K_ = 262657, 512, 513
R_TARGET = 3196
D = np.load('D.npy')
reps = np.load('reps.npy')
rep_pos = {int(u): i for i, u in enumerate(reps)}
res = {}

# ---------- exact: direct brute-force empty-window count for u=9899 ----------
def occupancy(marks, r):
    k = len(marks)
    a = np.arange(V)
    t2 = a + r
    wrap = t2 >= V
    hi = np.where(wrap, k + np.searchsorted(marks, t2 - V, side='left'),
                  np.searchsorted(marks, t2, side='left'))
    lo = np.searchsorted(marks, a, side='left')
    return (hi - lo).astype(np.int64)

marks9899 = np.sort((D * 9899) % V)
J9899 = occupancy(marks9899, R_TARGET)
bf_zero = int((J9899 == 0).sum())
res['bruteforce_empty_9899'] = bf_zero
print("u=9899: brute-force #{J=0} =", bf_zero, " (gap law says 416)", flush=True)

# ---------- m1's closed form R(r,K) and eps ----------
def Wtail(r, K):
    s = np.arange(1, r)
    F = np.sin(np.pi*(2*K+1)*s/V)/np.sin(np.pi*s/V)
    return V*r - (r*(2*K+1) + 2.0*np.sum((r-s)*F))

def eps_cf(r, K):
    return math.sqrt(max(Q*Wtail(r, K), 0.0)/V**2)

def R_direct(r, K):
    xi = np.arange(1, V)
    d = np.minimum(xi, V - xi)
    m = d > K
    num = np.sin(np.pi*r*xi[m]/V)
    den = np.sin(np.pi*xi[m]/V)
    return float(np.sum((num/den)**2))

print("\n--- R: closed form vs direct band sum (both float64) ---")
for (r, K) in [(1598, 41), (3196, 82), (3196, 165), (3196, 500), (6392, 2640)]:
    a, b = Wtail(r, K), R_direct(r, K)
    print(f"r={r:5d} K={K:5d}  closed={a:16.4f}  direct={b:16.4f}  rel={abs(a-b)/b:.2e}")
    res[f'R_{r}_{K}'] = dict(closed=a, direct=b)

# ---------- eps identity on a real Singer class ----------
print("\n--- eps identity on the record class u=23781 (r=3196) ---")
marks = np.sort((D * 23781) % V)
J = occupancy(marks, R_TARGET)
F = np.fft.rfft(J.astype(float))
for K in (165, 5280):
    t = F.copy(); t[0] = 0.0; t[1:K+1] = 0.0
    E = np.fft.irfft(t, n=V)
    rms_meas = math.sqrt(float(np.mean(E**2)))
    print(f"K={K:5d}: rms measured={rms_meas:.6f}  eps closed-form={eps_cf(R_TARGET, K):.6f}  rel={abs(rms_meas-eps_cf(R_TARGET,K))/rms_meas:.2e}")
    res[f'eps_{K}'] = dict(measured=rms_meas, closed=eps_cf(R_TARGET, K))

# ---------- K* table cells (bisection on the closed form) ----------
def Kstar(r, delta):
    lo, hi = 0, V//2
    if eps_cf(r, lo) <= delta: return 0
    while eps_cf(r, hi) > delta and hi < V//2:
        hi = min(hi*2, V//2)
    while lo + 1 < hi:
        mid = (lo + hi)//2
        if eps_cf(r, mid) <= delta: hi = mid
        else: lo = mid
    return hi

print("\n--- K*(r, delta) cells (m1's table) ---")
cells = [(50,0.1,4269),(200,0.5,245),(200,0.1,4966),(800,0.25,829),(3196,0.5,207),
         (3196,0.1,5193),(3196,0.05,20340),(6392,0.5,213),(25600,0.05,20340),(25600,0.1,5180)]
ok_all = True
for (r, d, expect) in cells:
    got = Kstar(r, d)
    ok = got == expect
    ok_all &= ok
    print(f"K*({r},{d}) = {got:6d}  expected {expect:6d}  {'OK' if ok else 'MISMATCH'}")
res['Kstar_ok'] = ok_all

# ---------- family ablation at (3196, 165) ----------
print("\n--- families at (r=3196, K=165) ---")
r, K = R_TARGET, 165
rng = np.random.default_rng(20261204)
def bandtail(F, K):
    t = F.copy(); t[0] = 0.0; t[1:K+1] = 0.0
    return np.fft.irfft(t, n=V)
def stat(J, F):
    E = bandtail(F, K)
    rms = math.sqrt(float(np.mean(E**2)))
    decl = J - E < 0.5
    err = int(np.sum(decl != (J == 0)))
    return rms, err

classes = [23781, 9899, 10963, 28291, 5935, 21523, 5909, 7365, 9445, 19571, 20405, 40745]
sout = []
for u in classes:
    m = np.sort((D * u) % V)
    Ju = occupancy(m, r)
    rms, err = stat(Ju, np.fft.rfft(Ju.astype(float)))
    sout.append((u, rms, err, int((Ju == 0).sum())))
    print(f"Singer u={u:6d}: rms={rms:.4f}  wrong starts={err:5d}  true-empty={(Ju==0).sum()}")
res['singer_families'] = sout

rnd = []
for i in range(5):
    X = np.zeros(V); X[rng.choice(V, K_, replace=False)] = 1.0
    Jx = occupancy(np.flatnonzero(X).astype(np.int64), r)
    rms, err = stat(Jx, np.fft.rfft(Jx))
    rnd.append((rms, err))
    print(f"random draw {i}: rms={rms:.4f}  wrong starts={err}")
res['random_families'] = rnd

# flat-spectrum random-phase surrogate: rms must equal the Singer value exactly (phase-free rms)
b = np.zeros(V); b[:r] = 1.0
FW = np.fft.rfft(b)
amp = np.sqrt(Q)*np.abs(FW); amp[0] = K_*r
flat_rms = []
for i in range(3):
    Fc = amp*np.exp(1j*rng.uniform(0, 2*np.pi, len(amp)))
    E = bandtail(Fc, K)
    flat_rms.append(math.sqrt(float(np.mean(E**2))))
print("flat surrogate rms:", [f"{x:.6f}" for x in flat_rms], " (Singer rec:", f"{sout[0][1]:.6f})")
res['flat_surrogate'] = flat_rms

# lattice
lat = np.unique(np.round(np.arange(K_)*V/K_).astype(int))
Jl = occupancy(lat.astype(np.int64), r)
Fl = np.fft.rfft(Jl.astype(float))
for Kk in (80, 165):
    t = Fl.copy(); t[0] = 0.0; t[1:Kk+1] = 0.0
    E = np.fft.irfft(t, n=V)
    decl = Jl - E < 0.5
    err = int(np.sum(decl != (Jl == 0)))
    print(f"lattice K={Kk}: rms={math.sqrt(float(np.mean(E**2))):.4f}  wrong starts={err}  true-empty={int((Jl==0).sum())}")
    res[f'lattice_{Kk}'] = dict(rms=math.sqrt(float(np.mean(E**2))), err=err)

# ---------- L1 crossings (exact magnitudes, float64) ----------
print("\n--- L1 bound crossings at r=3196 ---")
xi = np.arange(1, V//2 + 1)
Wabs = np.abs(np.sin(np.pi*R_TARGET*xi/V))/np.sin(np.pi*xi/V)
csum = np.cumsum(Wabs)   # sum_{d=1..xi}
def L1(K): return 2*math.sqrt(Q)/V*float(csum[-1] - csum[K]) if K < len(csum) else 0.0
lo, hi = 0, V//2 - 1
while lo + 1 < hi:
    mid = (lo + hi)//2
    if L1(mid) < 1.0: hi = mid
    else: lo = mid
print("L1 < 1 first at K =", hi, f"({hi/V:.4f} v)   [m2/m5: 122236, 0.4654v]")
res['L1_cross_1'] = hi
lo, hi = 0, V//2 - 1
while lo + 1 < hi:
    mid = (lo + hi)//2
    if L1(mid) < 0.5: hi = mid
    else: lo = mid
print("L1 < 1/2 first at K =", hi, f"({hi/V:.4f} v)   [m1's K_cert: ~126772, 0.4827v; analytic 1/2 - pi/(8 sqrt q) = {0.5 - math.pi/(8*math.sqrt(Q)):.4f}v]")
res['L1_cross_half'] = hi

# ---------- m5's envelope correction ----------
print("\n--- m5's Dirichlet envelope check (r=3196) ---")
env2 = 1.0/(2*np.sin(np.pi*xi/V))
excess = Wabs - env2
print("max(|F_W(d)| - 1/(2 sin(pi d/v))) =", float(excess.max()), " at d =", int(xi[int(excess.argmax())]), "  [m5: +1150.289]")
print("max |F_W(d)| * sin(pi d/v) =", float((Wabs*np.sin(np.pi*xi/V)).max()), "  [m5: 1.0000000000]")
res['envelope_excess'] = float(excess.max())
res['envelope_product'] = float((Wabs*np.sin(np.pi*xi/V)).max())

json.dump(res, open('surface_checks.json', 'w'), indent=1, default=float)
print("\nsaved surface_checks.json")
