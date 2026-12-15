# E-0110 — fresh no-check reader panel (text vs canonical reader) on MathConstruct

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0133** (hypothesis, now hypothesized): On MathConstruct with gpt-oss-120b in the no-check setting, the stop-at-agreement baseline ASC-2 decides agreement by exact equality of whitespace-stripped boxed text, which splits one construction written in different forms, so a frozen reference-free canonical-object reader (balanced last-box extraction, frozen LaTeX normalisation and exact parsing into a type-tagged nested key, using only the attempt text) raises the full-panel agreement-stop rate by at least 0.10 and lowers ASC-2 tokens, provided the newly merged pairs are true equivalences.
- Tests **C-0134** (hypothesis, now hypothesized): On MathConstruct with gpt-oss-120b in the no-check setting, checker-valid attempts usually produce genuinely different construction objects, so even under a sound canonical reader agreement between two attempts is rare (stop rate below 0.35) while an agreed answer is correct more often than a single attempt, making agreement-based baselines weak because stopping opportunities are scarce rather than because agreement is uninformative.
- Tests **C-0135** (hypothesis, now hypothesized): On MathConstruct with gpt-oss-120b, any accuracy or token change of ASC-2 under a canonical-object reader relative to text equality arises largely from evaluation artifacts, namely merging outputs that differ in correctness or specification-level identity (hidden order, multiplicity, mis-parsed types) or changing which attempts are parsable and hence the last-parsable fallback, rather than from merging true equivalents.

## 1. What the idea changes

_No concept diagram (the S1/S6 synthesis writes one in a `concept` block)._

## 2. Prediction vs result

- **not met** [win] — stop_rate (ASC2_G vs ASC2_T) = 0.009662, predicted > 0.1 · the text reader splits identical constructions often enough to change the baseline

![stop_rate](figures/prediction-1.svg)

- **met** [kill] — stop_rate (ASC2_G vs ASC2_T) = 0.009662, predicted < 0.05 · the text reader is not what makes agreement rare

![stop_rate](figures/prediction-2.svg)

- **met** — stop_rate (ASC2_G) = 0.2403, predicted < 0.35 · agreement stays rare under a sound reader; counted only if the residual-split audit finds distinct objects

![stop_rate](figures/prediction-3.svg)

- **not met** — inequivalent_share_new_merges (ASC2_G) = 0, predicted > 0.1 · a gain built on false merges is an evaluation artifact

![inequivalent_share_new_merges](figures/prediction-4.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0136 (parked): On MathConstruct with gpt-oss-120b in the no-check setting, wrong attempts collide on degenerate answers (parsed empty objects, scalar zero, all-equal elements, or declared non-existence), so with four attempts read by a reference-free canonical reader, unparsable reads excluded, parsed empty objects included and ties broken by earliest attempt, degenerate plurality classes occur on at least 5% of instances, plurality membership covaries negatively with offline validity on those instances, and the replicator-covariance ratio S(MAJ)/S(GOLD) over instances with mixed validity is below 0.5.
- C-0137 (parked): On the 2,596 OR word problems with gpt-oss-120b, running PHP with the corrected answer reader in the loop instead of the old reader at the same seeds changes population utility by less than 0.5 units, because the readers disagree on about 1% of base reads, while benchmark gold defects (about half of sampled one-attempt errors) dominate the uncertainty of any OR contrast.
- C-0149 (parked): On MathConstruct OWN-EF attempts by gpt-oss-120b in the no-check setting, submitted answers are boxed strings printed by the session's own code, mostly after a benchmark format-parser check (with acceptance also after two failed format retries and with fallback to final-channel text or the last submission), so a reference-free canonical-object reader raises the ASC-2 agreement-stop rate by less than 0.05 over whitespace-stripped text equality; this is a claim about that reader contrast only and does not assert that text equality identifies equivalent constructions.
- C-0156 (parked): On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 higher than the same reward computed with a coercing public-schema reader, while neither contrast is materially negative; the proposed explanation, that reference shape rejects malformed and mostly invalid answers, is reported by manifest stratum and is not part of the prediction.
- C-0157 (parked): On E-0102's fresh Qwen3-4B MathConstruct panel, restricted to attempts parsed by both readers, the benchmark parser's reference primitive type and list-depth coercion merge answers that the public-schema reader keeps apart, so its majority partition is a coarsening of the public-schema partition and differs from it on at least 5% of instances with two or more commonly parsed attempts.
- C-0162 (parked): On E-0102's 64-instance Qwen3-4B MathConstruct panel, at a fixed publicly derived answer schema, most rows whose parse status differs between the benchmark parser and a validating public-schema reader stop differing when the public-schema reader instead applies the benchmark's own coercion code, so those disagreements are sensitive to the comparator's operation; a smaller share is read only as residual disagreement between the reference-shaped parser and the public reader, attributed by manifest stratum, not as proof that public text lacks the information.
- C-0163 (parked): On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 lower than the same reward computed with a coercing public-schema reader, while neither contrast is materially positive; explicit schema conflicts and parameter-induced schema changes are candidate attributions reported separately, not part of the prediction.

## Model usage

- Running and auditing: Claude 4 calls · ≈$0.22 · 219.1k tok | Codex 4 calls (6-astra 4) · 234.5k fresh of 1.43M tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$2.44 · 2.80M tok | Codex 1 calls (6-astra 1) · 72.4k fresh of 631.6k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._
