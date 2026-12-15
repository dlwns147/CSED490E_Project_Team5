# E-0193 exec report: stage 0 fails the feasibility gate (GPU budget), no training run

**Plain summary.** E-0193 (label-free finish-short LoRA on Qwen3-4B vs a dev-frozen decoding policy) ran its stage 0: frozen manifest, runner config hash, reward and grader fixtures, and one GPU smoke on gpu-server (0.44 GPU-h) that put 2 train problems x 16 rollouts through one full training round and generated the frozen arms (cap16, live forced close at 4,096, non-thinking) and the trained adapter on 2 dev problems. Every fixture and the smoke scoring path passed (precheck --smoke OK). The measured throughput projects the registered design at 55.3 GPU-h against the 14 GPU-h cap (training alone 28.9 GPU-h), so the run stops as infeasible before any training, as the prereg's stage-0 rule says.

Question: does the label-free finish-short update stay within 3 accuracy points of the dev-frozen policy at >= 15% fewer charged tokens per served problem? Not answered: stopped at stage 0.

## What ran (results/jobs.jsonl)
| job | what | where | rc | GPU-h |
|---|---|---|---|---|
| 20261205-133205_d3fe3f_stage0cpu | stage-0 CPU (crashed: Fraction not JSON-serialisable in the grader fixture) | Slurm CPU | 1 | 0 |
| 20261205-133355_28a05e_stage0cpu | rerun, same name: manifest, hashes, reward + grader fixtures | Slurm CPU | 0 | 0 |
| 20261205-133613_7bd05b_smoke (--smoke, profile gpu) | model sha check; 32 rollouts; dev cap16 / forced4096 / nonthinking (2 problems x 2 seeds); 1 training round (4 minibatches); trainer fixtures; LoRA-served pol (2 x 2) | gpu-server GPU 7 (moved from Slurm pending) | 0 | 0.438 |
| 20261205-140404_37d518_smokepost (--smoke) | grade smoke rows, production analysis on the smoke units, stage-0 gate | Slurm CPU | 0 | 0 |

Commands (from host/rloop): `python -m rloop job --exp E-0193 --profile cpu --name stage0cpu -- ~/venvs/bfcl/bin/python experiments/E-0193/code/e0193_stage0_cpu.py`;
`python -m rloop job --exp E-0193 --profile gpu --smoke --detach --name smoke -- bash experiments/E-0193/code/e0193_wrap.sh smoke`;
`python -m rloop job --exp E-0193 --profile cpu --smoke --name smokepost -- bash experiments/E-0193/code/e0193_smoke_post.sh`; then `python -m rloop precheck --exp E-0193 --smoke` (pass, results/smoke_check.json).

Environment: Qwen3-4B, sha256 identical to the E-0102 reference (inputs/model_sha256_ref_E0102.txt); vLLM 0.22 in the gpu-server sj_nlp container, RTX PRO 6000 Blackwell (profile `gpu`), max-model-len 20,480, logprobs 1 (sampled token), prefix caching; trainer = HF transformers + peft, bf16, gradient checkpointing.
Runner config: code/runner_config.json, sha256 db633790a5ee9d1c8c0c38d697687e7558650cbf8501dd65519fb94cd8b0a3fc (recorded in results/stage0_cpu.json before the smoke).

## Stage-0 results
**Manifest** (results/manifest.json, sha256 71de7200...; results/stage0_cpu.json). Prereg rule on the named input nlp_data/construct/instances.jsonl (438 instances, 115 families, all buildable): held-out bucket 1 = **86 problems / 25 families** (prereg: "about 53", Units per arm 53); untouched bucket 0 = 111 / 28; train = 130 / 33; dev = 111 / 29; zero family overlap between splits.

**Fixtures** (all pass): reward formula vs hand values max error < 1e-6, shortness term 0 with < 2 finishers, finish-only = F, five F edge cases (results/stage0_cpu.json); grader: 12/12 reference solutions accepted, 12/12 open-thinking, no-answer and wrong answers rejected, queue-race regression 40/40 accepts under 4 threads; trainer (results/smoke/trainer_fixtures.json): one step raises the positive-advantage trace's log-prob (-1807.29 -> -1802.16) and lowers the negative one's (-3231.93 -> -3271.69); reload of the saved adapter reproduces 512 fixed-token log-probs with max abs difference 0.0 (limit 1e-3).

