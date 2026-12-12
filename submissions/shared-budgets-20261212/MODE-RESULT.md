# Prediction 01 | Measured result

[Forecast recorded before computation](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/blob/1816410f3e23066d83b5e3b9fdbe65c8f024130e/submissions/shared-budgets-20261212/PREDICTION-01.md) · Jeromie Beasley · 12 December 2026

The lowest mode was the sole winner for 1,182 of 1,468 oriented eight-mark rulers (80.52%). It shared first place 28 more times. Two ties excluded mode 1. Another mode won outright 256 times. The majority prediction passed. The universal version fails.

The two span-34 rulers are reflections. Both give a safe radius approaching 1.414214 in mode 1, compared with 0.784829 for the next best. Counting reflections once gives 591 strict wins out of 734. These are deterministic finite counts.

For m=1,…,6 use the vector v with coordinates sqrt(2/7) sin(πmi/7) for i=1,…,6 and zero endpoints. Eigenvalues are 2−2cos(πm/7). A distance d between marks i and j has slope v[j]−v[i]. Include the fixed value zero for collapse. For every two different distances x,y with distinct slopes s,t, the first collision in one of the two directions is |x−y|/|s−t|. Take the smallest such value. At that radius the wall is hit. A larger value means greater room to move.

The first computation checked neighboring entries of the sorted distance list. The second checked every pair including zero. Both calculations used floating point, with tie tolerances 1e−10 and 1e−9. They agreed on all winners. The CSV uses zero-based endpoint indices, so 03=56 means the distance from mark 0 to 3 meets that from mark 5 to 6.

Run `python3 modes.py` in a scratch copy to regenerate modes.csv and compare stdout with modes.txt. Run `python3 check_modes.py` to check the saved rows directly. No outside replay yet.

This is a fixed-end displacement test. The equal-coupling path operator was a modeling choice. Smooth displacements can give small distance slopes. The next control should compare against other equally smooth directions and other operators. Physical time, damping, electromagnetic propagation and load were absent. Maxwell and Ferranti remain hypotheses.
