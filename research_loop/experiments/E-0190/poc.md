# E-0190 — Worked-example replacement on logged Euler attempts

**prediction not checked** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0344** (solution, now parked): In tool-assisted Project Euler with a secondary external checker, buying one independent replacement after a confirmed statement-example mismatch improves held-out accuracy at matched total tokens over both a trace-matched randomized replacement policy and the measured no-check frontier.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **no data** [win] — min_matched_gain_l95 (example) = –, predicted < 0.0 · The joint lower bound must show improvement over both rivals.
- **no data** [win] — min_matched_gain (example) = –, predicted < 0.02 · Both point gains must clear the provisional adoption margin.
- **no data** [kill] — min_matched_gain_u95 (example) = –, predicted < 0.02 · A joint upper bound under the adoption margin against either rival rules out a worthwhile gain.
_Left out as null / non-numeric in metrics.json: min_matched_gain (1), min_matched_gain_l95 (1), min_matched_gain_u95 (1)._

## 3. Figures from the run

### Accuracy vs total charged tokens per arm, calibration split

![Accuracy vs total charged tokens per arm, calibration split](results/figures/frontier_calib.png)

82 calibration Euler problems, gpt-oss-120b E-0107 bank, 3 seeds (6 ordered first/replacement pairs per problem). EX = buy one replacement on a confirmed worked-example mismatch. Crosses = no-check frontier mixture and trace-matched random replacement at EX's cost. **How to read:** EX sits almost on top of ONE (+0.2 points for +7k tokens); the registered gate needed a plausible gain larger than the 1.1-1.3 point detectable effect.

### Accuracy of attempts whose final program reproduces vs fails the statement example

![Accuracy of attempts whose final program reproduces vs fails the statement example](results/figures/replay_class_accuracy_calib.png)

Resolved attempts only (64 pass, 11 confirmed mismatch), problem-bootstrap 95% intervals. Grades are offline only. **How to read:** Passing attempts are 96.9% correct; confirmed mismatches 54.5%, but 6 of the 11 mismatches are binding/linkage/precision artifacts on correct answers (hand audit).

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex –
- The iteration that designed it (shared with any other experiment it designed): Claude 5 calls · ≈$0.97 · 833.6k tok | Codex 3 calls (6.2-sol 3) · 149.2k fresh of 1.45M tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
