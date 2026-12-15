# Audit E-0244

## Recomputed verdict

**HOLD.** FB-1 won **0 of 15** model–task cells against the registered token-matched control hull. Thirteen cells met the futility criterion. Llama-3.1-8B on MAMO and BWOR prevented KILL because their simultaneous upper bounds reached **+1.23** and **+1.22 percentage points**, respectively, above the registered +1-point margin. No family or task met the transfer rule.

| Registered row | Recomputed value | Reference-scorer 95% interval | Decision |
|---|---:|---:|---|
| WIN if `models_generalizing > 1.5` | 0 | [0, 0] | Unmet |
| KILL if `cells_not_futile < 0.5` | 2 | [2, 2] | Unmet |

I recomputed both row values and their reference-scorer intervals. Each of the 3,480 units repeats the same experiment-wide count, so every bootstrap resample returns that count. Neither threshold falls inside those intervals. **The intervals that establish whether +1 point is within the noise are the cell bands below.** I recomputed the cell point gains from the per-problem arm accuracies and token costs, inspected the saved max-t bounds, and reapplied the locked decision rule. I did not independently regenerate the 2,000 bootstrap draws. The counts, point gains, and decisions agree with `metrics.json` and the results table. [Per-unit data](experiments/E-0244/results/per_unit.jsonl) · [Production metrics](experiments/E-0244/results/metrics.json) · [Decision table](experiments/E-0244/results/table_e0244.md)

## Per level and outputs

Each entry gives **FB-1 minus the control hull in percentage points**, followed by the inspected simultaneous lower and upper bounds. Bold entries contain the +1-point margin.

| Task | Problems per model | Gemma-3-4B | Phi-4-mini | Llama-3.1-8B |
|---|---:|---:|---:|---:|
| OptiBench | 202 | −5.94 [−8.44, −2.38] | −1.98 [−3.35, −0.03] | −0.99 [−2.22, +0.76] |
| MAMO | 656 | −2.13 [−3.61, −0.03] | −3.35 [−4.58, −1.60] | **−0.10 [−1.04, +1.23]** |
| BWOR | 82 | −0.81 [−2.03, +0.92] | 0.00 [0.00, 0.00] | **−1.22 [−2.93, +1.22]** |
| LogiOR | 92 | −1.45 [−2.98, +0.74] | −0.36 [−1.16, +0.78] | 0.00 [0.00, 0.00] |
| optc | 128 | −0.78 [−1.74, +0.59] | −0.52 [−1.30, +0.59] | −0.26 [−0.84, +0.56] |

The `by` fields are absent, so I recovered task and model from the unit IDs. Recounting the cell decisions gives **0 winning models at every task**. Non-futile cell counts are **0, 1, 1, 0, 0** in table order and **0, 0, 2** by model. All three models ran non-thinking CHEAP with the same five one-repair arms. Llama MAMO shows why the comparator matters. FB-1 gained **+1.02 points over SD-1** at 78 extra tokens, with simultaneous bounds **[−0.17, +2.45]**. SD+C-1 already reached 8.0% accuracy at 2,408 tokens, against 7.9% at 2,476 for FB-1. [Arm costs and paired differences](experiments/E-0244/results/table_e0244.md)

**Phi MAMO is strongly reader-sensitive.** CHEAP earned 130/1,968 seed-level successes (6.6%). Of its 1,838 failures, 978 were contract failures, giving the reported 53.2%. I found **724** of those 978 had a text prefix followed by a single terminal number within the production gold tolerance. Crediting just those rows would bring CHEAP to **at least 854/1,968 (43.4%)** for numerical-answer recovery. The locked prompt explicitly required the objective alone, so the 6.6% remains the applicable deployment score. [Raw MAMO outputs, seed 1](~/SJ/POSTECH/nlp_data/rloop_raw/E-0244/raw/opt_phi4mini_mamo_free_s1.jsonl) · [Seed 2](~/SJ/POSTECH/nlp_data/rloop_raw/E-0244/raw/opt_phi4mini_mamo_free_s2.jsonl) · [Seed 3](~/SJ/POSTECH/nlp_data/rloop_raw/E-0244/raw/opt_phi4mini_mamo_free_s3.jsonl)

