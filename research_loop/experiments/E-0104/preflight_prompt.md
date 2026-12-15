You are Codex, pre-flighting experiment E-0104 (T08 P0: preparation and dry run for a reader-validity check) READ-ONLY. Do not run new measurements or produce new numbers; review only.
Read: experiments/E-0104/prereg.md (the locked design), experiments/E-0104/code/t08_p0.py (implementation), experiments/E-0104/code/t08_pure.py (ast-extracted E-0102 functions), and the outputs in experiments/E-0104/results/ (p0_log.json, manifest_public.json, contract_s_rules.json, primitive_type_mapping.json, validator_rules.txt, fixtures.json, strata.json, calib_readers.jsonl, jobs.jsonl). Benchmark parser source: ~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/{parsing.py,utils.py,problems/problem.py}. E-0102 originals: poc/e0102_analysis.py, poc/e0102_grade.py (repo root ~/SJ/POSTECH/nlp).
Note: the freeze stage was run twice before any reference shape or disagreement was computed (the first freeze took the placeholder \boxed{...} as the type example; fixed so the example is the first \boxed holding real content).
Question: is P0 executable as frozen, and are there DEFINITION errors (in the readers, the contract-S rule table, the validator, the strata, the gates or the known-answer tests) that would make P1 (experiments/E-0105/prereg.md) uninterpretable? For each issue give severity (fatal | major | minor), the file/line, and a concrete repair. Be constructively critical; pair every criticism with a counter-proposal.
End with exactly one fenced block:
```preflight
pass: true|false
issues: [{id, severity, where, problem, repair}]
```
