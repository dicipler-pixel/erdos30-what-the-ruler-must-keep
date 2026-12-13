# Kernel replay scope • 13 December 2026

The 19 PASS lines in `receipt_kernel19.out` were extracted and sorted from the prior
Codex review of `a475a32a5ba47c471246e5086804a956ad292c7c`. The files in
`historical-sources.txt` identify that **previous** snapshot under the driver's local
`65/` prefix. The previous attempt stopped on F2 due to resource limits. Its later
isolated kernel replay passed. The sidon7 run exhausted resources and remains unconfirmed.
No new Lean execution is claimed for this repair. The SidonSlack change is commentary
only, and its theorem source from the namespace declaration onward is unchanged.

The review used Lean 4.35.0 and the reviewer-selected Mathlib revision in `mathlib.rev`.
`repro/KernelBatch.lean` processes each module against the Mathlib import environment.
It sends new declarations to Lean's in-memory kernel replay and checks that each theorem
name survives. It trusts imports. It skips one partial or unsafe constant in each of
ElevenMark, F2 and FourMark. This gives neither an independent kernel implementation nor
a complete audit of every declaration's axioms. Only the I7 printed axiom report is
compared here. The old empty SidonSlack output represented silent elaboration. Its
replacement records the actual historical kernel result for its two theorems.

For a fresh run install Elan, the pinned Lean toolchain, git, Bash, Python 3 and GNU
coreutils. From this folder use `bash replay.sh kernel19` for the 19 historical modules.
Use `bash replay.sh all` only on a suitably provisioned host. The latter adds the
resource-intensive sidon7 attempt, which previously exceeded memory. Capture stdout
and stderr externally with the command exit status for the new head. Each mode fetches
the exact Mathlib commit and its dependencies in scratch. Any failed command or
receipt mismatch stops the run. No such fresh run has been made for this revision.
