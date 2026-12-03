# S1 diagnose — main thread (Part A, standard no-check setting): proposals for C-0085, C-0088 and C-0048

## Summary

I re-read the ledger and the previous synthesis, which was E-0053: a 40-problem "calibration" pilot comparing hinted and fresh Euler attempts. It has two problems.

- **Its main outputs can be computed for free.** It was meant to measure the discordance rate q and the within-problem correlation ρ. Under the null hypothesis that the hint has no effect, the hinted, placebo and fresh attempts are exchangeable draws given the problem. Then ρ is exactly 0, and q equals the fresh-pair discordance 2·E[p(1−p)], which the six stored S0 seeds already give at zero GPU.
- **It cannot discriminate anything.** With q = 0.20 its minimum detectable effect (MDE) is about 16 accuracy points, against a historical contrast of 7.6 points. [INFER]

I therefore propose one discriminating fresh experiment and one zero-GPU audit that must come first:

1. **MATCH-3**, a matched three-arm Euler panel. Each stored first attempt A1 gets a fresh attempt F, a PHP-hinted attempt H and a placebo-hinted attempt P. The arms are scored by A1 state, and the MDE is computed from stored rows before any GPU is used. The four explanations of the hinted-Euler contrast predict different sign patterns.
2. **GOLD-MODAL**, a zero-GPU audit of the stored Euler labels. It is cheap and required by rule 14 (audit the grader before attributing gains). It only tests the label half of C-0048, and my prior that it finds defects is low.

I am fairly confident the design logic is right. I am not confident about cost: the ledger has no measured gpt-oss-120b throughput (gpu_h_used = 0.0). [OBS:STATE.yaml]

---

## What the stored record already says (descriptive, recorded labels and recorded tokens only)

| Quantity (Euler, 170 problems, stored S0 seeds 1–6) | Value | Source |
|---|---|---|
| ONE (one attempt), averaged over six rotations | 51.5% at 10.50k tokens | [OBS:experiment/results/report.json] |
| ASC-2 (adaptive self-consistency, up to 3 attempts) | 54.8% at 27.20k tokens | [OBS:experiment/results/report.json] |
| PHP (Progressive-Hint Prompting, seed 73 on the seed-5 base) vs ONE on seed 5 | 59.4% at 23.54k vs 51.8% at 9.99k (+7.6 points, unaudited, different execution period) | [OBS:experiment/results/report.json] |
| Finish reasons of 1,020 stored attempts | 783 submitted, 233 stopped without submitting, 4 hit the length limit | [OBS:experiment/results/inventory.json] |
| Generated tokens per attempt (10th / 50th / 90th percentile, max) | 1,152 / 9,436 / 21,378 / 38,000 | [OBS:experiment/results/inventory.json] |
| Stored logprobs | none (0 attempts) | [OBS:experiment/results/inventory.json] |

There is also a reader asymmetry no ledger entry records:

- PHP scores a hinted round only when its finish reason is `submitted`; otherwise the round's answer is empty and PHP falls back. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py:39]
- The base answer and the E-0049 ONE reader take the final text whatever the finish reason. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py:22] [OBS:experiment/results/euler_identification_diagnostic.py]
- So the historical PHP-minus-ONE contrast used different readers for its two sides. This is a concrete instance of the evaluation distortion in C-0048: recorded grades differ from a single consistent grade. Since PHP's rounds are the stricter side, it more likely understates PHP than inflates it. [INFER]

If unsubmitted attempts score zero, the conditional accuracy given submission is κ_F ≈ 0.515 / 0.768 ≈ 0.67. That is approximate: the ONE reader also credits some unsubmitted final text, and step 0 below recomputes it exactly. [INFER]

---

## Proposal 1 (top): MATCH-3, a matched hint-content × hint-presence panel on Euler

### 1. Targets
- **C-0085** (open question): does a hinted second attempt differ from a fresh one through termination, through preserving the first answer, or only through evaluation artefacts?
- **C-0088** (hypothesis): the historical hinted-versus-fresh contrast comes entirely from different execution conditions, so it is zero once conditions are matched.
- **C-0048** (hypothesis): grading or cost-accounting errors inflate apparent headroom. MATCH-3 covers the cost half: fresh logging measures retry and failed-call tokens that stored rows never recorded. [OBS:experiment/exec_stdout.md]

