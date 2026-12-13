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

## Later historical record from 13 December 2026

The [Open Math transcript](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/65#issuecomment-7673443284) at 17ce0f7d776bbad714e640a042161a5011030546 reports a thread-creation failure (exit 134), then exit 0 in both modes. This later run includes sidon7 for span ≤ 18 only. Its 20 sorted summary lines are preserved as `all.out`, SHA-256 73417baf62eed842dcc592fedbdec7deb0f5035ca77bd5e7105e5e793f4a2a57. The other 19 lines match the earlier receipt. This is historical builder evidence with six skipped constants and trusted imports.

## Detailed audit awaiting pinned execution

From this directory run `bash replay.sh audit /absolute/path/to/new-directory` with a fresh output path. The separate `repro/KernelBatchAudit.lean` driver reports each unsafe or partial name and reason and each theorem's sorted axiom list, including empty lists. It rejects axioms outside propext, Classical.choice and Quot.sound. The wrapper retains stderr in details.log, sorts detail lines into audit.out, checks the skip and theorem counts, and writes all.out only after matching the historical summary. The detailed output has not been generated or verified in this revision. No new Lean result is claimed.
