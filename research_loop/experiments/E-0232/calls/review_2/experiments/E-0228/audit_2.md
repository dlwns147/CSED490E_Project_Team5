# Audit E-0228

## Recomputed verdict

**HOLD.** OURS used **75.85%** of ALWAYS-THINK+F’s tokens with pool construction charged. The promotion ceiling was **60.01%**. Its accuracy was **0.32 percentage points below** the baseline hull, well short of the 3-point deficit required for KILL.

| Locked decision row | Recomputed value | Reference scorer’s 95% interval | Decision and margin |
|---|---:|---:|---|
| WIN if `gain_vs_hull > −0.0101` | −0.003204 | [−0.014186, 0.007327] | Met by 0.006896. The interval crosses the threshold. |
| WIN if `token_frac < 0.6001` | 0.758534 | [0.747285, 0.770581] | Missed by 0.158434. The entire interval exceeds the ceiling. |
| KILL if `gain_vs_hull < −0.03` | −0.003204 | [−0.013998, 0.006925] | Missed by 0.026796. The entire interval exceeds the cutoff. |

I reconstructed all 15 charged hulls from the per-unit arm accuracies and token counts. In every cell, the reconstructed gain and token fraction agree with the decision records to within \(3\times10^{-15}\). Problem weighting reproduces `metrics.json`. Equal cell weighting also gives HOLD, at −0.008001 gain and 0.874385 token fraction.

The intervals are the saved reference-scorer bootstrap results. I did not rerun the bootstrap. They resample 3,480 model–problem records with each cell’s hull and token denominator held fixed. They therefore describe less uncertainty than a calculation that also re-estimates those quantities would address. The registered decision uses point values.

## Validity

- **PASS — coverage.** Each model contributes 202 OptiBench, 656 MAMO, 82 BWOR, 92 LogiOR and 128 OptMATH problems. All 15 cells meet the 82-unit floor. The build reports complete three-seed stage coverage. LLMOPT is present in the 12 cells where stored, as registered.
- **PASS — production scoring path.** The finalizer invokes `build.py`, which calls `run_nlopt.correct()`. The stored-reader check reports 37,431/37,431 matches. OptiMind programs were re-executed with the common reader. LLMOPT used stored final-round output because its saved code was truncated. The packet allows independent reconstruction from graded arms onward. It does not contain the raw programs and keys needed to repeat every grade.
- **FAIL — fit/evaluation separation could only be verified for the supplied selector.** `gen.py` excludes the target ID when choosing a source program and uses execution agreement without gold labels. The packet lacks the historical `fact_from` records needed to verify that exclusion for every stored stage. I found no demonstrated self-retrieval.
- **PASS — matched decision baselines.** The arms use the same evaluation problems. Every fact-using policy receives one amortized pool charge per problem. The no-charge figures would meet both promotion rows, at −0.002032 gain and 0.546789 token fraction. The lock explicitly selects the charged comparison.
- **PASS — registered rival diagnosis.** The builder compares each accepted cheap pair with the same problem and seed’s full-think answer, counting recoveries and reversals separately. On Qwen3-8B OptiBench, full thinking recovered 29 answers and reversed 16, a net 13/606. On Qwen3-8B MAMO it recovered 32 and reversed 100. The diagnosis supports a task-specific effect.
- **PASS — run records.** All 21 started jobs have matching START, EXIT, return code and ledger times, including both failed smoke jobs. Job 1736093 has a cancellation-before-start event and a terminal abandoned record. The packet contains no independent `sacct` extract for that cancellation.
- **PASS — lock integrity.** The SHA-256 of `prereg.md` matches `prereg.lock`: `3ba55c1b32f1bcb2fd95c5fbf4faa02fba638ce0e35f1db45258c1f3cd7ed2bd`.
- **FAIL — amendment timing is unverified.** The packet contains an earlier decision table for 10 cells and 1,559 model–problem records, including the old OURS and DIFF. The final hash authenticates the amended text. It cannot establish when the simplified method was selected relative to inspection of those results.
- **PASS — sanity and smoke continuity.** Regrading found zero correctness differences in 30 stored rows per task. The final fixture passed 23/23 checks, and the production smoke scored all 15 cells. Excluding the subsequently added reporting-only `hull_setters.py` exactly reproduces the final smoke code hash `73ca737c…`. The full build uses the smoked builder.
- **FAIL — retry ablations.** The last amendment requires a retry turn on reached failures. The builder substitutes an independent full-think sample from the next seed. The primary OURS arm ends after one full think, so this deviation affects the ablation claim.
- **PASS — reported decision tables.** The charged pooled values, per-cell hulls and displayed precision agree with the unit records. The 127-item audited OptiBench subset is reported separately from the 202-item decision cell. There is no separate graphical figure in the packet.
- **FAIL — citation verification is partial.** I verified the identifiable Snell paper and the OptiBench benchmark title. I also located the Xiao benchmark-quality study. The packet does not establish the version of its cleaned keys or include the cited internal inventory, FINDINGS 10–23, directives or E-0225 record. [Snell et al.](https://arxiv.org/abs/2408.03314) · [OptiBench Meets ReSocratic](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3deb687c44d3687ace0729e5db3b4efd-Abstract-Conference.html) · [A Survey of Optimization Modeling Meets LLMs](https://ijcai.org/proceedings/2025/1192.pdf)

```audit
pass: true
verdict: hold
interval: "WIN gain [-0.014186, 0.007327], WIN token fraction [0.747285, 0.770581], KILL gain [-0.013998, 0.006925]."
blocking: []
nonblocking:
  - class: V
    flip: "hold -> hold"
    bound: "OURS and DIFF have identical per-problem accuracy and charged tokens on 3,461 of 3,480 model–problem records. On Qwen3-8B MAMO, removing DIFF moves the reported hull gain from 0.0 to +4.0 percentage points."
    finding: "The amended OURS and the registered difficulty baseline use the same two cheap samples and the same full-think fallback. Their agreement tolerances differ. Proximity to a hull containing DIFF gives little evidence that OURS contributes a distinct allocation mechanism."
    fix: "Keep DIFF in the registered verdict. Identify the shared decision rule and use the existing hull-without-DIFF column when describing performance against other policies."
  - class: V
    flip: "hold -> hold"
    bound: "On Qwen3-8B LogiOR, 87 of 276 seed-level paths reached the substituted stage under OURS+SB+R."
    finding: "The next seed receives the original problem. It never sees the failed attempt, so the reported ablation cannot measure the benefit or cost of a failure-conditioned retry."
    fix: "Label the measured ablation as independent resampling and mark the registered failure-conditioned retry result unmeasured."
  - class: V
    flip: "hold -> hold"
    bound: "The stored-only table already exposes charged gain and cost for 10 cells, with pooled values of +1.02 percentage points and 0.856 for the earlier OURS."
    finding: "The evidence establishes the final rule and its arithmetic, but does not establish that the method amendment preceded access to decision-cell results."
    fix: "Describe the result as an evaluation of the final amended rule. Reserve a prospective-selection claim for a timestamped amendment record that establishes the ordering."
```