I designed one pilot that covers all three targets, and wrote it up below as the stage-D synthesis. Nothing was run: I can't write files at this stage, so the entry-point script and the dry run don't exist yet, and the pilot only reaches the full run if its own dry run passes a computed precision gate and a Codex pre-flight. Before running, I can't say how large any effect will be.

# Iteration 66, stage D (design), thread T07: one natural proof-policy screen

## Summary

**What the pilot measures.** gpt-oss-120b writes hard competition proofs with no check at answer time:
- 6 independent high-effort attempts per problem, each capped at 48k tokens;
- a medium-effort arm with 3 attempts;
- a gpt-oss-20b arm with 3 attempts.

Every proof is graded offline with the stored strict judge. From these attempts, every policy except forcing is computed exactly by replaying the logged attempts. The policies are:
- restart at a cutoff (C-0138);
- fixed caps;
- the cost-matched mix of a short and a long cap;
- short-1@k;
- first-finished;
- medium effort (C-0140);
- the 20b-to-120b cascade (C-0141);
- the yield curve (C-0142) and the long-thinking readouts (C-0107).

**How this answers the iteration-59 rejection.** Codex rejected the last design for four reasons. The fixes:
- **Not executable.** The ticket now has an ordered stage chain: build → synthetic accounting tests → grader audit → 10-problem dry run → computed admission → Codex pre-flight → main run. The main stage refuses to start without both an admission pass and a pre-flight pass file.
- **Zero-variance precision gate.** The variance floor is now a fixed utility value of 15 U, not one computed from validity, so a dry run where everything is invalid cannot produce zero variance.
- **Baselines.** The cost-matched interpolation is recomputed inside each bootstrap replicate. The cutoff is chosen with 2-fold cross-fitting (pick on one half of the problems, score on the other, then swap), and that selection is redone inside the bootstrap too.
- **Grader error.** Error rates are estimated only from a blinded strict re-reading of a sample of proofs, never from the corpus's human labels.

**Forcing (C-0139)** gets no ticket. The screen logs, at every cutoff, whether each attempt is still thinking or already writing. A fork ticket is triggered only if enough attempts would be affected.

**Confidence.** The design is sound at the level of reasoning only. The planning precision figure (MDE ≈ 3.0 U at 200 problems) rests on an assumed spread of per-problem differences. The dry run replaces that assumption with a measurement.

## Analysis

### Target C-0138: restart at a dev-selected cutoff (lead)

**The model, per problem.** All costs are in thousands of tokens; utility is U = 100·acc − 0.5·ktok [OBS:CHARTER.md].
- RESTART(b, K) runs fresh attempts one after another, stops each at b tokens, submits the first one whose proof completes, and gives up after K attempts.
- With s_i = 1 − F_i(b), the expected number of runs is N_i = (1 − s_i^K)/F_i(b).
- Then accuracy A_i = N_i·G_i(b), cost C_i = N_i·M_i(b) and U_i = N_i·u_i(b), with u_i(b) = 100·G_i(b) − 0.5·M_i(b)/1000 [INFER].

**The derived prediction the pilot can contradict.** Split the gain over one 48k attempt into two parts:

U(RESTART(b,K)) − U(ONE@48k) = E_i[(N_i − 1)·u_i(b)] + E_i[u_i(b) − u_i(48k)]

- The **first term (restart term)** is the only part that a fixed cap ONE@b cannot reach. The second term is what simply capping at b already gets.
- The restart term is positive on problem i only if u_i(b) > 0, that is G_i(b) > M_i(b)/200,000. At b = 16k this means at least about 8% of attempts must give a valid proof within 16k [INFER].
- So restarting can only add value over a plain cap on problems where valid proofs within the cutoff are not rare. On problems the model almost never proves within b, restarting destroys utility.
- **Out-of-sample test.** Classify problems by the sign of û_i(b) using attempts 1–3. Measure the replayed RESTART(b,2) − ONE@b gain on attempts 4–6.
- **Falsifier.** If the gain on the û_i(b) < 0 class has a lower 95% bound above 0, the independence or accounting assumptions behind the model are wrong.

