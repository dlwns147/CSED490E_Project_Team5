# E-0109 — Finite submission-objective restart versus one measured rival

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0175** (hypothesis, now parked): On held-out Euler problems with gpt-oss-120b in the standard no-check setting, a two-attempt restart policy whose cutoff minimizes development-predicted two-attempt generated tokens per submission saves at least 10 percent of generated tokens, loses no more than 0.02 absolute accuracy, and gains at least 2 utility units against one frozen eligible development-selected measured baseline, with all policy attempts and failed work charged.
- Tests **C-0176** (hypothesis, now parked): On held-out Euler problems with gpt-oss-120b in the standard no-check setting, the two-attempt submission-objective restart policy reduces generated tokens by at least 10 percent but reduces accuracy by more than 0.02 against the frozen eligible measured rival, without identifying the cause of the accuracy loss.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — tokens_per_problem (submission_restart vs frozen_rival, relative) = –, predicted < -0.1 · The submission-objective policy must save at least ten percent of generated tokens after charging all policy work.
- **no data** [win] — accuracy (submission_restart vs frozen_rival) = –, predicted < -0.02 · The policy must preserve accuracy within two percentage points.
- **no data** [win] — utility (submission_restart vs frozen_rival) = –, predicted < 2.0 · The policy must gain at least two utility units.
- **no data** [kill] — tokens_per_problem (submission_restart vs frozen_rival, relative) = –, predicted < -0.1 · A precise saving below ten percent fails the registered efficiency requirement.
- **no data** [kill] — accuracy (submission_restart vs frozen_rival) = –, predicted < -0.02 · A precise accuracy loss exceeding two percentage points fails the registered accuracy requirement.
- **no data** [kill] — utility (submission_restart vs frozen_rival) = –, predicted < 2.0 · A precise gain below two utility units fails the registered utility requirement.
- **no data** — accuracy (submission_restart vs frozen_rival) = –, predicted < -0.02 · Accuracy-sacrificing savings require this accuracy loss together with a token ratio at most 0.90.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$0.83 · 1.13M tok | Codex 4 calls (6-astra 4) · 236.2k fresh of 1.24M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
