# Preregistration — Paired Part P proof baseline suite

Measure how much rigorous proof accuracy one uninterrupted attempt buys at increasing token budgets. Use the same fresh problems to measure two fixed with-check baselines and test whether refinement repairs enough drafts to beat uninterrupted generation at equal charged tokens.

- Type: discriminative
- Target claims: C-0297, C-0298
- Code change: new
- Depends on: none
- Actions: win → retain the fixed refinement workflow as the stronger secondary reference at the measured cost and seek confirmation before adoption; kill → retain uninterrupted generation as the stronger reference at that cost and close the fixed repair-yield hypothesis after audit.
- Retry because: none. The historical allocation screen evaluated judged selection, and this ticket tests one fixed refinement workflow on fresh problems.
- Rival mechanism: Uninterrupted generation buys at least as much strict-valid accuracy as the net repairs produced by critique and rewriting. The rival predicts a nonpositive refinement-minus-frontier difference on the same problems.
- Threshold basis: Equal charged tokens makes any reliably positive difference relevant to which arm serves as the reference. Use 7 percentage points as the planning resolution, borrowing the earlier proof allocation screen's decision scale. That figure is a precision target, with no assumed 7-point refinement benefit.
- Size: One independent cluster per held-out problem and one fixed seed schedule per problem. Lock evaluation size after the dry run. For paired standard deviation \(s_D\), the approximate minimum detectable effect is \(2.80s_D/\sqrt n\). The reviewer's speculative \(s_D=0.55\)–\(0.60\) would require 484–576 independent problems for a 7-percentage-point effect even with full human labels. For probability-sampled human labels, use \(2.80\) times the projected standard error of the full two-phase estimator. If attainable precision exceeds the planning resolution or the plausible benefit, omit efficacy-scale expansion and deliver the budgeted diagnostic table with an imprecise or unassessed efficacy result.
- Inputs: `~/SJ/POSTECH/nlp_data/proof/opc/sel_items.json`; `host/rloop/experiments/E-0114/results/heldout_pool.json`; `host/rloop/experiments/E-0114/results/sanity_set.json`; `host/rloop/experiments/E-0114/code/pscreen.py`; `poc/start_server.sh`; frozen gpt-oss-120b checkpoint from the worker mount documented in `host/rloop/experiments/E-0114/code/e0114_lane.sh`. The data, fixtures, and code were located. Verify the worker mount and checkpoint digest before launch.
- Start from: E-0114 (the proof-bank runner) for request serialization, completion parsing, token logging, and the strict offline judge. Build a new driver for the paired arms, mixture analysis, and blind packet.
- One-item command: none
- Expected fields: Problem and split identifiers, arm and stage, prompt and checkpoint hashes, seed, token counts and IDs, available log probabilities, finish reason, completion and cap flags, submitted proof ID, verifier and offline judge parse status, hardware and shard provenance, and any failed or retried request with its charge.
- Question: Does net repair from one critique and one rewrite buy more strict-valid accuracy than uninterrupted generation at the same mean charged tokens?

## Machine-readable predictions

Publish the two bound metrics only when the prespecified overlap, adjudication, precision, and audit gates pass. Each bound is on a proportion scale.

```predictions
- claim: C-0298
  role: win
  metric: human_matched_delta_ci_low
  group: refinement
  direction: above
  threshold: 0.0
  why: "The lower paired confidence bound places refinement above the strongest matched-cost uninterrupted mixture."
  p: 0.10
- claim: C-0298
  role: kill
  metric: human_matched_delta_ci_high
  group: refinement
  direction: below
  threshold: 0.0
  why: "The upper paired confidence bound places refinement below the strongest matched-cost uninterrupted mixture."
  p: 0.25
```

## Hypothesis and predictions

For draft validity \(D\), revised submission validity \(R\), and matched-cost uninterrupted validity \(L\), the accuracy gap is
\[
E[R-L]=P(D=0,R=1)-P(D=1,R=0)-(E[L]-E[D]).
\]
The repair hypothesis predicts a positive gap. The rival predicts that missed repairs, regressions, or the opportunity cost of extra generation leave the gap at or below zero. Grade draft-to-final transitions in the same blind sample and report their uncertainty.

## Design

