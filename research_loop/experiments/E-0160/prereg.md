# Preregistration — Part B frozen decoding reference

Measure four frozen Qwen3-4B decoding policies on the MathConstruct families registered for the finish-short pilot. The resulting table provides a reference for later trained policies at matched inference cost.

- Type: diagnostic
- Target claims: C-0290
- Code change: small
- Depends on: none
- Actions: win → lock the measured frozen frontier for the trained-policy comparison; kill → retain valid rows and identify the frozen arm or accounting fault that needs repair before comparing training.
- Rival mechanism: A change in decoding can recover some of the same accuracy–token trade-off as a weight update. A future trained policy that improves beyond decoding must produce positive paired accuracy excess at a bracketed frozen cost.
- Threshold basis: Zero excess defines equal-cost frontier ordering. This ticket has no trained-policy promotion or kill threshold.
- Size: Reuse E-0147's 45 calibration problems from 15 families, with four generation seeds per arm, and 53 evaluation problems from 19 held-out families, with eight seeds per arm. Bootstrap families with paired seeds and problems intact. Report pre-scale \(2.80s_D/\sqrt n\) where compatible prior pairs or dry-run data support it, and realized precision on the held-out families. The pertinent paired noise is unknown. The registered fixed-price calculation does not size an accuracy-at-matched-cost test. Treat the table as descriptive and leave weakly resolved comparisons open.
- Inputs: `host/rloop/experiments/E-0147/inputs/` and `host/rloop/experiments/E-0147/code/`, `host/rloop/experiments/E-0112/code/` for the offline grading dependency, and the MathConstruct data and package under `../nlp_data/`. These project locations are visible locally. Verify `/SSD/huggingface/Qwen/Qwen3-4B` and its registered fingerprint on the execution host. Check for admissible frozen rows already produced by E-0147 before generating duplicates.
- Start from: The E-0147 generation and grading clients. Add an arm-level ledger that reconstructs deployed fork costs and reports actual measurement costs separately.
- One-item command: `python host/rloop/experiments/E-0147/code/e0147_gen.py gen cal --arm base06 --seeds 1-1 --probs "$B0_SMOKE_ID" --par 1` with `B0_SMOKE_ID` set to one calibration ID from the manifest and `POC_BASE_URL` pointing to the frozen server.
- Expected fields: Problem, family, split, seed, arm, checkpoint fingerprint, offline grade, source prefix, closure boundary, per-call usage, finish reason, cap or truncation, log probabilities, and cost provenance.
- Question: Which frozen decoding points can anchor a future comparison with the finish-short policy and trained baselines?

```predictions
- claim: C-0290
  metric: family_overlap_count
  group: split_integrity
  direction: below
  threshold: 1
  why: "Calibration and held-out evaluation must share zero source families."
```

## Hypotheses under test & predictions

The table measures frozen accuracy and serving tokens. A forced-close row charges the prefix up to closure and the actual final continuation, including any re-prefill, under a declared serving policy. If measurement uses a completed donor trajectory to construct the prefix, report the unused donor suffix in measurement expenditure and exclude it from the explicitly labelled counterfactual deployment cost. A row without enough provenance to reconstruct deployment cost stays outside the paired frontier.

## Design

- **Manipulated variable:** Frozen decoding at temperature 0.6 and 0.3, and forced closure at 8,192 and 12,288 generated tokens using the temperature-0.6 prefix.
- **Controlled variables:** Registered checkpoint, thinking mode, family split, common evaluation seed schedule, prompt, top-p 0.95, top-k 20, total cap of 16,384 tokens, grader, and accounting.
- **Strongest simple baseline:** Default temperature 0.6, plus the eligible calibrated frozen envelope for later trained-policy comparisons.
- **Known-answer test:** Check family disjointness, identical-arm zero paired difference, and ledger fixtures for natural closure and a restarted continuation. Dry-run one to two calibration problems across the four arms and run the existing offline grader fixtures before scaling. Use an existing valid forced-close smoke row or a short-cap fixture to exercise the forced branch if neither real problem hits the registered caps.

## Metrics

- **Primary:** Paired held-out accuracy and fully attributed mean serving tokens, with intervals clustered by source family. Retain all four rows and show eligible matched-cost mixtures.
- **Secondary:** Input and output tokens, re-prefill, active-parameter-weighted token cost, finish and cap rates, thinking closure, log probabilities and failure kinds. Review sampled grader, gold and specification disagreements before interpretation. When comparing a trained policy later, report training tokens and GPU-hours separately.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Frozen arms and accounting pass | Common Part B reference available | None | A, publish frozen table |
| Wide paired intervals | Frozen ordering imprecise | None | A, retain points and intervals |
| Shared harness failure or an arm exceeds the budget | Affected comparison infeasible | None | A for usable results, D for a specific repair |

## Budget

- Max GPU-hours: 4 including startup and smoke, with scaling contingent on projected throughput. Reuse matched frozen rows wherever possible. No training allocation.
- Max wall-clock: 24 hours. Use gpu-server first, with equivalent Slurm fallback.

## Pseudocode

```
Verify the shared manifest, checkpoint fingerprint, and family split.
Reuse admissible frozen outputs and smoke-test the missing arms.
Freeze the serving cost convention and fill missing eligible rows.
Grade offline, audit disagreements, and publish the paired frozen table.
```
