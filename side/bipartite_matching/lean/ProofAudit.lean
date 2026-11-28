import Lean
import Lean.Replay
import Lean.Util.CollectAxioms

/-!
# Independent audit of generated proof modules

The candidate is never imported by this program. Its module data is read as data,
and its declarations are replayed through the kernel in the trusted Basic
environment. Candidate environment extensions and initialization code are not
installed. A second process runs this audit after candidate compilation.

Usage:
  lean --run ProofAudit.lean parse BODY
  lean --run ProofAudit.lean audit CANDIDATE_OLEAN FROZEN_DECLARATION

The frozen declaration starts with `theorem candidate` and has no proof body.
The temporary axiom used to elaborate its type exists only in a discarded
environment; it is never available to the candidate or replayed environment.
-/

open Lean

namespace ProofAudit

def fail (message : String) : IO α :=
  throw <| IO.userError message

def basicEnvironment : IO Environment :=
  importModules #[{ module := `MatchingProofs.Basic }] {} 0

def parseSyntax (env : Environment) (category : Name) (source : String)
    (fileName : String) : IO Syntax :=
  match Parser.runParserCategory env category source fileName with
  | .ok stx => pure stx
  | .error message => fail message

def expectedType (env : Environment) (declaration : String) : IO ConstantInfo := do
  let declarationPrefix := "theorem candidate"
  unless declaration.startsWith (declarationPrefix ++ " ") do
    fail "Frozen declaration must start with 'theorem candidate '."
  let source := "axiom proofAuditExpected" ++ declaration.drop declarationPrefix.length
  let stx ← parseSyntax env `command source "<frozen-declaration>"
  let context : Elab.Command.Context := {
    fileName := "<frozen-declaration>"
    fileMap := source.toFileMap
    tacticCache? := none
    snap? := none
    cancelTk? := none
  }
  let state := Elab.Command.mkState env
  let result ← EIO.toIO' <| ((Elab.Command.elabCommand stx) context).run state
  let (_, state) ← match result with
    | .ok result => pure result
    | .error ex => fail (← ex.toMessageData.toString)
  if state.messages.hasErrors then
    let mut messages := ""
    for message in state.messages.toList do
      messages := messages ++ (← message.toString) ++ "\n"
    fail messages
  match state.env.find? `proofAuditExpected with
  | some info => pure info
  | none => fail "Frozen declaration did not produce an expected type."

def parseBody (path : System.FilePath) : IO Unit := do
  let env ← basicEnvironment
  let source ← IO.FS.readFile path
  discard <| parseSyntax env `term source path.toString
  IO.println "PROOF_PARSE_OK"

def audit (oleanPath declarationPath : System.FilePath) : IO Unit := do
  let base ← basicEnvironment
  let declaration ← IO.FS.readFile declarationPath
  let expected ← expectedType base declaration
  -- Keep the compacted region alive while any expressions refer to module data.
  let (moduleData, _region) ← readModuleData oleanPath
  unless moduleData.imports.any (fun imp => imp.module == `MatchingProofs.Basic) do
    fail "Candidate must import MatchingProofs.Basic."
  for imp in moduleData.imports do
    unless (imp.module == `Init || imp.module == `MatchingProofs.Basic) && !imp.runtimeOnly do
      fail s!"Unexpected candidate import: {imp.module}"
  unless moduleData.constNames == moduleData.constants.map (·.name) do
    fail "Inconsistent module constant names."
  let mut additions : Std.HashMap Name ConstantInfo := {}
  for info in moduleData.constants do
    if base.find? info.name |>.isSome then
      fail s!"Candidate attempts to replace a trusted declaration: {info.name}"
    if additions.contains info.name then
      fail s!"Duplicate candidate declaration: {info.name}"
    if info.isUnsafe || info.isPartial then
      fail s!"Unsafe or partial declaration: {info.name}"
    match info with
    | .axiomInfo _ => fail s!"Candidate introduces an axiom: {info.name}"
    | .quotInfo _ => fail "Candidate introduces quotient primitives."
    | _ => pure ()
    additions := additions.insert info.name info
  let some (.thmInfo candidate) := additions[`candidate]?
    | fail "Missing theorem named candidate."
  unless candidate.levelParams.length == expected.levelParams.length do
    fail "Candidate universe parameters do not match the frozen declaration."
  let normalizedType := candidate.type.instantiateLevelParams candidate.levelParams
    (expected.levelParams.map Level.param)
  unless normalizedType == expected.type do
    fail "Candidate type does not match the frozen declaration."
  -- Replay uses Environment.addDecl with empty options: kernel checking is on.
  -- It only sees the original trusted environment plus validated additions.
  let checked ← base.replay additions
  let some (.thmInfo checkedCandidate) := checked.find? `candidate
    | fail "Kernel replay did not produce the candidate theorem."
  unless checkedCandidate.type == candidate.type do
    fail "Candidate type changed during replay."
  let (_, axiomState) := ((CollectAxioms.collect `candidate).run checked).run {}
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  for axiomName in axiomState.axioms do
    unless allowed.contains axiomName do
      fail s!"Disallowed axiom dependency: {axiomName}"
  let report := Json.mkObj [
    ("status", toJson "accepted"),
    ("candidate", toJson "candidate"),
    ("type_matches", toJson true),
    ("kernel_replayed", toJson true),
    ("declarations_replayed", toJson additions.size),
    ("axioms", toJson (axiomState.axioms.map Name.toString))
  ]
  IO.println ("PROOF_AUDIT_OK " ++ report.compress)

end ProofAudit

def main (args : List String) : IO UInt32 := do
  try
    match args with
    | ["parse", path] => ProofAudit.parseBody path
    | ["audit", oleanPath, declarationPath] => ProofAudit.audit oleanPath declarationPath
    | _ => ProofAudit.fail "Usage: ProofAudit.lean parse BODY | audit OLEAN FROZEN_DECLARATION"
    return 0
  catch error =>
    IO.eprintln ("PROOF_AUDIT_REJECTED " ++ error.toString)
    return 1
