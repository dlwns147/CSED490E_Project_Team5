# Preregistration — Reveal a computed value before program revision

For an existing numerical problem with an explicit computed case split, run one model-written branching program, then compare two continuations that can write a new answer program. A gain over the masked continuation identifies a contribution from the returned value. A gain over the measured baseline frontier determines whether the intervention is worth confirming.

- Type: discriminative
- Tier: pilot, Part A, standard no-check setting
- Target claims: C-0275 (intermediate results improve program revision)
- Code change: new
- Depends on: none
- Actions: win → design a confirmation on a fresh problem family with the complete Part A baseline suite; kill → retire this reveal policy at the registered budget and use the trace audit to identify which prediction failed.
- Retry because: The prior reveal draft was never queued. E-0152, the separate routing experiment, lost its cost bracket and changed its answer reader after generation. The new contrast uses a measured single-program policy that is affordable by construction and freezes one submission grammar before smoke. [OBS:experiment/exec_stdout.md]
- Rival mechanism: Extra deliberation may improve both continuations over immediate submission, or the initial code may already implement the case split. Both predict zero revealed-minus-masked accuracy on the same first programs with equal continuation opportunities. The information hypothesis predicts a positive difference both at native cost and at equal mean tokens.
- Threshold basis: Retain the existing 15-percentage-point frontier threshold at 8,192 charged tokens per problem. Roughly one extra correct answer per seven eligible problems is the investment threshold for confirming a specialized policy with unknown coverage. The mechanism threshold is zero. A near-zero mechanism estimate can remain imprecise even when the frontier contrast rules out a deployment-sized gain. [OBS:knowledge/claims.jsonl] [INFER]
- Size: Use 90–110 independent, deduplicated evaluation problem clusters and two fresh seeds per cluster. At planning \(s_D=0.40\) accuracy units, 90 clusters give \(2.80s_D/\sqrt n=11.8\) percentage points and about 13.7 points with the three-contrast multiplicity adjustment. Freeze \(s_D^*=\max(0.40,\max_j\sqrt{10}\,\mathrm{SE}_{\mathrm{boot},j})\) from the ten development clusters. Use \(n=\max(90,\lceil(3.24s_D^*/0.14)^2\rceil)\). Stop if that exceeds 110, the eligible supply, or the runtime cap. These are planning assumptions. [INFER]
- Inputs: `~/SJ/POSTECH/nlp_data/aime/aime.csv`, `E-0152/inputs/manifest.json`, `E-0152/code/e0152_run.py`, `E-0152/code/e0152_common.py`, `E-0152/code/e0152_tirtool.py`, `E-0152/code/e0152_lane.sh`, `E-0152/results/model_provenance.json`, `~/SJ/POSTECH/nlp/poc/start_server.sh`, `/SSD/huggingface/openai/gpt-oss-20b` (checkpoint on gpu-server, verified in the earlier lane log and fingerprinted again before smoke). The archived manifest excludes previous problem IDs. [OBS:experiment/results/logs_txt/20261204-222049_d00313_full.txt]
- Start from: `E-0152/code/e0152_run.py` for Harmony request and tool-loop handling and `E-0152/code/e0152_lane.sh` for server launch and cleanup. Build the new fork, manifest, cost ledger, and analysis in the queued experiment directory.
- One-item command: `bash experiments/<this E-id>/code/reveal_lane.sh smoke`
- Expected fields: `unit`, `split`, `seed`, `arm`, eligibility reason, shared program and execution hashes, value or mask status, explicit submission, offline correctness, request-level usage and provenance, token IDs and log probabilities, interpreter events, finish reason, and failure class.
- Question: Does revealing the computed value raise accuracy over masked revision and over ordinary solvers and their mixtures at the registered budget?

## Machine-readable predictions

```predictions
- {claim: C-0275, role: win, metric: frontier_gain_accuracy, group: revealed, direction: above, threshold: 0.15, p: 0.25, why: "The revealed policy clears the investment threshold against the strongest measured mixture affordable at 8,192 charged tokens per problem."}
- {claim: C-0275, role: win, metric: frontier_gain_lb95, group: revealed, direction: above, threshold: 0.0, p: 0.40, why: "The simultaneous interval supports positive frontier gain."}
- {claim: C-0275, role: win, metric: matched_reveal_minus_mask_lb95, group: revealed, direction: above, threshold: 0.0, p: 0.35, why: "Revealing the value improves accuracy at equal mean charged tokens."}
- {claim: C-0275, role: win, metric: native_reveal_minus_mask_lb95, group: revealed, direction: above, threshold: 0.0, p: 0.40, why: "The same-program contrast is positive before differences in mixture weights can influence it."}
- {claim: C-0275, role: kill, metric: frontier_gain_ub95, group: revealed, direction: below, threshold: 0.15, p: 0.48, why: "The simultaneous interval excludes the gain needed to confirm the policy at the registered budget."}
- {claim: C-0275, role: kill, metric: matched_reveal_minus_mask_ub95, group: revealed, direction: below, threshold: 0.0, p: 0.08, why: "The simultaneous interval excludes a positive contribution from revealing the value at equal mean cost."}
```

## Hypotheses under test & predictions

Let \(q\) be the error rate of immediate submission. For continuation \(j\), let \(r_j\) be its repair rate among incorrect immediate submissions and \(h_j\) its regression rate among correct ones. By conditioning on immediate correctness, the native reveal-minus-mask gap is \(q(r_R-r_M)-(1-q)(h_R-h_M)\). When there is no usable scalar, both policies submit the original program’s answer, so those units contribute zero to the gap. Even perfect revision can add at most the probability of a wrong immediate submission with a usable scalar. [INFER]

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0275 (intermediate results improve program revision) | Reveal gains 15 points over the frontier at the registered budget and beats masking both natively and at equal cost. | Another generation turn can help both arms, while the native reveal-minus-mask gap remains zero. A positive information effect can also be too small to clear the frontier threshold. |

