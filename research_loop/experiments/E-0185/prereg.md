# Preregistration — Live fixed-budget closure on Project Euler

Measure whether two fixed-budget policies produce usable accuracy–token reference points on Project Euler. Every policy can use Python to compute its answer. Every policy submits the same boxed final-answer format, which is graded offline.

- Type: diagnostic
- Target claims: C-0290
- Code change: small
- Depends on: none
- Actions: win → release the audited Euler points and their supported matched-cost intervals for later Part A comparisons; kill → record the failed integrity or load condition and keep the affected reference point unavailable.
- Retry because: E-0159, the infeasible Part A frontier run, combined static closure with full-vocabulary entropy probes. The new contrast directly executes static closure and one unforced attempt on gpt-oss-20b. It removes every entropy request and remote tokenizer call and exercises both paths at the intended concurrency before scaling.
- Rival mechanism: Closing reasoning saves charged tokens when the rest of the natural continuation costs more than the forced final response. Boundary overshoot and final-context replay can absorb the saving. The two explanations predict positive versus nonpositive paired token savings on the same problems and seeds.
- Threshold basis: Zero paired gross token savings is the boundary for crediting a cheaper reference. Complete cost and outcome coverage is the acceptance gate. Accuracy intervals describe the reference points. This ticket makes no adoption or non-inferiority decision.
- Size: Use ten engineering problems chosen by ascending SHA-256 hash of `B0-close|<id>` within Euler development. Evaluate on the other 160 of the 170 Euler problems, with seeds 181 and 182 in every arm. The independent unit is the problem. Average paired outcomes over seeds within problem. Before scaling, use the ten dry-run problems and both seeds to estimate paired noise \(s_D\) by problem-clustered bootstrap. Report the projected minimum detectable accuracy difference \(2.80s_D/\sqrt{160}\) and the analogous value for token cost. Relevant paired noise is currently unknown. The conservative planning bound \(s_D\le 1\) for a population accuracy contrast gives an approximate worst-case detectable effect of 22 percentage points versus the unforced arm. The dry-run estimate is uncertain. The panel is sized for reference coverage and precision reporting, with any weakly resolved ordering left open.
- Inputs: `~/SJ/POSTECH/nlp/poc/`, `experiments/E-0159/code/`, `experiments/E-0152/results/model_provenance.json`, `~/SJ/POSTECH/nlp_data/compute/euler_dev.json`, `~/SJ/POSTECH/nlp_data/compute/euler_test.json`, `/SSD/huggingface/openai/gpt-oss-20b` (execution host only). The source and manifests exist locally. A prior serving log confirms the checkpoint path on gpu-server. Verify the assigned lane’s checkpoint and tokenizer against the saved fingerprint before smoke. Use fresh generations.
- Start from: Copy `poc/tir_native.py`'s native Euler generation and grading loop into the ticket's runner. Reuse the request ledger and the final-channel boundary serialization from E-0159's code. Add the two static triggers, local tokenizer, and the CLI below.
- One-item command: From the project root with the lane’s `POC_BASE_URL`, `POC_DATA` and `B0_EXPDIR` set, run `python "$B0_EXPDIR/code/b0_static.py" --mode smoke --items 1 --seeds 181 --workers 1 --arms one,close4000,close8000`.
- Expected fields: Problem, split, seed, arm, checkpoint and tokenizer fingerprints, request IDs, tool-turn boundaries and outputs, per-call prompt, cached and generated tokens, sampled-token log probabilities, finish reason, truncation, final answer, offline grade and failure type.
- Question: Which live static-closure policies supply an auditable lower-cost reference beside one unforced attempt on the same Euler problems?

```predictions
- claim: C-0290
  metric: incomplete_or_unreconciled_keys
  group: heldout
  direction: below
  threshold: 1
  why: "Every scheduled problem–seed–arm key must have a terminal outcome and a reconciled usage ledger."
```

## Hypotheses under test & predictions

