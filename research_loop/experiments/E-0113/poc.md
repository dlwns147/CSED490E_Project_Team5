# E-0113 — First-reminder restart admission screen

**KILL (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0181** (hypothesis, now hypothesized): On Euler with gpt-oss-120b in the standard no-check setting, restarting once at the first submission-reminder boundary improves mean utility by more than 2 units over termination-triggered RESTART when every incurred input and output token is charged.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — utility_all_tokens (reminder_restart vs restart) = -38.62, predicted > 2.0 · More than 2 utility units is the prespecified useful-effect screen under full token charging.

![utility_all_tokens](figures/prediction-1.svg)

- **met** [kill] — utility_all_tokens (reminder_restart vs restart) = -38.62, predicted < 0.0 · A negative pilot mean screens out this fixed policy from immediate prospective follow-up without changing its ledger status.

![utility_all_tokens](figures/prediction-2.svg)

## 3. Figures from the run

### Accuracy vs total tokens for the five policies

![Accuracy vs total tokens for the five policies](results/figures/acc_cost.png)

Mean over 170 Euler problems, each averaged over the 6 ordered pairs of its 3 logged gpt-oss-120b attempts (seeds 151-153). Tokens are input + output, as charged in U_all. **How to read:** Up is more accurate, left is cheaper. reminder_restart sits right of restart (more tokens) and slightly lower (less accurate).

## Ruled out on the way

- C-0174 (parked): In standard no-check gpt-oss-120b Project Euler tool-loop attempts, it is unknown how often a correct final-answer candidate is available in model-delivered tool output before an incorrect final output, under a candidate definition frozen without gold information; the event supplies hindsight accuracy headroom only for the specified printed-candidate selection class.
  - G-0024: On the 510-attempt E-0107 Euler bank, the E-0129 frozen gold-free scan found no resolved gold-equal printed number in any of 249 wrong attempts (upper end 0.0059 per attempt counting 3 log-incomplete attempts as hits, below the registered 0.02 line), a gold-dependent oracle matcher also found none, and the related last-printed-integer fallback was already killed (0 of 125 rescues); further stored-row work on this bank cannot add information, and the result covers this bank only.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6-astra 2) · 134.2k fresh of 911.7k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$0.40 · 352.8k tok | Codex 2 calls (6-astra 2) · 123.5k fresh of 785.8k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
