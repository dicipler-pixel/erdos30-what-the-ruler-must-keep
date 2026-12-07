# SCRIPT: verify_m1rev2
"""Referee verification of m1 rev2 (d8): prolate certificate, enclosure, firing table."""
import json
import numpy as np
from mpmath import mp, mpf, cos as mcos, sin as msin, sqrt as msqrt

V, Q, K513, R = 262657, 512, 513, 3196
D = np.load('D.npy')
def marks_of(u): return np.sort((D * u) % V)
def occupancy(marks, r=R):
    k = len(marks); a = np.arange(V); t2 = a + r
    hi = np.where(t2 >= V, k + np.searchsorted(marks, t2 - V, side='left'),
                  np.searchsorted(marks, t2, side='left'))
    return (hi - np.searchsorted(marks, a, side='left')).astype(np.int64)

def prolate_h(K):
    """top prolate eigenvector on W=[0,r), real orthonormal basis (their 2.2); h=f^2."""
    K0 = K // 2
    n = 2*K0 + 1
    Wt = np.arange(R)
    Phi = np.empty((R, n))
    Phi[:, 0] = 1.0
    xi = np.arange(1, K0+1)
    ang = 2*np.pi*np.outer(Wt, xi)/V
    Phi[:, 1::2] = np.sqrt(2)*np.cos(ang)
    Phi[:, 2::2] = np.sqrt(2)*np.sin(ang)
    A = (Phi.T @ Phi)/V
    w, U = np.linalg.eigh(A)
    u = U[:, -1]
    f = Phi @ u                          # f on all t? no: Phi is only W rows.
    return u, K0

def f_all(u_vec, K0):
    t = np.arange(V)
    n = 2*K0 + 1
    xi = np.arange(1, K0+1)
    ang = 2*np.pi*np.outer(t, xi)/V
    F = np.empty((V, n))
    F[:, 0] = u_vec[0]
    F[:, 1::2] = np.sqrt(2)*np.cos(ang)*u_vec[1::2]
    F[:, 2::2] = np.sqrt(2)*np.sin(ang)*u_vec[2::2]
    return F.sum(axis=1)

res = {}
A9899 = marks_of(9899)
J9899 = occupancy(A9899)
empty = J9899 == 0
indA = np.zeros(V); indA[A9899] = 1.0
FA9899 = np.fft.fft(indA)

for K in (161, 162, 164, 240):
    u_vec, K0 = prolate_h(K)
    f = f_all(u_vec, K0)
    h = f*f
    # band check
    Hh = np.fft.fft(f)
    pw = np.abs(Hh)**2
    xi = np.arange(V); d = np.minimum(xi, V - xi)
    bandleak = pw[d > K].max()
    mu = h[:R].min()
    M = np.fft.ifft(FA9899 * np.conj(np.fft.fft(h))).real
    Mdir = float(h[(A9899 - 260847) % V].sum())
    lam = mu / M
    fired = int(np.sum((lam > 1.0) & empty)); false = int(np.sum((lam > 1.0) & ~empty))
    print(f"K={K}: bandleak={bandleak:.2e}  min_h={mu:.9f}  M(a*) fft={M[260847]:.9f} direct={Mdir:.9f}  "
          f"lam={mu/Mdir:.9f}  fired={fired}/416  FALSE={false}  maxlam_nonempty={lam[~empty].max():.4f}", flush=True)
    res[f'K{K}'] = dict(minh=float(mu), M=float(Mdir), lam=float(mu/Mdir), fired=fired,
                        false=false, bandleak=float(bandleak))
    if K == 164:
        # mpmath-40 recomputation of lambda at the flagship
        mp.dps = 40
        c = [mpf(0)]*len(u_vec)
        c[0] = mpf(u_vec[0])
        for j in range(1, K0+1):
            c[2*j-1] = mpf(u_vec[2*j-1]); c[2*j] = mpf(u_vec[2*j])
        def fmp(t):
            s = c[0]
            for j in range(1, K0+1):
                w = 2*mp.pi*j/V
                s += mpf(np.sqrt(2))*(c[2*j-1]*mcos(w*t) + c[2*j]*msin(w*t))
            return s
        hwin = [fmp(t)**2 for t in range(R)]
        mu40 = min(hwin)
        M40 = sum(hmp for hmp in (fmp(int(x)-260847 if x >= 260847 else int(x)+V-260847)**2 for x in A9899))
        # careful: (x - a) mod V
        M40 = sum(fmp((int(x)-260847) % V)**2 for x in A9899)
        lam40 = mu40/M40
        print(f"mpmath-40: min_h={mp.nstr(mu40,18)}  M={mp.nstr(M40,18)}  lam={mp.nstr(lam40,22)}", flush=True)
        res['enclosure'] = dict(minh=float(mu40), M=float(M40), lam=float(lam40))

# u=23781 at K=52
A23781 = marks_of(23781)
J23781 = occupancy(A23781)
empty2 = J23781 == 0
indB = np.zeros(V); indB[A23781] = 1.0
FAB = np.fft.fft(indB)
u_vec, K0 = prolate_h(52)
h = f_all(u_vec, K0)**2
mu = h[:R].min()
M = np.fft.ifft(FAB * np.conj(np.fft.fft(h))).real
lam = mu / M
fired = int(np.sum((lam > 1.0) & empty2)); false = int(np.sum((lam > 1.0) & ~empty2))
print(f"u=23781 K=52: fired={fired}/8992  FALSE={false}  maxlam_nonempty={lam[~empty2].max():.4f}", flush=True)
res['u23781_K52'] = dict(fired=fired, false=false)

json.dump(res, open('m1rev2_checks.json','w'), indent=1)
print("saved")