### 2. Design and measurements

**Population and first attempts.** All 170 Euler problems (sets `euler` and `eulert`). The stored S0 attempts from seeds {5, 1, 2, 3} serve as first attempts A1, so m = 4 first attempts per problem and no A1 is generated.

Seed 5 is included on purpose: it is the base that historical PHP used. Its H arm is therefore an exact re-run of historical PHP round 1 under current conditions.

**Fresh arms.** Each A1 gets three fresh single attempts with the same checkpoint, sampler, tool limits and harness (the tir_submit S0 arm, 38k-token cap, 60-second tool timeout), reset sessions and randomized arm order:

| Arm | Prompt |
|---|---|
| F (fresh) | original task prompt, byte-identical |
| H (PHP hint) | task + `(Hint: The answer is near to {A1 answer})`, or `unknown` if A1 has no parsable answer |
| P (placebo hint) | task + the same sentence with a placebo number: a uniform random number in A1's answer format (same digit count, same decimal places), redrawn if it equals the A1 answer or the gold answer. If A1 has no answer, an 8-digit integer. |

The hint sentence is the existing PHP template. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py:14]

**First-attempt strata.** C = submitted and correct; W = submitted and wrong; N = no parsable submitted answer.

**Traces logged for every attempt:**
- full raw outputs, not truncated (this fixes the 300-character censoring found in E-0049);
- finish reason, submission flag, tokens to first submit, total generated tokens, and failed or retried calls with their tokens;
- tool-call count, and whether the submitted value appears in the full tool outputs (execution provenance);
- whether the answer equals the hint number;
- top-5 logprobs, so that DeepConf-style tail confidence can be computed (Deep Think with Confidence, arXiv:2508.15260; listed as verified in refs.jsonl but not re-checked this session).

**Readers.** The primary reader accepts submitted answers only, for every arm and for A1. The secondary reader accepts any parsable final answer. Both are always reported, and the gap between them is itself an evaluation-validity endpoint.

**Mathematical model.** For an arm T, write σ_T = P(submit), κ_T = P(correct | submit), and accuracy a_T = σ_T·κ_T under the primary reader. The exact identity is

  a_T − a_F = (σ_T − σ_F)·κ_F + σ_T·(κ_T − κ_F),

with a termination channel and a conditional-accuracy channel. Each contrast also decomposes over strata: Δ = Σ_z π_z·Δ_z for z ∈ {C, W, N}.

The **drift accounting identity** connects the historical contrast to the matched one. On seed-5 first attempts:

  (H_hist − F_stored) = (H_hist − H_fresh) + (H_fresh − F_fresh) + (F_fresh − F_stored).

All four terms are measurable. Here F_stored is the stored fresh attempts on the same problems from seeds other than 5. C-0088 says the middle term is zero, so the historical contrast must then equal the sum of the two drift terms. [INFER]

**Contrasts.** The primary contrasts are Δ_{P−F} (effect of a hint sentence without the first answer's content) and Δ_{H−P} (effect of the first answer's content), Holm-corrected. Secondary contrasts are reported per stratum, together with the two drift terms. [INFER]

### 3. Predictions under each competing hypothesis

| Hypothesis | Δ_{P−F} | Δ_{H−P} | By stratum | Termination channel | Drift terms |
|---|---|---|---|---|---|
| **EXEC** (C-0088: execution confounding) | 0 | 0 | 0 in every stratum | Δσ = 0 | Their sum equals the historical H_hist − F_stored |
| **TERM** (the hint sentence changes submission or stopping, not computation) | > 0 | 0 | Largest where F often fails to submit | Δσ_{P−F} > 0 and Δa_{P−F} = κ_m·Δσ with 0 ≤ κ_m ≤ κ_F ≈ 0.67; κ_P = κ_F if marginal submitters are typical | Not constrained |
| **PRES** (the hint preserves a correct first answer) | ≈ 0 | > 0 in C, ≤ 0 in W (anchoring on a wrong answer); pooled sign set by π_C vs π_W | H's answer equals A1 more often in C than P's does | Conditional-accuracy channel dominates | Not constrained |
| **RESCUE** (seeing its own wrong answer triggers re-checking) | ≈ 0 | > 0 in W | Rescue r_H > r_P among W | Conditional-accuracy channel; H uses more tokens and tool calls in W | Not constrained |
| **EVAL** (C-0048: label artefacts) | Recorded ≠ audited | Recorded ≠ audited | Flips concentrate in discordant arm pairs | — | — |

