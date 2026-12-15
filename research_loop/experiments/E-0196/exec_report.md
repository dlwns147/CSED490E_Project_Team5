# E-0196 report: locating decisive Lean-translation tokens (development stage; preflight failed -> infeasible)

Question: do the three lowest-margin statement slots of a failed Qwen3-4B translation locate a sharp drop in the chance of a faithful completion more often than uniform slots? The development stage could not support the registered 40-cluster test, so the main run was not started: `infeasible: true`.
What was built and run (code in experiments/E-0196/code, copied from E-0177 fp/dsl/guard, E-0178 geometry guard/grader, E-0170/E-0172 gpu_lane; teammate d5cb40a unmodified, read-only): loc196.py (screen first draws, read top-5 logprobs over the draw with one `prompt_logprobs=5` request per trace (never the full vocabulary), parse statement slots, probe raw-token prefixes before and after every slot and at 10 thinking checkpoints with 16 continuations each, nominate and independently confirm the largest drop, score margin/entropy/uniform locators, per-request retries, token and grader ledger), score196.py (supply, cost, lift with unresolved bounded both ways, bootstrap, simulated power), supply196.py. Sampling on gpu-server where free, else Slurm RTX PRO 6000; grading in the lane on CPU (no Lean).
Development clusters (disjoint from nothing yet frozen; the matching 'fit' split of E-0177: 10 clusters, one theorem each; geometry G01-G08 of E-0178's 40 theorems, which are the whole geometry pool), 18 clusters, 76 screened draws (up to 8 per cluster, all retained): census: guard failures 37, faithful 22, unfaithful 12, unfaithful needing audit 3, equivalent-unresolved 2.
Checks: smoke on 2 matching + 1 geometry cluster (smoke5; smoke check file passes; `precheck --smoke` OK). The first matching smoke exposed a real bug (the stop token `<|im_end|>` was decoded into the text and made every JSON fail the guard: 0 of 80 draws survived); fixed by stripping trailing stop ids, smoke and development rerun on the final code.

## Preflight results (results/summary.json, supply.json, readings.json)
| check | measured | needed | verdict |
|---|---|---|---|
| eligible clusters (one first draw each, guard-passing unfaithful), stored first draws of the real pools | geometry 7 of 40 theorems; matching 3 of 31 clusters (first theorem) to 14 (best theorem per cluster) | 40 | FAIL: 10 to 21 available |
| MDE at the available supply (planning SD 0.50) | 0.44 (10 clusters) to 0.31 (21 clusters) | <= 0.22 | FAIL |
| development first-draw eligibility | 2 of 10 matching, 2 of 8 geometry (within 8 draws: 6 and 6) | - | consistent with the stored pools |
| resolved traces (one confirmed dominant drop >= 0.5 at a statement slot) | 0 of 12 probed traces | needed for any lift | FAIL |
| simulated power of the full win rule at +0.40 lift, 40 clusters | 0.00 (resolved share 0) | >= 0.80 | FAIL |
| budget | 0.447 GPU-h for 12 probed clusters (0.037 per cluster incl. screening); 40 clusters would cost about 1.5 GPU-h | 3.0 | passes |
| both pools resolve to original prompts, gold specifications and audited graders | yes (E-0177 matching pool with 123 theorems; E-0178 geometry pool with 40 hand-written references) | - | pass; but the geometry pool is only 40 theorems, so no disjoint development clusters remain for a 40-cluster evaluation |
The dev/eval disjointness also fails for geometry: the 40-theorem pool cannot give 40 evaluation clusters and a disjoint development set.

## Readings (the logits and margins themselves)
- Statement-side faithful-completion rate: at every one of 667 probed prefixes (12 traces, before and after each statement slot, 16 continuations each) the rate is exactly 0.00 (upper bound counting unresolved grades also 0.00). From the first statement token on, the trace is already unfaithful: no statement slot carries a drop, so there is nothing for any statement locator to find.
- Thinking side: the rate at 10 checkpoints (0, 1/9..8/9 of the thinking, end) changes by at least 0.5 between adjacent checkpoints in 5 of 12 traces and the largest adjacent change is 0.875 (G02: 0.94, 1.00, 1.00, 1.00, 0.12, 0.00, ...; G06: 1.00, 1.00 then 0.25; G08: 1.00, 0.69, 0.75, 0.19, ...); in matching traces the faithful rate is mostly low from the start (0.06-0.12, one 0.69 and one 0.62 checkpoint). The meaning of the translation is settled during thinking, which is the registered rival.
- Margins (raw model, top-1 minus top-2 logit gap in nats at the statement slots, 16-37 slots per trace): lowest slot margins per trace 8.6 to 15.8 nats, medians 19.8 to 28.5, maxima 25.0 to 36.6. The three lowest-margin slots are therefore not uncertain tokens (the closest top-2 gap is a probability ratio of about 5,000 to 1); typical lowest-3 values: P-C9 13.5/17.6/17.8, G02 8.6/14.5/17.8, G05 9.4/14.1/15.9.
- Entropy (top-5 renormalised, nats): the three maxima are 1.2 to 1.8 and fall in the thinking text in all 12 traces (0 of 12 inside the statement).
- Uniform baseline: expected hit of three uniform slots 12.6% on average (16 to 45 slots).
Lift (unresolved bounded both ways, 12 clusters): point lower -0.126, point upper +0.874; bootstrap 95%: ci_low -0.144, ci_high +0.892. Registered rows: win lift_point_lower > 0.30 not met; win lift_ci_low > 0 not met; kill lift_ci_high < 0.30 not met (the unresolved traces keep the bound open). Hit rates among resolved traces do not exist (0 resolved).
Tokens (development, 18 clusters, final code): screening 177,560 completion tokens; probing per eligible cluster 272,127 prompt and 441,584 completion tokens, 111 requests, 53 prefix probes, 6.5 s grader CPU; development total 5.48 M completion tokens; offline grader CPU 55 s (geometry) and 1.6 s (matching) per job. Earlier runs on the first code revision and two lost-output runs (disk quota) are counted in GPU-h.
GPU-h (engine records, all jobs incl. superseded and lost-output ones): 1.42 of 3.0.

## Deviations and gaps
- Entropy locator uses the top-5 logprobs, not the full vocabulary (registered 'full-vocabulary entropy maxima'): the full-vocabulary request was ruled out by the vLLM lesson; only the entropy rows are affected.
- Margins come from the unscaled model distribution (prompt_logprobs), not the sampler's temperature-0.6, top-k 20 distribution.
- Thinking probes use 10 prefixes (8 fixed fractions plus the start and the end of thinking).
- Development used up to 8 screened draws per cluster to obtain traces (first-draw eligibility reported separately); evaluation would use exactly one.
- Not done: the 40-cluster evaluation, independent confirmation at scale, blind Claude audit of gold/rubric (no pivotal case arose: no confirmed drop), matching clusters chosen as one theorem per E-0177 'fit' cluster.
- Job records: the Slurm GPU jobs smoke2, smoke3, dev_geometry and dev_matching2 are recorded with rc 1 although their logs show `client exit 0` and `lane exit 0`: the project wrapper poc/slurm/job.sh exits non-zero after a successful lane on Slurm nodes (gpu-server runs record rc 0). A Slurm rerun cannot supersede them, so they stay as failed records; their outputs are valid and used. Two earlier dev runs lost their outputs to a disk-quota error (the files are not used).
- results/raw symlink not created.
