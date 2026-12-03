# Results — E-0008

Source: `docs/prereg/PREREG_DIFF.md` lines [2577]

### MCOP — result (written 2026-12-01 12:56 UTC; registered scorer poc/mcop.py score)
| group | arm | accuracy | mean tokens | calls | U | finish |
|---|---|---|---|---|---|---|
| HARD (38; stored 12-seed OWN-EF rate 14.0%) | OWN | 7.9% | 9.46k | 20.2 | 3.17 | 31 submitted, 6 stop, 1 harness error |
| HARD | OPER | 5.3% | 10.41k | 20.1 | 0.06 | 30 submitted, 7 stop, 1 length |
| CONTROL (29; stored rate 94.0%) | OWN | 89.7% | 3.57k | 9.3 | 87.87 | 29 submitted |
| CONTROL | OPER | 96.6% | 4.32k | 10.2 | 94.39 | 29 submitted |
HARD: OPER − OWN net −1, accuracy −2.63 [−12.50, +5.26], utility −3.11 [−12.96, +5.01] (bootstrap by family); CONTROL: net +2, +6.90 [0.00, +16.67], U +6.52 [−0.28, +16.17]. OPER compliance (defines base / extend / valid): 11 / 38 HARD, 15 / 29 CONTROL. **REGISTERED: INCONCLUSIVE** by the rule's own guard (one OWN session on HARD ended in a harness JSONDecodeError, token use unknown) — but no value of that session can make HARD net ≥ +3 (OPER is already 1 net below OWN), so the construction-rule interface is **not shown** to help where the model fails at every size. Reading: on the every-size-failing families the model mostly does not adopt the operator form (29%) and both arms stay near the stored 14% rate; the CONTROL gain (+2 instances) is small and its utility interval includes 0. gpu-server: GPUs 6–7 empty, no sbx_tir_* left.