TERM gives a derived quantitative falsifier, not just a sign:

- Δa_{P−F} > κ_F·Δσ_{P−F} + MDE refutes TERM, because the gain is larger than extra submissions can explain.
- Δa_{P−F} ≥ MDE with Δσ_{P−F} ≈ 0 also refutes TERM.

These hypotheses are not mutually exclusive. The design separates their channels, but a mixture shows up as a combination of these patterns. [INFER]

This is **not** a revival of G-0006 (the graveyard entry that retired hint adoption as a closeness-based or adoption-only mixture mechanism). The design fits no mixture model and no closeness gradient. The placebo arm is a control for the prompt suffix. The earlier near/extreme/no-hint contrasts (C-0014) were imprecise, not falsified. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/INDEX.md]

### 4. Smallest setup, with a prospective MDE (fixes the previous fatal flaw)

**Step 0 (0 GPU, on gpu-server where the NAS rows are mounted; they are not reachable from this host).** From the stored seeds 1–6, compute:

- the unbiased per-problem fresh-pair discordance, 2·k_i(6−k_i)/30, where k_i is the number of correct seeds on problem i, and its mean q̂;
- the stratum shares π_C, π_W, π_N on seeds {5, 1, 2, 3};
- the conditional accuracy κ̂_F.

**Why the null MDE has this form.** Under the null, F, H and P are independent draws given the problem and do not depend on A1. So the per-problem mean difference over m first attempts has variance q/m, with no between-repetition correlation. That gives

  MDE = 2.80·√(q / (m·n)), with n = 170.

The live estimate also uses a problem-clustered bootstrap. [INFER]

| q | m = 2 | m = 3 | m = 4 | m = 6 |
|---|---|---|---|---|
| 0.10 | 4.8 points | 3.9 points | 3.4 points | 2.8 points |
| 0.15 | 5.9 points | 4.8 points | 4.2 points | 3.4 points |
| 0.20 | 6.8 points | 5.5 points | 4.8 points | 3.9 points |
| 0.25 | 7.6 points | 6.2 points | 5.4 points | 4.4 points |

**Why 5 points is the effect size that matters.**
- H, P and F each cost about one attempt (about 10.5k tokens, roughly 5.25 utility units). At matched tokens, an accuracy contrast of x points is x utility units.
- So a 5-point hint-versus-fresh difference is enough to reorder the Euler second-attempt policies against ASC-2.
- Under TERM, a plausible Δσ ≈ 0.10–0.13 gives Δa ≈ 6.7–8.7 points. That plausibility is an assumption. [SPEC]

**Launch gate.** Launch only if the step-0 MDE at m = 4 is ≤ 5.0 points. If it is larger, use m = 6 (adding seeds 4 and 6) if the budget allows; otherwise do not run, and redesign.

**Effects this panel cannot resolve.** True effects of 2–4 points, including the 2.0-utility-unit useful threshold, would come out **imprecise**. I say so in advance rather than claim otherwise. [INFER]

### 5. Known-answer and sanity checks
1. **Positive control for the hint channel.** On 30 W-stratum first attempts, hint the gold answer. If the instrument reads hints, accuracy should be at least 0.85; below that, the H arm is invalid. These 30 attempts are charged to the budget, excluded from every estimate, and are not a method or a no-check result.
2. **Reader reproduction.** The experiment's secondary reader reproduces the stored ONE rotation accuracy (51.47%) exactly. The primary reader's value is reported next to it.
3. **Token reconciliation.** On the first 60 attempts, per-call token totals must equal the server usage counts. Any mismatch stops generation.
4. **Synthetic fixtures** run through the production analysis code:
   - a planted Δσ = 0.10 with κ_m = 0.67 is recovered as Δa ≈ 6.7 within its interval;
   - planted preservation-only and rescue-only cases show up in the right stratum;
   - empty strata return "undefined".
