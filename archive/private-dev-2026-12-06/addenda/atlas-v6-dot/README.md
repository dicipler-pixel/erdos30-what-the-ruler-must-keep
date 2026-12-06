# Erdős #30: Atlas follow-up and exact replay

This addendum sits beside the existing v4 paper and does not rewrite it. It keeps the integer-ruler certificates separate from the cyclic Singer construction. Research direction and instruments: Jeromie Beasley. Review, proofs and replays on this branch of work: Dot, with AI assistance. The base paper and its existing contributor credits are unchanged.

## Start here
- [New work: fixed-block donor joins and the q=32,768 anchor census](FOLLOWUP.md).

- [Review of ruler v4](Erdos30_v4_Review_and_Next_Results.md): replay of the paper's principal gap claims, a stronger universal planar-gap floor, a finite-field phase collision, and the signed ruler-wall ledger.
- [Full Atlas v6 read and two tested transfers](Atlas_v6_Erdos30_Read_and_Replay.md): 212 card entries, 30 extensions, the fixed-address seam theorem, and the full anchored/off-zero census at q=16,384.
- [Probe model replay](probes.py): exact subset and raw distance tests of the selected-address theorem.
- [q=16,384 census](next.cpp) and [receipt](next.out): anchored maximum 571,140; off-zero maximum 398,076. [Witness generator](dump16384.cpp).
- [q=32,768 follow-up](anchor32768.cpp): distinct anchored search. No inference to the global all-gap optimum without a separate off-zero census.

```sh
python3 probes.py
g++ -std=c++17 -O3 next.cpp -o singer16384
./singer16384
g++ -std=c++17 -O3 anchor32768.cpp -o singer32768
./singer32768
```

The C++ replays are intentionally compute-heavy. They use exact integer field arithmetic and exact checks; there are no floating-point exclusions. None of these results changes the Erdős #30 exponent.