- **Single attempts.** Use frozen gpt-oss-120b at high effort with caps of 16,000, 32,000, 48,000, and 96,000 generated tokens. Smoke-test the 96,000-token cap with a 131,072-token context and verify actual context headroom. At each shorter cap, use exact token-prefix replay only for an ordinary hard cap with documented backend semantics. On the disjoint dry-run problems, compare direct and replayed prefixes, submission state, and accounting against same-cap repeat controls. Label all replays conditional on C-0167 (the distributional cap-invariance assumption). If the check exposes cap-dependent behavior, run the shorter caps live where affordable. If the long anchor fails, use 48,000 as the largest supported anchor in this ticket and report any resulting coverage gaps.
- **Refinement.** Generate one draft with a 32,000-token cap. If it completes, make one critique call capped at 8,000 generated tokens and one rewrite capped at 32,000 generated tokens. Submit the completed rewrite or fall back to the completed draft if the rewrite or critique fails. An incomplete draft ends the arm without a submission. Reuse the measured 32,000-token trajectory for the draft when its execution settings match, and charge it in full to the logical arm.
- **Best-of-two.** Generate two independently seeded attempts with 32,000-token caps. Give each completed candidate one generative verifier call capped at 8,000 generated tokens, then submit the highest parseable score. Break ties by seed order and fall back to the first completed proof if every score is unparseable. Keep this configuration fixed. Classify rows outside observed mean charged-token overlap as off-frontier.
- **Controls and sampling.** Use the same problem statements, generator settings, and predeclared seed schedule across paired rows. Use separate verifier and grader prompts and seed streams. Use a deterministic random order of the held-out problems. Reserve the first ten for the dry run, including a one- or two-problem pipeline smoke test. Before evaluation, lock manifests, settings, sample size, and packet capacity. Flag duplicate and malformed problem statements before generation.
- **Strongest simple baseline.** Use the best measured single-attempt point or randomized mixture of two measured single-attempt anchors at equal mean charged tokens. Recompute the frontier within the paired bootstrap. If a contrast falls outside the measured cost range in the point estimate or within the confidence envelope used to make the decision, report the overlap limitation and withhold a directional verdict.
- **Known-answer check.** On a synthetic fixture, mix arms costing 10 and 30 tokens per problem with respective validities 0 and 1. The matched baseline at 20 tokens per problem must have validity 0.5. A known-valid proof finishing after the shorter cap must contribute zero at that cap. An injected unparseable judge output must be recorded as a grading failure. Verify charge reconciliation when a trajectory is reused between arms.

## Metrics

- **Cost and completion.** Report per-arm mean charged input and output tokens with paired intervals, completion rate, cap-hit rate, failures by kind, and active-parameter tokens. Charge all answer-time calls, repeated context, cached input tokens, and failed calls to the arm that consumes them. Report offline judge usage and GPU time separately. A missing submission scores zero. Distinguish grader failures from invalid proofs.
- **Accuracy.** First report strict-judge validity by arm, the judge's historical fixture error rates with denominators, and any contrast modelled from those verdicts. Audit the strict rubric, statement sufficiency, and parser on fixture and blind disagreement examples. Draw a blind problem-level packet that oversamples judge disagreement across arms and assigns positive, recorded inclusion probability to each nonempty stratum, including agreement strata. Present proof texts in randomized order with arm and judge metadata removed. Deduplicate identical proof texts within problem. Include sampled drafts for transition analysis. Apply a common strict rubric and adjudicate disputed labels blind.
- **Inference.** Estimate each arm’s human-valid accuracy as its full-sample judge mean plus the inverse-probability-weighted human-minus-judge correction. Bootstrap by problem, preserving pairing and accounting for the stratified human sampling design. Refit the cost mixture and account for frontier selection in the paired 95% bounds. Report arm-specific false acceptance and rejection with uncertainty where the sample supports them. Pending or insufficient human labels leave efficacy on HOLD.

## Decision rule

| Outcome | Interpretation | Claim status change after audit | Next action |
|---|---|---|---|
| Human-calibrated lower bound above zero at matched cost | The fixed refinement workflow improves strict validity | Support C-0298 | Retain the stronger secondary reference and seek confirmation |
| Human-calibrated upper bound below zero at matched cost | The tested workflow buys less validity than uninterrupted generation | Refute C-0298 | Close the fixed repair hypothesis and retain the uninterrupted reference |
| Interval overlaps zero, labels are insufficient, or the precision gate fails | The accuracy contrast is imprecise or unassessed | None | Deliver the table and state the limiting source of uncertainty |
| Missing input, failed serving or grading gate, or inadequate charged-token overlap | The affected contrast is infeasible as designed | None | Report the valid rows and identify the specific gap |
| Required arms have valid measurements and the blind packet is assembled | The baseline task has a usable deliverable at the stated scope | Record completion of the baseline task after review | Publish the table with each row's evaluation status |

## Budget

- Max GPU-hours: 16 total, including serving startup, smoke and dry runs, offline judge calls, and retries. Release full shards only after the projected cost and precision gate. Shard by independent problem IDs, using gpu-server first and Slurm RTXPro6000 capacity next. Keep a separate ledger for diagnostic execution and any efficacy expansion.
- Max wall-clock: Four active GPU hours per shard within the aggregate cap. Queue delay and human grading are separate. Record observed grading time from the first adjudicated batch before committing to a human-labelled precision target.

## Pseudocode

```text
verify inputs, serving limits, strict judge fixtures, and item manifests
run disjoint smoke and dry splits
freeze configs and evaluation size after cost, overlap, and precision checks
generate paired arms on fresh evaluation problems
reconcile each arm's charged calls and score submitted proofs offline
sample blind problems with recorded inclusion probabilities
compute the baseline table and paired bounds when adjudication supports them
```
