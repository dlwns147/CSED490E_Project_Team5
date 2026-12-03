# Iteration 66, stage D (design), thread T07: gate response and final version

## Summary

The reviewer did not pass the draft. I accept five of its seven issues and take the other two in modified form, and the decisions change the plan. The draft's main problem was that it asked the queue to admit a full 15 GPU-hour screen whose code and dry run did not exist. I accept the reviewer's counter-proposal on that point. This stage now locks only a small preparation ticket, PSCREEN-PREP, of at most 1.5 GPU-hours. It builds the instrument, runs synthetic and grader tests, and does a 10-problem dry run with full logging. The main screen stays in design status. It comes back as a second preregistration after the preparation results, with the statistics fixed below.

I also checked the two papers I cite, in this session. The short-m@k paper is "Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning" [FACT:arXiv:2505.17813]. It launches k generations in parallel, stops once the first m reasoning chains finish, and takes a majority vote over those m. The Open Proof Corpus paper is "The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs" [FACT:arXiv:2506.21621]. Its abstract describes over 5,000 human-evaluated proofs. The page I fetched did not say whether its labels are binary. Nothing has been measured yet. Effect sizes are unknown and the planning figures below are speculation. The preparation run replaces them with measurements.

## Response to the review

| # | Reviewer's issue | Decision | What changes |
|---|---|---|---|
| 1 | No code or dry-run evidence exists, and a future `preflight` stage does not satisfy admission | accept | The locked ticket is PSCREEN-PREP only. The main prereg is withheld until PREP returns code, manifest, test outputs, traces and a measured cost. Replay is defined as truncating one fixed request stream, so no server cap changes. Retry and cancellation charges are explicit. |
| 2 | The sign-class falsifier is invalid, because conditioning on a negative estimate from 3 attempts does not make the true utility negative | accept | The falsifier is removed. The renewal equations stay as justification and as synthetic code checks. The 8% threshold is restated in terms of mean charged tokens. |
| 3 | Admission projected the minimum detectable effect (MDE) only against ONE@48k | accept | Admission now projects every primary contrast, with selection repeated inside the bootstrap and audit uncertainty included. A grid cell that cannot resolve its contrast triggers a redesign, not an admission. |
| 4 | Decision regions overlap, failure to beat a baseline is read as explanation, and the cascade and medium-effort rules omit accuracy or utility | accept | Three separate outputs per contrast. The comparison is against the strongest measured baseline, chosen on the development half. The cascade must improve utility. "Pointless" language is removed. |
| 5 | The grader test passes an always-rejecting grader, and the audit estimator is unspecified | accept | The test now has valid controls and invalid counterparts, with both thresholds frozen. The audit correction uses a Horvitz–Thompson estimator with policy-selection weights. |
| 6 | The C-0107 and C-0142 readouts lack frozen bins, events and censoring | accept | Frozen below. |
| 7 | The forcing ceiling `100·Ĝ_i(48k)` is not an upper bound | alternative | The reviewer's bound is correct and adopted. I add that it can be estimated per attempt without conditioning per problem. When its upper confidence limit is below 2 U, forcing is excluded against continuing at that cutoff. That is a real, assumption-free result, not only a prioritization rule. It does not speak to forcing against restart. |

## Analysis

### C-0138: restart at a dev-selected cutoff (lead target)

**The model.** All costs are in thousands of tokens, and U = 100·acc − 0.5·ktok [OBS:CHARTER.md]. For problem i, let F_i(b) be the probability that a fresh attempt completes a proof within b tokens. Let G_i(b) be the probability that it completes a valid proof. Let M_i(b) be the expected tokens charged, and u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000.

RESTART(b, K) submits the first completed proof and gives up after K attempts. Under independent fresh attempts the expected number of runs is N_i = Σ_{j=0..K−1} (1 − F_i(b))^j. The sum form stays well defined when F_i = 0. Then
- U_i(RESTART) = N_i·u_i(b);
- ΔU_i(RESTART − ONE@b) = (N_i − 1)·u_i(b) [INFER].

