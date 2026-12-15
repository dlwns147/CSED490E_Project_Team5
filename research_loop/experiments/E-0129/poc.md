# E-0129 — lossless regrade, two-sided pair census, endpoint recomputation and gold-free printed-candidate scan on the E-0107 Euler bank

**KILL (engine)** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0094** (hypothesis, now hypothesized): Part of the apparent within-pair trace signal on Euler discordant pairs may come from grader or gold-answer errors that flip which member is recorded as right.
- Tests **C-0174** (question, now parked): In standard no-check gpt-oss-120b Project Euler tool-loop attempts, it is unknown how often a correct final-answer candidate is available in model-delivered tool output before an incorrect final output, under a candidate definition frozen without gold information; the event supplies hindsight accuracy headroom only for the specified printed-candidate selection class.
- Tests **C-0212** (observation, now observed): In the E-0107 gpt-oss-120b Project Euler bank, the recorded grader marked the pe776 seed-151 submission '9.627509725002e+33' wrong while marking the numerically identical seed-152 and seed-153 submissions '9.627509725002e33' correct, so at least one of 510 recorded labels is a grader false negative caused by an explicit plus sign in a scientific-notation exponent, understating single-attempt accuracy on that bank by about 0.2 points.

## 1. What the idea changes

```mermaid
flowchart LR
  A[E-0107 510 Euler attempts] --> G["grader (changed: lossless exponent normalisation)"]
  G --> L[label changes]
  L --> C["census: both members of 36 + 62 discordant pairs"]
  L --> R["rebuild pairs, recompute frozen E-0123 endpoints"]
  A --> S["tool-output scan (changed: gold-free candidates)"]
  S --> H["finite-bank hit interval, unresolved as 0 and 1"]
  C --> D{any endpoint interpretation changes?}
  R --> D
  H --> D
```

## 2. Prediction vs result

- **met** [win] — flips_to_correct (E0107_lossless_regrade) = 1, predicted > 0.5 · at least one recorded label (pe776 seed 151) flips to correct under lossless exponent normalisation

![flips_to_correct](figures/prediction-1.svg)

- **not met** [kill] — flips_to_correct (E0107_lossless_regrade) = 1, predicted < 0.5 · if no label flips, the seed-151 wrong label has another cause and the plus-sign explanation is wrong

![flips_to_correct](figures/prediction-2.svg)

- **not met** [win] — endpoints_changing_registered_interpretation (E0123_recomputed) = 0, predicted > 0.5 · if at least one frozen E-0123 endpoint changes its registered interpretation under corrected labels, label errors matter for the pair signal in this bank

![endpoints_changing_registered_interpretation](figures/prediction-3.svg)

- **met** [kill] — endpoints_changing_registered_interpretation (E0123_recomputed) = 0, predicted < 0.5 · if no endpoint changes interpretation after correcting every verified error, label errors do not change the E-0123 reading for this bank

![endpoints_changing_registered_interpretation](figures/prediction-4.svg)

- **met** [kill] — h_bank_upper (gold_free_scan) = 0.005882, predicted < 0.02 · a finite-bank upper end (unresolved counted as hits) below 0.02 excludes the exploratory 2% rescue level on this bank only

![h_bank_upper](figures/prediction-5.svg)

- **not met** [win] — h_bank_lower (gold_free_scan) = 0, predicted > 0.05 · a resolved lower end above the claim's exploratory 0.05 target would show material printed-correct headroom on this bank

![h_bank_lower](figures/prediction-6.svg)

## 3. Figures from the run

### E-0123 pair endpoints, recorded versus corrected labels

![E-0123 pair endpoints, recorded versus corrected labels](results/figures/endpoints_recorded_vs_corrected.png)

Problem-weighted pair rates on the 170-problem E-0107 Euler bank (510 attempts, 3 seeds); points are estimates, bars the Bonferroni-adjusted 95% bootstrap interval (10,000 problem resamples). One label (pe776 seed 151) corrected. **How to read:** Grey and blue points sit almost on top of each other for every endpoint; none crosses a registered threshold.

### Gold-free printed-candidate scan, counts on corrected labels

![Gold-free printed-candidate scan, counts on corrected labels](results/figures/scan_counts.png)

Attempt counts out of 510 stored attempts; scan of delivered tool output (4,000-character boundary) with the frozen candidate grammar. **How to read:** Of 249 wrong attempts 247 print at least one number, none prints a gold-equal one; 3 stay unresolved because tool-output events are missing from the log; the positive control finds the gold in 257 of 261 correct attempts.

## Ruled out on the way