**Trivial explanations, each with its own baseline.**
- Any gain is just capping: caught by ONE@b* (a dev-selected fixed cap) and by the cost-matched 16k/48k interpolation.
- Any gain is just lowering thinking effort: caught by the medium-effort arm (C-0140).
- The judge favours short proofs (C-0111): caught by the blinded strict re-reading stratified by length.

**Why fresh attempts, not forks.** Stopping a logged 48k attempt at b is exact: autoregressive sampling of the first b tokens does not depend on the cap, and the replay uses the logged token IDs. No regeneration is needed [INFER].

**Prior work.**
- First-finished selection by thinking completion: short-m@k, which stops once the first m reasoning traces finish and majority-votes among them [FACT:arXiv:2505.17813].
- Fixed-cutoff restarts for randomized algorithms (Luby et al.): doi:10.1016/0020-0190(93)90029-9 resolves to an Elsevier record, but I could not read its title in this session, so here it is an unverified recollection.
- **Delta from prior work.** Here success is not observable at run time: the policy submits the first *completed* proof without knowing whether it is valid.

### Target C-0107: long thinking wastes tokens (descriptive only)

The screen gives three readouts with no causal reading [INFER]:
- the per-problem valid-completion hazard against thinking tokens;
- the fraction of valid proofs that finish before the median thinking length of all attempts;
- the truncation rate at 48k.

The C-0142 yield curve (valid proofs per thousand tokens at each cutoff) comes from the same rows. As the iteration-63 review established, neither readout identifies a mechanism.

### Target C-0139: forcing the proof at a thinking cap (no ticket now)

- **What the screen estimates.** At each cutoff, per problem: â_i (fraction of attempts still thinking), ŵ_i (fraction already writing), and the conditional future utilities u^C (continue to 48k) and u^R (fresh restart).
- **Why it cannot be answered here.** The forced-proof utility u^F needs a fork, so neither forcing contrast can be estimated from this screen [INFER].
- **Trigger for a fork ticket.** A 16k fork is designed only if both hold:
  - E_i[â_i] ≥ 0.20 at 16k, so enough attempts would be affected;
  - the best-case forcing gain E_i[â_i·(u_max − û^C_i)] has a point estimate of at least 2 U. Here u_max = 100·Ĝ_i(48k) is the most a forced proof could gain, assuming its write-up costs nothing.

  If either fails, C-0139 is proposed for parking.
- The logged top-5 logprobs and channel boundaries also feed the deferred learned stopping rule.

### C-0140 (medium effort) and C-0141 (cascade), same ticket

**C-0140.** Medium-effort single attempt minus the cross-fitted best high-effort policy, on utility. Non-inferiority margin −2 U, plus a check that mean tokens are no higher.

**C-0141.** Every 20b attempt is paired with every 120b attempt on the same problem; this is valid because fresh attempts are independent given the problem. Per problem:
- ΔA_i = G_s,i(b_s) − F_s,i(b_s)·G_l,i(48k);
- ΔC_i = M_s,i(b_s) − F_s,i(b_s)·M_l,i(48k).

The small-model cap b_s ∈ {16k, 32k, 48k} is cross-fitted on the dev half. The accuracy non-inferiority margin is fixed now at 5 points.

Active parameters per model are read from each model's config at the `build` stage, not taken from memory. The earlier figures (5.1B and 3.6B) are unverified recollections.

### Evaluation first (rule 14)

**Grader.** The frozen strict `JUDGE` prompt in `host/proof/opc_sel.py`, run on gpt-oss-120b at medium effort, gives the first reading. gpt-oss-20b at high effort with the identical prompt gives a second reading for sensitivity.

**Open Proof Corpus labels.** They apply the corpus's own human grading standard, which differs from our strict rubric [FACT:arXiv:2506.21621]. Agreement with them is reported as rubric disagreement, not as an error rate.

**Strict error rates** come only from a blinded strict re-reading of a stratified sample:
- 120 proofs, stratified by arm × length tercile × judge-agreement stratum;
- known inclusion probabilities, with inverse-probability weighting;
- the reader is Claude, which is model evidence, not independent ground truth.

**Known-answer test for the grader.** Take 10 proofs that the strict re-reading accepted and plant one false lemma in each. The first judge must reject at least 8 of the 10. Otherwise the grader is declared unfit and the ticket stops as infeasible.