Let \(S\) be the gross billed tokens remaining on the ordinary continuation from a policy’s trigger and \(F\) the gross billed tokens of the forced final call, including its full prompt. When both policies share a prefix, paired saving is \(S-F\) at a binding trigger and zero when neither path is changed. The predicted cost difference is positive if mean savings on triggered problems outweigh the forced final cost and any prefix variation. Record trigger frequency, actual boundary length and both cost terms to diagnose the sign.

## Design

- **Manipulated variable:** One unforced attempt, or force the native final channel at the first completed Python tool turn after 4,000 or 8,000 cumulative generated tokens. Preserve ordinary termination if the trigger is never reached. A triggered arm makes one final-only call within the remaining common budget. If fewer than 16 tokens remain under the shared generation and context caps, record a cap outcome.
- **Controls and baseline:** One unforced attempt is the simple baseline. Use the same gpt-oss-20b checkpoint, medium reasoning effort, native tool harness, boxed-answer instruction, temperature 1.0, top-p 0.95, paired seeds, 16,384 generated-token cap, 32,768-token context limit, 30-tool-call limit and offline Euler grader throughout. Freeze both trigger values before smoke. The engineering problems supply feasibility data only.
- **Known-answer and smoke tests:** A scripted trace must force a final call at its first eligible boundary, and its parsed boxed answer must match the planted gold. An identical-policy pair must have zero excess. Use synthetic points at 1,000 and 3,000 tokens per problem with accuracies 0.4 and 0.8. At 2,000 tokens the mixture must yield \((0.4+0.8)/2\) within \(10^{-9}\). Inject a lost response and verify that unresolved usage makes the pair ineligible. On one real problem, check tokenizer parity, the final channel, extraction and token accounting. Exercise a forced call with a smoke-only lower trigger if the real attempt finishes before both registered triggers.
- **Load check:** Run all three policies on the ten engineering problems at no more than eight workers per server. Disable hidden client retries, log request latency and reconcile server-side usage before retrying any possibly billed request. Scale only after the dry run reconciles every request, exercises both natural and forced termination, and projects completion within the per-shard cap.

## Metrics

- **Primary:** Each arm’s offline accuracy and gross billed serving tokens per problem, with paired 95% problem-clustered bootstrap intervals. Charge all prompt and generated tokens per deployed call, including repeated context and any billed retries. Refit mixture weights inside each bootstrap draw and compare against eligible bracketing rows. Report unbracketed costs without extrapolation.
- **Secondary:** Generated tokens, cache hits, uncached prefill, active-parameter-weighted token cost, trigger rate, overshoot, execution provenance, sampled-token log probabilities, finish reasons, truncation and failure kinds. Retain model nonanswers in the denominator. Audit a prespecified sample of paired disagreements against the raw final answers, problem specification and gold labels before interpreting accuracy.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Complete, audited panel with positive paired token savings for a closure row | The row supplies a cheaper measured reference. Report its accuracy and interval. | None | A, release the reference |
| Complete panel with overlapping cost intervals or imprecise accuracy ordering | The row supplies a descriptive reference with limited precision. | None | A, publish the intervals and unresolved ordering |
| Failed load check, unresolved usage, or incomplete paired panel | The affected comparison is infeasible. Preserve logs and identify the missing reference. | None | A, record the failure |

## Budget

- Max GPU-hours: 8, including startup and smoke. Allocate at most 1 to smoke and dry run, then submit four independent single-GPU shards together, capped at 1.75 GPU-hours each, using gpu-server first and equivalent Slurm lanes as needed. Keep both seeds and all policies for a problem on its shard. Record job provenance and clean up lane-owned processes and temporary files.
- Max wall-clock: 24 hours.

## Pseudocode

```text
Verify inputs and checkpoint, then freeze the engineering and evaluation manifests.
Run the fixtures, the one-problem smoke test and the engineering load check.
If the load check passes, launch the paired problem shards and reconcile their ledgers.
Grade offline, audit disagreements and report the accuracy–token points and intervals.
```