## Design

- **Model and data.** Use gpt-oss-20b on existing AIME integer-answer problems. Claude screens statements without gold answers or model outputs. Require a scalar or category that must be computed from the instance and an explicit statement-defined split into different mathematical obligations. Exclude branches decided directly from the stated inputs. Exclude prior manifest items and near duplicates, assign entire contest years to one split, and freeze eligibility reasons and the seeded selection order. The smoke seed is 6200. Development and evaluation use paired fresh seeds 6201 and 6202 on disjoint problem clusters.
- **Manipulation.** Generate one program that computes a case value and implements the full branch logic. Execute it once. Immediate submission \(S\) renders the program’s designated answer field deterministically and has a hard 4,096-token total cap. The two continuations receive the identical first-program trace and execution status, with the program’s submitted answer and unrelated execution output withheld. Feed one continuation the bounded, typed case value and the other a neutral mask with the same token count and position. Each can generate and execute one new answer program under the same caps. A missing case value returns \(S\) in both arms. The interpreter computes values and answers. Gold answers and judgments stay offline.
- **Measured baselines and matching.** Measure \(S\), medium-effort text-only, ordinary code-allowed, and a Python-only adaptation of the MathArena code-forced policy on the same units and seeds. Give the latter three policies 4,096- and 16,384-token total-cap variants with up to 20 calls in tool-enabled arms. Freeze the policy set. The baseline frontier at \(B=8{,}192\) is the highest mean accuracy over their mixtures with mean cost at most \(B\). Evaluate reveal at \(B\), mixing it with \(S\) by cost alone when necessary. If reveal spends less than \(B\), report the baseline frontier at its actual cost as well. For the mechanism comparison, match both continuations exactly at \(b=\min(B,\bar T_R,\bar T_M)\), mixing each with \(S\) by cost alone. For \(j\) with \(\bar T_j>\bar T_S\), use continuation probability \((b-\bar T_S)/(\bar T_j-\bar T_S)\); use the native arm when its cost already equals \(b\). Since each continuation includes the full cost of \(S\), matching remains defined with a single dominating baseline. [INFER]
- **Preflight.** Screen for enough clusters before GPU allocation. Smoke one or two development items and dry-run ten with both seeds. Before unlocking evaluation, log all three paired minimum detectable effects, the repair ceiling, and end-to-end throughput. Stop if the estimated net effects on development are smaller than the corresponding detectable effects, the optimistic repair ceiling cannot clear the frontier threshold, or the projected total exceeds the budget. Preserve an infeasible report with the failed gate.
- **Known-answer test and grading.** A computed parity fixture must branch correctly and expose the value only in the revealed continuation. A budget fixture with \(S=(4{,}000,0.50)\), reveal \(=(12{,}000,0.90)\), mask \(=(8{,}000,0.60)\), and a single dominating rival \(=(4{,}000,0.65)\) must return matched reveal-minus-mask \(0.10\) and frontier gain \(0.05\) within \(10^{-9}\). Lock the offline reader to a single boxed integer in a complete final message or a standalone integer occupying the entire complete final message. Ignore analysis, unmarked interpreter output, ambiguous multiple submissions, and incomplete final frames. Audit up to 20 seed-fixed, arm-blinded disagreement clusters for statement, gold and parser defects. A decision must survive bounds over unresolved audit labels.

## Metrics

- **Primary.** Report frontier gain at \(B\), reveal-minus-mask at equal cost, and native reveal-minus-mask. Resample problem clusters with both seeds and all arms together in 10,000 fixed-seed bootstrap replicates. Recompute costs, mixture weights, and the frontier in every replicate. Use Bonferroni-adjusted two-sided intervals for 95% simultaneous coverage across the three contrasts. Publish the joint accuracy–cost points and sensitivity to frontier ties and unresolved scores.
- **Secondary.** Report per-arm accuracy and model input plus output tokens, repeated context and tool returns included once per request through usage. Charge full prefix costs to each policy and preserve request-level records for any failed or retried calls. Also report active parameters times tokens, execution time, calls, answer-format failures, first mathematical error on audited traces, provenance, log probabilities, and finish and truncation rates. The recent Part A baseline suite remains a confirmation requirement.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All win rows pass and the result survives audit | Returned information improves revision and clears the budgeted investment threshold on the eligible AIME panel. | Remains hypothesized at pilot tier. | A, then P for confirmation design. |
| Either kill row passes and survives audit | The corresponding registered prediction fails at the tested budget or cost match. | Remains hypothesized at pilot tier. | A to record the result and retire the tested policy. |
| Neither decision resolves | The pilot is imprecise at the registered thresholds. | None. | A to report the bounds. |
| Eligibility, precision, accounting, fixtures or runtime gate fails | The registered contrast is infeasible. | None. | D only if a concrete repair is available. |

## Budget

- Max GPU-hours: 2.0, including smoke, dry run, server startup and cleanup.
- Max wall-clock: 3 hours after resource allocation.
- Use the tracked experiment job wrapper and retain request and interpreter logs alongside `jobs.jsonl`.

## Pseudocode

```text
screen existing statements and freeze eligible splits
fingerprint inputs and validate grading, masking and costs on fixtures
smoke the full pipeline and dry-run ten development clusters
lock the precision, runtime and repair-ceiling certificate
generate all arms on identical held-out clusters and paired seeds
audit blinded disagreements and reconcile all charges
bootstrap the registered mixture contrasts and write decision metrics
```
