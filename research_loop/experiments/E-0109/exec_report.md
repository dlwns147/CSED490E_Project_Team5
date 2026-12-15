# E-0109 execution report — finite submission-objective restart vs one measured rival (gate: INFEASIBLE, no generation)

**Summary.** The preparation and power gate ran on CPU from the E-0107 logged Euler bank (gpt-oss-120b, 170 problems x 3 seeds 151-153, 38k cap, standard no check). All 9 synthetic fixtures passed. The label-free selection rule chose the 38,000-token cutoff, which is exactly the frozen rival RESTART (restart only when the first attempt ends without submitting), so the two arms are the same policy; the gate failed (contrasts not decidable at n = 85, projected runtime 2.22 GPU-h > 2.0 cap). No generation was run, as the prereg requires.

**Question.** Does a two-attempt restart policy whose cutoff minimises predicted tokens per submission save >= 10% tokens at <= 2 points accuracy loss and >= 2 utility units gain against one measured rival?

## What was run
| Step | Where | Command | Output |
|---|---|---|---|
| Preparation (split, fixtures, development replay estimates, rival selection, power and runtime gate) | Slurm CPU (job 1713519), 0 GPU-h | `rloop job --exp E-0109 --gpus 0 --name prep -- srun -J nlp_e0109prep -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=8G ~/venvs/bfcl/bin/python experiments/E-0109/code/e0109_prep.py` | `results/prep.json`, `results/prep_stdout.txt` |

A first run (job 1713518) differed only in a hand-computed fixture constant (pooled plug-in expected 7,000; the correct value is 0.5*1000 + 0.5*(8000+500+4000) = 6,750). The constant was fixed and the script rerun; both runs are in `results/jobs.jsonl`.

## Dependency checks (`prep.json: provenance`)
170 problems, 3 independent sessions each, 0 missing usage records, replay at 38k equal to the direct records for all 510 attempts (0 mismatches), all 2,550 replay rows "conditionally replayable" (replayed cutoffs remain conditional on C-0167). Split: SHA-256 of `T09-100:<id>`, 85 development / 85 evaluation problems.

## Fixtures (all pass)
Immediate submission; terminal non-submission then submission; fallback to second then first nonempty answer; wrong early submission kept; replayed cutoff inside a tool request charged at most the allowance; exact finite-distribution (ordered pairs without replacement) reproduced exactly; heterogeneous fixture: ordered-pair estimate 8,500 tokens vs pooled plug-in 6,750.

## Development estimates (85 problems, 6 ordered session pairs per problem; `dev_candidates`)
| cutoff | accuracy | gen ktok/problem | submission prob | ktok / submission |
|---|---|---|---|---|
| 8k | 0.380 | 10.72 | 0.471 | 22.78 |
| 16k | 0.478 | 14.15 | 0.741 | 19.09 |
| 24k | 0.510 | 14.26 | 0.839 | 16.99 |
| 38k | 0.516 | 14.28 | 0.871 | **16.41 (selected)** |

Selection refit in 2,000 problem resamples: 38k 1,983, 24k 16, 8k 1.

Rival (`rivals_dev`): ONE U = 43.81 (acc 0.490, 10.41 ktok); RESTART U = 44.43 (acc 0.516, 14.28 ktok) -> frozen rival RESTART. PHP, short-m@k and online DeepConf have no records on the E-0107 development sessions (P03 used other seeds and its raw data is not in the dependency bundle), so they were ineligible.

Finite-cutoff opportunity vs the same policy at 38k (simultaneous 95% over 4 cutoffs): token ratio 8k 0.750 [0.656, 0.860] with dU -11.75; 16k 0.991 [0.914, 1.064] dU -3.66; 24k 0.998 [0.987, 1.014] dU -0.58.

## Power and runtime gate (`power_gate`, `runtime`)
| contrast (selected policy - RESTART) | dev estimate | boundary | s_D (2 replicates) | MDE (n = 85) | distance | decidable |
|---|---|---|---|---|---|---|
| accuracy | 0.000 | -0.02 | 0.207 | 0.063 | 0.02 | no |
| utility | 0.00 | +2.0 | 21.30 | 6.47 | 2.0 | no |
| tokens C_m - 0.90 C_r (ktok) | +1.43 | 0 | 5.51 | 1.67 | 1.43 | no |

Projected runtime (E-0107 throughput 1.42 s per 1k generated tokens on one GPU, both arms x 2 replicates x 85 problems + 10-row dry run + 0.25 h overhead): 2.22 GPU-h > 2.0 cap.

**Gate verdict: INFEASIBLE/UNDERPOWERED. No generation, no dry run, no evaluation.**

## Predictions vs observed
No evaluation data exist; `results/metrics.json` is not written, so no prediction row has an observed value. Development-only facts: predicted token ratio 1.00 (registered win requires <= 0.90), accuracy and utility differences 0 by identity of the two policies.

## Deviations
- Rival candidate set reduced to ONE and RESTART (others lack compatible development records; prereg says missing records make them ineligible).
- s_D for the two-replicate design = between-problem SD of development mean contrasts plus within-problem variance / 2 (conservative; the prereg does not fix this estimator).
- Fixture constant fixed and rerun once (above).

GPU-h used: 0.0 (two CPU jobs, 12-20 s each).
