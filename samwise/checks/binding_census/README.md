# Binding census (Samwise's own code, for PR #5)

`census.c` lists every k-mark Sidon set 0 = a0 < … < a_{k-1} = s that is binding at the prize window u = round((3/√8)(s+1)^{3/4}), meaning every d in [1, u−1] is a difference. Mirror images are counted separately. `rho.py` rechecks each set (Sidon and binding) and scores ρ = W/W_req exactly, with θ0 = 1/9. Both are written from the Notation section of the PR #5 paper, not from anyone's code.

```sh
gcc -O2 -o census census.c -lm
./census 11 11 153 > k11.txt      # one line per set: s u a0 … a_{k-1}
python3 rho.py k8.txt k9.txt k10.txt k11.txt
```

| k | Spans searched | Sets | Minimum ρ | Run time on this box |
|---|---|---:|---|---|
| 8 | 8–97 | 54 | 168705/69632 | under 1 s |
| 9 | 9–123 | 64 | 227529/109744 | 6 s |
| 10 | 10–159 | 68 | 1179/484 | 21 s |
| 11 | 11–153 | 76 | 1374939/581728 | about 10 CPU min |
| 12 | 12–162 | 60 | 4743/2048 = 2.3159 (span 92); 0 below the margin | three chunks, done 09:08 CST |

`k8.txt` and `k9.txt` came from the first version of `census.c`, which had a weaker counting bound. `k10.txt` came from that version too, and the current version reproduces it byte for byte. `k11.txt` comes from the current version.