**Smoke** (results/smoke/export, graded in results/smoke/graded_smoke.jsonl; numbers from results/stage0_gate.json `smoke_arms`, job log):
| arm (smoke units) | rows | mean generated tokens | mean charged tokens / attempt | finish rate F | cap hits | correct |
|---|---|---|---|---|---|---|
| cap16 rollouts, 2 train problems x 16 | 32 | 16,140 | 16,338 | 0.094 | 0.906 | 0 |
| cap16, 2 dev x 2 | 4 | 16,384 | 16,498 | 0 | 1.0 | 0 |
| forced close at 4,096 (live, 2 requests) | 4 | 5,349 | 9,697 | 1.0 | 0 | 0 |
| non-thinking | 4 | 6,008 | 6,126 | 0.75 | 0.25 | 0 |
| pol (smoke adapter, 1 round) | 4 | 16,384 | 16,498 | 0 | 1.0 | 0 |
Forced close charges both requests: e.g. croatian-2020-4__v3 seed 1, request 1 prompt 137 + 4,096 output, request 2 re-sends 4,257 prompt tokens (prompt + 4,096 + 24 suffix tokens) and generates the answer: 9,419 charged vs 5,025 generated.
The smoke analysis (pol vs cap16 on 2 dev problems) ran through the production code; its values (all-zero differences) only test the scoring path and are kept in results/smoke/metrics_smoke.json, not as results.

**Throughput and cost** (results/stage0_gate.json): cap16 generation 935.8 generated tokens/s with 32 concurrent 16k sequences (smoke) vs 994.7 tok/s from E-0147's logged base run on the same GPU type (604 rows, 8,869 s) and 1,023 tok/s LoRA-served; trainer 16.3 s per 15.9k-token trace (16 traces, old log-probs + 4 minibatches, 261.7 s; E-0147: 11.8 s). Projection with the more favourable measured rate (994.7 tok/s), 14,605 generated tokens per cap16 attempt (E-0147 calibration mean), half the rollouts with nonzero advantage:
| part | GPU-h |
|---|---|
| stage-0 dev training run (3 rounds x 32 x 16) | 9.63 |
| trained_short training | 9.63 |
| trained_finish_only training | 9.63 |
| dev selection, 6 frozen candidates x 111 problems x 4 seeds | 7.81 |
| held-out frozen, 6 candidates x 86 x 8 | 12.10 |
| held-out trained arms, 2 x 86 x 8 | 5.46 |
| server starts | 1.0 |
| **total** | **55.3** (cap 14) |
Floor (no stage-0 training run, no dev selection, cap16 the only frozen arm): 28.5 GPU-h. The two registered training runs alone (19.3 GPU-h) exceed the cap. Wall-clock: one training run is about 9.6 h of sequential rounds, so stage 0 + training also exceeds the 12 h wall-clock limit.

**Power gate (proxy, secondary).** The registered noise source (stage-0 dev training run) is the step that does not fit, so only a proxy was computed: E-0147's trained-vs-frozen calibration rows that fall in E-0193's train/dev families (18 problems, 6 families, 4 seeds), resampled to 25 held-out families: P(WIN | loss 0, saving 25%) = 0.15 (need >= 0.7); P(KILL | loss 6, saving 25%) = 0.18 (need >= 0.7); P(KILL | loss 0, saving 5%) = 1.0; false-win 0.0 at both failure alternatives. A 6-family proxy is weak; it is not the registered gate.

## Why infeasible and the exact fix
Fails: the registered schedule cannot run within Max GPU-hours 14 (projected 55.3; training alone 28.9 with the stage-0 run) nor within 12 h wall-clock.
Fix (the thread chooses one):
1. Keep the design and raise the budget to >= 56 GPU-h and >= 24 h wall-clock (rollouts of each round sharded over GPUs), or
2. Keep 14 GPU-h and cut the work about 4x: drop the stage-0 training run (gate power from existing paired rows), 8 rollouts per problem instead of 16 (2 x 4.8 GPU-h), held-out frozen arms cap16 + one forced-close point chosen on existing dev rows, held-out panel <= 53 problems. By the same rates this is about 17 GPU-h (training 9.6, held-out trained 3.5, frozen 3.2, servers 1), so a 14 GPU-h version also needs fewer rounds or problems per round.
Also fix in the redesign: (a) the manifest rule on instances.jsonl gives 86 held-out problems / 25 families, not 53 (Units per arm 53); either register 86 or register the E-0147 population (instances_g.jsonl with its family_bucket map: 53 problems / 19 families), which would also let E-0147 / E-0160 frozen T0.6 rows be reused; (b) the power gate's noise source should be data that exists before training (E-0147 paired rows, 15 calibration families), since the proxy here has only 6 families.

E-0160's rows were not used: under the registered manifest (instances.jsonl, "__v" instances) none of its problems (instances_g, "__g" instances) are in the panel. Nothing was written to E-0160.

## Deviations
- stage-0 power gate: registered from the stage-0 dev training run's paired SDs; ran only a proxy from E-0147 rows, because the budget gate failed first (affects_decision: false; no win/kill row evaluated).
- grader: the validated reader does not cover these instances; the E-0102 original reader (Problem.parse on the text after the last </think>) with the fixed checker is used (affects_decision: false).
- stage-0 CPU job crashed once (rc 1) and was rerun under the same name (affects_decision: false).

