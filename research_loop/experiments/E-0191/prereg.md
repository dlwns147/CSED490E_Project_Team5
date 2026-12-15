# Preregistration — Final-channel proof extension

Extra tokens may be more productive after a proof starts appearing in the final channel. Replay one fixed extension and compare its proof validity at equal total tokens with two rival ways to spend the same budget.

- Type: discriminative
- Target claims: C-0345
- Code change: new
- Depends on: none
- Actions: win → size one fresh live confirmation; kill → drop this phase rule.
- Retry because: none.
- Rival mechanism: Final-channel entry predicts completion but supplies no extra valid proofs per token over equal-cost random extension or the uninterrupted frontier.
- Threshold basis: Positive paired advantage against both rivals is required to justify adding phase-dependent control. Use the development estimate of plausible gain and paired noise to determine whether the held-out comparison can resolve it.
- Size: 140 development and 140 held-out problems, one archived first draw each. Before opening held-out outcomes, estimate each contrast’s paired spread by a problem bootstrap; report MDE ≈ 2.80·s_D/√140. Stop at feasibility or a justified upper bound if the plausible gain is smaller.
- Inputs: E-0163/results/raw_merged, E-0163/results/manifest.json, E-0163/results/per_unit.jsonl, E-0163/results/summary.json, E-0163/results/dry_replay.json, E-0163/code/e0163.py, E-0163/code/analyze.py
- Start from: none.
- One-item command: none.
- Expected fields: Problem and split, phase at cutoff, first complete submission position, finish reason, replay eligibility, grader state, arm tokens and validity bounds.
- Question: Does phase-gated continuation recover more valid proofs per charged token than either rival?

```predictions
- claim: C-0345
  role: win
  metric: worst_rival_valid_gain_lcb_pp
  group: writeout
  direction: above
  threshold: 0
  why: "Both equal-cost validity contrasts clear zero."
  p: 0.15
- claim: C-0345
  role: kill
  metric: worst_rival_valid_gain_ucb_pp
  group: writeout
  direction: below
  threshold: 0
  why: "At least one rival excludes a positive gain."
  p: 0.25
```

## Hypotheses under test & predictions

For unfinished attempts at 32,000 tokens, let \(F\) mark entry into the final channel, \(Y\) mark a valid completion by 36,000, and \(B\) be the charge for extension. The phase mechanism predicts \(E[FY]/E[FB]>E[Y]/E[B]\). The rival predicts no positive enrichment. Multiply each yield by its extra tokens per problem to predict its accuracy gain.

## Design

- Manipulated variable: Extend to 36,000 only when \(F=1\), versus extending unfinished draws at random with probability \(E[FB]/E[B]\).
- Controlled variables: Same prompts, first draws, submission semantics, and token accounting. Use cutoff-visible token IDs to locate final-channel entry.
- Strongest simple baseline: Upper hull of the measured uninterrupted caps at policy mean charge. Also compare expected outcomes under the random-extension mixture. Recompute matching in each problem-bootstrap replicate and use simultaneous 95% bounds across rivals.
- Model / data: Archived gpt-oss-120b is required to reuse the same continuations. Scope is the audited mixed rigorous-solution pool.
- Seeds / independent items: Freeze the problem split before reading outcomes. Store one split per problem. Use the Size gate.
- Known-answer / sanity test: With equal extension costs and an eligible completion only in the final-channel case, the phase policy recovers the full completion and the half-probability random rival recovers half. Test boundary inclusion and exact charges.

## Metrics

- Primary: Validity bounds against both matched rivals in percentage points, with total tokens per problem beside each arm.
- Secondary: Completion and parsed acceptance separately. Blindly audit changed submissions, problem specifications, references where available, and grading failures. Carry unresolved labels as intervals in the paired contrast. Record truncation, token and logprob availability, provenance, and transport failures separately.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Both lower bounds positive and audit passes | Replay supports confirmation | Keep hypothesized pending live test | A |
| Either upper bound below zero | Fixed replay prediction fails | Refute after audit on replay scope | A |
| Wide bounds or missing inputs | Imprecise or infeasible, respectively | Hold | A |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: One working day, including available blind review.

## Pseudocode

```text
smoke and freeze split; size on development
replay fixed rule and rivals; audit changed submissions blind
bootstrap matched contrasts with label bounds; log feasibility separately
```
