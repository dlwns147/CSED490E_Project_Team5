E-0103 (the hard-cap replay and server-prefix diagnostic) passes audit **as a limited diagnostic record**, with corrections below. The stored evidence supports the reported mock-test success and failure of same-seed prefix agreement; it does not establish real-server replay equivalence or authorize a larger experiment. [OBS:experiment/results/fixtures/fixtures.json] [OBS:experiment/results/real/agreement_d8.json]

I read code and stored artifacts without executing experiment code, generating labels, or rerunning measurements.

### Evidence checked

- **Execution provenance:** Every reported job has a registry entry. The supplied snapshot omits its job logs, but matching logs and server records exist under `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0103/results/`. The fixture log records 500/500 comparisons passing, and the failed-server logs support the reported batch-invariant startup failures. The available solver files match the recorded MD5 hashes. [OBS:experiment/results/jobs.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0103/results/jobs]
- **Arithmetic and sanity checks:** The stored server request totals reconcile with the reported subtraction of probe requests. The displayed accuracy and utility values agree with the stored descriptive summaries. The retained hard-cap fixture shows direct and replay states agreeing while the completed-request alternative submits beyond the cap. These are consistency checks, not independent validation of correctness labels. [OBS:experiment/results/real/metrics_def_m2.txt] [OBS:experiment/results/analysis.json] [OBS:experiment/results/fixtures/fixtures.json]
- **Baseline and scope:** Direct and replay runs use the same solver and seed schedule. Accuracy remains descriptive; no method gain or population inference is established. Text reconstruction failed its registered equality prediction, exact-boundary behavior remains unmeasured, and batch-invariant serving was infeasible in the attempted configurations. These outcomes should remain separate. [OBS:experiment/code/e0103_real.py:85] [OBS:experiment/exec_report.md:46]
- **Figures:** Both figures have identifiable generating code and appropriate axis ranges. The reach-probability figure explicitly labels replay as conditional. The empty batch-invariant row should explicitly say “infeasible.” [OBS:experiment/code/e0103_analyze.py:252] [OBS:experiment/results/figures/prefix_divergence.png] [OBS:experiment/results/figures/reach_probability.png]

### Findings

**Nonblocking — The full-bank cost projection mixes different populations.**  
At `experiment/code/e0103_analyze.py:202`, the numerator includes generated tokens from both direct-cap arms, while the denominator contains only the 38k attempts. The resulting “upper tokens per attempt” is neither the measured 38k mean nor a justified population upper bound. Correct the population accounting and regenerate the projection before using it for admission; the discrepancy does not invalidate prefix disagreement. [OBS:experiment/code/e0103_analyze.py:80] [OBS:experiment/code/e0103_analyze.py:199]

**Nonblocking — Machine-readable GPU accounting omits the failed emulation startup.**  
At `experiment/code/e0103_analyze.py:177`, failed native startup receives special handling, but failed emulation startup does not. Consequently, `analysis.json` records 0.455 GPU-hours while the report includes the additional 0.025 GPU-hours and reports approximately 0.48. Apply the same accounting to both failed startups and reconcile the job registry, analysis, and report. The stored durations remain below the registered ceiling. [OBS:experiment/results/analysis.json:913] [OBS:experiment/exec_report.md:112]

**Nonblocking — The repeat-request interpretation overstates the probe.**  
`experiment/exec_report.md:70` says the same request was sent three times. The probe changes `max_tokens` between requests and compares each subsequent stream only with the first; it does not establish pairwise disagreement between all three. Replace that sentence with the actual comparison and leave the cause of divergence unresolved. [OBS:experiment/code/e0103_probe2.py:13] [OBS:experiment/exec_report.md:70]

**Nonblocking — Instrument validation has narrower coverage than “complete” suggests.**  
The real event-completeness check and server-side text-equality check cover the 38k arm, although the preregistration describes logged responses generally. The offline tokenizer diagnosis covers both arms, but it is a different check. Report the denominators explicitly and extend the missing checks before claiming complete instrument validation. The failed text-equality prediction must remain failed. [OBS:experiment/code/e0103_analyze.py:101] [OBS:experiment/code/e0103_real.py:97] [OBS:experiment/results/real/i2d.json]

**Nonblocking — Retry-cost validation is incomplete.**  
Fixture `state()` excludes transport retries from `charged_requests`, and descriptive utility uses solver `out_tokens` rather than transport usage bounds. The separate retry fixture verifies inventory retention, but not end-to-end policy charging under retries. No real retries were reported here, so this does not change the current descriptive results; repair and test that path before reusing the instrument for runs containing retries. [OBS:experiment/code/e0103_fixtures.py:128] [OBS:experiment/code/e0103_fixtures.py:263] [OBS:experiment/code/e0103_analyze.py:189]

```verdict
pass: true
blocking: []
nonblocking:
  - "The full-bank projection mixes tokens from both cap arms with the 38k-only attempt denominator; correct the projection before using it for admission."
  - "Machine-readable GPU accounting omits the failed emulation startup; reconcile analysis.json, jobs.jsonl and the execution report."
  - "The repeat-request narrative incorrectly describes requests with different max_tokens as identical and asserts an untested pairwise comparison."
  - "Event-completeness and server-side text-reconstruction checks cover the 38k arm rather than all logged responses; qualify their scope and retain the failed reconstruction outcome."
  - "Retry fixtures do not validate end-to-end charged-request and utility accounting; repair this limitation before applying the instrument to runs containing retries."
  - "Include the original execution logs in the audit snapshot and label the empty batch-invariant figure row as infeasible."
prereg_deviations:
  - "The full CPU fixture suite overlapped real generation instead of completing before the GPU phases."
  - "An additional exact-cutoff probe and an emulation-backend startup attempt were added."
  - "The executor supplied an assumed full-bank size for the cost projection."
  - "The two direct-cap arms ran concurrently in separate processes against one server."
  - "Server-side text reconstruction was tested only on the 38k arm, with an additional offline-tokenizer diagnosis covering both arms."
  - "Jobs used the gpu-server wrapper, whose GPU fields recorded zero despite GPU allocation."
```