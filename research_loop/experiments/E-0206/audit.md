# Audit E-0206

## Recomputed verdict

**HOLD.** Preference training produced 119 more faithful, Lean-proved translations than double-epoch SFT across 2,048 paired draws. The gain was **5.81 percentage points**, with a registered paired-theorem 95% interval of **2.34 to 9.18 points**. All three numerical win conditions are met and the kill condition is unmet. The reference scorer nevertheless returns HOLD because three decision metrics contain only one scored unit each, against 128 required. [Per-unit results](experiments/E-0206/results/per_unit.jsonl) · [Reference scorer](scripts/score.py)

| Registered row | Recomputed value | 95% uncertainty and margin | Result |
|---|---:|---|---|
| Win · gain above 5 points | +5.8105 points | Paired interval +2.3438 to +9.1797 points. The 0.8105-point margin is inside sampling noise. | Met |
| Win · gain LCB above 0 | +2.3438 points | The lower endpoint of the paired interval clears zero. The scorer cannot estimate a separate interval from its single stored value. | Met |
| Win · token ratio below 1.10 | 1.039274 | Mean tokens per output were 3,929.37 versus 3,780.88. The single ratio gives no scorer interval, so its 0.0607 margin cannot be assessed from that row. | Met |
| Kill · gain UCB below 2 points | +9.1797 points | The upper endpoint exceeds the kill threshold by 7.1797 points. Even the lower endpoint exceeds 2 points. The scorer gives no separate interval for the UCB. | Unmet |

The gain interval above is the experiment’s stored 10,000-resample interval. As an independent arithmetic check, the paired theorem SD of 0.19453 across 128 theorems gives an approximate 95% interval of **2.44 to 9.18 points**. I did not execute either bootstrap. [Evaluation summary](experiments/E-0206/results/summary_eval.json)

## Validity

- **Coverage and gates.** Each arm has 128 distinct evaluation theorems, two wordings and eight draws per wording. Preference, double-epoch SFT and survivor SFT scored 636, 517 and 507 successes respectively out of 2,048 each. Stage 0 passed with 246 of 255 negatives dropping the ambient graph. On 24 development theorems, the projected detectable differences were 7.95, 5.60 and 4.63 points at 4, 8 and 16 draws. Sixteen was the first setting to pass. [Candidates](experiments/E-0206/results/candidates.jsonl) · [Stage 0](experiments/E-0206/results/stage0.json) · [Development gate](experiments/E-0206/results/gate.json)
- **Production scoring.** The finalizer processed all three arms through the E-0171 parser, equivalence grader and class-level Lean result path. The success predicate requires both a faithful equivalence grade and `lean_ok`. Counting those flags reproduces the arm totals above. All three arms recorded zero evaluation retries. [Production processor](experiments/E-0206/code/proc206.py) · [Finalizer log](experiments/E-0206/results/jobs/E-0206-finalize.log)
- **Fit and evaluation separation.** The 346 distinct training-pair IDs have zero overlap with the evaluation IDs. The E-0171 manifest contains no repeated reference class. Positive selection uses training theorems, and negative selection uses training-only teacher samples. Two evaluation theorems were exposed during the smoke test. Full-run evaluation outputs were also generated and graded before the development gate was applied. The gate itself reads only development theorems, and I found no path from evaluation grades into fitting or draw-count selection. [Pair construction](experiments/E-0206/code/build_pairs.py) · [Lane script](experiments/E-0206/code/lane206.sh) · [Finalizer](experiments/E-0206/code/finalize.sh)
- **Baseline and registered rival.** Both trained arms used the same 346 positives. Preference used 255 same-prompt negatives, and the planted negative-only likelihood check passed on both pairs. The registered six-epoch SFT rival ran, and the survivor arm reused the E-0171 adapter. **The training-token match failed:** preference used 4,540,446 gradient-bearing target tokens versus 5,429,556 for double SFT, a ratio of **0.83625**, outside the registered 10% tolerance. The estimated forward-compute ratio was 0.97829. A comparison satisfying the training-token control could move the gain across the five-point threshold. [Training summary](experiments/E-0206/results/summary.json) · [Preregistration](experiments/E-0206/prereg.md)
- **Run reconciliation.** Both smoke runs, all three full arms and the CPU finalizer have matching successful exits. The logged durations for smoke GPU, smoke CPU, preference, double SFT and survivor SFT are 618, 28, 13,301, 12,891 and 8,522 seconds. The finalizer ran from epoch 1796465532 to 1796465617 and exited 0. Its duplicate ledger entry has the same stamps. [Experiment ledger](experiments/E-0206/jobs.jsonl) · [Engine ledger](experiments/E-0206/results/jobs.jsonl) · [Run logs](experiments/E-0206/results/jobs)
- **Lock and citations.** The preregistration SHA-256 matches the lock exactly: `6767e2c4962eaeb22b0d11fa2514281ed1ea1fe64337c7c9c5422f0cd2819469`. The preregistration cites no external publication by title. I verified the internal dependency titled *countermodel-veto self-training versus valid-sample self-training*, its named manifest, specs, candidates, gate and training builder, and the local `sft_lora.py`. Its gate records the cited SD of 0.2386 and detectable difference of 5.9 points. The compute-node base-model directory was unavailable on the audit host. [Lock](experiments/E-0206/prereg.lock) · [E-0171 preregistration](../../../E-0171/prereg.md) · [E-0171 gate](../../../E-0171/results/gate_dev.json)

## Code findings

1. **Decision-metric serialization changes the verdict.** `analyze206.py` writes 128 theorem differences for the point gain, then writes each confidence bound and the token ratio once under a synthetic unit ID. `score.py` checks coverage separately for each registered metric. This makes three rows short and changes the numerical PROMOTE to HOLD. Copying each scalar across 128 IDs would produce spurious zero-width intervals. The scorer needs the paired theorem values and a way to derive each registered aggregate from them. [Metric writer](experiments/E-0206/code/analyze206.py) · [Coverage rule](scripts/score.py)
2. **The preference update uses two dropout draws for the same negative.** With LoRA dropout active, `train206.py` computes the DPO coefficient from one negative forward pass and applies it to the gradient of another. That changes the preference-arm update from the stated exact DPO gradient and can move the measured gain. The negative-only sanity check uses a single pass per update and does not test this discrepancy. Its magnitude and direction in the full run are unknown. [Training implementation](experiments/E-0206/code/train206.py)
3. **The blind review is unverified.** The analysis sampled 132 of 659 changed output pairs, meeting the 20% sampling requirement. The recorded status says the sample awaits review. No completed blind judgments were evidenced. [Evaluation summary](experiments/E-0206/results/summary_eval.json)

```audit
pass: false
verdict: hold
interval: "Paired theorem gain +0.05810546875, registered 95% interval [0.0234375, 0.091796875]. The +0.05 win threshold lies inside."
blocking:
  - "LCB, UCB and token ratio each have one scored unit against 128 required. This changes the reference verdict from promote to hold."
  - "The registered training-token match failed: preference/double-SFT = 0.83625."
  - "The DPO coefficient and negative gradient use different dropout draws. The effect on the narrow win margin is unquantified."
nonblocking:
  - "The blind sample covers 132 of 659 changed pairs. Completed judgments were not evidenced."
  - "Two evaluation theorems were used for smoke testing and full evaluation outputs were processed before the dev gate. No fit or gate dependence on their grades was found."
  - "The compute-node base-model directory could not be inspected on the audit host."
```