# Preregistration — Verify the supply of computed case splits

Before generating model answers, establish whether an existing numerical benchmark can supply enough independent problems whose statements require computing a value to choose between distinct mathematical obligations. A verified panel warrants sizing a fresh model experiment. A bounded shortfall warrants parking this eligibility-based design.

- Type: diagnostic
- Target claims: none (the result informs whether to test C-0275, intermediate results improve program revision)
- Code change: new
- Depends on: none
- Actions: win → freeze the qualified panel and design the paired reveal experiment with a fresh development power and runtime gate; kill → park the current reveal design for the screened sources and release its GPU allocation
- Retry because: E-0156 (the AIME reveal experiment) stopped before generation. The redesign checks additional existing benchmarks, reads sampled statements in full, and uses explicit bounds for unresolved and unread cases.
- Rival mechanism: Conditional wording can express ordinary constraints, a rule applied directly to stated inputs, or recursion. Those mechanisms predict few confirmed computed case splits even when keyword matches are frequent.
- Threshold basis: The original decision requires at least 90 independent evaluation clusters and 10 disjoint development clusters in one benchmark. At the prior planning spread of 0.40 accuracy units, 90 evaluation clusters give an unadjusted paired minimum detectable effect of about 11.8 percentage points by \(2.80s_D/\sqrt n\), before the multiple-comparison adjustment and a fresh estimate of paired noise. Eligibility counts alone cannot certify power.
- Size: Use deduplicated problem clusters as the units. In each of five benchmarks, sample up to 60 evaluation and 20 development representatives uniformly without replacement. Allow up to 80 additional full reads across all benchmarks to verify a promising manifest. Exact finite-population bounds govern the supply decision. No solving seeds are used.
- Inputs: `E-0156/inputs/pool.json`, `E-0152/inputs/manifest.json`, `~/SJ/POSTECH/nlp_data/compute/euler_dev.json`, `~/SJ/POSTECH/nlp_data/compute/euler_test.json`, `~/SJ/POSTECH/nlp_data/optmath_train/sirl_dl/repo/test_data/MAMO_EasyLP_fixed.jsonl`, `~/SJ/POSTECH/nlp_data/optmath_train/optiguide_dl/optimind/data/optimind_cleaned_classified_mamo_complex.csv`, `~/SJ/POSTECH/nlp_data/optmath_train/optiguide_dl/optimind/data/optimind_cleaned_classified_optmath.csv`, `~/SJ/POSTECH/nlp_data/optmath_train/optiguide_dl/optimind/data/optimind_cleaned_classified_industryor.csv`.
- Start from: none
- One-item command: none
- Expected fields: benchmark, cluster ID, split, sample phase, eligibility label, discriminator and both obligations for positives, exclusion reason for negatives, and input fingerprints.
- Question: Can one existing benchmark furnish 90 eligible evaluation clusters and 10 eligible development clusters under the original eligibility rule?

## Machine-readable predictions

```predictions
- {claim: C-0275, metric: panel_ready, group: supply, direction: above, threshold: 0.5, why: "At least one benchmark provides 90 verified evaluation clusters and 10 separate verified development clusters."}
- {claim: C-0275, metric: panel_ruled_out, group: supply, direction: above, threshold: 0.5, why: "Every screened benchmark has at least one split whose eligible supply is bounded below the required count."}
```

## Hypotheses under test & predictions

| Feasibility proposition | Prediction |
|---|---|
| An existing benchmark can support the reveal experiment | One benchmark yields a frozen manifest of at least 90 evaluation clusters and 10 development clusters that pass full-statement review. |
| The eligible cases are too scarce in these sources | Every benchmark's upper supply bound falls below its requirement in at least one split. |

## Design

- **Population and controls.** Use the existing AIME pool, Project Euler, MAMO, OptMATH and IndustryOR. Use the archived AIME year split and official Euler split. For the operations research benchmarks, hash source-template groups into development or evaluation before review, with one fifth assigned to development. Cluster exact duplicates and statements linked by at least 0.8 Jaccard similarity on normalized word trigrams. Keep source-template groups together where identified. Drop clusters spanning fixed splits or overlapping the earlier routing manifest. Freeze one representative per cluster. The scope is existing scalar numerical tasks in these five sources.
- **Screen.** Claude reads complete statements with reference answers, solutions and model outputs withheld. A positive must identify a quantity that requires computation and two explicit, distinct answer-relevant obligations selected by its value. A direct input condition, an ordinary feasibility constraint or an internal recurrence step is ineligible. Mark unresolved cases separately. Recheck every proposed positive against the full statement before freezing it. Use a fixed uniform sample per split with seed `276`. Schedule the additional reads in the benchmark with the highest minimum of its confirmed evaluation and development fractions relative to their targets, breaking ties by benchmark name. Conditional vocabulary may order those additional reads and never establishes a negative label.
- **Strongest simple comparator.** Compare the feasibility call with the previous keyword-assisted procedure on the same rubric. The decisive bound gives unresolved cases the benefit of eligibility. Use the additional reads only for verified lower counts and deterministic bounds.
- **Known-answer / sanity test.** Smoke on one or two real records and on fixtures. A planted case that computes a shortest-path length and explicitly asks for different quantities depending on its parity is eligible. A fixture that supplies the parity directly is ineligible. For 4 draws without replacement from 10 clusters containing 3 eligible clusters, the probability of zero hits must equal \(\binom{7}{4}/\binom{10}{4}\) within \(10^{-9}\). Verify that exported review rows contain only statements and metadata and that no cluster appears in both splits.

## Metrics

- **Primary.** For each split let \(L\) be the number of verified positives. Let \(U\) be the smaller of the deterministic upper count (all clusters except verified negatives) and, for completed fixed samples, the one-sided exact hypergeometric upper count at level \(1-0.05/10\). For the latter, count unresolved sample entries as eligible and invert \(\Pr_K(X\le x)\ge 0.05/10\) over candidate eligible totals \(K\). Publish both bounds, verified IDs and unresolved reasons by benchmark and split.
- **Secondary.** Report screening time and the gap between the verified manifest and its supply bounds. This ticket produces no solving accuracy or token estimates. Any follow-up must compare fresh same-problem accuracy and fully charged tokens for immediate submission, masked revision, revealed revision, text-only solving, ordinary code use and code-forced solving, with paired intervals against their affordable baseline mixtures.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| A single benchmark has \(L_{\rm eval}\ge90\) and \(L_{\rm dev}\ge10\). | A concrete panel exists. | None. | A, then D to size fresh generation and check repair headroom. |
| Every benchmark has \(U_{\rm eval}<90\) or \(U_{\rm dev}<10\). | The screened sources cannot supply the required panel at the stated simultaneous confidence level. | Park the current design on feasibility grounds. | A, then return the thread to gap scouting or stop it. |
| Neither condition holds at the cap. | Supply remains unresolved. | None. | A to report the bounds and defer GPU use pending a qualifying manifest. |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: 3 hours, including full-statement review. Use the tracked CPU job wrapper for the loader and analysis. Save the manifests, screening decisions and logs.

## Pseudocode

```text
load statement-only inputs and freeze clusters, splits and fixed random samples
validate fixtures and smoke on one or two real records
read fixed samples in full and record positive, negative or unresolved
compute finite-population bounds from completed fixed samples
use bounded additional reads to verify a promising panel if needed
emit split-level bounds, confirmed IDs and panel decision
```
