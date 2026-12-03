I'm keeping my vote at **S3** and parking C-0043. Voter 2's point that nothing is locked is real, but locking C-0043 would register a test whose result the record already predicts.

- **The fixed rule has already been measured.** It is PROV2. On Euler, PROV2 − ONE came out at +1.93, +1.85, +0.88 and +0.98 U, with every interval except one covering 0. All four are below δ_U = 2.0 [OBS:docs/prereg/PREREG_DIFF.md l.1511–1512, l.1612; OBS:iterations/0005-S1/synthesis_check1.md].
- **Rule 11 rules out running it.** On Euler (n = 170), the close relative P-PHP had MDE ≈ 4.7 U [OBS:CHARTER §6, G-0007], so the plausible effect of about 1–2 U is below any likely MDE. On OR and MathConstruct, provenance adds nothing beyond difficulty [OBS:E-0017], so the plausible effect there is about 0. The likely results are "underpowered" or "excludes 2 U for a heuristic gate", and the second is an incremental negative [INFER].
- **The prereg is not executable as written.** The known-answer fixture's truths (W = 5, G = 3) hold only for one attempt order, but the estimator averages over both orders, so the control fails by construction. The results root also resolves to a folder without the inputs, so every family would be marked infeasible [OBS:synthesis_check1.md]. Repairing that would be a fifth S1 spent on a test with near-zero information gain.
- **G-0007 points to S3.** Its revive condition is "a mechanism model predicts ≥ 5 U". Only a hypothesis stage can produce such a model.
- **What S3 should produce.** Hypotheses with a selector/stopping model that predict where the C-0042 headroom lives, for example rescue mass a versus discordance and trace signals. Each must predict ≥ 2 U, checkable on stored rows with a minimal, executable prereg.
- **Why not S1.** The C-0043 decomposition (G as a sum of rescue, harm and cost terms) is still useful, but as the analysis tool S3 hypotheses are tested with, not as an experiment on its own.

```vote
next: S3
focus: [C-0042, C-0029, C-0035]
reason: "C-0043 re-runs PROV2, which is already measured below 2.0 U on Euler and has ~0 plausible effect on OR/MC (E-0017), so rule 11 forbids running it; S3 must supply mechanism models predicting >=2 U (>=5 U to meet G-0007 revive_if) for capturing the C-0042 headroom"
est_cost_gpu_h: 0
unresolved_fatal:
  - "C-0043 prereg not executable as written: fixture-1 truths (W=5,G=3) hold only for one order under ordered-pair averaging; results root resolves to results/x44, which lacks tirsub3_S0_*/tirsubf_OWN_* inputs (synthesis_check1)"
  - "C-0043 fixed rule is PROV2, already measured on Euler at +0.88..+1.93 U, all below delta_U=2.0; plausible effect < MDE on Euler and ~0 on OR/MC (E-0017), violating rule 11"
kill: []
park: [C-0043]
kill_direction: false
exploration_exception: false
calibration_passed: null
escalate: true
escalate_reason: "Fifth S1 would pass without a locked prereg; C-0043 re-specifies the pre-loop PROV2 rule whose Euler results are already below threshold; STATE.stage (S1) disagrees with the iter-5 operator history entry (S1->S3). Non-blocking."
```