# SCRIPT: partition_capacity.py
"""Which run partitions of h gaps can still supply L labels (Law 2)?"""
import sys
def parts(n, mx=None):
    mx = n if mx is None else mx
    if n == 0: yield (); return
    for v in range(min(n, mx), 0, -1):
        for rest in parts(n-v, v): yield (v,)+rest
cap = lambda p: sum(x*(x+1)//2 for x in p)
Lam = {1:1,2:3,3:6,4:9,5:13,6:18,7:21,8:28,9:37,10:45,11:47}
if __name__ == "__main__":
    for h in sorted(Lam):
        L = Lam[h]+1
        ok = [p for p in parts(h) if cap(p) >= L]
        print(f"h={h:2d}  Lam={Lam[h]:2d}  L=Lam+1={L:2d}  partitions reaching L: "
              f"{[(p,cap(p)) for p in ok]}")
