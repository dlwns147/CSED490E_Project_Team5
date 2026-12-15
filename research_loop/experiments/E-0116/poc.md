# E-0116 — unchanged submission-objective restart

**prediction not checked** · audit ✗ failed · 0 GPU-h (self_reported)

- Tests **C-0175** (hypothesis, now parked): On held-out Euler problems with gpt-oss-120b in the standard no-check setting, a two-attempt restart policy whose cutoff minimizes development-predicted two-attempt generated tokens per submission saves at least 10 percent of generated tokens, loses no more than 0.02 absolute accuracy, and gains at least 2 utility units against one frozen eligible development-selected measured baseline, with all policy attempts and failed work charged.
- Tests **C-0176** (hypothesis, now parked): On held-out Euler problems with gpt-oss-120b in the standard no-check setting, the two-attempt submission-objective restart policy reduces generated tokens by at least 10 percent but reduces accuracy by more than 0.02 against the frozen eligible measured rival, without identifying the cause of the accuracy loss.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — tokens_per_problem (submission_restart vs frozen_rival, relative) = –, predicted < -0.1 · The existing hypothesis requires at least ten percent fewer generated tokens.
- **no data** [win] — accuracy (submission_restart vs frozen_rival) = –, predicted < -0.02 · The existing hypothesis permits no more than two percentage points of accuracy loss.
- **no data** [win] — utility (submission_restart vs frozen_rival) = –, predicted < 2.0 · The existing hypothesis requires at least two utility units of improvement.
- **no data** [kill] — tokens_per_problem (submission_restart vs frozen_rival, relative) = –, predicted < -0.1 · Failure to save ten percent of tokens violates the existing performance prediction.
- **no data** [win] — tokens_per_problem (submission_restart vs frozen_rival, relative) = –, predicted < -0.1 · The accuracy-sacrifice hypothesis also requires at least ten percent token savings.
- **no data** [win] — accuracy (submission_restart vs frozen_rival) = –, predicted < -0.02 · The accuracy-sacrifice hypothesis requires an accuracy loss exceeding two percentage points.
- **no data** [kill] — tokens_per_problem (submission_restart vs frozen_rival, relative) = –, predicted < -0.1 · Absence of the required token saving violates the accuracy-sacrifice hypothesis.
## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.79 · 634.9k tok | Codex 1 calls (6-astra 1) · 54.9k fresh of 237.9k tok
- The iteration that designed it (shared with any other experiment it designed): Claude – | Codex 1 calls (6-astra 1) · 62.5k fresh of 340.7k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
