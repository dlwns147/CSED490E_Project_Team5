# Start packet — E-0147 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: poc
- Target claims: C-0264
- Code change: new
- Depends on: none
- Inputs: host/rloop/experiments/E-0102/results/manifest.json, host/rloop/experiments/E-0102/results/graded.jsonl, host/rloop/experiments/E-0144/results/manifest_eval.json, host/rloop/experiments/E-0144/code/fin_step.py, host/rloop/experiments/E-0144/code/fin_gen.py, host/rloop/experiments/E-0144/code/fin_common.py, host/rloop/experiments/E-0102/code/e0102_grade.py
- Start from: E-0144 fin_step.py (loop it over fresh on-policy batches) and fin_gen.py (add forced-close and temperature arms)
- One-item command: none (new loop; smoke is one step on 2 problems x 8 rollouts plus one forced-close request)
- Expected fields: per attempt: arm, problem, family, split, seed, n_gen, finish_reason, think_closed, F_pub, correct
- Rival mechanism: Training only moves termination, which frozen forced closing does equally well, so the matched U difference is about 0. The training account predicts a positive difference on the same problems.
- Threshold basis: 3.0 U is about 3 accuracy points or 6k tokens. An earlier model simulation predicted 4.4 to 4.9 U for a finish-rate gain of 0.10 (E-0144 results/stage0.json; a prediction, not a measurement). A rough, uncomputed guess puts the minimum detectable effect at 3 to 5 U, so gate G1 computes it.
- Actions: win → run the completion-preserving shuffled-shortness control and a second training seed; kill → use frozen decoding at this budget and stop this reward at this dose
- Size: Independent units are the 19 held-out families (problems within a family are correlated, so the family-clustered bootstrap, not the 53 problems, sets the precision), with 8 seeds per arm. Resolving the 3.0 U threshold needs 2.80 × SE ≤ 3.0 U, i.e. SE ≤ about 1.07 U, which is not shown. Gate G1 stops only if 2.80 × SE exceeds 4.4 U, so a G1 pass still allows a minimum detectable effect up to 4.4 U, above the 3.0 U threshold. As written, this size does not resolve the threshold; the claim depends on G1 and the realized SE.
```predictions
- claim: C-0264
  role: win
  metric: u_excess
  group: trained_minus_frozen
  direction: above
  threshold: 3.0
  p: 0.12
  why: "the gain is large enough to change which policy is deployed"
- claim: C-0264
  role: win
  metric: u_excess_lb95
  group: trained_minus_frozen
  direction: above
  threshold: 0.0
  p: 0.12
  why: "the gain is resolved under family clustering"
- claim: C-0264
  role: kill
  metric: u_excess_ub95
  group: trained_minus_frozen
  direction: below
  threshold: 3.0
  p: 0.55
  why: "a gain of deployment size is excluded"
```

## Earlier attempts


`iterations/0347-S7/failure0.md`:
# Run failure (round 0): crash

KeyError: 'imc-2012-2__g4'

```
    fileobj = self.myfileobj = builtins.open(filename, mode or 'rb')
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0147/gen/cal_base06/bxmo-2020-4__g6__s103.json.gz'
force pid 3340150 exit 1 2026-12-04T22:50:25
force pid 3340152 exit 1 2026-12-04T22:50:26
cal_base03 180 rows exported
cal_pol 180 rows exported
cal_force8192 0 rows exported
cal_force12288 0 rows exported
lane end exit 1; gpu mem 3 MiB 2026-12-04T22:51:27

RLOOP_PROVENANCE host=login-node cuda_visible=all gpus=
srun: interactive job(srun/salloc)은 최대 6시간으로 제한됩니다.
srun: job 1726667 queued and waiting for resources
srun: job 1726667 has been allocated resources
Traceback (most recent call last):
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0147/code/e0147_grade.py", line 46, in <module>
    for r in pool.imap_unordered(work, todo, chunksize=4):
  File "/usr/lib64/python3.11/multiprocessing/pool.py", line 451, in <genexpr>
    return (item for chunk in result for item in chunk)
- earlier attempt kept in `experiments/E-0147/attempts/attempt-1`
