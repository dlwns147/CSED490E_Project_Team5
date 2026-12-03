# Preregistration — E-0031: G1LADDER, resource-limit ladder on stored G1 dev failures (zero GPU)

- Type: discriminative
- Target claims: C-0036, C-0037 (and C-0026)
- Origin: operator delegate, 2026-12-02, minimal core of the iteration-4 Part II design (not locked by F4). Independent check: a Codex pre-flight.
- Frozen targets: host/proof/g1ladder/targets.json (sha256 420d7d8d4246c993…); ladder 232 = {10^3: 46, 10^4: 69, 10^6: 63, 10^9: 54}; control 106.

## Design and decision rule (verbatim from host/proof/g1ladder/g1ladder.py, sha256 78baa6bf9208d020…)
```
"""G1LADDER (rloop E-0031, registered 2026-12-02 before any check; claims C-0036 vs C-0037; untracked, dev only).
Question: is part of Goedel-Prover-V2-8B's G1 failure boundary (10^3 -> 10^4 and beyond) an execution-resource limit?  The stored
KIT-G dev G1 attempts (results/proof/lean_goedel_kitg_dev.jsonl, 8 samples x 60 statements, 16k cap) whose ONLY Lean error is
"maximum recursion depth has been reached" are re-checked UNCHANGED (same statement, same body) under a frozen ladder of raised limits:
  L0  default options (the failure must reproduce; a non-reproducing row is reported and excluded from the ladder count)
  L1  set_option maxRecDepth 10000 + set_option maxHeartbeats 1000000
  L2  set_option maxRecDepth 200000 + set_option maxHeartbeats 0 (unlimited), wall timeout 900 s per check
An attempt RECOVERS if it is accepted at L1 or L2 by run_lean.check_batch AND blocker_fill.axioms_ok (standard axioms only) AND its body
has no native_decide / ofReduceBool / sorry / axiom.  Control stratum (reported, no decision): attempts whose errors include anything
other than recursion depth, checked at L2 only.
Known-answer test (must pass, else INFEASIBLE): a planted valid proof that is resource-limited — theorem ka : ((Finset.range 3000).filter
(fun n => n % 3 = 0)).card = 1000 := by decide — fails at L0 with a resource error and is accepted at L2.
Decision (per N stratum, reported with exact binomial intervals over attempts and the count of distinct statements):
  C-0036 (resource limit) SUPPORTED if >= 1 attempt at N >= 10^4 recovers (with KA passing);
  C-0037 (structural at >= 10^4) SUPPORTED if 0 attempts at N >= 10^4 recover (with KA passing; L2 is the strongest limit tried, so
  'structural' means 'not recovered by limits up to L2 within 900 s').
usage: python g1ladder.py targets | check <L0|L1|L2|CTRL|KA> (Slurm CPU) | report.   Lean scratch files go to run_lean._TMP (node /tmp)
and are deleted by check_batch / axioms_ok; this script writes only its own result files in this folder."""
import json, os, re, sys, collections
from concurrent.futures import ThreadPoolExecutor
```

## Budget
- 0 GPU-h, at most 120 CPU-h on Slurm CPU partitions (`--wrap`, never docker).
