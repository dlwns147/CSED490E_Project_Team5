# Preregistration — E-0044: G1LADDER-8 (zero GPU)

- Type: discriminative
- Target claims: C-0036, C-0037
- Frozen inputs unchanged. Script g1ladder8.py sha256 691d69066c447d69…
- Operator note: if this registration is stopped again at pre-flight, the G1 ladder line is closed as infeasible within budget (graveyard with revive_if).

```
G1LADDER-8 (rloop E-0044; E-0043 stopped at Codex pre-flight: (1) the CPU meter was per shard, not an aggregate ceiling; (2) the in-job KA ran at
concurrency 3 while targets ran at 8, and execution settings were not recorded.  Fixes: one Slurm job runs `all` = in-job KA, L0, L1, L2 in
sequence in ONE process with ONE meter (sum of compile walls) capped at 120 CPU-h across all levels; the in-job KA runs PROCS concurrent
compiles (the three levels replicated to fill PROCS) in the same ThreadPoolExecutor size as the targets, and all must pass; hostname, PROCS,
SLURM_CPUS_PER_TASK and Lean provenance are recorded in settings.json.  The L0 denominator is the 69 frozen 10^4 targets; no-recovery
conclusions are scoped to reproduced targets.  Earlier history (E-0043): E-0041 passed its doubled KA but was stopped at Codex pre-flight: (1) the 1,800 s wall was not reconciled with
the 120 CPU-h ceiling; (2) the KA was not bound to the target execution conditions; (3) timeout-dominated L0 censoring had no rule.  Fixes:
  * SCOPE: the ladder runs on the N = 10^4 stratum only (69 frozen targets; the decision stratum).  Worst case 69 x 3 levels x 0.5 h = 104 CPU-h
    <= 120; a running CPU-hour meter (sum of compile walls x 1 core) stops the job at 120 h and the result is then INCOMPLETE;
  * the KA (ladderProbe 800, L0 / L1 / L2) runs INSIDE each check job, on the same node and at the same concurrency, immediately before the
    targets; if it fails the job aborts and the level is INCOMPLETE;
  * L0 timeouts are CENSORED: if more than 20% of the 69 targets time out at L0 the result is INCONCLUSIVE; otherwise they are reported and
    leave the ladder;
  * stale wording: the wall is T = 1800 s everywhere.
Earlier history (E-0041): E-0038 passed pre-flight but its KA FAILED on timing: ladderProbe 800 hit the 600 s wall at L0 on the Slurm node
(the calibration run, T 300 s, had returned a recursion error) while L1 / L2 were accepted.  The wall is raised to T = 1800 s and the KA runs
TWICE (both must pass), to separate node-load timing from the instrument.  Otherwise identical; earlier history: E-0037 stopped at Codex pre-flight: rec_only must require Lean's ordinary error exit, rc = 1, so an abnormal exit can
never count as an L0 reproduction or pass the KA.  Otherwise identical to E-0037: registered 2026-12-02 before any target check; replaces E-0031 / E-0033 (pre-flight STOPs) and E-0036 (its
known-answer check FAILED: ladderProbe 3000 timed out at L0 and aborted with rc 134 at L2); claims C-0036 / C-0037;
untracked, dev only).  Pre-flight fixes (host/collab/reviews/preflight_e0031_by_codex.md):
  * options are APPENDED after the complete original header (imports first; the header already sets maxHeartbeats 0, kept at every
    level), and only maxRecDepth varies:  L0 = header unchanged (Lean default maxRecDepth 512);  L1 = + set_option maxRecDepth 8192;
    L2 = + set_option maxRecDepth 100000;
  * E-0036 KA failure and instrument calibration (no target read; ladderProbe n in {400, 800, 1500}, T 300 s): n = 400 / 800 give a
    recursion-only error at L0 and are accepted (no axioms) at L1 and L2; n = 1500 is rejected at L0 and ABORTS (rc 134, native stack) at L1
    and L2.  Hence (i) KA uses n = 800 and passes iff L0 is recursion-only AND L1 AND L2 are accepted; (ii) at L1 / L2 an abort (process ends
    with a code other than 0 / 1 and no error line) is its own class 'crash' (an abnormal exit; not by itself proof of resource exhaustion) and a wall timeout is 'timeout' — both are resource outcomes
    (not recovered), not infrastructure; only a missing record or an input-hash mismatch is incomplete;
  * pre-flight 2 (E-0033 STOP) fixes: complete diagnostics and termination status classify L0 (rc must be non-zero, every error line
    recursion-depth); raw output kept in raw8/; headers, statements and the Lean/Mathlib build are frozen (frozen_inputs.json) and checked;
    check() refuses without a passing KA for this script and build; report() audits every frozen 10^4 target, incomplete -> INCONCLUSIVE
    with precedence over recoveries;
  * every attempt is compiled ALONE (no shared file between attempts), with one fixed wall budget T = 1800 s for the compile and the same
    file carries `#print axioms <the theorem>`; full output (first 4,000 chars) is kept;
  * L0 REPRODUCES only if the process ends, the output has >= 1 error and EVERY error line is a recursion-depth error; any other L0 outcome is
    classified 'non-reproduction' (other errors or an L0 timeout), 'accepted at L0' (build drift) or 'infrastructure' (no output), and leaves
    the ladder;
  * ACCEPTED (any level) = return code 0, no error line, the stored body is byte-identical to the frozen target (sha256), the body has no
    native_decide / ofReduceBool / sorry / axiom / implemented_by / extern, and the `#print axioms` line for THIS theorem lists only
    propext / Classical.choice / Quot.sound (or no axioms);
  * known-answer test first (Codex's candidate): header + `def ladderProbe : Nat -> Bool | 0 => true | n + 1 => (ladderProbe n && true)`,
    theorem ka : ladderProbe 800 = true := by decide.  KA PASSES iff L0 gives only recursion-depth errors AND L1 AND L2 are ACCEPTED.  If it fails,
    the experiment is INFEASIBLE as designed (reported; no claim change);
  * decision, scoped to C-0036's note (recovery at exactly N = 10^4 with only depth raised):
      >= 1 reproduced 10^4 attempt ACCEPTED at L1 or L2  -> C-0036 SUPPORTED as an existence result (that artifact was depth-limited);
      0 recoveries at 10^4 with every eligible 10^4 check completed -> "no recovery within the frozen ladder" (neither C-0036 nor C-0037
      is decided; zero recovery does not establish invalidity);  any 10^4 record missing, input-mismatched or with no output -> INCONCLUSIVE
      (timeouts and crashes are resource outcomes, reported per class, not incompleteness).
    Other N strata are reported descriptively, with statement-level denominators (attempts are clustered by statement).
usage: python g1ladder8.py freeze | ka | check <L0|L1|L2> [shard i/n] | report.   Lean scratch files are written to run_lean._TMP (node /tmp) and
deleted after each compile; results go only to this folder.
```
