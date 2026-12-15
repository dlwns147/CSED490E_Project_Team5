# Audit E-0228

## Recomputed verdict

**The submitted ledger scores KILL. The registered same-reader comparison is unscorable from that ledger.** OURS falls 4.943 percentage points below the reported baseline hull, clearing the KILL threshold by 1.943 points. The specialist that sets the hull in several cells received a different answer reader. An actual BWOR output changes from correct to wrong when read by the generalist rule.

I recomputed the two charged means from the 3,255 `ours` entries for each metric and applied the strict inequalities in the locked predictions. The intervals below come from the recorded reference-scorer bootstrap. I did not rerun the scorer.

| Locked row | Ledger mean | Recorded 95% interval | Decision and margin |
|---|---:|---:|---|
| WIN if `gain_vs_hull > −0.0101` | −0.049430 | [−0.059559, −0.038765] | Misses by 3.933 accuracy points. Entire interval misses. |
| WIN if `token_frac < 0.6001` | 0.747141 | [0.735699, 0.758248] | Misses by 0.147041. Entire interval misses. |
| KILL if `gain_vs_hull < −0.03` | −0.049430 | [−0.059504, −0.039353] | Clears by 1.943 accuracy points. Entire interval clears. |

The intervals describe the submitted ledger. `build.py` subtracts a fixed estimated cell hull from each OURS outcome and divides each token count by a fixed cell denominator. `score.py` resamples model–problem IDs, so the intervals omit uncertainty from re-estimating those quantities and from the same problem appearing under three models. The locked decision uses point values.

## Validity