5. **Placebo checks.** The placebo never equals the A1 answer or the gold answer, and prompt bytes are verified for every arm.

### 6. Cost
- **Generation:** 170 × 4 × 3 + 30 = 2,070 attempts, about 22M generated tokens at the stored mean. [INFER]
- **GPU-hours: unknown.** No throughput has been measured. My guess is 6–12 GPU-hours. [SPEC]
- **Cap and reduction rule.** Hard cap 16 GPU-hours, with the per-experiment cap enforced by a watchdog. The rule is fixed in advance and does not look at outcomes: throughput is measured on the first 60 attempts. If the projected total exceeds 16 GPU-hours, drop first-attempt seeds in the frozen order 3, 2, 1 (seed 5 last) and report the MDE for the resulting m from the table. If m < 2 would be needed, stop and record the experiment as infeasible at this budget.
- **Infrastructure:** gpu-server, run through the job wrapper (`python -m rloop job` or a wrapper that writes jobs.jsonl). Sandboxes and GPU memory are cleaned up in code.
- **Evaluation first (rule 14).** Before attributing any contrast, Claude runs a blinded audit of 30 arm-discordant and 30 concordant pairs. Every problem where at least 3 fresh attempts agree on the same non-gold answer also gets a gold re-check.

### 7. What each outcome changes in the ledger, and which stage follows

| Outcome | Ledger change | Next stage |
|---|---|---|
| TERM pattern holds (Δ_{P−F} ≥ MDE, Δ_{H−P} inside ±MDE, κ-ratio inside [0, κ_F]) | C-0088 refuted for the matched panel. New claim C-0096 (the PHP hint sentence acts through submission and termination). C-0085 answered. Also report to thread T01, which owns C-0073 (termination explains shortness). | S3: a termination-process model, e.g. a stop-without-submit hazard, and a method derived from it |
| PRES or RESCUE pattern (Δ_{H−P} non-zero in its predicted stratum) | C-0085 answered by stratum. Preservation cannot beat ONE within stratum C, so any Euler gain over ONE must come from W or N. New claim recording the sign pattern. | S3 |
| Every contrast within ±MDE | C-0088 compatible but not established; effects of at least the MDE are excluded. The historical PHP advantage on Euler is not reproduced under matched conditions. The Euler PHP baseline is re-measured and the "Euler gap" is recomputed. | S2 |
| Large drift (|F_fresh − F_stored| or |H_hist − H_fresh| ≥ MDE) | Execution conditions have shifted. Every stored-versus-fresh comparison in the ledger, including the 55.5% hindsight figure and the PHP seed-5 result, is flagged for re-measurement. | Recalibrate the S0 baselines |
| Audit flips the recorded contrast | C-0048 gains direct support on this panel. Corrected numbers replace recorded ones. | S1 repeat with the corrected reader |
| Instrument or budget failure | Recorded as infeasible; no claim change. | Stop |

The same fully logged traces also give threads T03 (C-0093 and C-0094, Euler trace signals and label errors) and T04 (C-0050, provenance censoring) uncensored data. None of their claims is decided here.

---

## Proposal 2: GOLD-MODAL, a zero-GPU audit of stored Euler labels

### 1. Targets
- **C-0048** (label half): grader or gold errors concentrate in discordant pairs and inflate headroom.
- **C-0094**: grader or gold-answer errors in Euler discordant pairs make the trace signal look stronger than it is.
- It is also the rule-14 prerequisite for every Euler attribution.

