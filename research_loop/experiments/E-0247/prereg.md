# E-0247 · Tool fact extractor v2: correct import paths and real overloads (CPU, stored failures)

**In plain words**: E-0245 found that for Nemotron 81-93% (4 tasks) and gemma 23-55% of API failures the FB fact carried no
correction: unimportable modules ("import pywraplp" -> "unresolved") and SWIG calls rendered "(self, *args)"
(MPSolver.MakeRowConstraint). v2 fixes the extractor deterministically from the installed libraries. This experiment
measures, on the stored failures only, whether v2 turns uninformative facts into correct, informative ones; it is the
prerequisite of E-0248. No generation.

- Id: E-0247
- Type: measurement (tool validity), CPU only
- Code change: new (feedback_v2.py beside an unedited copy of E-0239/code/feedback.py; no change to any stored row)
- v2 rules (deterministic, library-sourced, no hand-written per-symbol text):
  - ModuleNotFoundError / ImportError for name N: search the installed distributions (importlib.metadata files +
    pkgutil.walk_packages over the solver packages listed in the contract line) for modules whose last component == N
    (or whose exported attribute == N); return the importable full path(s), each verified by actually importing it in the
    sandbox, e.g. "pywraplp is importable as: from ortools.linear_solver import pywraplp".
  - A signature that renders "(self, *args)" / "(*args, **kwargs)": take the overloads from the object's docstring (SWIG
    puts "Overload 1/2/..." C++ prototypes there) or from the wrapper module source text for that symbol; return them
    verbatim (at most 4 overloads, 200 chars each).
  - AttributeError on a non-existent name: unchanged (already informative), but the "real names" list is ranked by string
    similarity to the failing name (difflib), top 5.
  - Everything else: identical to v1.
- Measures (per task x model; 8 models: Qwen3-1.7B/4B/8B, granite, nemotron, gemma-3-4b, phi-4-mini, llama-3.1-8b; all
  CHEAP visible failures of category A or B stored in E-0239 / E-0242 / E-0244):
  (a) informative share v1 vs v2 (E-0245's rule, primary and key-matched variants);
  (b) correctness of v2 facts: on a stratified sample of 200 changed facts (seed 0; per model x failure key), an
      automated check that the suggested import path imports and that the failing call, rewritten to one of the returned
      overloads' arities, raises no TypeError/AttributeError when executed on a dummy solver object in the sandbox;
      report the pass share; + 30 facts read by the executor with one-line verdicts;
  (c) token length of v1 vs v2 fact blocks (mean, p95).
- Gate for E-0248 (registered): v2 is used in E-0248 iff (a) informative share rises by >= 20 pt on Nemotron in >= 3 tasks
  and does not fall in any cell, and (b) pass share >= 90%. Otherwise E-0248 uses v1 and the report says why.
- Sanity: v1 re-rendered from the stored fb_meta equals the stored fact text on 50 rows per model (string equality).
- Outputs: results/info_v1_v2.md, results/correctness.md, results/length.md, report.md. Budget: CPU; executor $10.

Review 1 (Codex, 3 blocking, all accepted as proposed; these override the lines above where they differ):
- Scoring rule (issue 1): both versions scored with one failure-key-specific rule. Import failure: credited iff a delivered
  import statement, executed in the sandbox, binds the missing name to the intended object (the one the failing code
  used). A/attribute and signature failures: E-0245's key-matched rule. Gate uses the paired, key-matched share; the
  historical E-0245 score is reported beside.
- Overload validity (issue 2): every prototype actually shown is validated against the failure-keyed Python callable in the
  production sandbox with a receiver and argument types consistent with that prototype; a fact is credited only if every
  shown form is supported; unverified forms are removed from the delivered text before any scoring.
- Gate (issue 3): validate each distinct (failure key, target object, rendered fact) once (deterministic) and map the verdict
  to all its stored rows. E-0248 uses v2 iff the paired gain in VERIFIED informative facts is >= 20 pt in each of >= 3
  Nemotron tasks and no cell loses verified informative share. The 200-fact sample audit becomes a report only.
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).