**The registered consequence.** Restart can add value over its own single capped attempt only through problems where u_i(b) > 0, that is G_i(b) > M_i(b)/200,000. M_i(b) is the mean charged tokens, which is at most b. With M_i = 16,000 the threshold is 8%, but a cutoff of 16k does not by itself imply it [INFER].

**What is tested.** The reviewer showed that classifying problems by the sign of û_i from 3 attempts and testing the held-out gain does not falsify the model, because the true u_i can be positive when û_i is negative. That test is dropped. The substantive test is the held-out policy contrast, with the cutoff chosen on one half of the problems and scored on the other. The renewal formulas are used only as synthetic implementation checks.

**Trivial explanations, each with its own baseline.**
- Any gain is just capping: the dev-selected fixed cap and the matched-cost mixture.
- Any gain is just lower effort: the medium-effort arm.
- The judge favours short proofs (C-0111): the strict re-reading, stratified by length.

**Prior work.** Short-m@k stops on thinking completion and votes among the first m [FACT:arXiv:2505.17813]. Here no check exists at answer time, so the policy submits the first completed proof without knowing whether it is valid.

### C-0107: long thinking wastes tokens (descriptive only)

The screen cannot tell wasted reasoning from problem heterogeneity. The readouts, frozen now, are all pooled across problems with a problem-clustered bootstrap:
- **Bins** (thousands of thinking tokens): [0,4), [4,8), [8,12), [12,16), [16,24), [24,32), [32,40), [40,48].
- **Completion hazard**, per bin. The event is a whole-proof end inside the bin. The at-risk set is attempts still thinking at the bin start. Attempts still thinking at 48k are right-censored and not counted as failures.
- **Validity among completions**, per bin.
- **Truncation rate** at 48k.

The C-0142 yield curve is valid proofs per thousand tokens at each cutoff. If the interval for (best yield below 48k) − (yield at 48k) crosses 0, the location of the maximum is reported as unresolved.

### C-0139: forcing the proof at a cap (still untested)

Let a_i be the probability that an attempt is still thinking at cutoff b. Let u_i^C be the conditional utility of continuing after b. The utility of forcing satisfies u^F ≤ 100, because validity is at most 1 and future cost is at least 0. This gives, per problem,

ΔU(FORCE − CONTINUE) ≤ E_i[a_i·(100 − u_i^C)].

I estimate it per attempt, with no per-problem conditioning: the bound equals 100·P̂(thinking at b) minus the mean over attempts of 1{thinking at b}·(100·V − 0.5·(ktok_total − b/1000)). The bootstrap interval is problem-clustered.
- **If the upper 95% limit is below 2.0 U,** forcing cannot add a useful effect over continuing at that cutoff, and I would propose parking that contrast.
- **If it is not,** a bounded 16k prefix-fork ticket is designed.
- The bound says nothing about forcing against restart. For that, the analogous bound replaces u^C with the fresh-restart utility.

### C-0140 (medium effort) and C-0141 (20b-first cascade)

- **C-0140.** Medium-effort ONE minus the dev-selected strongest high-effort policy. "Matches" requires two things: a utility lower 95% bound above −2 U, and an accuracy lower bound above −5 points. Mean tokens are reported alongside.
- **C-0141.** Every 20b attempt is paired with every 120b attempt on the same problem. Per problem, ΔA_i = G_s,i(b_s) − F_s,i(b_s)·G_l,i(48k) and ΔC_i = M_s,i(b_s) − F_s,i(b_s)·M_l,i(48k). A cascade is a candidate only if accuracy is non-inferior within 5 points, tokens fall, and utility improves with a lower bound above 0. The 20b cap b_s ∈ {16k, 32k, 48k} is dev-selected. Active parameters are read from each model's config at the `build` stage.

### Evaluation first (rule 14)

**Grader known-answer test, both classes, frozen now.**
- **Valid controls.** 10 Open Proof Corpus proofs with human-certified correct labels. Whether the corpus labels fit our strict rubric is itself a rubric-disagreement readout.
- **Invalid counterparts.** 10 proofs, each with one planted, consequential false lemma. The strict re-reading verifies that the error is consequential.
- **Pass.** The judge accepts at least 8/10 controls and rejects at least 8/10 invalid proofs.
- **Power.** With 10 per class, this catches only gross failures such as an always-rejecting or always-accepting grader. It is not a calibration.