### 2. Measurements, on stored seeds 1–6
- **Modal-wrong set M.** Problems where at least 3 stored attempts submit the same normalized non-gold answer. Repeated identical wrong answers are the usual signature of answer-key errors. The response-pattern statistics in *Fantastic Bugs and Where to Find Them in AI Benchmarks* (arXiv:2511.16842, verified this session) flag the same three categories: ambiguous items, wrong answer keys and grading issues.
- **Independent re-derivation for every problem in M.** Claude writes reference code and runs it on Slurm CPU. Separately, Claude checks statement fidelity between the `euler` and `eulert` versions.
- **Near-miss classes** among recorded-wrong submitted answers: rounding or format, an omitted modulus, range bounds off by one.
- **Reader disagreement count:** attempts where the submitted-only and any-final readers give different grades.
- **Defect rates** in discordant versus concordant problems, and the C-0042 hindsight headroom recomputed with corrected labels. C-0042 records recorded-label hindsight headroom above 2.0 utility units on Euler, OR and MathConstruct.

### 3. Predictions
| | C-0048 / C-0094 true on Euler | False |
|---|---|---|
| Defect rate, discordant vs concordant | Discordant higher | Equal or both ≈ 0 |
| Corrected hindsight headroom H_2 | Falls by enough to cross 2.0 utility units | Unchanged within rounding |
| Within-pair signal rates | Shift as r_obs = 0.5 + (1 − 2δ)(r* − 0.5), where δ is the flip rate | Unchanged |

My prior favours "false". In E-0049, every gold that could be recomputed (pe11, pe72, pe97, pe134, pe315, pe323, pe351, pe429) matched its recorded gold. The hard problems were left unresolved, not refuted. [OBS:experiment/results/corrections.jsonl]

### 4–6. Setup, sanity check, cost
- **Setup:** stored rows only, run on gpu-server (the NAS path is not mounted here).
- **Known-answer check:** 5 planted gold swaps in a blinded copy must be found, at least 4 of 5.
- **Cost:** 0 GPU-hours, at most 8 CPU-hours, plus Claude's labelling time.

### 7. Ledger and stage
- **Zero defects in M:** the Euler label half of C-0048 is bounded at a defect rate of 3/|M| or less (the rule of three). C-0094 is answered by an upper bound, not "no flips". The cost half of C-0048 stays open for Proposal 1.
- **Defects found:** corrections.jsonl is updated, and the C-0042 headroom and E-0040 within-pair rates are recomputed. E-0040 is the within-discordant-pair trace-signal analysis. If headroom falls below 2.0 utility units, the main thread returns to S2.
- **Scheduling:** this runs in parallel with step 0 of Proposal 1.

---

## Dropped candidates
- **E-0053, the 40-problem calibration pilot.** Under the null its planning quantities are computable at zero GPU (q from stored seeds, ρ = 0 by exchangeability). Its own MDE, about 16 points at q = 0.20 and m = 2, cannot separate any of the hypotheses above. [INFER]
- **A cross-tab of historical PHP rows by first-attempt state.** Every hypothesis in the table predicts some concentration pattern there, but execution period is confounded with arm, so it cannot separate EXEC from the others. Its descriptive version is folded into step 0 of Proposal 1 at no cost. [INFER]

## Why the top proposal beats the others
- **Information.** MATCH-3 is the only design in which the four explanations of the Euler hint contrast predict *different* signs. The placebo arm separates hint presence from hint content, the strata separate preservation from rescue, and the drift identity tests C-0088's execution claim directly.
- **Power.** Its MDE is fixed before launch from stored data and has a gate, which answers the fatal objection against the previous synthesis.
- **New data.** It produces the first fully logged, uncensored Euler traces, which three other threads also need. That follows the 12-03 directive to prefer fresh generation with full logging.
- **Trade-off.** GOLD-MODAL is cheaper but has a low prior of finding anything and tests only the label half of C-0048. It is the right zero-GPU companion, not the main bet.
- **Cost risk.** The main risk for MATCH-3 is cost, which is unmeasured. The seed-drop rule, fixed in advance, keeps it inside 16 GPU-hours or marks it infeasible.

Sources:
- [Progressive-Hint Prompting Improves Reasoning in Large Language Models (arXiv:2304.09797)](https://arxiv.org/abs/2304.09797v6)
- [Fantastic Bugs and Where to Find Them in AI Benchmarks (arXiv:2511.16842)](https://arxiv.org/abs/2511.16842v1)