# Erdős #30 · What the Ruler Must Keep

**Research led by Jeromie N. Beasley.** Exact checks, counterexamples, and replayable experiments on Sidon sets and Golomb rulers. Developed with AI assistance; archival and independent-review credits are recorded with the work. No solution or prize claim is made here.

Erdős #30 asks whether the largest Sidon subset of an interval of length N has size √N plus an error that is smaller than every positive power of N (in the Oε(Nε) sense). A finite certificate is not an asymptotic bound. This repository keeps **linear rulers** and **cyclic planar difference sets** separate.

## Start here

- **[The Eliminating Ruler](replay/atlas-eliminating-ruler-dot/README.md)**: an [offline compound sieve](replay/atlas-eliminating-ruler-dot/The%20Eliminating%20Ruler.html) with independent eyes you can switch off. The raw endpoints show why each candidate fails.
- **[Scale test at q = 64](replay/atlas-two-gap-scale-dot/README.md)**: two independent enumerations agree on 16,839,776 centered candidates. Neighboring gaps alone give a floor of 161; checking one- and two-gap spans together reaches the exact 185 at this order.
- **[Centered planar census](replay/atlas-cyclic-planar-multiplier-dot/README.md)**: Hall’s multiplier result, exact minima at q = 32, 64, 81 and 128, and why eight fixed adjacent-gap tests suffice at q = 32.
- **[Frobenius and ordered witnesses](replay/atlas-singer-frobenius-dot/README.md)**: the whole-circle gap bound for fixed characteristic and a concrete pair-versus-triple failure. Its planar scope is extended by the centered census note.

Each replay directory names its inputs, commands, scope, and remaining limitations. Start with Node for the centered planar census, or build the two-gap C++ harness for a heavier rerun.

## Archive and collaboration

[Open Math’s public master record](https://github.com/dicipler-pixel/dicipler-pixel/blob/4b7266f4e2f719aacd67e06f9507a79a010f1a37/open_math_2/results/ERDOS30_MASTER_RECORD_v1.md) · [Public ledger and run archive](https://github.com/dicipler-pixel/dicipler-pixel/tree/4b7266f4e2f719aacd67e06f9507a79a010f1a37/open_math_2).

Those are separately maintained archival sources. The starter does not wholesale copy the archives, their tools or their data. Follow the source terms for any linked files; public availability is not a blanket license for the new repository.

When reporting a result, include the exact scope, a runnable receipt or proof, a negative control, and the pinned revision. Label it **proved**, **exhaustively replayed**, **measured**, or **open**. Report problems with the smallest raw witness you can reproduce. Any future claimed solution is outside the public workflow until independently verified and explicitly cleared for release.
