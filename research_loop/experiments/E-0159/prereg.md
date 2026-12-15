# Preregistration — Part A answering frontier

Measure the accuracy and serving cost of frozen gpt-oss-120b on common Project Euler and MathConstruct panels. Identify which baseline rows can be used for paired comparisons and document which still require live execution.

- Type: diagnostic
- Target claims: C-0290
- Code change: new
- Depends on: none
- Actions: win → publish auditable rows and their matched-cost mixtures for later Part A comparisons; kill → publish the admissible subset and name the missing rows and their blockers.
- Rival mechanism: Same-cost static closing can match entropy-triggered closing when entropy adds little information about which prefixes can safely finish. A useful entropy signal produces positive paired accuracy excess above the calibrated mixture at the same charged cost.
- Threshold basis: Zero paired accuracy excess defines the frontier boundary. A confidence interval crossing that boundary leaves ordering unresolved. This ticket makes no adoption or non-inferiority decision.
- Size: Use the P03 panel of 170 Euler problems and 276 MathConstruct instances from 95 source families, with seeds 161–164. Reserve whole problem or family clusters for calibration before scoring held-out comparisons. The executor reports exact split sizes and pre-scale paired noise from admissible stored pairs or the dry run. Report detectable accuracy difference as \(2.80s_D/\sqrt n\) on the held-out split, with the bootstrap resampling clusters and retaining all paired seeds. New-arm noise is unknown. If the detectable difference exceeds the effect the executor can justify from calibration, release descriptive rows only and skip any confirmatory comparison.
- Inputs: From the project root, `poc/` for the P03 runner, tool harness, graders, and lane scripts, and `host/rloop/pilots/P03/` for summaries and job provenance. The P03 harness reads `../nlp_data/compute/euler_dev.json`, `../nlp_data/compute/euler_test.json`, `../nlp_data/construct/`, and `../nlp_data/mathconstruct_dl/`. The gpu-server execution inputs are `/SSD/huggingface/openai/gpt-oss-120b` and, for replay, `/NAS/SJ/POSTECH/nlp/results/x44/p03v2/`. The source and local data locations are visible in the project tree or its data sibling. Verify the exact checkpoint, trace files, data mirror and fingerprints on the lane before execution. Archived summaries alone support historical rows.
- Start from: `poc/p03_gen2.py`, `poc/p03_analyze.py`, `poc/p03_lane2.sh`, and the P03 submission harness. Add live channel closure, probe accounting, and a per-call cost ledger.
- One-item command: `python poc/b0_part_a.py --mode smoke --dataset euler --items 1 --seeds 161` is the interface for the new executor script. Run it after implementation, then run the ten-problem dry run before scaling.
- Expected fields: Dataset, problem, cluster, split, seed, arm, model and harness fingerprints, normalized submission, offline grade, finish and cap flags, tool turn boundaries, provenance, log probabilities, probe entropy, and per-call prompt, generated, cached, reprocessed, and cancelled tokens.
- Question: Which measured no-check policies supply reusable accuracy–token reference points on each panel?

```predictions
- claim: C-0290
  metric: identical_policy_accuracy_excess
  group: replay_fixture
  direction: below
  threshold: 0.000001
  why: "Two copies of the same policy should have zero absolute paired accuracy excess at equal cost."
```

## Hypotheses under test & predictions

The diagnostic estimates both coordinates of each policy. For eligible bracketing baselines with costs \(T_0<T_1\), the predicted accuracy at cost \(T\) is \((1-w)A_0+wA_1\), where \(w=(T-T_0)/(T_1-T_0)\). An entropy advantage predicts positive paired excess over the best eligible mixture. If excess is compatible with zero, ordering remains unresolved. Recompute mixture weights and the eligible envelope within paired bootstrap draws. Leave unbracketed costs visible.

## Design

- **Manipulated variable:** Answering policy. Replay one attempt, RESTART, two-agreement stopping, and plain majority when provenance and full costs permit. Keep token-order short-1@2 and short-1@4 and two-warm-up confidence filtering labelled as replay adaptations. Keep Euler Progressive-Hint Prompting on the separate one-base-seed comparison.
- **Controlled variables:** Hold the checkpoint, prompts, tool harness, seeds, original context and call limits, grading, and accounting fixed. Use offline gold grading only. Keep failures and cap hits in the denominator.
- **Strongest simple baseline:** The eligible envelope of one attempt, RESTART, and static forced-close points, with other matched baseline rows added where available.
- **Model / data:** gpt-oss-120b at medium reasoning effort, on the P03 Euler and MathConstruct panels. American Invitational Mathematics Examination, gpt-oss-20b, full online DeepConf, live completion racing, and a standalone Early-Stopping Self-Consistency implementation remain explicit gaps.
- **New generation:** Use only completed tool turns or legal assistant boundaries with no pending output. At the first eligible boundary after a static analysis-token cap, close analysis and open the final channel with the native serialization, leaving room to generate a final answer under the original total cap. Select two caps on disjoint calibration clusters using a fixed grid recorded before scoring. Use the same closure for the entropy arm. At eligible boundaries, obtain the full next-token distribution after a forked closure and fit the published smoothed-variance stopping rule on calibration only. If the server exposes only top-\(k\) logits or cannot close at a valid boundary, record the entropy arm as infeasible.
- **Sanity and pre-scale check:** Verify identical-policy excess, exact mixture endpoints and midpoint, and complete cost on a fixture with a discarded probe. Dry-run ten real problems across both datasets. Check parsing, variable entropy over valid prefixes, preservation of the original continuation after a discarded probe, accounting reconciliation, and projected lane time. Release admissible rows if live scaling would exceed the cap.

## Metrics

- **Primary:** Per dataset and arm, offline accuracy and mean serving tokens per problem, with paired cluster intervals for cost and matched-cost accuracy excess.
- **Secondary:** Input and output totals, cache and re-prefill accounting, active-parameter-weighted token cost, tool calls, missing submissions, log-probability summaries, finish reasons, truncation, and failure types. Audit a sample of disagreements against grader, gold, and problem specification before attributing any difference to a policy.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Comparable, auditable rows | Usable reference frontier at measured costs | None | A, publish tables and coverage |
| Interval crosses the comparison boundary | Imprecise ordering | None | A, retain descriptive rows |
| Missing inputs, failed smoke, or cost overrun | Affected arm infeasible | None | A for available rows, D only for a specific repair |

## Budget

- Max GPU-hours: 12 including startup, smoke, and discarded work. Replay uses zero GPU-hours and the dry run has a two-GPU-hour cap. The 12-hour accelerator ceiling is provisional, based on the recorded P03 lanes. Scale only after the dry-run projection fits.
- Max wall-clock: 24 hours. Use gpu-server first and Slurm if the same protocol is available.

## Pseudocode

```
Verify execution inputs and lock cluster splits.
Load eligible replay rows and run cost and mixture fixtures.
Smoke live closures and entropy probes, then measure feasibility on ten problems.
Freeze calibration settings and run only eligible arms within the cap.
Grade offline, audit disagreements, and publish paired frontiers and coverage gaps.
```