On `mamo_easy-86`, CHEAP printed `The minimum total cost is: $92` for gold `92`. FB-1 received the offending line and the exact output contract, then printed the same line again. The fresh draw printed `Optimal objective value: 92.0`. On `mamo_easy-87`, the same style of output contained `16.0` for gold `17`, so stripping prose would still leave a wrong answer. The claim that *no repair fixes* Phi’s contract failures comes from whole-percent rounding. Exact fixes out of 978 were **4 FB-1, 0 SD-1, 4 SD+C-1, 1 SYM-C-1, and 63 RESAMPLE-1**. Phi averaged 445 CHEAP output tokens, with two length stops and zero missing code blocks in 1,968 attempts. [CHEAP examples](~/SJ/POSTECH/nlp_data/rloop_raw/E-0244/raw/opt_phi4mini_mamo_free_s1.jsonl:1) · [FB-1 repairs](~/SJ/POSTECH/nlp_data/rloop_raw/E-0244/raw/opt_phi4mini_mamo_repfb1_s1.jsonl) · [Exact fix rates](experiments/E-0244/results/metrics.json)

**Llama MAMO shows a different failure.** CHEAP earned 53/1,968 (2.7%). There were 1,476 runtime errors, 1,333 API-classified failures, zero missing code blocks, and ten length stops. The mean output was 580 tokens. On `mamo_easy-27`, the generated program called `objective.SetMaximization(False)` and Python raised `TypeError: Objective.SetMaximization() takes 1 positional argument but 2 were given`. That error appeared **459 times** across the three CHEAP seeds. A different stdout reader cannot recover an objective from those crashes. The recorded programs, model-specific server settings, and successful arithmetic probes support genuine API and formatting behavior under this harness. The stored rows retain extracted code and execution output. Exact rendered chat tokens, full assistant messages, logits, margins, and token probabilities were unavailable, so a template contribution to the failure rates remains unquantified. [Llama example](~/SJ/POSTECH/nlp_data/rloop_raw/E-0244/raw/opt_llama8b_mamo_free_s1.jsonl:1) · [Generation path](experiments/E-0244/code/gen.py) · [Smoke probes](experiments/E-0244/results/smoke/smoke.md)

The registered failure-mix rival also has a direct counterexample. API plus contract failures account for about **85%** of Llama MAMO errors and **79%** of Phi MAMO errors, against about **79%** for Qwen3-8B. On the implemented shared strata, the conditional FB-1 minus SYM-C-1 gains were **−0.39 points** for Gemma [−1.41, +0.40], **+0.09** for Phi [−0.29, +0.42], and **+0.20** for Llama [−0.74, +1.38]. I inspected these intervals. All three family-minus-Qwen intervals also include zero. The experiment supports neither mechanism transfer nor a Qwen-specific response. [Failure categories and conditional estimates](experiments/E-0244/results/table_e0244.md)

## Validity

