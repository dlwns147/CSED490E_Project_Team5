# Audit E-0232

## Recomputed verdict

**The recorded rows score KILL. The registered policy is unscorable from those rows.** OURS fell **3.9061 percentage points** below the matched-token frontier on the five-task mixture. The registered 95% interval was **[−4.6222, −3.3101] points**, so the KILL margin is outside the estimated sampling noise. The validity issue arises earlier: the production reader accepted outputs that the registered contract would have sent to repair. Some of those repair calls were never made.

| Registered row | Value, percentage points | 95% interval, percentage points | Decision |
|---|---:|---:|---|
| WIN if `gain_vs_hull` > +0.99 | −3.9061 | [−4.6222, −3.3101] | Misses both the executable threshold and the prose threshold of +1.00 |
| WIN if `gain_lcb` > 0 | −4.6222 | [−4.6222, −4.6222] | Misses |
| KILL if `gain_ucb` < 0 | −3.3101 | [−3.3101, −3.3101] | Meets |

Weighting the 15 distinct cell gains by their frequencies in `per_unit.jsonl` gives the pooled point estimate. Each endpoint appears unchanged in all 3,480 units, which explains its zero-width scorer interval. The first row uses the registered within-task bootstrap that carries models together and rebuilds the hull. The generic interval in `score.log`, [−4.0889, −3.7229], resamples repeated cell means. I checked the registered bootstrap implementation and the recorded endpoints without executing the draws.

## Validity

- **PASS — Coverage.** Each of the ten arms has 3,480 distinct problem-by-model accuracy units. Each model contributes 202 OptiBench, 656 MAMO, 82 BWOR, 92 LogiOR and 128 optc problems. The builder averages the three seeds before pooling.
- **PASS — Production scoring path.** I traced generation through the 60-second, 4-GiB sandbox, last-line reader, `run_nlopt.correct`, cell hulls and reference scorer. The imported `run_nlopt.py` matches the supplied copy by SHA-256.
- **FAIL — Registered answer contract.** The reader extracts the last numeric substring from a line and accepts “no best solution” anywhere in it. Both routing and grading inherit that behavior. The concrete missing branch appears in finding 1.
- **PASS — Fit/evaluation leakage.** The policies use fixed prompts and gates. Generation uses the question, program and permitted feedback. Gold enters grading and retrospective categorization. The bootstrap carries each problem’s arms, seeds and models together within task.
- **PASS — Matched baseline.** The hull uses all eight registered comparators, the null point, randomized mixtures and free disposal at OURS’s mean input-plus-output tokens in each cell. The build reports zero unmeasured input-token counts. The five-task calculation uses the registered full OptiBench third and audited MAMO subset.
- **PASS — Registered rivals.** RESAMPLE uses a fresh original-prompt draw with seed offset `100+s`. REVISE receives the failed program and fixed revision request. Both share OURS’s implemented trigger, agreement gate, THINK fallback and token accounting. Both enter the decision hull.
- **FAIL — Example-free feedback.** An actual evaluation repair prompt included a worked library example. Finding 2 identifies the row.
- **FAIL — Every job independently reconciled.** The 56 available `EXIT` logs agree with the recorded return codes and end times, and the available `START` stamps agree. The first cancelled smoke has a Slurm cancellation stamp. For the pre-start cancellations, the manifest records cancellation, but scheduler accounting was inaccessible, so I could not independently verify every job. All 48 final shards recorded success.
- **PASS — Preregistration lock.** The SHA-256 of `prereg.md` is `ff8b15ce6e9e6e8f8ea5943ba0bb6c99feae60fc35a9445f8c9c8ac400d70580`, exactly matching `prereg.lock`.
- **PASS — Recorded sanity and smoke fixtures.** The record reports 10/10 stored crashes and 19/19 scorer fixtures passing. The successful smoke covers one model, two tasks, five problems per task, three seeds and all arms. Its diagnostic fixture contains no number, and its example check looks for a Markdown fence. Both defects identified below pass those fixtures.
- **FAIL — Full-run identity with the smoke.** Smoke 4 and the initial full launch record `8ec78fac4786`. Replacement jobs record other revisions, including `3da83a4e45ed` and `3dcab61902f5`. The supplied code tree hashes to `a55c51232f00…` under the documented recipe. These hashes do not establish which generation or scoring files changed.
- **PASS — Aggregate and displays.** The decision values agree across `per_unit.jsonl`, `metrics.json` and the rounded results table. The per-task gains in table order are −2.52, −0.64, −9.31, −12.39 and −13.26 points. The separately reported output-token-only gain is −2.36 points. There is no plotted figure under `results/`.
- **FAIL — Compute budget.** The table records 48.26 GPU-hours against 40 registered. The decision frontier uses model tokens, so this overrun does not change the row arithmetic.
- **PASS — Publication titles.** I verified all four external works and located the internal E-0228, E-0230 and E-0231 preregistrations. I could not independently identify the historical “records 10–18” from that reference alone. [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128) · [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) · [Large Language Model Cascades with Mixture of Thoughts Representations for Cost-efficient Reasoning](https://arxiv.org/abs/2310.03094) · [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/abs/2408.03314)

```audit
pass: false
verdict: unscorable
interval: "Implemented policy: −3.9061 pp, registered bootstrap 95% [−4.6222, −3.3101] pp. Strict-contract policy: unavailable."
blocking:
  - class: D
    flip: "kill -> unscorable"
    bound: "The recorded upper endpoint would have to rise 3.3101 pp to remove KILL. I found 427 CHEAP evaluation seed rows with accepted terminal lines outside the bare-number/exact-sentinel contract, including 148 in seed 1, 142 in seed 2 and 137 in seed 3. Each CHEAP draw participates in two cyclic branch pairs. This is exposure, not an estimate of the corrected gain."
    finding: "On Qwen3-8B optc-72 seed 3, the terminal line was 'Optimal objective value: 34.0'. The reader accepted 34 against gold 25. Under the registered contract the line triggers repair. The recorded shard has no first-turn repair or replacement for that seed and problem. Changing its correctness flag cannot recover the missing answer, fallback decision or token cost."
    fix: "Use one full-line parser for routing and grading. Re-read stored terminal lines, generate only newly reached branches, then rebuild the affected policies, hulls and paired interval."
nonblocking:
  - class: V
    flip: "kill -> kill for the implemented feedback, with a narrower no-example claim"
    bound: "At least one confirmed evaluation prompt: gpt-oss-20b, OptiBench-270, FEEDBACK turn 1, seed 2. Its math.hypot docstring includes the worked call hypot(3.0, 4.0) and result 5.0."
    finding: "The fence-only sanity check admits executable examples embedded in library docstrings. The evidence supports repair without retrieved solved optimization problems. It does not establish repair without examples of any kind."
    fix: "Describe the observed condition as allowing library examples. To score the literal registration, strip worked examples and regenerate the affected prompt and its dependent turns."
```