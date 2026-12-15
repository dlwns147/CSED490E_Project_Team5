# E-0241 · Does the repair feedback point at the fix? Offline actionability of FB vs FB+ (descriptive, CPU; D-050)

- Id: E-0241
- Gap: FB resolves the failing symbol for 93% of API-failure rows (E-0232 mechanism: named 1,994 / 2,098, resolved 1,957)
  but one FB repair fixes 33% vs stderr-only 30%; known weak spots: pybind overloads rendered as "(self, *args)" while the
  TypeError lists the supported overloads (MakeRowConstraint, 152 Qwen3-8B rows), non-existent names answered with a 600-char
  dir() dump instead of the nearest real names, argument-type errors without the passed type, contract failures without the
  printed last line. Whether a feedback text built only from information already in the error message / installed library
  (FB+) points at the call the eventual fix used more often than FB, before any generation, is unmeasured.
- Estimand: per model (Qwen3-1.7B, 4B where E-0236 rows exist; Qwen3-8B from E-0232 / E-0234) x task: among CHEAP visible
  failures whose problem x seed later has a CORRECT program (any stored arm: FB / PLAIN / REVISE / RESAMPLE repairs, THINK,
  AGENT chains), the share whose feedback text contains the fix target, for SD (stderr), SYM-C (symbol names), FB (current),
  FB+ (below).
- Fix target (fixed before reading rows): the library call(s) in the correct program that differ from the failing program's
  named symbol(s): the attribute / function name actually used at the corresponding line (difflib alignment of the two
  programs), and for an overload error the argument count / keyword names used. "Contains" = the target name appears in the
  feedback text, and for overloads an overload listed with the same number of positional arguments.
- FB+ (deterministic, no human text beyond field labels, no example code): FB plus (1) for a pybind TypeError, the full list
  of supported overloads from the error message / the callable's __doc__ signature lines; (2) for a non-existent name, the 5
  public names of the parent closest by difflib ratio, each with its signature, instead of the dir() dump; (3) for an argument
  type error, the type of each passed argument from the failing line (static) beside the expected signature; (4) for a
  contract failure, the program's actual last stdout line quoted beside the contract.
- Code change: small (analysis only; no generation; CPU; descriptive, no predictions block)
- Inputs: experiments/E-0232/code/feedback.py (copy; FB+ is a new function in the copy), E-0232 raw rows (Qwen3-8B, all arms),
  E-0234 raw rows if ended, E-0236 raw rows (Qwen3-1.7B / 4B) that exist at run time (list them); the sandbox interpreter for
  introspection (Slurm CPU job or login node, light).
- Outputs: results/actionability.md per model x task x failure subtype (A non-existent / signature / modelling rule; B; D; X):
  n, % target contained for SD / SYM-C / FB / FB+, mean feedback tokens; 10 example pairs (failing call, fix target, FB text
  excerpt, FB+ excerpt) for the top-3 Qwen3-8B wrong calls; report.md one page.
- Sanity test: on 5 hand-checked failures (one per subtype) the fix target extractor returns the hand-read target.
- Budget: CPU only; executor $8.
- Actions: if FB+ contains the target clearly more often than FB on small models, register a generation test of FB+ vs FB vs
  SYM-C on Qwen3-1.7B / 4B / 8B; otherwise the feedback content is not the bottleneck.
