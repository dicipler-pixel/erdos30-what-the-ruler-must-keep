#!/usr/bin/env python3
# SCRIPT: check_parameters.py
"""Exact, non-enumerative arithmetic for the k=13 two-window audit."""

def is_window(N, L):
    return 4 * (2*L + 1)**4 <= 81*N**3 < 4 * (2*L + 3)**4

def window(N):
    L = 0
    while not is_window(N, L):
        L += 1
        assert L < N
    return L

print("window table (span S, N=S+1, L, S>3L):")
for S in range(200, 224):
    L = window(S + 1)
    print(S, S + 1, L, S > 3*L)
    if S <= 204:
        assert L == 56
    if S >= 205:
        assert L >= 57
    assert S > 3*L

print("constants:")
print("4*113^4=", 4*113**4)
print("81*201^3=", 81*201**3)
print("81*205^3=", 81*205**3)
print("4*115^4=", 4*115**4)
print("81*206^3=", 81*206**3)

# Positive a,b are forced by 0,S in A. F is the size of the exhibited far family.
F = lambda a,b: a*b + 2*(13-a-b)
assert all(F(a,b) == (a-2)*(b-2)+22
           for a in range(1,14) for b in range(1,14) if a+b <= 13)
print("L>=57 residual cases with F<=21 (all have a=1 or b=1):")
res57 = [(a,b,F(a,b)) for a in range(1,14) for b in range(1,14)
         if a+b <= 13 and F(a,b) <= 21]
print(res57)
assert all(a == 1 or b == 1 for a,b,_ in res57)
assert all(F(a,b) >= 22 for a in range(2,13) for b in range(2,13) if a+b <= 13)

print("L=56 cases surviving F<=22, classified before the constructive step:")
surv56 = [(a,b,F(a,b)) for a in range(1,14) for b in range(1,14)
          if a+b <= 13 and F(a,b) <= 22]
print(surv56)
for a,b,_ in surv56:
    assert a == 1 or b == 1 or a == 2 or b == 2
assert F(1,1) == 23
assert all(F(a,b) >= 23 for a in range(3,13) for b in range(3,13) if a+b <= 13)
print("far(1,1)=23 and far(a,b)>=23 when a,b>=3; remaining one-window cases need Sidon NoCover12")
print("all arithmetic assertions passed")
