# E-0111 — bounded feedback replay for ONE inside the self-test-prompted setting

**HOLD (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0177** (hypothesis, now hypothesized): On gpt-oss-120b MathConstruct OWN-EF attempts (P03 seeds 161-165, 276 instances), which also carry the self-test instruction, the reference-derived parser feedback raises single-attempt accuracy of ONE by at least 1.5 points over each attempt stopped at its first submission, under the benchmark grader and for first submissions identified as zero-scored.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — accuracy_pct (ONE_EF vs ONE_FIRST) = 1.386, predicted > 1.5 · feedback adds at least 1.5 points to ONE inside the self-test setting

![accuracy_pct](figures/prediction-1.svg)

- **not met** [kill] — accuracy_pct (ONE_EF vs ONE_FIRST) = 1.386, predicted < 1.0 · below 1 point the feedback is immaterial for ONE

![accuracy_pct](figures/prediction-2.svg)

## 3. Figures from the run

### ONE accuracy with vs without the parser feedback, per seed

![ONE accuracy with vs without the parser feedback, per seed](results/figures/ef_vs_first.png)

gpt-oss-120b, P03 MathConstruct OWN-EF rows, seeds 161-165, both arms graded by the same common grader. Left, the identifiable subset with both arms on the same attempts; right, all attempts, with the first-submission arm as bounds over the 10 prefix-only attempts. **How to read:** Left, the vertical gap is the feedback effect on matched attempts; right, the feedback line against the band of possible first-submission accuracies.

## Ruled out on the way

- C-0136 (parked): On MathConstruct with gpt-oss-120b in the no-check setting, wrong attempts collide on degenerate answers (parsed empty objects, scalar zero, all-equal elements, or declared non-existence), so with four attempts read by a reference-free canonical reader, unparsable reads excluded, parsed empty objects included and ties broken by earliest attempt, degenerate plurality classes occur on at least 5% of instances, plurality membership covaries negatively with offline validity on those instances, and the replicator-covariance ratio S(MAJ)/S(GOLD) over instances with mixed validity is below 0.5.
- C-0137 (parked): On the 2,596 OR word problems with gpt-oss-120b, running PHP with the corrected answer reader in the loop instead of the old reader at the same seeds changes population utility by less than 0.5 units, because the readers disagree on about 1% of base reads, while benchmark gold defects (about half of sampled one-attempt errors) dominate the uncertainty of any OR contrast.
- C-0149 (parked): On MathConstruct OWN-EF attempts by gpt-oss-120b in the no-check setting, submitted answers are boxed strings printed by the session's own code, mostly after a benchmark format-parser check (with acceptance also after two failed format retries and with fallback to final-channel text or the last submission), so a reference-free canonical-object reader raises the ASC-2 agreement-stop rate by less than 0.05 over whitespace-stripped text equality; this is a claim about that reader contrast only and does not assert that text equality identifies equivalent constructions.
- C-0156 (parked): On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 higher than the same reward computed with a coercing public-schema reader, while neither contrast is materially negative; the proposed explanation, that reference shape rejects malformed and mostly invalid answers, is reported by manifest stratum and is not part of the prediction.
- C-0157 (parked): On E-0102's fresh Qwen3-4B MathConstruct panel, restricted to attempts parsed by both readers, the benchmark parser's reference primitive type and list-depth coercion merge answers that the public-schema reader keeps apart, so its majority partition is a coarsening of the public-schema partition and differs from it on at least 5% of instances with two or more commonly parsed attempts.
- C-0162 (parked): On E-0102's 64-instance Qwen3-4B MathConstruct panel, at a fixed publicly derived answer schema, most rows whose parse status differs between the benchmark parser and a validating public-schema reader stop differing when the public-schema reader instead applies the benchmark's own coercion code, so those disagreements are sensitive to the comparator's operation; a smaller share is read only as residual disagreement between the reference-shaped parser and the public reader, attributed by manifest stratum, not as proof that public text lacks the information.
- C-0163 (parked): On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 lower than the same reward computed with a coercing public-schema reader, while neither contrast is materially positive; explicit schema conflicts and parameter-induced schema changes are candidate attributions reported separately, not part of the prediction.

## Model usage

- Running and auditing: Claude 5 calls · ≈$0.50 · 623.8k tok | Codex 4 calls (6-astra 4) · 176.4k fresh of 976.7k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$2.44 · 2.80M tok | Codex 1 calls (6-astra 1) · 72.4k fresh of 631.6k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