### Precision (rule 11), computed before any run

**Primary contrast.** Per-problem cross-fitted ΔU_i of RESTART(b\*, K\*) minus ONE@48k.

**Planning spread [SPEC].**
- Problems that no attempt ever proves contribute a cost-only difference, with a spread of about 2–3 U.
- Assume about 25% of problems have a per-problem accuracy difference of about 30 points, plus finite-attempt replay noise.
- This gives s_D ≈ 15 U, which is registered as the floor.

**MDE.** MDE = 2.80 × 15/√200 ≈ 2.97 U at n = 200 cross-fitted problems.

**Plausible effect [SPEC].** About 3.0 U. The reasoning: if about 20% of high-effort attempts truncate at 48k and restarting recovers half of their tokens, that saves about 4.8 thousand tokens, which is 2.4 U, plus savings on slow completions.

So n = 200 is just adequate. At admission, s_plan = max(1.3 × s_D measured in the dry run, 15 U). Admission takes the smallest n in {200, 240} with projected MDE ≤ 3.0 U and projected aggregate cost ≤ 15 GPU-h. If neither qualifies, the ticket stops as underpowered (infeasible as designed) and the main run is not started.

The accuracy contrasts use a floor of 15 points, which gives an MDE of about 3.0 points against the 5-point margin.

## Open questions

- **Throughput, completion rates and the real spread s_D are unknown.** The cheapest check is the 10-problem dry run, under 1 GPU-hour, inside this ticket.
- **How usable is the strict judge on our own generator's proofs?** Unknown until the planted-error test and the 120-proof strict re-reading.
- **Contamination.** gpt-oss's training cutoff relative to the competition years is reported only as a descriptive stratum by year.
- **QED-Nano as a small-model baseline** still needs its released artifacts inspected. That is not part of this ticket.

## Ranked shortlist