- **PASS — coverage.** All six arms have 1,160 problem units per model, three seeds averaged per unit, across all 15 registered cells. The builder requires every triggered repair before admitting a problem. The full build reports zero missing problems.
- **PASS — production scorer.** I traced strict last-line parsing, gold tolerance, the shared CHEAP trigger, repair-answer selection, charging both calls, construction of the control hull, and its reconstruction within each bootstrap draw. The max-t implementation computes separate simultaneous one-sided bounds for superiority and futility. The paired endpoints do not establish a joint two-sided 95% band. [Reader](experiments/E-0244/code/feedback.py) · [Builder](experiments/E-0244/code/build244.py) · [Bounds](experiments/E-0244/code/build234.py)
- **PASS — fit/evaluation separation.** There is no fitted policy. Evaluation IDs select the problems, repairs receive the problem and execution feedback, and the scorer uses gold after generation. Smoke reused evaluation problems to exercise the path. I found no fitted quantity transferred from smoke to production.
- **PASS — matched baseline.** Each repair arm starts from the same problem, seed, CHEAP program, and visibility trigger. Controls include stderr, stderr plus contract, symbol plus contract, fresh draw, and CHEAP. The deployment comparison uses input plus output tokens and permits mixtures and free disposal.
- **FAIL — registered mechanism rival.** The deployment rival was implemented. For the mechanism comparison, the classifier maps every nonempty unreadable contract output to the same key. The Phi–Qwen MAMO comparison treats 978 Phi and 320 Qwen rows as one shared stratum. The requested comparison conditional on the violated contract form remains unverified. [Classifier](experiments/E-0244/code/e0231/classify.py) · [Mechanism builder](experiments/E-0244/code/build244.py)
- **PASS — jobs.** The 28 launched run IDs have terminal records matching their log START and EXIT stamps, including failed attempts and their replacements. [Job ledger](experiments/E-0244/jobs.jsonl)
- **PASS — preregistration lock.** The recomputed SHA-256 is `5274080b360bc028704417e02f0b74fce9c4bbd23b5964f8f5898a8cb9c61f71`, matching the lock. [Preregistration](experiments/E-0244/prereg.md) · [Lock](experiments/E-0244/prereg.lock)
- **PASS — sanity and smoke execution.** All three servers answered the arithmetic probe. The prompt-frame checks passed on five failures per model. The production builder scored all six arms on five problems from each of two tasks per model. [Smoke record](experiments/E-0244/results/smoke/smoke.md) · [Prompt fixtures](experiments/E-0244/results/smoke/sanity1.json)
- **FAIL — exact smoked-code identity could not be verified for every full job.** Smoke launches record `49d6384ff50e`. The post-smoke manifest records `bc549f8627f8`, and four full launches record `feade58e425b`, including two successful Gemma jobs. The documented entry points agree. The available revision records do not establish byte identity of every executed path.
- **PASS — experiment citations.** I matched the internal preregistrations for E-0231, E-0232, E-0234, E-0238, E-0239, and E-0242 to the cited classifier, routing, repair, failure-analysis, small-model comparison, and non-Qwen studies. The prereg cites these by ID and supplies no external paper titles. I did not independently verify the Llama mirror’s claimed byte identity with Meta’s gated weights.
- **PASS — numeric display.** The full result table agrees with the decision rows and cell point gains. There is no separate plotted figure. The table includes the Qwen reference cells. The promised joint display with E-0242 is absent. E-0242’s separate table reports zero winning families and eight non-futile cells out of ten. Its cells do not enter this decision.

```audit
pass: true
verdict: hold
interval: "models_generalizing 0 [0, 0]; cells_not_futile 2 [2, 2]. Both are bootstraps of repeated decision counts. Llama MAMO and BWOR have simultaneous upper bounds of +1.23 and +1.22 points."
blocking: []
nonblocking:
  - class: V
    flip: "hold -> hold"
    bound: "724 of 978 Phi MAMO contract failures end in a single number within gold tolerance. Crediting these raises CHEAP numerical-answer recovery from 6.6% to at least 43.4%."
    finding: "Strict executable-output accuracy substantially understates Phi's recovery of the numerical objective. Whole-percent display also hides 4 FB-1 fixes and 63 fresh-draw fixes."
    fix: "Retain the locked deployment score. Describe Phi's result as strict-contract accuracy and report the exact fix counts beside the numerical-recovery bound."
  - class: V
    flip: "hold -> hold"
    bound: "One generic unreadable-output key pools 978 Phi and 320 Qwen MAMO rows. Those 978 rows account for 77% of Phi's 1,271 shared-support rows."
    finding: "The pooled key does not establish shared support on the specific violated contract form, as required for the mechanism interpretation."
    fix: "Keep the family mechanism reading unresolved. Derive the contract-form keys from stored stdout before interpreting a form-matched conditional gain."
```