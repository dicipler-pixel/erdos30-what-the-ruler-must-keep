# SCRIPT: ceiling.py
"""R2: the row-sum inequality can certify at most 1.5q + sqrt(q)/3 + O(1)."""
import math
C2 = lambda n: n*(n-1)//2
C3 = lambda n: n*(n-1)*(n-2)//6
def B(q, cap, Mmax=None):
    v = q*q+q+1; k = q+1; s = 0; best = 0; arg = 0
    for M in range(1, min(k-1, Mmax or int(6*math.sqrt(q))+20)+1):
        s += cap(M); b = k-M
        f = (v - s + C2(b) + b - 1)//b
        if f > best: best, arg = f, M
    return best, arg
if __name__ == "__main__":
    print("R2: certified G with the smallest admissible caps A_j=C(j,2)+1 vs 1.5q+sqrt(q)/3")
    for q in [10**2, 10**3, 10**4, 10**6, 10**8]:
        a, M = B(q, lambda M: C2(M)+1)
        print(f"  q={q:<10} certified={a:<12} 1.5q+sqrt(q)/3={1.5*q+math.sqrt(q)/3:<16.1f} (M={M})")
    print("R2: at the published orders, caps in force vs exact minima")
    Lam = {1:1,2:2,3:4,4:7,5:10,6:14,7:19,8:22,9:29,10:38,11:46}
    exact = {32:76, 64:185, 81:245, 128:464}
    for q in [32, 64, 81, 128]:
        a, M = B(q, lambda M: Lam.get(M, C2(M+1)))
        print(f"  q={q:<5} certified={a:<5} 1.5q={1.5*q:<7.1f} c*q={1.6008284*q:<7.1f} exact={exact[q]}")