- **FAIL — registered coverage.** All 15 cells clear the 82-unit floor. The ledger contains 127, 656, 82, 92 and 128 problems per model across the five tasks. OptiBench specifies 202. Substituting the three full-third cell summaries yields 3,480 model–problem units, gain **−0.045507** and token fraction **0.758534**. Coverage alone preserves KILL. The full-third unit rows needed for its bootstrap are absent from the decision ledger.
- **PASS — production scorer.** The builder calls `run_nlopt.correct()` on extracted predictions. Its numeric rule is absolute error at most `max(0.01, 0.001 × |gold|)`, and a missing prediction scores wrong. The reference scorer takes the group means and gives a met KILL row precedence. [Experiment builder](./experiments/E-0228/code/build.py) · [Reference scorer](./scripts/score.py)
- **PASS — fit/evaluation separation for the registered retrieval procedure.** Both the new generator and the stored `run_form` selector exclude the target ID before choosing a source program. Pool admission uses execution and agreement. The pool is benchmark-local and label-free. I verified the selection logic, not the provenance of every historical output.
- **FAIL — matched baseline.** The generalist reader takes the last nonempty stdout line after successful execution. OptiMind’s harness intercepts Gurobi optimization and appends an `OMOBJ` answer. It also allows 200 seconds and 8 GiB versus 60 seconds and 4 GiB. The shared final grader cannot correct these upstream differences. [Generation and extraction paths](./experiments/E-0228/code/gen.py)
- **PASS — registered rival measured.** The ledger includes CHEAP, ALWAYS-THINK+F, T→T, SC-3, DIFF and OptiMind in all cells, plus LLMOPT where stored. The builder charges both cheap calls and any reached full think. DIFF uses `1e−6` relative agreement with a unit scale floor, while OURS uses the production grading tolerance. The reported hull without DIFF permits that distinction to be checked. Paired recoveries and reversals are recorded separately from the competitive verdict.
- **FAIL — run closure independently verified for 19 of 20 submissions.** All 19 started runs have matching START, EXIT, return code and timestamps, including the two failed smoke jobs. Job 1736093 has cancellation and abandonment entries documenting cancellation while pending. Its scheduler record could not be independently checked because `sacct` access was denied.
- **PASS — lock integrity.** `sha256sum -c` verifies `3ba55c1b32f1bcb2fd95c5fbf4faa02fba638ce0e35f1db45258c1f3cd7ed2bd`. Amendment timing has a separate limitation. The 02:33 stored-only output already shows decision metrics for ten cells under an earlier policy. The claim that amendments preceded *any* decision-cell scoring is therefore unsupported. The full 15-cell result came later.
- **PASS — sanity and smoke.** Regrading matched stored correctness on all 150 checked rows. The replacement smoke exercised the new generation cells, and the amended policy fixture passed 20/20. The amended production-path smoke covered all 15 cells and returned the expected HOLD at 30 units. The supplied code tree hashes to the recorded re-smoke digest `8d658cb2cb084384ab7e834df7281b9654c9fb5b5d90e54e654d78fa48779bf7`. [Smoke record](./experiments/E-0228/results/smoke/smoke.md)
- **FAIL — retry ablation fidelity.** The last amendment calls for generating a retry turn where one is missing. The builder always substitutes the next seed’s stored full think. This affects both retry ablations. The final two-stage OURS never enters that branch.
- **PASS — aggregate and display.** The recomputed ledger means agree with `metrics.json` and with the pooled table’s rounded **−4.94 points / 0.747**. Its separately labeled equal-cell means are **−9.64 points / 0.860**. There is no separate production figure. [Metrics](./experiments/E-0228/results/metrics.json) · [Result table](./experiments/E-0228/results/table_idea1.md)
- **PASS — identifiable citations.** I verified the internal inventory, the October 23 findings entries, E-0225’s preregistration, and the titles of the identifiable external sources. Snell et al. support the difficulty-allocation motivation. Xiao et al. document the benchmark cleaning. The preregistration gives no publication title for the assertion that BWOR and LogiOR lack published audits, which I could not verify exhaustively. [Snell et al., *Scaling LLM Test-Time Compute Optimally Can Be More Effective than Scaling Parameters for Reasoning*](https://proceedings.iclr.cc/paper_files/paper/2025/file/1b623663fd9b874366f3ce019fdfdd44-Paper-Conference.pdf) · [Xiao et al., *A Survey of Optimization Modeling Meets LLMs: Progress and Future Directions*](https://arxiv.org/abs/2508.10047)

```audit
pass: false
verdict: unscorable
interval: "Submitted ledger: KILL, gain −0.049430 [−0.059504, −0.039353]. Registered same-reader gain and interval unavailable."
blocking:
  - class: D
    flip: "kill -> unscorable"
    bound: "A 1.943-point decrease in the submitted pooled hull would move the point decision to HOLD with OURS fixed. On BWOR-018, OptiMind seed 1 printed the correct total 34 and then assignments ending in 'cost = 6k'. The generalist reader returns 6. The specialist wrapper appended 'OMOBJ: 34.0' and earned credit."
    finding: "The specialist reader changes actual correctness on a hull-setting baseline. On Qwen3-8B/BWOR, OptiMind alone attains the reported 64.6% hull against OURS at 44.3%. The ledger retains the resulting credit, so it cannot establish the pooled common-reader hull or which side of −3 points it falls on."
    fix: "Apply one registered reader and matched execution limits to the existing programs, restore the full 202-item OptiBench third, and rebuild the cell hulls and decision rows."
nonblocking:
  - class: V
    flip: "ledger kill -> ledger kill; false-pass attribution is narrower"
    bound: "On Qwen3-8B/BWOR the hull deficit is 20.3 points. Replacing every accepted cheap pair with its paired full think recovers 7 answers and reverses 1, a net 6/246 = 2.44 points. On Qwen3-32B/MAMO the net is (22−118)/1968 = −4.88 points."
    finding: "A competitive deficit does not establish that wrong cheap agreements caused it. The registered paired comparison measures a much smaller loss in the BWOR example and a gain from stopping in the MAMO example."
    fix: "Record the frontier verdict and the signed recovery-minus-reversal result separately."
  - class: V
    flip: "ledger kill -> ledger kill; retry-turn ablations unverified"
    bound: "On Qwen3-8B/LogiOR, 87 of 276 seed–problem paths reach the substituted stage. Its outputs can affect up to 31.5 accuracy points in that ablation cell."
    finding: "The retry rows measure an independent full-think resample. They do not establish the accuracy or cost of a turn conditioned on the previous failure."
    fix: "Label the existing rows as next-seed resampling. Use failure-conditioned outputs on the reached paths to report the registered retry-turn rows."
```