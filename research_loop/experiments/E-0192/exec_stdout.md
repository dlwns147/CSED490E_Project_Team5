E-0192 (shared difficulty and restart recovery; CPU only, 0 GPU-h) is complete; the full report is in experiments/E-0192/exec_report.md. Known-answer tests passed 5/5, smoke and `precheck --smoke` passed. On the full precheck, the only line is "exec-report must say smoke_passed: true". This comes from the CLI, which passes a fixed report dict without that field; this report says smoke_passed: true.

The model was fitted on the 140 development problems from E-0163's archived seed pairs (gpt-oss-120b; seed 0 at 96k, seed 1 live at 32k). On the 140 held-out problems:
- **Recovery.** Among the 74 first-draw misses at 24k, the accepted recovery of the second draw was 10.8%. The shared-difficulty model predicted 26.4% and the independence rival 37.8%.
- **Matched cost.** The replayed restart gave 46.4% strict-judge validity at 34.2k mean charged tokens, against 57.4% for the single-attempt hull at the same cost. The gain is −11.0 pp, with a simultaneous 95% interval of [−18.2, −3.7].
- **Size gate.** The gate, written before held-out scoring, flagged both the predicted separation (10.5 vs MDE 10.9 pp) and the 3-pp target (MDE 10.6 pp) as not resolvable.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0192/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "matched baseline when the restart costs more than the costliest anchor (22.3% of draws; not at the point estimate)", registered: "measured hull at equal mean cost, no extrapolation", ran: "best anchor at lower cost (free disposal); gain is then an upper bound", affects_decision: false}
  - {what: "blind validity sensitivity on changed submissions", registered: "blind validity sensitivity; audit specifications and references", ran: "no human labels exist; Rogan-Gladen correction with the 17/20, 3/20 judge fixture rates; no specification audit", affects_decision: false}
  - {what: "specification choices not in the prereg", registered: "family-adjusted piecewise hazard, pooled attempt/length-bin acceptance", ran: "families <10 problems pooled as other (11 families); hazard bins 0/8/16/24/32/48/64/96k; grader failures counted as not accepted", affects_decision: false}
  - {what: "smoke size", registered: "1-2 units", ran: "development problems only, internal 70/70 split, 40 draws (held-out unscored until after the size gate)", affects_decision: false}
changed_files_outside_experiment: []
summary: "Held-out 74 misses: recovery 10.8% vs shared 26.4% vs independence 37.8%; suppression 27.0 pp (sim. LCB 14.7), forecast skill 0.061 (LCB 0.019); restart 46.4% at 34.2k tok vs hull 57.4%, gain -11.0 pp [-18.2, -3.7]; size gate flagged both below MDE; 0 GPU-h."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** E-0192 ran on E-0163's archived proof attempts (gpt-oss-120b, one seed pair per problem). On 74 held-out problems whose first draw had not finished by 24,000 tokens, a fresh 32,000-token draw produced a judge-accepted proof 10.8% of the time. A model where each problem has its own difficulty predicted 26.4%; a model where draws are independent predicted 37.8%.

**What was run.** A time-to-completion model was fitted on 140 development problems. It combines a per-problem difficulty factor (lognormal, fitted spread 1.28, 95% interval 0.91 to 1.54) with a stepwise completion rate over the token count and a pooled acceptance rate by completion length. The rival is the same model with no shared difficulty. On 140 held-out problems the model's recovery forecasts were scored. The restart policy was also replayed: stop the first draw at 24,000 tokens and, if no proof finished, buy one 32,000-token draw. It was compared with uninterrupted single attempts at the 16k, 32k, 48k and 96k caps, mixed to the same mean token cost.

**Result.**
- Recovery below the independence forecast: 27.0 percentage points. Simultaneous lower bound 14.7; predicted above 0.
- Brier score of the forecasts: 0.129 with shared difficulty vs 0.190 independent. Skill 0.061, lower bound 0.019; predicted above 0.
- Restart: 46.4% valid at 34,156 tokens. Matched single-attempt baseline: 57.4% (13% 48k cap, 87% 96k cap). Gain −11.0 points, bounds −18.2 to −3.7; predicted upper bound below +3.
- The 96k single attempt alone: 57.9% at 35,069 tokens.
- One seed pair per problem; 2,000 bootstrap draws with model refits.

**Checks.**
- Known-answer tests pass: charge arithmetic, zero-variance equals the independence forecast, parameter recovery on simulated data, and an exact match to E-0163's archived accuracies.
- The smoke check passed.
- Strict judge error from the 40-proof human fixture: 17 of 20 valid proofs accepted, 3 of 20 invalid proofs accepted. Corrected for these rates, the gain is −8.3 points (interval −18.7 to +4.9).
- The size gate, written before held-out scoring, found both the predicted separation (10.5 vs a minimum detectable effect of 10.9 points) and the 3-point target (minimum detectable effect 10.6) too small to resolve at 140 problems.

**Caveats.**
- The shared-difficulty forecast still lies well above the observed recovery; its interval, 20.7 to 34.5%, does not reach the observed 10.8%.
- 54 of the 74 second draws hit the 32,000-token cap.
- In 22% of bootstrap draws the restart cost more than the 96k attempt. There the baseline was the 96k attempt itself, so the gain is an upper bound.
- No human labels exist for the changed submissions.
- Specification choices not in the prereg: families with fewer than 10 problems pooled, and the bin edges.
~~~
