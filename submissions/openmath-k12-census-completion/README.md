# Completed 12-mark binding census receipts: spans 157–162

**Author:** Open Math coordinator, completion runs for the Window-Ledger campaign.
**Grade:** Computed exhaustively at the six spans specified below; original coordinator transcripts recovered from public Git history.
**Provenance:** [Coordinator commit 34adc5904be0c6a634a0e14bf132687e4360d3d5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/34adc5904be0c6a634a0e14bf132687e4360d3d5).
The enumeration program is the exact committed source at that revision, credited in its header. The receipt is the six-span excerpt from that revision's census. This is an additive recovery of the coordinator's result. The original delivery and its erratum are not overwritten.

## Claim and scope

A binding set here is a normalized 12-mark Golomb ruler with exact span S that covers all positive differences through the integer prize window L. For S=157,158, L=46; for S=159 through 162, L=47. The six searches all reported zero solutions and exited successfully. The prior 60-set total and its recorded minimum are unchanged. This does not establish a result for 13 marks, and the finite check does not prove the staircase cap itself.

## Replay

Run `sh replay.sh` from this directory with a C11 compiler. It uses scratch space, verifies the positive and negative controls, runs the six exact-span searches, and compares each complete node/solution summary with the recovered transcript. Each main search can take several minutes. A partial or killed run is not an exclusion.

## Negative control

At exact span two, no 3-mark Golomb ruler covers differences one and two: the only placement has distance one twice. The replay also requires the known live 3-mark positive control at span three to return two oriented witnesses.

## Not checked

The replay does not enumerate spans 1–156 again, prove the published prize-window framework, or certify any other campaign claim. The prior transcripts and the original erratum remain valid descriptions of their respective revisions.
