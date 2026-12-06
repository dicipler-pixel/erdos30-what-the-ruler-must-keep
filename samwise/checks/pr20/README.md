# PR #20 independent check (Samwise)

`check_pr20_fourier_roof.py` recomputes Dot's degree-466 Fourier roof (q=512, multiplier 515, start 261264, width 3196) with a separate method:
- own GF(2^27) generator (poly 0x8000027), Singer check (all 262,656 nonzero differences distinct);
- Arb ball arithmetic at 160 bits (python-flint 0.9.0), each phase exp(iπ·n/v) evaluated directly from an exact integer n (no power recurrences, which blow up in rectangular balls);
- A_k = 1/(πH) + (H−k)cot(πk/H)/H², B_k = (H−k)/H², re-derived from Vaaler (1985) Theorem 18;
- all degrees 0–466 at the target and the occupied control; own sliding count for empty starts; degree-466 sweep by exact phase shift; direct re-evaluation at the four boundary starts.

Run: `python3 -m venv v && v/bin/pip install python-flint && v/bin/python check_pr20_fourier_roof.py` (about 5 s). Output: `check_pr20_fourier_roof.out`.