**Audit correction (main screen).**
1. Freeze the held-out policies after the cross-fit.
2. Sample the audit set by Poisson sampling, with known inclusion probabilities π_a, over attempts that carry policy-selection weight in any primary policy. Stratify by judge verdict × arm × length tercile.
3. Claude re-reads each sampled proof blind. This is model evidence, not independent ground truth.
4. Corrected accuracy of policy π adds Σ_a w_{π,a}·(audit_a − judge_a)/π_a, where w_{π,a} is the share of tuples in which attempt a is submitted.
5. Each problem's corrected contrast is one cluster statistic, so the problem bootstrap carries audit-sampling variance.

The corrected interval is conditional on the realized selection. A result is called grading-robust only if the corrected interval falls in the same decision region as the uncorrected one. An inconclusive audit is reported as grading-sensitive.

### Replay and accounting contract

- **One request configuration.** Every attempt is generated once at max_tokens = 48k, and every policy cutoff truncates that logged stream at token b. This is equivalent to cancelling the identical request at token b, so no server cap is changed.
- **Cancellation overrun.** The dry run issues 10 live streaming cancels at b = 8k and records the extra tokens generated after the cancel. The overrun is reported as a deployment sensitivity.
- **Logical attempt.** One logical attempt is one seed. On an error, the attempt counts as not completed and is charged up to the error. The single same-seed retry is logged, but it is not a replay attempt. Its tokens go into a separate measurement-overhead line. If the error rate exceeds 2%, the screen is infeasible.
- **Completion and charges.** Completion, ties, and the no-submission case are as in the draft: the final message must end naturally before the cutoff, all tokens are charged, and V = 0 if nothing completes.

### Decision regions (all contrasts)

Three separate outputs per contrast:
- **(a)** evidence for Δ > 0: the lower 95% bound is above 0;
- **(b)** useful effect excluded: the upper bound is below δ (δ = 2.0 U, the smallest effect of interest per directive C-0033, or the 5-point margin for accuracy);
- **(c)** imprecise: otherwise.

"Positive but below useful size" is a valid combined outcome. Failure to beat a baseline is unresolved unless (b) holds. Pilot results change no claim status.

**Baselines.** The strongest baseline is chosen on the dev half from the following, and then compared with restart on the held-out half:
- the fixed-cap grid;
- the cost-matched mixture along the measured cap frontier;
- medium effort;
- short-1@k by thinking completion, with the write-up charged;
- whole-proof first-finished, labelled as an adaptation.

The mixture is recomputed inside each bootstrap replicate. Where the frontier does not reach the restart cost, the mixture is reported as unavailable.

### Admission, to be computed from PREP

- **Per-contrast projection.** For each primary contrast c (utility versus ONE@48k, versus the strongest dev baseline, and versus the mixture; accuracy non-inferiority), project n_req(c) = (2.80·s_up,c/δ_c)². The 10-problem dry run gives only a noisy spread, so s_up is the one-sided 90% upper bound on s_D, which is 1.47 × the measured s_D with 9 degrees of freedom. A grid cell is not selected on only 10 problems.
- **Selection inflation.** The planted-effect test reports how much the selection step inflates the bootstrap standard error compared with a fixed policy. That factor is applied to the dry-run spread.
- **Audit variance.** It is projected from the dry-run audit residuals, with audit size n_aud ≤ 300 so that audit variance stays at or below 25% of the total.
- **Rule.** Admit only if the largest n_req is at most the eligible pool and the projected cost is at most 16 GPU-hours. Beyond 16 GPU-hours, the budget may go up to 30 only with the stated MDE as justification. Otherwise redesign, for example by moving the medium and 20b arms to their own ticket. If that does not resolve the contrasts either, the screen is infeasible as designed, not falsified.

**Planning, speculation.** With s_D ≈ 15 U, n = 200 gives an MDE of about 2.97 U, which is above δ = 2.0 U. Reaching 2.0 U would need about 440 problems. So the 200-problem plan is probably underpowered against stronger baselines, and the dry-run measurement may force a redesign. Whether the spread is really 15 U is unknown. The cheapest check is the dry run.

## Open questions