- C-0090 (parked): The legacy Euler final-message confidence (mean of at most 64 retained log-probabilities, missing values dropped, rounded to 3 decimals) includes near-deterministic structural tokens whose weight grows as the content portion shrinks, so part or all of any wrong-higher legacy confidence rate reflects message composition rather than content confidence.
- C-0113 (parked): On fresh Euler attempts with gpt-oss-120b, the problem-stratified cause-specific discrete-time hazard of submitting a final answer per 2,000-generated-token bin, estimated from several independent attempts per problem with competing terminations censored for that cause, has a negative slope in elapsed generated tokens.
- C-0114 (parked): On fresh Euler attempts with gpt-oss-120b, a declining pooled submission hazard in elapsed generated tokens coexists with a problem-stratified within-problem slope that is practically negligible, meaning its 95% interval lies inside plus or minus 0.20 log-odds per 8,000 tokens, which is compatible with variation in problem-specific submission propensity producing the pooled decline.
- C-0115 (parked): On MathConstruct attempts with gpt-oss-120b, shorter length predicts correctness within normally completed discordant pairs after controlling for problem identity, rather than only identifying non-submission failures.
- C-0116 (parked): On Euler bases that do not submit within the fixed cap, PHP-style hints increase second-attempt submission probability relative to matched fresh attempts, providing a termination channel for overlap between PHP and RESTART gains.
- C-0132 (parked): On Euler with gpt-oss-120b in the standard no-check setting, for attempts still running at the first completed-message boundary after 16,000 generated tokens, abandoning the attempt for a fresh one gives higher charged utility over the next 8,000 generated tokens than continuing the same attempt, where window utility is 100 times the probability of a correct submission within the window minus 0.5 times the thousands of tokens spent in the window.
- C-0144 (parked): On Euler with gpt-oss-120b in the standard no-check setting, answers produced by a first attempt that is still running after 16,000 generated tokens are correct less often than a fresh second attempt yields a correct answer including its fallback, so a two-attempt restart in which the first attempt is hard-capped at 16,000 tokens (the request's max_tokens is limited to the remaining budget and a length-terminated response is not executed) has higher accuracy and lower fully charged tokens than the same policy at the 38,000-token cap.
- C-0145 (parked): On Euler with gpt-oss-120b in the standard no-check setting, most first attempts that fail to submit terminate before 16,000 generated tokens by stopping after the runner's unsubmitted-message nudges, by the 200-call limit or by an error, rather than by running to the 38,000-token cap, so moving the restart cutoff between 16,000 and 38,000 tokens changes neither accuracy nor tokens materially.
- C-0146 (parked): On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, a two-attempt policy that hard-caps the first attempt at a cutoff chosen by cross-fitting over problem folds from 8,000 to 38,000 generated tokens, or restarts immediately after an unsubmitted termination, and answers with attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's last non-empty answer, reaches higher accuracy at no more fully charged tokens than termination-triggered RESTART with the identical fallback and lies above the matched-cost mixture frontier of the frozen measured panel, while its increment over capped ONE at the same cutoff is reported as the value of buying the second attempt in accuracy, tokens and utility.
- C-0152 (parked): On fresh Euler attempts with gpt-oss-120b in the standard no-check setting, the chance of submitting a final answer is a property of each completed tool call, so a token-scale decline in the within-problem submission hazard arises because later calls are longer.
- C-0153 (parked): On fresh Euler attempts with gpt-oss-120b, part of the observed shape of the problem-stratified submission hazard in elapsed tokens is produced by the runner's reminder messages after unsubmitted answers, which allow late second-chance submissions, rather than by the model's progress within an attempt.
- C-0167 (parked): For the unmodified hard-cap submit runner tir_submit.solve on the gpt-oss-120b vLLM server, the per-token sampling distribution given an identical history does not depend on the request's max_tokens, so the outcome of a capped run at any cutoff below 38,000 tokens has the same distribution as the truncation of an independent 38,000-token run, which makes replayed marginal accuracy and token estimates unbiased even though same-seed runs do not reproduce token paths.
- C-0190 (parked): On Euler with gpt-oss-120b in the standard no-check tool loop, starting the fresh attempt at the first attempt's second unsubmitted final message instead of at termination after the fourth message changes generated-token utility over termination-triggered RESTART by 0.245 times 0.5 times the mean tail tokens of never-submitters plus a late-submitter term, because never-submitting attempts save their tail while late submitters, 9% of attempts and 11% correct in E-0107, are replaced by a full new attempt.
- C-0237 (parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, the policy RG1, which buys an independent fresh second attempt whenever the first attempt submitted only after at least one solver reminder or never submitted, and then keeps the submitted attempt with fewer reminders (ties broken by higher end-of-attempt DeepConf top-5 confidence over the last 2,048 tokens, then by the first attempt), has higher mean generated-token utility than termination-triggered RESTART on a fresh bank, because reminder count predicts first-attempt correctness before purchase (93% correct with no reminder versus 70% after one) and the reminder order may resolve discordant pairs better than chance.
- C-0246 (parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, a fixed cap on the number of tool turns before an attempt is stopped without an answer, set before the first request whose marginal value S_j*(100*h_c(j) - c_j) turns negative (with S_j the chance an attempt reaches request j, h_c(j) its chance of a correct submission there, and c_j its charged cost 0.5*(generated tokens + kappa*prompt length)/1000), raises utility 100*accuracy - 0.5*(generated ktok + kappa*re-sent input ktok) over an uncapped single attempt by at least 1.0 unit at the frozen price kappa = 0.0275, and predicts the best fixed turn cap within 0.3 units without per-price tuning, because re-sent input grows with the square of the turn count and the longest attempts are almost never correct.
  - G-0031: The preregistered E-0136 development screen on the stored E-0107 bank found RG1 minus termination-triggered RESTART at -1.46 generated-token utility units (95% interval -2.63 to -0.23, 170 problems, 3 seeds), the gate fires on 85% of attempts so it is nearly always-buy, and even a perfect selector in the reminder cells beats RESTART by only +0.11 units because a second attempt costs about 11.7 thousand tokens; this is a resource decision, not falsification.

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.35 · 292.6k tok | Codex 2 calls (6-astra 2) · 136.5k fresh of 902.1k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.93 · 4.32M tok | Codex 1 calls (6-astra 1) · 66.2k fresh of 317.7k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