## Files
code/: runner_config.json, e0193_common.py, e0193_stage0_cpu.py, e0193_grade.py, e0193_gen.py, e0193_train.py, e0193_lane.sh, e0193_wrap.sh, e0193_export.py, e0193_analysis.py, e0193_gate.py, e0193_smoke_post.sh.
results/: manifest.json, stage0_cpu.json, stage0_gate.json, smoke/ (export, graded_smoke.jsonl, trainer_fixtures.json, train_log_r1.json, analysis_smoke.json, metrics_smoke.json, per_unit_smoke.jsonl), smoke_check.json, logs_txt/, jobs.jsonl. Full smoke rows and the smoke adapter are on gpu-server at /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0193/smoke.

```exec-report
status: infeasible
gpu_h_used: 0.438
results_dir: experiments/E-0193/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "stage-0 power gate", registered: "paired SDs from a stage-0 dev training run (3 rounds), bootstrap at planned sizes", ran: "budget gate failed first; power computed only from an E-0147 proxy (18 problems, 6 families)", affects_decision: false}
  - {what: "answer reader", registered: "validated reader implied", ran: "E-0102 original reader with the fixed forked checker (validated reader does not cover these instances)", affects_decision: false}
  - {what: "stage-0 CPU job", registered: "one run", ran: "crashed once (Fraction not JSON-serialisable), rerun under the same name, rc 0", affects_decision: false}
changed_files_outside_experiment: []
summary: "Stage 0 fails the feasibility gate: measured throughput (936-995 generated tok/s, 16.3 s per training trace) projects 55.3 GPU-h vs the 14 GPU-h cap (training alone 28.9; floor 28.5), and 12 h wall-clock is also exceeded; all fixtures and the smoke scoring path passed; held-out bucket under the registered rule is 86 problems / 25 families, not 53. Fix: raise to >=56 GPU-h and >=24 h, or cut ~4x (no stage-0 training run, 8 rollouts, <=53 held-out problems, 2 frozen arms, fewer rounds)."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** E-0193 (label-free finish-short LoRA training on Qwen3-4B against the best frozen decoding policy chosen on development families) stopped at its stage-0 feasibility gate. The registered design needs about 55 GPU-hours. The cap is 14. No training was run.
**What was run.** CPU checks:
- the frozen problem manifest and the hash of the runner configuration;
- reward-formula checks and grader checks.

One GPU smoke on gpu-server, 0.44 GPU-hours:
- 2 training problems × 16 rollouts through one full training round of 4 minibatches;
- trainer checks;
- the frozen arms on 2 development problems: 16k cap, live forced close at 4,096 tokens and non-thinking;
- the smoke adapter served through vLLM.

The production scoring code ran on the smoke units, and the engine's smoke precheck passed.
**Result.** Throughput:
- generation measured 936 generated tokens per second (smoke) and 995 (earlier E-0147 log, same GPU type);
- training takes 16.3 s per 16k-token trace.

Projected cost at these rates:
- the full design: 55.3 GPU-hours (cap 14);
- each of the three training runs: 9.6 GPU-hours;
- the floor, with no development training run, no development selection and only one frozen held-out arm: 28.5 GPU-hours.

The registered hash rule on instances.jsonl gives 86 held-out problems in 25 families, not the 53 the prereg expects.

Forced close now charges the re-sent prefix. One example: 9,419 tokens charged against 5,025 generated.

A weak power proxy from earlier E-0147 rows (6 families) gave a win probability of 0.15 at no loss and a 25% saving. The gate needs at least 0.7.
**Checks.** All checks passed:
- reward formula within 1e-6;
- grader: 12 of 12 reference answers accepted, all corrupted answers rejected, and the queue-race regression check 40 of 40;
- one optimizer step raised the log-probability of the positive-advantage trace and lowered the negative one;
- adapter reload reproduced the log-probabilities exactly.

Deviations:
- the power gate is only a proxy, because the budget gate failed first;
- grading used the original answer reader, because the validated reader does not cover these instances;
- one CPU job crashed and was rerun under the same name.
**Caveats.** The projection takes tokens per attempt from E-0147's calibration rows. Forced-answer lengths are estimated at 60% of the 2,048 cap. The power proxy has only 6 families. Exact fix:
- either raise the budget to at least 56 GPU-hours and 24 hours of wall-clock, with rollouts sharded;
- or cut the work about 4×, re-register the held-out panel size (86, or the E-0147 population of 53 problems, which would also allow reuse of the E-0147/E-0160 frozen rows), and take the power-gate noise from data that exists before training.
~~~