- Per-problem completion rates, throughput, cancellation overrun and s_D are unknown. PSCREEN-PREP measures them for under 1.5 GPU-hours.
- Whether the strict judge is usable on gpt-oss's own proofs is unknown until the grader test and the dry-run audit.
- Contamination of the competition years in gpt-oss's training data is reported only as a descriptive stratum.
- QED-Nano artifact access is not part of this ticket.

## Ranked shortlist

1. **PSCREEN-PREP.** It is the cheapest step that decides whether the main screen is executable and adequately powered.
2. **Main PSCREEN screen (C-0138, C-0140, C-0141, C-0142, C-0107).** It returns as a second prereg after PREP.
3. **16k prefix-fork for forcing (C-0139).** Only if the forcing bound is not excluded.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0138","notes":"Iteration 66 D (final): the locked ticket is the preparation run PSCREEN-PREP (build, synthetic accounting and planted-effect tests, grader known-answer test with valid controls and invalid counterparts, a 10-problem dry run with full logging and live cancellations). The main screen (200+ Open Proof Corpus problems x 6 high-effort gpt-oss-120b attempts at 48k, cross-fitted cutoff selection repeated inside the problem bootstrap) stays in design status until PREP returns. The earlier sign-class falsifier is withdrawn because a negative estimate from 3 attempts does not make the true utility negative; the renewal equation Delta U = (N_i - 1) u_i(b) is kept only as a synthetic implementation check."}
{"op":"update","id":"C-0107","notes":"Iteration 66 D (final): descriptive readouts with frozen bins (0-4, 4-8, 8-12, 12-16, 16-24, 24-32, 32-40, 40-48k thinking tokens), completion hazard over the at-risk set still thinking at bin start, right-censoring at 48k, and validity among completions; pooled across problems with a problem-clustered bootstrap; no mechanism reading."}
{"op":"update","id":"C-0139","notes":"Iteration 66 D (final): still untested. The assumption-free bound on forcing minus continuing at cutoff b is E_i[a_i(100 - u_i^C)], with a_i the probability of still thinking at b; if its upper 95% limit is below 2 utility units, forcing is excluded against continuing at that cutoff only; otherwise a 16k prefix-fork ticket is designed. The earlier ceiling using natural valid-completion yield is withdrawn because it is not an upper bound."}
{"op":"update","id":"C-0140","notes":"Iteration 66 D (final): to be tested in the main screen; medium effort counts as matching only if the utility lower bound is above -2 units and the accuracy lower bound is above -5 points against the dev-selected strongest high-effort policy."}
{"op":"update","id":"C-0141","notes":"Iteration 66 D (final): to be tested in the main screen; a candidate cascade needs accuracy non-inferior within 5 points, lower tokens, and a utility improvement with lower 95% bound above 0."}
{"op":"update","id":"C-0142","notes":"Iteration 66 D (final): descriptive yield curve on the grid 8-48k; an interval for best-yield-below-48k minus yield-at-48k that crosses 0 leaves the location of the maximum unresolved."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
```

```graveyard-jsonl
```

```concept
flowchart LR
  P[10 dry-run problems] --> H["gpt-oss-120b high, 6 x 48k"]
  P --> M["gpt-oss-120b medium, 3 x 48k"]
  P --> S["gpt-oss-20b, 3 x 48k"]
  H --> R["replay: truncate stream at b, restart up to K (changed)"]
  H --> L["10 live cancels at 8k"]
  R --> G[offline strict judge + audit sample]
  M --> G
  S --> G
  G --> A["admission: MDE per contrast, GPU-h"]
```

~~~prereg
# Preregistration — PSCREEN-PREP: instrument build and dry run for the natural proof-attempt screen

- Type: diagnostic (pilot tier; changes no claim status)
- Target claims: C-0138 (primary), C-0140, C-0141, C-0142, C-0107, C-0139 (readouts to be tested in the later main screen); admission evidence for the main screen
- Question (one sentence): Can the natural proof-attempt screen (gpt-oss-120b high and medium effort and gpt-oss-20b, replayed policies, offline strict judge) be built and run as specified, with a trustworthy grader and enough projected precision to resolve every primary contrast within budget?
- Depends on: none. A separate main-screen prereg is written only after this ticket's results.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Instrument is executable as designed (supports C-0138 design) | The accounting known-answer test matches hand-computed values; the planted-effect test covers the planted values (0 and +4 U) in at least 91% of 300 replications with 1,000 bootstrap draws; dry-run error rate at most 2% | Any mismatch, coverage below 91%, or error rate above 2%: infeasible as designed (not falsified); the named instrument is repaired |
| Replay equals one request stream truncated at b | Token IDs recounted from logged streams match logged counts for 20 attempts; live cancel at 8k overruns by a small number of tokens, reported | A mismatch in counts: replay contract is broken and the ticket stops |
| Strict judge usable (C-0110 / C-0111 evaluation) | Accepts at least 8/10 valid controls and rejects at least 8/10 invalid counterparts | Fewer in either class: grader unfit, ticket stops as infeasible |
| Main screen is adequately powered (design) | For every primary contrast, n_req = (2.80 s_up / delta)^2 is at most the eligible pool and projected cost is at most 16 GPU-h (or at most 30 with MDE justification) | Otherwise the main screen is redesigned (for example secondary arms split off); the result is "underpowered as designed", not "falsified" |

## Design
- Manipulated variable: none among policies in this ticket. The generation configuration is fixed (one request config, max_tokens = 48k). Replay applies the candidate policies offline: RESTART(b,K) with b in {8,12,16,24,32,40}k and K in {2,3}, fixed caps, ONE-medium, short-1@k, first-finished, and the 20b-to-120b cascade.
- Controlled variables: checkpoint, tokenizer and vLLM config hashes; temperature 1.0, top_p 1.0; one frozen prompt (problem plus a one-line instruction to write a complete rigorous proof); seed = hash(problem_id, arm, attempt index); fresh sessions only; frozen judge prompt, model, effort and seed.
- Strongest simple baseline (compute- and tuning-matched): ONE@48k, a dev-selected fixed cap ONE@b*, and the cost-matched mixture along the measured cap frontier. Short-1@k (thinking completion, write-up charged) and ONE-medium are also replayed.
- Model / data (smallest that can answer the question): 10 problems drawn with numpy seed 20261203 from problem ids in `nlp_data/proof/opc/sel_items.json`, splits S2test, S3 and S4 (600 problems), without looking at labels. The manifest and its sha256 are written before generation. S1 and S2dev are excluded because they were used to develop the judge. Arms per problem: 6 gpt-oss-120b high effort, 3 gpt-oss-120b medium effort, 3 gpt-oss-20b, all at 48k.
- Seeds: 6 / 3 / 3 independent attempts per problem per arm, as above (at least 3 each).
- Known-answer / sanity tests (all must pass; a failure ends the ticket as infeasible, not falsified):
  1. Accounting: synthetic rows with truncated, empty, refused, errored, tied and all-failed attempts give hand-computed denominators and charged tokens for every policy.
  2. Planted effect: synthetic two-route attempt populations with planted RESTART gains of 0 U and +4 U; the cross-fitted estimator with selection inside the bootstrap covers the planted value in at least 91% of 300 replications; in-sample selection must show optimism bias; the ratio of bootstrap SE with selection to the SE without selection is recorded.
  3. Closed-form check: on synthetic data, tuple replay matches N_i·G_i(b) and N_i·M_i(b) within Monte Carlo error (code check only, not a test of the model).
  4. Replay: token counts and channel boundaries recomputed from the logged token IDs for 20 attempts equal the logged values; 10 live streaming cancels at b = 8k record tokens generated after the cancel.
  5. Grader: 10 valid controls (Open Proof Corpus proofs with human-certified correct labels) and 10 invalid counterparts (a planted, consequential false lemma verified by the strict re-reading); pass if at least 8/10 accepted and at least 8/10 rejected.
- Logged for every generation: full token IDs, sampled-token and top-5 logprobs, channel boundaries and channel state at each grid cutoff, finish reason, truncation flag, request id, seed, timestamps, retries and errors. A logical attempt is one seed; on an error it counts as not completed and is charged up to the error; the one same-seed retry is logged and charged to a measurement-overhead line, not replayed.
- Entry point: `host/proof/pscreen.py`, written by Claude at execution and run through `python -m rloop job` so that jobs.jsonl rows and logs are kept.

## Metrics
- Primary (diagnostic): pass or fail of tests 1–5, plus the admission table: for every primary contrast c (utility versus ONE@48k, versus the dev-selected strongest baseline, versus the mixture; accuracy non-inferiority within a 5-point margin) the measured paired SD s_D,c over the 10 problems for fixed grid policies, the one-sided 90% upper bound s_up,c = s_D,c·sqrt(9/4.168) ≈ 1.47·s_D,c, the selection-inflation ratio from test 2, and n_req(c) = (2.80·s_up,c·inflation/delta_c)^2 with delta = 2.0 U for utility and 2.80·SE ≤ 5 points for accuracy non-inferiority.
- Secondary: tokens per attempt, wall-clock and GPU-hours per attempt by arm; completion and truncation rates; error rate; channel state (thinking, writing, finished) at each grid cutoff; the forcing-bound quantities; first-reading and second-reading judge agreement; a blind strict re-reading of 40 stratified dry-run proofs for judge false-accept and false-reject rates, from which the audit-added variance and audit size n_aud ≤ 300 are projected; live cancel overrun. With 10 problems these numbers are descriptive and carry wide intervals; they are used only for admission and design.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any of tests 1–5 fails, or the error rate exceeds 2% | Infeasible as designed (not falsified); the named instrument is faulty | none | D: repair the named instrument and rerun PREP |
| All tests pass, and for every primary contrast n_req is within the pool and the projected cost is within 16 GPU-h (up to 30 with stated MDE) | Main screen is executable and adequately powered | none | D: write the main-screen prereg with the measured n, then queue it |
| All tests pass but some contrast needs more than the cost allows | Underpowered as designed | none | D: redesign (for example split medium and 20b arms off, lower K grid) or drop the contrast |
| Judge KAT passes but the dry-run audit shows false-accept or false-reject rates large enough that n_aud > 300 | Grading-limited | none | D: grader repair or a smaller claim before the main screen |
| The forcing bound has upper 95% limit below 2.0 U at every grid cutoff | Forcing is excluded against continuing (not against restart) | none (proposal: park the forcing contrast) | none for C-0139 |

## Budget
- Max GPU-hours: 1.5 total, enforced by the entry point from a running total. Planning figures (speculation, replaced by the measurement): generation about 0.8 for 10 problems × 12 attempts, judge readings of about 240 proofs about 0.15.
- Max wall-clock: 6 h on gpu-server GPUs (any of 0–7). GPU memory and temporary files are cleaned in the job wrapper on exit. Tests 1–3 and the replay run on CPU.

## Pseudocode
```
build:    write host/proof/pscreen.py; read model configs -> active params
freeze:   manifest(10 problems, seed 20261203), fold split, prompt and judge hashes
kat:      accounting(synthetic); planted(0U, +4U, 300 reps x 1000 bootstrap, crossfit + selection-in-bootstrap, coverage >= 0.91); closed-form code check
g0:       judge on 10 valid controls and 10 planted-invalid proofs; pass if >= 8/10 each
dry:      for p in 10 problems: gen(120b, high, 6), gen(120b, medium, 3), gen(20b, 3) at max_tokens 48k with full logging;
          10 live cancels at 8k; recount tokens for 20 attempts; grade with both judges; strict re-reading of 40 stratified proofs
admit:    for each primary contrast: s_D over 10 problems -> s_up = 1.47 s_D; n_req = (2.80 s_up inflation / delta)^2;
          projected GPU-h from measured tokens/GPU-h; write admission.json (pass, redesign, or infeasible)
report:   results/proof/pscreen_prep/ with traces; apply decision table; cleanup gpu-server
```
~~~

~~~brief
**What changed.** The proof thread now has a small preparation run, not a 15 GPU-hour screen, as its next step, and the main screen is on hold until that run returns code, tests and a measured cost.
**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we build and run a fair comparison of restarting at a token cutoff against one long attempt, a well-chosen fixed cutoff and lower reasoning effort, and will it be precise enough to give an answer?
**Result.** The reviewing model rejected the first design because the code and dry run did not exist yet. We accepted that. The preparation ticket builds the code, runs a 10-problem dry run with full logging, tests the proof grader on known-good and deliberately flawed proofs, and computes whether each required comparison can be resolved within 16 GPU-hours. We also dropped a flawed test and fixed an invalid bound for the forcing idea.
**Why we think so.** Reasoning only. No proof from this generator has been graded yet. The two papers we cite were checked in this session.
**What would prove it wrong.** The preparation ticket fails if the grader accepts flawed proofs or rejects good ones, if token accounting does not match, or if the main screen would need far more than 16 GPU-hours to detect a 2-point utility difference. A failure means the design was not executable or not precise enough, not that restarting is wrong.
**Disagreements.** None remaining; one reviewer point was adopted with a small addition (the forcing bound can be estimated per attempt).
**Next.** Run the preparation ticket (at most 1.5 GPU-hours), then write the main-screen preregistration from its measurements. The main screen would cost about 12–30 GPU-hours.
~~~

## Vote

- The reviewer is right that the design gate needs executed evidence, so this stage locks only the bounded preparation ticket.
- The next step is its results, so analysis (A) is the right stage once they arrive.
- Priority stays high: the ticket cheaply shows whether the whole restart line is measurable.

```vote
next: A
focus: [C-0138, C-0140, C-0141, C-0142, C-0107, C-0139]
reason: "Run the bounded preparation ticket (code, synthetic tests, grader test with valid and invalid proofs, 10-problem dry run) and analyze whether the proof-policy screen is executable and powered enough for each required comparison before designing the main run."
est_cost_gpu_h: 1.5
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```

```response
- issue: "The screen has no implemented entry point or dry-run evidence, and a future preflight stage does not satisfy queue admission; the replay needs an executable cancellation and retry contract."
  decision: accept
  reason: "The locked ticket is now only the preparation run (code, synthetic tests, grader test, 10-problem dry run with live cancels); the main screen returns as a second prereg after it, and replay is defined as truncating one fixed request stream with explicit retry and cancellation charges."
- issue: "The renewal-model falsifier treats a negative utility estimate from three attempts as negative true utility, so a positive held-out gain could falsely reject the model."
  decision: accept
  reason: "The reviewer's selection argument is correct, so the sign-class test is removed, the renewal equations are kept only as synthetic code checks, and the 8% threshold is restated in terms of mean charged tokens."
- issue: "Admission projects the minimum detectable effect only against one 48k attempt, not against the tuned cap, the matched mixture and the accuracy margin."
  decision: accept
  reason: "Admission now computes n_req for every primary contrast from an upper bound on the paired spread, with selection inflation and audit variance included, and redesigns when a contrast cannot be resolved within budget."
- issue: "Decision regions overlap, failure to beat a baseline is read as explanation, and the cascade and medium-effort rules can pass while losing utility or accuracy."
  decision: accept
  reason: "Each contrast now has three separate outputs (positive, useful effect excluded, imprecise), comparison is against the dev-selected strongest measured baseline, the cascade needs a utility gain, and medium effort needs accuracy and utility non-inferiority."
- issue: "The grader sanity test passes an always-rejecting grader, and the audit estimator for corrected paired policy accuracy is unspecified."
  decision: accept
  reason: "The test now has valid controls and invalid counterparts with both thresholds frozen, and the audit uses a Horvitz–Thompson correction with policy-selection weights, reported as conditional on the realized selection and as grading-sensitive when inconclusive."
- issue: "The long-thinking readouts lack frozen bins, events, at-risk sets and censoring, and a yield interval crossing zero does not show the yield peaks at the cap."
  decision: accept
  reason: "The bins, completion event, at-risk set and right-censoring at 48k are frozen, estimates are pooled across problems, and a crossing interval leaves the maximum unresolved."
- issue: "The forcing ceiling uses unconditional natural valid-completion yield, which is not an upper bound on forced-proof utility."
  decision: alternative
  reason: "The reviewer's bound E_i[a_i(100 - u_i^C)] is correct and adopted; I add a per-attempt estimator and note that an upper limit below 2 U excludes forcing against continuing at that cutoff as an assumption-free result, while the restart contrast needs its own bound."
```