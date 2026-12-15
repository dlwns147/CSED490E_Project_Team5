# E-0262 report
status: closed (not run)

Closed by the user (2026-12-13, "262는 닫고") on the PI's recommendation (decisions D-e262-e263-stop): the paired pilot
(results/probes/p2.md, 40 eligible NBS failures per model, gs07) gave S-FACT 4 / S-FEEDBACK 3 / S-FRESH 4 of 40 (Qwen3-4B)
and 4 / 4 / 6 of 34 (Qwen3-8B); the registered WIN (+15 pt conditional) was out of reach and every reachable outcome meant
no method change (PROCESS step 3). Observations (pilot, not a verdict): replayed NBS programs are infeasible formulations
(probe p1, 664/666 reproduced, IIS extracted for 473 units); verified diagnostics do not repair them more often than raw
solver feedback or a framed retry; S-FACT re-solves often crash on new invented ortools members (q4b 24/40 crash);
S-FEEDBACK mostly repeats the NBS program (31/40). Code kept: code/method/status_resolve.py, diagnostics.py, diag_runner.py,
diag_cli.py (nlp/code). No claim changes.
