E-0159 (Part A answering frontier) is now reported as infeasible for its fresh closure arms, by PI decision: the fresh closure arms could not be measured as registered. 644 of the 1,784 fresh attempts were zero-token client time-outs, so held-out comparisons over all 170 Euler + 276 MathConstruct problems x 4 seeds are impossible, and gpt-oss-120b is not rerun. The replay reference points (stored P03 samples, 0 GPU-h) and the exploratory closure numbers stay as descriptive results. No new GPU run was made; precheck prints only the reminder that the report must say `smoke_passed: true`, which it does.

## Cause of the time-outs (from shard rows, shard logs and server logs; inferred, not proven)
- What failed: every error row is `TimeoutError('timed out')` with 0 generated tokens recorded. 644 of 939 attempts that were written (322 Euler, 322 MathConstruct; 69% of what finished, 36% of the 1,784 planned). They are spread over all six shards, all four seeds and both panels (`results/raw_local/full_shard*`).
- Where it fires: many error rows have a wall time of 120.0 to 120.1 s, which is exactly two tries x 60 s. The harness retries an attempt once, and the only 60 s timeout in the path is `poc/llm.py` `post_json` (line 73, `urllib` timeout 60), used for `/tokenize` (called after every tool turn and for each probe prompt). The other error rows (up to about 4,400 s) are the same failure striking later in an attempt, after earlier turns succeeded; the attempt is restarted by the retry and fails again. The client-side `openai` timeout is 200,000 s (`POC_TIMEOUT`), so it is not the generation requests that time out.
- Not KV-cache preemption: `grep -i preempt` finds 0 lines in all nine server logs (kept: last 400 lines of each); GPU KV-cache usage never exceeded 26.6% (peak per shard 16 to 27%).
- Not GPU queue saturation in the usual sense: waiting requests were 0 in almost all logged intervals (one shard peaked at 46 waiting once); running requests peaked at 17 to 37 per shard, far below the 256 default limit. But generation throughput was low (shard medians 67 to 335 tokens/s with up to 37 running), i.e. the engine was mostly idle while requests were pending.
- Most likely cause: the single-process HTTP front end of the vLLM server (and the 4-CPU job) was saturated by the full-vocabulary entropy probes. Each probe returns logprobs for all 201,088 tokens (JSON of that size per request; 545 + 905 successful probes in the analysed rows, many more attempted), which the server must serialize and the client parse, with 40 workers per dataset (two datasets per shard, 80 client threads) plus sandbox processes on 4 CPUs. A blocked event loop answers `/tokenize` late, which trips the 60 s timeout. Supporting facts: the smoke and 10-problem dry runs (up to 16 workers per dataset) had 0 error rows, and the failures appear only in the 40-worker full run; the timing of server stalls is not in the kept logs, so this remains an inference.
- Redesign advice (gpt-oss-20b per the small-model rule): do not request full-vocabulary logprobs; obtain entropy from a server-side reduction (for example a top-k of 20 with the tail mass, or a sampled-token entropy estimate), or probe at fewer boundaries; tokenize locally with the model tokenizer instead of the `/tokenize` endpoint; raise the urllib timeout and do not turn a transport time-out into a zero-token result (retry the request, not the attempt); cap workers per shard at about 16 and keep a per-shard GPU-h budget; keep a heartbeat log of request latency.

## Results kept (descriptive; unchanged)
- Replay reference points on stored P03 samples (seeds 161-164; accuracy % [95% CI] @ generated ktok): Euler ONE 48.1 [41.6, 54.7] @ 9.83, RESTART 50.7 [44.1, 57.5] @ 13.73, short-1@4 53.5 @ 28.52, ASC-2 51.8 @ 25.36, MAJ@4 53.5 @ 39.34, DeepConf-offline high 54.1 @ 39.34; MathConstruct ONE 79.8 [73.2, 85.9] @ 5.18, RESTART 81.5 [75.0, 87.5] @ 6.21, short-1@2 82.2 @ 7.65, short-1@4 84.8 [78.2, 90.9] @ 12.36, ASC-2 81.6 @ 14.80, MAJ@4 82.2 @ 20.73, DeepConf-offline 84.1 @ 20.73. Detectable paired difference about 2 points on each panel. Source: `results/analysis.json` (`stored`).
- Exploratory fresh closure numbers (non-error attempts only, 46 Euler and 81 MathConstruct held-out problems, partial seeds, fast-attempt bias): every closure arm below the unclosed attempt in accuracy; entropy versus static closing unresolved. Source: `results/analysis.json` (`fresh`, status "EXPLORATORY").
- GPU-h: about 9.1 real (recorded 22.63 under the old queue-time accounting), as stated in the previous hand-off.

```exec-report
status: done
gpu_h_used: 9.1
results_dir: experiments/E-0159/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "GPU-hours accounting", registered: "12 GPU-h cap including smoke and discarded work", ran: "recorded 22.63 under the old queue-time accounting; estimated real about 9.1 from lane timestamps", affects_decision: false}
  - {what: "closure probe cap", registered: "final answer left room under the original total cap", ran: "closure generation capped at 512 tokens in the full run (1024 in the dry run)", affects_decision: false}
changed_files_outside_experiment: ["poc/b0_part_a.py"]
summary: "Infeasible for the fresh closure arms: 644 of 1,784 fresh attempts were zero-token client time-outs (most likely the 60 s /tokenize timeout hit while full-vocabulary logprob responses saturated the server front end; no KV preemption, KV use under 27%), so held-out comparisons over all problems and seeds are impossible; replay reference points and exploratory closure numbers kept as descriptive."
```

~~~brief
**What changed.** E-0159 is now marked infeasible for the fresh closure arms (static forced close and entropy-triggered close): they could not be measured as registered. The replay reference points for Euler and MathConstruct stand as descriptive results.
**What was run.** No new GPU work. I examined why the fresh attempts failed, using the shard rows, shard logs and server logs.
**Result.** 644 of the 1,784 planned fresh attempts (322 per panel) ended as zero-token client time-outs, which rules out held-out comparisons over all 170 + 276 problems times 4 seeds. There was no KV-cache preemption (0 log lines), KV-cache use stayed under 27%, and almost no requests waited. Many failed attempts took exactly 120 s, which is two tries of the 60 s timeout on the tokenizer endpoint, so the likely cause is a saturated server front end from the full-vocabulary probe responses (about 201,000 values each) with 80 client threads on 4 CPUs.
**Checks.** Fixtures pass 5 of 5; precheck prints only the reminder to state smoke_passed true, which the report does.
**Caveats.** The cause is inferred: the kept server logs cover only the last 400 lines, and the dry run with fewer workers had no errors. For a redesign on gpt-oss-20b, avoid full-vocabulary logprobs, tokenize locally, retry requests rather than attempts, and cap workers per shard.
~~~
