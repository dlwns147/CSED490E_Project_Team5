I'm voting **S0**: the record shows calibration has not actually passed, so every later stage's entry check currently rests on a flag the files contradict.

1. **Calibration is not met.** The charter says calibration passes when Codex's import audit passes both E-0001 and E-0002. `host/rloop/experiments/E-0001/audit.json` has `"pass": false`, round 1, blocked because "The OR headline uses known-defective grades and has not been reconciled under corrected evaluation" [OBS]. E-0002 passed [OBS]. `prev/decision.yaml` also says calibration stays false "until E-0026 re-audit of the OR row". Yet `STATE.yaml` has `calibration_passed: true` with no audit behind it [INFER].
2. **The fix is already locked and cheap.** E-0026 (PHP-OR-R) has a locked prereg, `prereg.lock` exists, and nothing has run yet [OBS]. It reads answers without looking at the gold labels and is capped at 4 GPU-h. It is designed to replace E-0001's OR row whatever the result is, and it directly answers C-0024, which the synthesis ranked #1 [OBS].
3. **Why not S1 or S3?** The synthesis itself says no candidate has a working quantitative prediction yet, so S3 now would produce hypotheses without grounding. The S1 diagnostics (C-0025 frontier, C-0029 provenance) are only meaningful on OR once the grading is corrected; the C-0025 diagnostic needs "correctly evaluated populations". So E-0026 has to come first [INFER].
4. **Cost versus value.** About 4 of the 300 GPU-h. Running it removes a dependency that four of the six open claims share, and it is the cheapest experiment already locked.
5. **What E-0026 cannot settle.** It is a baseline measurement, not a methods result. Its population is fixed at all 2,596 OR problems, so no power gate applies. The C-0005 audit failure ("upper bound" imputation) is resolved only by this measurement.
6. **For the PI.** The flag mismatch needs a human to check the engine's flag-update path. A guard flag set without an audit is a process bug.

```vote
next: S0
focus: [C-0001, C-0005, C-0024]
reason: "E-0001 audit.json pass=false contradicts STATE calibration_passed=true; run the locked E-0026 OR re-calibration (≤4 GPU-h) before any S1–S8 work"
est_cost_gpu_h: 4
unresolved_fatal: ["calibration flag inconsistent with record: experiments/E-0001/audit.json pass=false (OR row unreconciled); CHARTER §4 calibration criterion not met", "C-0005 audit failed (imputation is not an upper bound); pending E-0026"]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: false
escalate: true
escalate_reason: "STATE.yaml flags.calibration_passed=true while experiments/E-0001/audit.json has pass=false and prev/decision.yaml says calibration pending the E-0026 re-audit; the engine set a guard flag without a passing audit. Please check the flag-update path."
```