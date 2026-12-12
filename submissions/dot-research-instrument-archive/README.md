# Erdős #30 research instruments — December 8 archive
Credit: Jeromie Beasley. Archive assembly and replay: Dot.

These four HTML files are the delivered originals, unchanged. This archive is a preservation packet, not a new mathematical result or an endorsement of every sentence in the tools. The checksum file covers the four originals, this note, and the replay. Half-Tick Exit also survives byte-for-byte in the older [Samwise copy](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/blob/0cad46f/checks/facelab34/facelab34.html); it is included here so the four-tool packet is complete. No older copy was replaced.

| Tool | What was checked | Scope and flags |
|---|---|---|
| [Face Lab: Ordered Light](originals/Face_Lab_Ordered_Light_v1%282%29.html) | The code has 24 addressed records, which reduce to 19 distinct wall equations and 17 unoriented normal directions; the embedded reference mesh has 34 faces and 58 vertices. A literal distinct-distance check agrees with the horizon and two-mark extension lists on 78 selected horizons (136 legal extensions in all). | Do not confuse repeated supplier records with extra walls. FFT arithmetic is floating-point; in these tests the integer ledger and a literal recomputation check its output. The optical readout is an analogy, not a physical result. |
| [Hotel Erdős: Four-Cell Matrix](originals/Hotel_Erdos_Four_Cell_Matrix.html) | Exhaustively replayed the address check at all 512 selectable cutoffs of the built-in order-512 dial. At L=62 the positive fixture satisfies 62/62 paired labels; the shifted fixture satisfies 0/62, with the first failure at 1. The positive run examined at distance 40 gains an extra mark after doubling. | The shift is applied only to the 2L view, with the origin and L view fixed. This rejects a mismatched pair of readouts, not arbitrary translated dials or any unrestricted Sidon ruler. A global run-embedding exclusion remains open. |
| [Face Lab: The Half-Tick Exit](originals/Face_Lab_34_The_Half_Tick_Exit.html) | The native census reproduced all eight-mark spans 34–40: 1,468 oriented rulers; both same-chamber fixed-span triple moves with all six intermediate whole-tick corners blocked occur at span 40. The featured box has 44 monotone half-tick paths. | This is a local move-box obstruction. The straight segment itself is clear; the half-tick route is not the only continuous route. The census covers exactly three internal one-tick mark moves at fixed span, not all edits. |
| [Singer Wheel: Projective Bundle](originals/Singer_Wheel_Projective_Bundle_Live_v1%282%29.html) | Built-in checks rebuilt the order-2, 16 and 512 fixtures and their directed-difference coverage. At window size 3,196, the order-512 multipliers 1229 and 515 have 0 and 416 empty starts respectively. | These are fixed fixtures, not a search over all dilates. At order 512 the implementation checks line tags at stride 317, not exhaustively at every address; it does check all directed-difference coverage. The decimal aperture output is numerical; this replay did not independently recertify its fixed-point interval. |

## Replay and negative controls

Run `node replay.js` from this folder and compare with `replay.out`; run `sha256sum -c SHA256SUMS` for archive integrity. The Ordered Light replay rejects a prefix with a repeated distance, the Hotel control preserves the counts while failing the paired addresses, and the Singer test keeps the nonempty control separate from the empty-window witness.

## Not checked

Full interactive rendering and accessibility were not checked. Neither the physics metaphors, broader theorem transfers, nor claims outside the enumerated domains were certified. The source files are untouched, including their wording.