1. **This screen.** It decides on held-out problems whether restart (C-0138) beats one long attempt, a dev-selected cap and the cost-matched mix. In the same run it tests the lower-effort rival (C-0140) and the cascade (C-0141).
2. **The 16k fork for forcing (C-0139).** Only if the trigger computed by the screen is met.
3. **A learned no-check stopping rule** from the logged token statistics. Later.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0138","notes":"Iteration 66 D: the test is a natural screen preregistered in iteration 66: 200-240 OPC problems from PR-SEL S2test/S3/S4 x 6 high-effort gpt-oss-120b attempts at 48k tokens. (b,K) is chosen over b in {8,12,16,24,32,40}k and K in {2,3}, 2-fold cross-fitted with the selection repeated inside each problem bootstrap replicate. Comparators: ONE@48k, a dev-selected fixed cap ONE@b*, the cost-matched 16k/48k interpolation, short-1@k by thinking completion, whole-proof first-finished and medium-effort ONE. The model-derived check is that restart beats the same-cap single attempt only on problems with G_i(b) > M_i(b)/200000, tested out of sample (classify on attempts 1-3, replay on attempts 4-6)."}
{"op":"update","id":"C-0107","notes":"Iteration 66 D: the natural screen reports, descriptively, the per-problem valid-completion hazard against thinking tokens, the fraction of valid proofs finishing before the median thinking length, and the 48k truncation rate; no mechanism reading."}
{"op":"update","id":"C-0139","notes":"Iteration 66 D: no ticket. The natural screen estimates the per-problem thinking fraction a_i and writing fraction w_i at each cutoff, plus the continue and restart future utilities. A 16k fork is designed only if the mean thinking fraction at 16k is at least 0.20 and the best-case forcing gain E_i[a_i(100*G_i(48k) - u^C_i)] has a point estimate of at least 2 utility units; otherwise parking is proposed."}
{"op":"update","id":"C-0140","notes":"Iteration 66 D: tested in the same screen with 3 medium-effort attempts per problem; non-inferiority margin -2 utility units against the cross-fitted best high-effort policy, plus a no-higher-mean-tokens check."}
{"op":"update","id":"C-0141","notes":"Iteration 66 D: tested in the same screen with 3 gpt-oss-20b attempts per problem, replayed by pairing every 20b attempt with every 120b attempt on the same problem; b_s in {16,32,48}k cross-fitted; accuracy non-inferiority margin 5 points fixed at design; active parameters read from the model configs."}
{"op":"update","id":"C-0142","notes":"Iteration 66 D: estimated from the high-effort arm of the natural screen on the grid {8,16,24,32,40,48}k, with a problem-clustered bootstrap; descriptive only."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2501.19393","title":"s1: Simple test-time scaling"}
```

```graveyard-jsonl
```

```concept
flowchart LR
  P[OPC problem] --> H["gpt-oss-120b high, 6 x 48k"]
  P --> M["gpt-oss-120b medium, 3 x 48k"]
  P --> S["gpt-oss-20b, 3 x 48k"]
  H --> R["replay: stop at b, restart up to K (changed)"]
  H --> B[baselines: ONE@48k, ONE@b*, mix, short-1@k]
  S --> C["cascade 20b -> 120b (changed)"]
  R --> G[strict offline judge]
  B --> G
  M --> G
  C --> G
  G --> U[accuracy, tokens, U per problem, bootstrap]
```

~~~prereg
# Preregistration — PSCREEN: natural proof-attempt screen for no-check budget policies

- Type: poc (pilot tier; changes no claim status)
- Target claims: C-0138 (primary), C-0140, C-0141, C-0142, C-0107 (descriptive), C-0139 (trigger estimate only); readouts for C-0104, C-0109, C-0111
- Question (one sentence): For gpt-oss-120b on hard competition proofs with no answer-time check, does restarting attempts at a cross-fitted token cutoff beat one 48k attempt, a dev-selected fixed cap and the cost-matched cap mixture on held-out utility, and is it beaten by simply lowering reasoning effort or by a completion-gated 20b-to-120b cascade?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0138 restart works | cross-fitted ΔU(RESTART* − ONE@48k) and ΔU(RESTART* − matched-cost mixture) both have lower 95% bound > 0; ΔU(RESTART* − ONE@b*) > 0 | upper 95% bound < 2.0 U against ONE@48k or the mixture (excluded); otherwise imprecise |
| Trivial: the gain is just capping | RESTART* − ONE@b* interval covers 0 or is negative, while ONE@b* beats ONE@48k | RESTART* − ONE@b* lower bound > 0 |
| Model check (renewal decomposition) | out of sample, the RESTART(b,2) − ONE@b gain is ≥ 0 on the û_i(b) > 0 class and ≤ 0 on the û_i(b) < 0 class | gain on the û_i(b) < 0 class has lower 95% bound > 0 (independence or accounting broken) |
| C-0140 medium effort matches | ONE-medium − best cross-fitted high-effort policy: lower 95% bound > −2.0 U and mean tokens no higher | upper 95% bound < −2.0 U |
| C-0141 cascade | ΔA interval wholly above −5 points and Δktok upper bound < 0 | ΔA wholly below −5 points, or Δktok lower bound ≥ 0 |
| C-0142 yield peaks at the cap | interval of (best yield below 48k) − (yield at 48k) includes or lies below 0 | that interval lies above 0 |
| C-0110 / C-0111 grading artifact | the decision row changes under the second judge or under the IPW-weighted strict re-reading | same decision row under all three gradings |

## Design
- Manipulated variable: the generation and stopping policy, replayed from logged attempts. Policies:
  - RESTART(b, K) with b ∈ {8, 12, 16, 24, 32, 40}k and K ∈ {2, 3};
  - fixed caps ONE@b for b ∈ {8, …, 48}k;
  - reasoning effort (high vs medium);
  - model (gpt-oss-120b vs gpt-oss-20b, used in the cascade).
- Controlled variables:
  - checkpoint, tokenizer and vLLM config hashes;
  - temperature 1.0, top_p 1.0;
  - one frozen prompt: the problem plus a one-line instruction to write a complete rigorous proof, hashed in the manifest;
  - seed = hash(problem_id, arm, attempt index), with fresh sessions and no continuations;
  - the judge prompt, model, effort and seed are frozen before generation.
- Population: problem ids from `nlp_data/proof/opc/sel_items.json`, splits S2test ∪ S3 ∪ S4 (600 problems). S1 and S2dev are excluded because they were used for judge development.
  - Drawn with numpy seed 20261203, without looking at labels.
  - 10 dry-run problems (excluded from inference) plus 240 main problems, of which the first 200 are used unless admission picks 240.
  - The manifest and its sha256 are written before any generation.
  - Results describe this OPC sample only.
- Strongest simple baselines (compute- and tuning-matched):
  - ONE@48k;
  - ONE@b* (a fixed cap chosen by the same cross-fit, which is the tuning-matched rival);
  - the expected matched-cost interpolation of ONE@16k and ONE@48k: λ = (C48 − C_R)/(C48 − C16), recomputed in every bootstrap replicate, marked "unavailable" if the target cost lies outside the segment;
  - short-1@k for k ∈ {2, 3}, by thinking completion, with the selected attempt's write-up charged [FACT:arXiv:2505.17813];
  - whole-proof first-finished for k ∈ {2, 3}, labelled as an adaptation;
  - ONE-medium@48k.
- Replay contract:
  - ordered-distinct-tuple replay over the logged attempts;
  - token-synchronous clock;
  - ties go to the lower attempt index;
  - "completed" means the final-channel message ended naturally before the cutoff;
  - truncation, server error, refusal, malformed channel or an empty final message count as not completed, with every token charged;
  - if no attempt completes, there is no submission and V = 0;
  - cancelled parallel attempts are charged up to the cancel moment;
  - charged cost = all generated tokens (thinking + final, including discarded attempts); prompt tokens are reported separately.
- Selection: 2-fold cross-fit with a frozen random split of problems. (b, K), b*, b_s and the high-effort comparator for C-0140 are chosen on one fold by mean replayed U and evaluated on the other fold, then the folds swap. The selection is repeated inside each of the 10,000 problem-bootstrap replicates.
- Seeds: 6 independent high-effort attempts, 3 medium-effort and 3 gpt-oss-20b attempts per problem, all fresh sessions. Inference uses a paired, problem-clustered bootstrap.
- Grading: first reading by gpt-oss-120b (medium effort, stored strict `JUDGE`, host/proof/opc_sel.py) on every proof; second reading by gpt-oss-20b (high effort, identical prompt) on every proof; blinded strict re-reading by Claude of 120 proofs stratified by arm × within-problem length tercile × judge agreement, with known inclusion probabilities and IPW estimates. OPC human-label agreement is reported as rubric disagreement only.
- Known-answer / sanity tests (all must pass before `admit`):
  1. Accounting: synthetic rows with truncated, empty, refused, errored, tied and all-failed attempts give hand-computed denominators and charged tokens for every policy.
  2. Planted effect: synthetic two-route attempt populations with planted RESTART gains of 0 U and +4 U. The cross-fitted, selection-in-bootstrap estimator covers the planted value at ≥ 93% over 500 replications. In-sample selection must show its optimism bias, which demonstrates that cross-fitting is needed.
  3. Large-sample code check: on synthetic data, tuple replay matches the closed forms N_i·G_i(b) and N_i·M_i(b) within Monte Carlo error. This checks the code only; it is not a test of the model.
  4. Truncation identity: for 20 logged attempts, channel-boundary and token counts recomputed from the logged token IDs equal the logged values. 10 regenerations with max_tokens = b are informational only.
  5. Grader: the first judge rejects ≥ 8/10 strict-accepted proofs with one planted false lemma each; otherwise the grader is unfit and the ticket stops as infeasible.
- Stages of one entry point, `host/proof/pscreen.py`, written by Claude at execution and run through `python -m rloop job`, which writes jobs.jsonl rows:
  1. `build`;
  2. `freeze`;
  3. `kat` (tests 1–3);
  4. `g0` (grader audit on stored PR-SEL rows plus test 5);
  5. `dry` (10 problems, all arms, all logging; tests 4);
  6. `admit` (projected MDE and GPU-h, written to admission.json);
  7. `preflight` (Codex reviews the code, the KAT outputs and the dry-run artifacts; the result is written to preflight.json);
  8. `main`;
  9. `grade`;
  10. `adjudicate`;
  11. `replay`;
  12. `report`.

  `main` refuses to start unless admission.json shows a pass and preflight.json shows a pass.
- Logged for every generation: full token IDs, sampled-token and top-5 logprobs, channel boundaries, channel state at every grid cutoff, finish reason, truncation flag, request id, seed, timestamps, retries and errors. An errored request is retried once with the same seed; both are charged.

## Metrics
- Primary: the cross-fitted paired problem-clustered differences in accuracy, mean charged thousands of tokens and U for RESTART(b*, K*) against ONE@48k, ONE@b* and the matched-cost interpolation. MDE = 2.80·SE_cluster is reported. The accuracy–tokens Pareto plot shows every arm.
- Secondary:
  - the same contrasts against short-1@k, first-finished and ONE-medium;
  - the C-0140 and C-0141 contrasts;
  - active-parameter tokens (active parameters from the configs × tokens) as a separate cost coordinate;
  - the renewal-decomposition model check;
  - the C-0142 yield curve;
  - C-0107 readouts (valid-completion hazard, share of valid proofs before the median thinking length, truncation rate);
  - C-0139 trigger quantities (mean â_i and ŵ_i at each cutoff, best-case forcing gain);
  - C-0104 late-minus-early validity among completers, reported as two separate outputs: whether the interval excludes 0, and whether it lies inside ±10 points;
  - C-0109 recorded mixedness from the 6 high-effort attempts (low if upper bound ≤ 0.04, high if lower bound ≥ 0.08, otherwise imprecise);
  - C-0111 judge false-accept rate by length tercile from the strict re-reading;
  - failure kinds per arm; deployment cost reported separately from measurement cost.
- Decision regions: utility improvement is positive if the lower bound > 0, excluded if the upper bound < 2.0 U, imprecise otherwise. Accuracy non-inferiority margin: 5 points (fixed now).

## Decision rule (outcome → next action)
Pilot tier: no claim status changes. A positive result moves on only to a confirm-tier ticket on a fresh problem draw.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| A KAT, g0, admission or pre-flight fails | infeasible as designed (not falsified) | none | P: repair the named instrument |
| RESTART* lower bound > 0 against ONE@48k, ONE@b* and the mixture, accuracy within the 5-point margin, same row under both judges and the re-reading | restart is a no-check proof method candidate | none | confirm-tier prereg on fresh OPC problems |
| RESTART* beats ONE@48k but not ONE@b* or the mixture | the saving is explained by capping alone | none | P: drop restart as a method; consider capping only as a baseline |
| Upper bound < 2.0 U against ONE@48k or the mixture | restart excluded on this sample | none (proposal: refute at the A gate) | P: cascade or forcing line, whichever the screen favours |
| ONE-medium non-inferior (lower bound > −2.0 U, tokens no higher) | lowering effort makes cap policies pointless here | none | P: effort-level policies; budget policies only on top of medium effort |
| Model check fails (gain on the û_i(b) < 0 class has lower bound > 0) | dependence between attempts or an accounting error | none | audit accounting before any reading |
| Cascade meets both C-0141 criteria | small-first cascade is a candidate | none | confirm-tier cascade prereg |
| Mean â_i(16k) ≥ 0.20 and best-case forcing gain ≥ 2 U | forcing has room to act | none | D: 16k fork ticket (C-0139) |
| The decision row changes under the second judge or the re-reading | grading sensitivity | none | P: grader repair first |
| Any primary interval neither positive nor excluded | imprecise | none | A: decide on expansion from the measured variance |

## Budget
- Max GPU-hours: 15 aggregate, enforced by the entry point using a running total. Planning figures, replaced by the dry-run measurement:
  - dry run ≤ 0.8;
  - high arm 200 × 6 × ~25k = 30M tokens ≈ 6.7;
  - medium arm 200 × 3 × ~12k ≈ 1.6;
  - 20b arm 200 × 3 × ~20k ≈ 1.3;
  - two judge readings of about 2,400 proofs ≈ 1.5;
  - total about 12 at n = 200, about 14.4 at n = 240.
  - Replay and bootstrap run on CPU.
- Max wall-clock: 24 h on gpu-server GPUs (any of 0–7). GPU memory and temporary files are cleaned in the job wrapper on exit.

## Pseudocode
```
build: write host/proof/pscreen.py; record model configs -> active params
freeze: manifest(S2test∪S3∪S4, seed 20261203; dry10, main240), fold split, prompt/judge hashes
kat: accounting(synthetic) ; planted(0U,+4U, 500 reps, crossfit+selection-in-bootstrap, coverage>=0.93) ; closed-form code check
g0: stored PR-SEL rows -> rubric disagreement, length-tercile false accepts ; planted-false-lemma test (>=8/10 rejected)
dry: for p in dry10: gen(120b,high,6) gen(120b,medium,3) gen(20b,high,3) at 48k with full logging; grade both judges
     measure tokens/GPU-h, completion and state at grid b, s_D of cross-fitted ΔU
admit: s_plan = max(1.3*s_D_dry, 15 U); n = min{200,240 : 2.80*s_plan/sqrt(n) <= 3.0 and projGPUh <= 15}; else exit 1 (underpowered)
preflight: Codex reviews code + KAT + dry artifacts -> preflight.json; main refuses unless pass
main: same generation on main n; grade (judge1, judge2) ; adjudicate 120 stratified, blinded
replay: per problem, tuple replay of RESTART(b,K), ONE@b, MIX(λ in bootstrap), short-1@k(think), FF-proof, ONE-medium, CASCADE(b_s)
        2-fold cross-fit with selection inside 10,000 problem-bootstrap replicates -> Δacc, Δktok, ΔU, active-param tokens
        model check (classify on attempts 1-3, replay on 4-6); yield curve; C-0107/C-0104/C-0109/C-0139 readouts
report: apply decision table; results.json + traces under results/proof/pscreen/; cleanup gpu-server
```
~~~

~~~brief
**What changed.** The proof thread now has one runnable plan. It builds the policy comparison from ordinary independent proof attempts and makes its own small dry run a pass/fail gate before the main run.
**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, does stopping attempts at a token cutoff and restarting give better accuracy for the tokens spent than one long attempt or a well-chosen fixed cutoff?
**Result.** A screen of 200 Open Proof Corpus problems:
- gpt-oss-120b at high effort, 6 attempts of up to 48,000 tokens each;
- gpt-oss-120b at medium effort, 3 attempts;
- gpt-oss-20b, 3 attempts.

Every proof is graded offline by a strict model judge. The cutoff is chosen on one half of the problems and tested on the other. The same data test whether simply lowering effort is as good (C-0140), and whether trying the 20b model first and falling back to 120b saves tokens without losing more than 5 accuracy points (C-0141).
**Why we think so.** Reasoning only. The model predicts restarting can help only on problems where at least about 8% of attempts give a valid proof within the cutoff, and the screen checks this on attempts held out from the classification.
**What would prove it wrong.** Restarting is out if its utility gain over one long attempt, or over the cost-matched mix of short and long attempts, is clearly below 2 points. It is explained away if a plain fixed cutoff does as well.
**Disagreements.** None yet; Codex reviews the code and the dry run before the main run.
**Next.** The dry run (under 1 GPU-hour), then the main run only if the projected detectable effect is at most 3 utility points: about 12–15 GPU-hours.
~~~

## Vote

- This D stage produced one executable, self-gated pilot covering every focus claim. Forcing (C-0139) waits on a trigger the pilot computes.
- The thread's next real step is the queued experiment, then analysis, so A is the right next stage once results arrive.
- Priority stays high: the pilot can cheaply show that restarting, or the whole budget-policy line, is pointless.
- I request review because this is a design gate and the last design was rejected.

```vote
next: A
focus: [C-0138, C-0140, C-0141, C-0142, C-0107, C-0139]
reason: "Run the natural proof-attempt screen (gpt-oss-120b high and medium effort plus gpt-oss-20b, graded offline), gated on its own dry run, then analyze whether restarting at a cross-fitted cutoff (C-0138) beats one long attempt, a fixed cutoff and the cost-matched mix, and whether lower effort (C-0140) or the 20b-first cascade (C-0141) does as well."
est_cost_gpu_h: 15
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