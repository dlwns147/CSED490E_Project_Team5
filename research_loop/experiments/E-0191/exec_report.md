# E-0191 execution report: final-channel proof extension (replay; stopped at the size gate)

E-0191 replayed E-0163's archived gpt-oss-120b proof draws (one uninterrupted 96k-cap draw per problem, high effort) to test a phase rule: stop at 32,000 generated tokens unless the final-channel header is already visible, and then extend to 36,000. On the 140 development problems, the rule beat random extension at the same mean charge by +2.8 pp (joint 95% bounds [0.0, +6.3], after fix round 2). Against the uninterrupted frontier it gained +0.7 pp ([-4.2, +4.1]). The registered size gate then stopped the run: the plausible gain against the frontier (dev upper bound 4.1 pp) is smaller than the held-out minimum detectable effect (4.9 pp). The 140 held-out outcomes therefore stay sealed, and the two registered bound metrics are null (HOLD). The known-answer tests passed (6/6), the smoke run and both prechecks passed, and the run used 0 GPU-hours.

## Question
Does extending a draw from 32k to 36k generated tokens only after it has entered the final channel buy more strict-valid proofs per charged token than (a) extending unfinished draws at random at the same expected charge, or (b) the best uninterrupted-cap mixture (E-0163's 16/32/48/96k replays) at the same mean charge?

## What was run (CPU only, 0 GPU-h)
- Inputs: E-0163's raw data (`~/SJ/POSTECH/nlp_data/rloop_raw/E-0163`) for the 280 eval problems, read through `E-0163/code/analyze.py` (load_unit, jverd, arms) without changing it. Each problem's gen0 draw has its full token IDs and logprobs (280/280 have ID length equal to T), and every finish is `stop` (completed).
- **F** (phase at the cutoff) is 1 when the token pair 200005 17196 (`<|channel|>final`) lies wholly inside the first 32,000 tokens. The first header found agrees with E-0163's logged `think_end` on 280/280.
- **Y** is 1 when a draw still running at 32k completes by 36,000 tokens (inclusive) with a strict-judge VALID proof. A finish at exactly 32,000 counts as complete at the cutoff.
- **Charge** = prompt tokens + generated tokens, as in E-0163. The primary accounting is one streamed request with max_tokens 36,000, which the client stops at 32,000 unless F=1, so no prefix is re-sent. The sensitivity `resend` uses a hard 32k call plus a continuation call that re-sends prompt + 32,000 tokens as input, charged in full. Its random rival is re-matched on that charge.
- **Random rival**: the expected outcome when each unfinished draw is extended with probability q = E[FB]/E[B]. **Frontier rival**: the best measured cap or two-cap mixture at the policy's mean charge. Both are re-matched in every problem-bootstrap draw (4,000 draws). The bounds are simultaneous 95% bounds (Bonferroni over the 2 rivals, 1.25%/98.75% percentiles). Unresolved grading labels are carried as the extreme bound over every assignment of them (fix round 1). Dev has 5 grading failures, so 32 assignments; all 5 are outside the 32k-36k window.
- **Split**: the problems were sorted by sha256("E-0191|split|v1|pid"), giving 140 dev and 140 held-out (`results/split.json`). The split was frozen before any outcome was read.
- **Size gate** (the rule was fixed in code before held-out outcomes were read): s_D = dev bootstrap SD × √140, and MDE = 2.80·s_D/√140. The plausible gain is the dev simultaneous upper bound. The held-out half is opened only if that bound is at least the MDE for both rivals.
- **Blind audit** of the changed submissions: all 14 gen0 proofs completed between 32,001 and 36,000 tokens (both splits) went into a shuffled packet with phase, arm and judge removed (`results/audit/packet.md`). A separate Claude grader saw only the packet and labelled them under the strict rubric (`results/audit/labels.json`, `notes.json`). Only the 8 dev labels were joined; the 6 held-out labels stay unjoined. No reference solutions are available for this pool. The grader found no malformed problem statements.

Commands, run from the rloop root through `python -m rloop job --exp E-0191`:
- `--smoke --gpus 0 -- bfcl/bin/python experiments/E-0191/code/e0191.py smoke`: runs the tests, then 24 problems through the same scoring code. `precheck --smoke` passed.
- `--profile cpu --name prep -- bfcl/bin/python .../e0191.py prep`
- `--profile cpu --name analyze -- geo/bin/python .../e0191.py analyze`. The first try under the bfcl venv failed (rc 1, no matplotlib) and was rerun under the same name with the geo venv.

## Results: development split (140 problems, 1 archived draw each; strict offline judge)
Source files: `results/summary.json` and `results/metrics.json`.

| Arm | Judge-valid | Mean charged tokens / problem |
|---|---|---|
| E-0163 single 16k (replay) | 35.7% | 13,833 |
| E-0163 single 32k (replay) | 46.4% | 21,848 |
| E-0163 single 48k (replay) | 56.4% | 26,708 |
| E-0163 single 96k | 59.3% | 31,408 |
| **Phase rule (32k, extend to 36k if F=1)** | **49.3%** [40.7, 57.1] | 21,862 |
| Random extension, same charge (q = 0.009) | 46.5% | 21,862 |
| Frontier mixture at the same charge (0.376×16k + 0.624×48k) | 48.6% | 21,862 |

| Contrast (pp, joint 95%: 1.25th/98.75th percentiles, extreme over all 32 label assignments; corrected in fix round 2) | Judge labels | Blind-audit labels on changed proofs |
|---|---|---|
| Phase − random | +2.82 [0.00, +6.27] | +2.12 [0.00, +4.93] |
| Phase − frontier | +0.65 [-4.21, +4.09] | +0.83 [-3.91, +3.55] |
| Phase − random (resend charge) | +2.58 [0.00, +5.39] | +1.96 [-0.01, +4.45] |
| Phase − frontier (resend charge; phase costs 22,783) | -0.83 [-5.81, +1.80] | -0.55 [-5.41, +1.63] |

- **Mechanism counts (dev).** 57 of 140 draws were still running at 32k. Phase at the cutoff: 83 completed, 53 in analysis, 4 in an open final message. All 4 F=1 draws completed by 36k, all judge-valid (blind audit: 3 valid, 1 invalid, JMO_2012_2). They used a mean of 465 extra tokens and finished 2,027–2,419 tokens after final-channel entry. Of the 53 F=0 draws, 4 completed by 36k and 2 were judge-valid (blind audit: 1). Their mean extension charge was 3,871 tokens.
- **Yield per 1,000 extension tokens.** E[FY]/E[FB] = 2.15 versus E[Y]/E[B] = 0.029 (judge labels).
- **Length clues.** Mean logprob of the last 1,000 tokens before the cutoff was -0.21 for F=1 and -0.75 for F=0. Logprobs are available for 140/140 and token IDs for 140/140. There were 0 transport failures and 0 retries in the source draws.
- **Size gate.** Phase vs random: s_D = 16.3 pp, MDE 3.86 pp, dev upper bound 6.27 pp, so this contrast was resolvable. Phase vs frontier (after fix round 2): s_D = 20.8 pp, MDE 4.93 pp, dev upper bound 4.09 pp, so it was not resolvable. Result: STOP, and the held-out half stays sealed.
- **Structural upper bound.** The rule can change only draws with F=1. That caps its gain over the 32k cap at P(F=1): 4/140 = 2.9 pp on dev and 5/140 = 3.6 pp on held-out. F is a cutoff covariate, so counting it opens no outcome. Both are below the frontier MDE.
- **Blind audit vs judge (8 dev proofs).** They agree on 6/8. Both disagreements are judge-VALID / audit-INVALID: IMOSL_2001_22 (F=0) and JMO_2012_2 (F=1).
- **Judge error** (E-0163 fixture, 40 human-labelled proofs): accepts 17/20 valid and 3/20 invalid proofs.

## Registered metrics
`worst_rival_valid_gain_lcb_pp` and `worst_rival_valid_gain_ucb_pp` (group writeout) are null because the registered size gate stopped the run before the held-out comparison. Decision row: "wide bounds or missing inputs → Hold". The predictions were a lower bound > 0 (p = 0.15) and an upper bound < 0 (p = 0.25). Neither was measured.

## Figure
`results/figures/acc_tokens.png`: dev validity against mean charged tokens for the cap frontier, the phase rule, random extension and the frontier mixture.

## Deviations
1. Held-out not evaluated: the registered size gate stopped the run. The bound metrics are null and the per_unit rows are dev only (split fit). (affects_decision: false; this is the prereg's own stop branch.)
2. Two choices the prereg leaves open: the primary charge assumes a streamed stop (no re-sent prefix), with the resend charge reported beside it; and simultaneous bounds use Bonferroni. (affects_decision: false)
3. The changed-submission audit was done by a blind Claude subagent rather than a human; its labels are used only as a sensitivity analysis.

## Fix round 1 (audit round 0 feedback)
1. **Every label assignment.** The bounds now take the extreme over every permissible assignment of the unresolved labels. Dev has 5 grading failures: bmo2_2022_4, IMOSL_2016_14, EGMO_2016_4, BMOSL_2021_24 and bulgarian-EMT_2011_12_1. None of them is in the 32k-36k window; they enter only through the 16/32/48/96k anchors. That gives 2^5 = 32 assignments, all enumerated exactly with the same 4,000 bootstrap draws (`bounds()` in code/e0191.py).
   - The simultaneous bounds are the min and max over the 32 assignments; s_D is the maximum over assignments.
   - Phase − frontier: [-3.63, +3.55] pp, with point estimates from +0.21 to +0.92 across assignments (before: [-3.32, +3.54]). [superseded in fix round 2: these were 2.5th/97.5th percentiles]
   - Phase − random: unchanged at [+0.70, +5.62], because no unresolved label enters that contrast.
   - **Gate, re-assessed on dev only:** the frontier MDE is 4.93 pp and the dev upper bound is 3.55 pp, so the result is still STOP. The held-out half remains sealed. [fix round 2: 4.09 < 4.93, still STOP]
2. **Figure.** The frontier is now drawn as the upper concave hull of the cap mixtures; the 32k cap lies below the 16k-48k chord on dev. The measured caps are shown as separate open markers.
3. **New tests.** Two known-answer tests were added: the upper hull drops a dominated cap, and a mixed label assignment sets each unit separately. All 8 tests pass, and `precheck --smoke` passes.
4. **Exploratory row, not part of the decision:** the mean logprob of the last 1,000 tokens before 32k, over all 57 dev draws still running at 32k (all 57 have logprobs).

   | Group | n | Mean logprob |
   |---|---|---|
   | Entered the final channel (F=1) | 4 | -0.21 |
   | Not in the final channel (F=0) | 53 | -0.75 |
   | Valid by 36k | 6 | -0.37 |
   | Not valid by 36k | 51 | -0.75 |
   | Complete by 36k | 8 | -0.41 |
   | Not complete by 36k | 49 | -0.76 |

   - AUC of this logprob for predicting validity by 36k: 0.89. For predicting completion by 36k: 0.88.
   - Within F=0 drafts only (2 valid by 36k vs 51 not): AUC 0.67.
   - For separating F=1 from F=0: AUC 1.00.
   - Source: `results/summary.json`, `descr.dev.exploratory_lp_tail1000_at_cut`.
   - Commands: `job --smoke --gpus 0 --name smoke_fix1 -- geo/bin/python .../e0191.py smoke`, then `precheck --smoke`, then `job --profile cpu --name analyze_fix1 -- geo/bin/python .../e0191.py analyze`. CPU only, 0 GPU-h.

## Fix round 2 (audit round 1 feedback)
- **Percentile level.** The code used the 2.5th/97.5th percentiles (ALPHA_SIM = 0.05/2), while this report stated 1.25th/98.75th. The code now uses ALPHA_SIM = 0.05/2/2, which gives the 1.25th/98.75th percentiles and joint two-sided 95% coverage across the two rivals.
- **Test.** Known-answer test 9 checks the levels: on 0..10000 the bounds must be exactly 125 and 9875. All 9 tests pass.
- **Recomputed development envelope.** Extreme over all 32 assignments of the unresolved labels, same 4,000 draws:
  - Phase − frontier: [-4.21, +4.09] pp.
  - Phase − random: [0.00, +6.27] pp.
  - The fix-round-1 bounds above, [-3.63, +3.55] and [+0.70, +5.62], were at the 2.5th/97.5th percentiles; the table now shows the corrected values.
- **Gate, re-assessed on development only.** The frontier upper bound is 4.09 pp, below the MDE of 4.93 pp. The paired spread is unchanged (20.8 pp), so the MDE is unchanged. Result: STOP. The held-out half remains sealed.
- **Commands.** `job --smoke --gpus 0 --name smoke_fix2 ... smoke`, then `precheck --smoke` (OK), then `job --profile cpu --name analyze_fix2 ... analyze`. CPU only, 0 GPU-h.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0191/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "held-out comparison not run; registered size gate stopped (worst_rival_valid_gain_lcb_pp and worst_rival_valid_gain_ucb_pp null, per_unit dev rows only)", registered: "140 dev + 140 held-out with stop at a justified upper bound if plausible gain < MDE", ran: "dev 140; frontier dev UCB 4.09 pp (1.25/98.75 percentiles, extreme over all 32 label assignments) < held-out MDE 4.93 pp -> stop, held-out sealed", affects_decision: false}
  - {what: "extension charge interpretation", registered: "B = charge for extension, same token accounting as E-0163", ran: "primary = streamed stop at 32k unless F (no re-sent prefix); resend-charged variant reported beside it", affects_decision: false}
  - {what: "simultaneous bounds method and blind auditor", registered: "simultaneous 95% across rivals; blind audit of changed submissions", ran: "Bonferroni percentile bootstrap at 1.25/98.75 (4000 draws), extreme over all 2^5 label assignments; blind Claude subagent labels used as sensitivity only", affects_decision: false}
changed_files_outside_experiment: []
summary: "Fix 2: percentiles corrected to 1.25/98.75; dev phase-frontier [-4.21,+4.09] pp, phase-random [0.00,+6.27] pp over all 32 label assignments; gate still stops (4.09 < MDE 4.93); held-out sealed (HOLD)."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```
