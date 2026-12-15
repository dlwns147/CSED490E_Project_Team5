# Audit E-0212

**The registered rows yield KILL. The audit fails the preregistered identical-policy check.** LIVE scored 3.57 percentage points below the comparator hull at its mean generated-token cost. The result rules out the target 5-point gain on the measured runs. The separate contrast for retained interpreter state remains inconclusive.

## Recomputed verdict

Both decision rows use the same 160 per-problem gains in `per_unit.jsonl`. Their mean is **−0.035717**. At LIVE’s mean of 12,418.61 generated tokens, the hull mixes 95.71% FULL and 4.29% SHORT-1@2. That gives hull accuracy 0.276342 against LIVE’s 0.240625.

| Registered row | Value | Reference scorer 95% interval | Decision |
|---|---:|---:|---|
| WIN if gain > +0.050 | −0.035717 | [−0.060314, −0.010717] | Misses by 8.57 points. The threshold is outside the interval. |
| KILL if gain < −0.010 | −0.035717 | [−0.063171, −0.011388] | Clears by 2.57 points. The threshold is just outside the interval. |

The preregistration also requires rebuilding the hull within each paired problem resample. The recorded 4,000-draw interval is **[−0.062934, −0.014148]**. Its upper bound clears both the −0.010 row threshold and the +0.050 futility bound. I checked the point estimate from the unit values and the hull arithmetic. The bootstrap endpoints come from the saved outputs and inspection of the resampling code, without rerunning it.

LIVE minus INV-EMPTY was **+0.015625**, with 95% interval **[−0.009375, +0.043750]**. That interval includes both zero and the preregistered +0.030 worthwhile effect. The experiment therefore leaves open whether retained objects help. LIVE minus EMPTY was +0.0250 [0.0000, +0.0501], while EMPTY minus FULL was −0.0594 [−0.0938, −0.0281].

## Validity

- **Coverage passes.** All eight arms have the same 160 distinct evaluation IDs as the E-0185 manifest. The four fork shards each logged 480 reconciled rows and the four comparator shards each logged 160, covering 320 problem-seed observations per arm with seeds 211 and 212. All eight shard logs reported zero unresolved rows and zero errors.
- **Production scoring passes.** `grade_row` uses E-0185’s `b0_parse.parse` on the final channel and applies the same nonempty-box and normalized-gold equality test as `grade_exact`. The decision analysis consumes that exact score. The more permissive parser score is reported separately.
- **Fit/evaluation separation passes.** The raw tau-selection rows contain precisely the ten engineering IDs, six records each for three candidate cutoffs and two seeds. None occurs among the 160 evaluation IDs. Tau 8,000 won with 4/20 correct and was frozen before the first panel lane started.
- **The registered baseline and rivals are present.** The six fork arms share the prefix, incur its cost, inherit the same remaining limits and receive identical outcomes on early finishes. FULL, LIVE and MASK receive interpreter copies. LIVE and INV-EMPTY share the inventory with the registered framing. All seven comparators enter the hull. FULL alone scored 0.275 at 11,978.76 tokens, beating LIVE by 3.44 points while using fewer tokens.
- **The identical-policy gate fails.** On `pe755`, seed 211, concurrent FULL and FULL2 differed by 5,549 tokens and one exact answer. On `pe341` they differed by 1,087 tokens. Serving the pair sequentially still gave 7,360 versus 6,718 tokens on `pe755`, with both answers scored wrong. The `pass: true` smoke flag predates that sequential check. The discrepancy affects the same two quantities that determine the hull, and FULL supplies 95.71% of its weight. The available checks do not establish the magnitude or direction of this effect on the panel.
- **Exit accounting is incomplete across the two ledgers.** All seven runs in the experiment-level `jobs.jsonl` have corroborating end times and exit codes, including the finalizer’s `START 1796464297` and `EXIT 0 1796464321`. For `fork_3`, the payload log supplies the omitted start time, `1796457972`. In `results/jobs.jsonl`, five Slurm starter records report `rc=1` while their payload logs end `rc=0` for jobs 1732331–1732335. Their starter logs corroborate the outer failure, and their payload logs corroborate successful generation and complete row counts. This is a real accounting discrepancy with no identified loss of scored units.
- **Lock passes.** The SHA-256 of `prereg.md` matches `prereg.lock` exactly: `222273e1ded8bad43c068ed4a6454fee62f4cc2640837809a34ede41e42c9fba`.

## Code findings

`score.py` bootstraps the exported gains with the full-panel hull weights fixed. Its two row intervals differ because they consume successive random draws. `e212_stats.gain_boot` implements the registered uncertainty calculation by resampling problem IDs jointly across arms and rebuilding the hull at each draw’s LIVE cost. Both calculations agree on KILL here.

The independent-comparator seed formula reuses a random seed across nominal replicates. For a given problem, SHORT-1@2’s second attempt under seed 211 gets the same initial seed as its first attempt under 212. RESTART-T has the analogous overlap on successive restarts. Also, SHORT-1@2 selects the first boxed **completed attempt in generated-token time** and reconstructs the losing attempt’s charge afterward. An earlier box within a final response or different tool latency can change a literal first-to-box race. These issues can move the comparator point. Removing both independently timed comparators still gives a fork-only gain of −0.034375 [−0.062500, −0.012500].

## Citation checks

I verified the internal E-0185 preregistration, *Live fixed-budget closure on Project Euler*, and gap 2 of scout `261205-155052`, *Part A — Keep the Python workspace across an Euler reasoning restart*. The three identifiable public works exist under the following titles.

- *Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* supports the short-m@k citation. I could not verify a separate work titled “RESTART” from the preregistration’s attribution. [arXiv 2505.17813](https://arxiv.org/abs/2505.17813)
- *The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management*. [JetBrains Research](https://kairos.jetbrains.com/research/publications/complexity-trap)
- *DTOC: Dynamic Tool Output Compression for Adaptive Context Management in AI Agents*. [arXiv 2609.26121](https://arxiv.org/abs/2609.26121)

```audit
pass: false
verdict: kill
interval: "gain_vs_hull = -0.035717, paired hull-recomputed 95% CI [-0.062934, -0.014148], n = 160"
blocking:
  - "The preregistered identical-policy check failed on generated tokens and exact correctness. The sequential repeat still failed token equality on pe755. FULL anchors the decision hull."
nonblocking:
  - "LIVE minus INV-EMPTY spans both zero and +0.03, leaving the retained-state mechanism unresolved."
  - "Five Slurm starter exit codes disagree with successful payload exits. The affected shards have complete reconciled rows."
  - "The generic scorer fixes hull weights during resampling. The registered hull-recomputed interval also supports KILL."
  - "Independent comparator seeds overlap across replicates, and SHORT-1@2 uses completed-attempt token time for the race. The fork-only hull also supports KILL."
  - "A separate RESTART citation could not be identified from the preregistration."
```