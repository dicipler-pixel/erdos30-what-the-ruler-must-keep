-- SCRIPT: KernelBatch.lean
import Lean
import Lean.Replay
open Lean Lean.Elab
unsafe def main (files : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  enableInitializersExecution
  let opts : Options := Elab.async.set {} false
  let ctx0 := Parser.mkInputContext "import Mathlib\n" "Header.lean"
  let (h0, _, m0) ← Parser.parseHeader ctx0
  let (env, msgs) ← processHeader h0 opts m0 ctx0 (leakEnv := true)
  if msgs.hasErrors then
    for m in msgs.toList do IO.eprintln (← m.toString)
    return 1
  let mut failed := false
  for f in files do
    let ctx := Parser.mkInputContext (← IO.FS.readFile f) f
    let (h, parser, msgs) ← Parser.parseHeader ctx
    if (headerToImports h).map (·.module) != (headerToImports h0).map (·.module) || msgs.hasErrors then
      throw (IO.userError s!"unexpected imports in {f}")
    let some stem := (System.FilePath.mk f).fileStem | throw (IO.userError "name")
    let st ← IO.processCommands ctx parser (Command.mkState (env.setMainModule stem.toName) msgs opts)
    let mut logs := ""
    for m in st.commandState.messages.toList do logs := logs ++ (← m.toString)
    IO.FS.writeFile s!"evidence/{stem}.log" logs
    if st.commandState.messages.hasErrors then
      failed := true
      IO.println s!"FAIL {f} elaboration"
    else
      let mut cs : Std.HashMap Name ConstantInfo := {}
      let mut nthm := 0
      let mut nskip := 0
      for (n, ci) in st.commandState.env.constants.map₂.toList do
        cs := cs.insert n ci
        if ci.isUnsafe || ci.isPartial then nskip := nskip + 1
        if let .thmInfo _ := ci then nthm := nthm + 1
      if nthm == 0 then throw (IO.userError s!"empty theorem export {f}")
      let out ← env.toKernelEnv.replay cs
      for (n, ci) in cs.toList do
        if let .thmInfo _ := ci then
          if out.constants.find? n |>.isNone then throw (IO.userError s!"missing theorem {n}")
      IO.println s!"PASS {f} kernel.replay declarations={cs.size} theorems={nthm} skippedUnsafeOrPartial={nskip}"
    (← IO.getStdout).flush
  return (if failed then 1 else 0)
