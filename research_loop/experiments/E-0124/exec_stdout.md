E-0124 (PFORCE, forced proof at 16k from stored prefixes plus a medium-effort diagnostic) ran to completion on one Slurm RTXPro6000 job (0.394 GPU-h of the 2.0 cap, including image check, server start-up and the dry run). Forcing the 95 open-thinking attempts at 16,000 tokens gave a strict-valid rate of 0.095 (9/95) and a paired utility gain of -3.13 U against continuing to 48k, with a one-sided 90% interval [-8.37, +1.92] U: neither the win rule nor the kill rule fired. Medium effort used 6.28 ktok per attempt (0.186 of one 48k attempt) at a strict-valid rate of 0.25 (one 48k attempt: 0.367). All CPU tests, the judge sanity (0.85), the fork integrity check and `precheck` passed. Full report: `experiments/E-0124/exec_report.md`; numbers: `results/analysis.json`, `results/metrics.json`.

Predictions against results (30 problems, forced and continuation arms on the same 120 stored attempts, 60 fresh medium attempts, one seed each):
- force16_gain_lb90_U: win if above 0; observed -8.37 U.
- force16_gain_ub90_U: kill if below 0; observed +1.92 U.
- forced_valid_rate: win if above 0.15; observed 0.095 (80% clustered interval 0.052 to 0.140).
- label_or_input_charge_sign_change: below 0.5; observed 0 (gain -1.46 U with audit labels on the audited proofs, -9.54 U with the 16k prefix charged as input); the propagation simulation flips the sign (see caveat).
- medium_ktok_ratio_vs_one48: below 0.65; observed 0.186.
- medium_valid_rate: above 0.20; observed 0.25.
- judge_audit_agreement_forced: above 0.75; observed 0.829 (29/35; continued proofs 0.714, 25/35).
- heldout_n_req_force16_ub90: below 560; observed 1,346 with the prereg formula 1.96 x s_D_ub^2 (s_D 22.8 U at m = 4, 90% upper bound 26.2 U), 336 with 0.49 x s_D_ub^2 (the formula for a 4 U gain).

Other facts: forced mean cost 16.7 ktok per attempt (all 95 forced proofs completed, mean 2,066 tokens, none truncated), forced accuracy 25.0% against 36.7% for continuing (-11.7 points, 17.1 ktok saved); forced utility 16.6 U, ONE@48k 19.8 U, medium 21.9 U; forced minus the interpolated fixed-cap frontier at the same cost: +6.9 U.

Deviations: the one-item check ran inside the GPU job under the E-0124 path (prereg names E-NEW-A); the dry run is 3 real forks kept as data; the generation stop was set at 1.5 h (never reached; job elapsed 0.39 h); the prereg n_req formula is inconsistent with a 4 U gain (both values reported); the blind audit could not hide the arm perfectly (problem texts repeat, style differs); a propagation simulation was added for unaudited labels. Claude did the blind audit of 70 proofs (35 forced, 35 matched continued) itself.

Caveats: with unaudited proofs redrawn at the audited judge-vs-audit rates the gain is +1.0 to +6.9 U (10th to 90th percentile) and positive in 96.8% of draws, so the sign is not robust to audit labels; the screen has an MDE of about 12 U; planted-coverage test 3 passed with two rates exactly on their thresholds (0.507 and 0.15).

```exec-report
status: done
gpu_h_used: 0.394
results_dir: experiments/E-0124/results
sanity_test_passed: true
infeasible: false
deviations:
  - "one-item check ran inside the GPU job with the E-0124 path (prereg names E-NEW-A)"
  - "dry run = 3 real forks with the main-phase seeds, kept as data and judged"
  - "generation stop at 5400 s from job start (1.5 h) instead of 1.6 h; never reached, job elapsed 1419 s"
  - "prereg n_req formula 1.96*s_D_ub^2 is inconsistent with a 4 U gain; metrics.json uses it as written, analysis.json also has 0.49*s_D_ub^2"
  - "blind audit by Claude could not fully hide arm (problem texts repeat across items); extra propagation simulation for unaudited labels"
changed_files_outside_experiment: []
summary: "forced 16k: p_F 0.095 (9/95), gain -3.13 U [lb90 -8.37, ub90 +1.92], neither win nor kill; medium: 0.186 of 48k tokens, valid rate 0.25; tests and sanity passed; 0.394 GPU-h"
```

~~~brief
**What changed.** We now know that forcing a proof at 16,000 tokens from the stored thinking prefix gives a strict-valid rate of 9.5% (9 of 95 forks), and that medium effort uses only 18.6% of the tokens of one 48k attempt.
**What was run.** E-0124 (PFORCE) took the 120 stored high-effort attempts of E-0114 on 30 proof problems; for the 95 attempts still thinking at 16k tokens it wrote the closing tokens and let gpt-oss-120b write the final proof (up to 6,000 tokens), and it also ran 60 fresh medium-effort attempts (2 per problem). A strict judge graded every new proof, and Claude audited 70 proofs blind. The comparison is paired per prefix against letting the same attempt continue to 48k.
**Result.** Forced proofs: strict-valid rate 0.095 (predicted win above 0.15); paired utility gain -3.13 U with a one-sided 90% interval from -8.37 to +1.92 U (win needs a lower bound above 0, kill needs an upper bound below 0, neither fired); accuracy 25.0% against 36.7% for continuing, tokens 16.7 against 33.8 ktok per attempt. Medium effort: 6.28 ktok per attempt, ratio 0.186 (predicted below 0.65), valid rate 0.25 (predicted above 0.20). Judge-audit agreement on forced proofs 0.829 (predicted above 0.75). Held-out size 1,346 problems with the prereg formula (predicted below 560), 336 with the formula for a 4 U gain. One seed per attempt, 30 problems.
**Checks.** All CPU tests passed (two planted-coverage rates sit exactly on their thresholds), judge sanity 0.85, fork integrity 3 of 3, one-item check passed; the job used 0.394 GPU-hours of 2.0. Deviations: dry run used 3 real forks, generation stop set at 1.5 hours, one-item check ran inside the GPU job.
**Caveats.** With unaudited proofs redrawn at the judge-versus-audit disagreement rates, the gain turns positive (+1.0 to +6.9 U) in 96.8% of draws, so the sign of the gain is not robust to grading; the minimum detectable effect is about 12 U; the audit could not fully hide the arm; the held-out size depends on which formula is used.
~~~
