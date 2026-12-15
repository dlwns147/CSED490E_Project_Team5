The execution gates stopped a training run that could not fit its budget and kept an invalid translator comparison exploratory. The clearest opportunity is to move feasibility and scoring checks into the pilot dry run, before full execution. The recent records support these changes, while missing current-version quality rates prevent a conclusion about whether the latest prompts regressed. [OBS:recent/0476-T06-A/synthesis.md] [OBS:process/directives.md] [OBS:process/signals.json]

## What worked

- Iteration 462 passed audit and recorded a kill verdict for E-0171 (self-training on formal translations screened by counterexamples). The execution record reports 3.63 measured GPU-hours across 25 jobs. [OBS:recent/0462-S7/decision.yaml] [OBS:process/metrics.jsonl]
- Iteration 464 stopped E-0193 (label-free reinforcement learning for shorter math solutions) at its feasibility check. The smoke run projected 55.3 GPU-hours against a 14 GPU-hour cap. Iteration 476 routed it back to proposal as infeasible, preserving the distinction between an untested and a falsified hypothesis. [OBS:recent/0476-T06-A/synthesis.md]

## Waste and failure patterns

- E-0181 (thinking versus non-thinking formal translation, iteration 355) reached audit with 22 recorded jobs and two fix rounds. The audit found that output-only accounting reversed the registered total-token decision, the evaluation used a different graph universe, and the supposed manual audit copied automated labels. The logged zero GPU-hours cannot establish zero cost given the documented scheduler accounting defects. Design review could have caught the mismatched definitions, and the dry run could have checked their implementation. [OBS:process/metrics.jsonl] [OBS:process/directives.md] [OBS:process/CHANGELOG.md] [INFER]
- The E-0181 and E-0172 (repair versus fresh proof-translation redraw) escalations halted new starts for 3.7 hours while GPUs sat idle. The changelog records a subsequent switch to experiment-local escalation. Separately, iteration 470’s coordination calls recorded 162,273 Claude input tokens and 295,019 Codex input tokens. Those call sizes show an opportunity to trim context, while their effect on decision quality remains unknown. [OBS:process/CHANGELOG.md] [OBS:process/metrics.jsonl]
- Iteration 474 enforced the attempt cap for E-0205 (formal translation retry ticket) after admission, when two prior inconclusive executions had already exhausted the allowance and the reviewer had granted no exception. Surface that eligibility during review. The available records do not establish recurring fabrication, graveyard reuse, rubber-stamping, or self-preference. [OBS:recent/0474-T18-A/synthesis.md] [OBS:rloop/prompts/gate_review.md] [INFER]

## Directive conflicts

The directive to keep GPUs busy encountered a global audit stop, which the changelog says was subsequently localized. The requirement to charge all compute still cannot be verified from scheduler records alone for the 44 jobs logged with zero duration during the wrapper fault. The smallest check is to reconcile those rows against retained start and end logs and identify any costs that remain estimates. [OBS:process/directives.md] [OBS:process/CHANGELOG.md] [INFER]

## Proposed changes

- **`prompt-wording`** In `rloop/prompts/gate_review.md`, append to “Attempt cap” the sentence “Before ranking a repeat candidate, state its executed-attempt count and identify the changed prediction or repaired failure that warrants `retry_ok`.” Risk is stale counts during parallel execution. Keep admission authoritative and track tickets rejected solely for missing retry approval. [OBS:recent/0474-T18-A/synthesis.md] [INFER]
- **`gate/budget/rule` (PI approval)** In `rloop/PROCESS.md`, add before full launch “For training, use the dry run to report throughput, projected end-to-end GPU-hours and wall time, and whether baseline accuracy and truncation meet the registered panel criteria. For a new or changed grader, run a disagreement fixture through production scoring and verify independent labels, the registered evaluation universe, and input-plus-output token totals.” Risk is extrapolating from an unrepresentative smoke sample. Use representative workloads and track full launches later stopped for feasibility or scoring defects. [OBS:recent/0476-T06-A/synthesis.md] [OBS:process/directives.md] [INFER]

## Roadmap check

- **R1 deferred.** The changelog does not document three unchanged, unreverted retro adoptions. [OBS:process/CHANGELOG.md]
- **R2 deferred.** There are 27 prompt versions, but both current-version regression rates are null, so worsening is unestablished. [OBS:process/signals.json]
- **R3 deferred.** The recent second-round vote rate is 0.0 versus the 0.3 trigger, and the reviewed records do not show repeated adversarial-stage kills of higher-ranked candidates while lower-ranked ones survived. [OBS:process/signals.json] [OBS:recent/0474-T18-A/synthesis.md]
- **R4 triggered.** Both the metrics-row and iteration thresholds are met. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.metrics_lines = 2664 >= 2000; signals.iterations = 157 >= 40"
```