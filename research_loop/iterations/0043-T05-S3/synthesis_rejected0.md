I reviewed both candidates, both cross-reviews, the RESTART scoring code and stored results, and the relevant literature. RESTART has a recorded Euler accuracy gain over one attempt, but superiority over the strongest matched-cost baseline remains unestablished. The synthesis retains the distinct explanations while removing unsupported numerical forecasts; disagreement about the leading mechanism remains unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 1. Convergent

### Target and recorded evidence

C-0100 (whether RESTART or its successors improve the accuracy–tokens frontier) concerns Part A inference with gpt-oss-120b on Euler and MathConstruct, without answer-time checking or model judging. Both candidates ultimately require comparisons against measured baselines and their matched-cost mixtures, rather than interpreting an accuracy gain over a cheaper arm as frontier superiority. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

E-0100 (fresh Euler RESTART confirmation) defines RESTART as at most two independent attempts, each capped at 38,000 generated tokens, stopping at the first submitted answer. Its six cyclic rotations reuse seeds 21–26 on each of 170 problems; the 1,020 rotations are not independent replications. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

| Recorded arm | Accuracy | Mean generated tokens per rotation |
|---|---:|---:|
| ONE: retain the first attempt | 50.7% | 10.53k |
| RESTART: stop at the first eligible submission | 53.3% | 14.28k |
| ASC-2: project agreement-stopping implementation | 54.1% | 27.09k |
| ALWAYS-SHORTER: generate both, retain the shorter | 51.9% | 21.06k |

These are recorded results on the same 170-problem, six-seed Euler panel, not a new measurement or an independent evaluation audit. ASC-2 compares the first two answers and, absent agreement, obtains a third; its executable definition matters more than its shorthand name. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

RESTART minus ONE is recorded as +2.65 accuracy percentage points, with a problem-clustered 95% interval of [+1.57, +3.82], for +3.75k generated tokens per rotation. RESTART minus ASC-2 is −0.78 points [−2.16, +0.69] for −12.80k tokens; the registered accuracy noninferiority criterion was not met. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

The recorded completion counts are 778 rotations accepted at attempt 1, 104 at attempt 2, and 138 with neither accepted. ONE can receive correctness credit from a final answer regardless of finish status, whereas RESTART requires submission within its cap. Consequently, net improvement does not identify the gross correctness of rescued submissions. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log]

Utility remains \(U=100A-0.5K\), where \(A\) is accuracy as a fraction and \(K\) is fully charged thousands of tokens. The scoring log does not report a paired utility interval, and its generated-token accounting does not by itself establish complete charging of all stages. No audited utility or frontier win is asserted here. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [INFER]

### Shared comparison and attribution requirements

For a policy that retains or replaces an initial answer, let \(S\) indicate replacement and \(Y_1,Y_2\) denote offline-validated correctness. Candidate A’s exact identity survives both reviews:

\[
\Delta A
=\Pr(S=1,Y_1=0,Y_2=1)
-\Pr(S=1,Y_1=1,Y_2=0).
\]

It separates rescue from harm without assuming independent attempts. Applying it to RESTART requires representing rejected or missing submissions explicitly, rather than silently equating the RESTART and ONE readers. [INFER]

The matched-cost target is

\[
F(k)=
\max_{\substack{w_b\ge0,\ \sum_b w_b=1\\
\sum_b w_bK_b\le k}}
\sum_b w_bA_b,
\qquad
g=A_{\mathrm{candidate}}-F(K_{\mathrm{candidate}}).
\]

Here \(b\) indexes measured baseline configurations, and mixture assignment is independent of the problem’s answer. Baseline selection and mixture weights must be frozen using separate development data or included in uncertainty estimation. [INFER]

The required baseline set includes Progressive-Hint Prompting (PHP), short-m@k, online DeepConf, the project’s provenance selector PROV2, GATE-SHORT, and separately specified Adaptive Self-Consistency (ASC) and Early-stopping Self-Consistency (ESC) implementations. Historical PHP results and fresh RESTART results cannot establish a paired frontier comparison. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent contributions that survive review

### A: Shorter-attempt cutoff equivalence and prior art

Stopping attempt 2 once it cannot beat the incumbent’s length preserves the selected answer only when length accounting, completion eligibility, ties, generation prefixes, and subsequent trace use are identical. Under those conditions,

\[
Y_{\mathrm{cut}}=Y_{\mathrm{full}},\qquad
\Delta U=0.5\,E[W-O],
\]

where \(W\) is deleted charged work and \(O\) is stopping overhead, both in thousands of tokens. This is an implementation equivalence to test, not an explanation of submission-based RESTART. [INFER]

Sequential stopping of this kind already appears in Section 5.3 of [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/html/2505.17813v2). It belongs among baselines; the cutoff alone is not a new contribution. [FACT:arXiv:2505.17813]

### A: Completed-answer discrimination versus termination-only discrimination

For normally completed attempts on problem \(i\), A proposes

\[
\operatorname{logit}\Pr(Y=1\mid i,L,T=\mathrm{normal})
=\alpha_i-\beta L.
\]

Under conditional independence, shorter-is-correct probability in a discordant pair is
\(\sigma(\beta(L_\ell-L_s))\). The competing termination-only model predicts \(1/2\) within that stratum. A precise nonpositive slope rejects the positive-length-information model; a precise positive residual effect rejects the termination-only restriction. Wide intervals establish neither. [INFER]

C-0054 (stored shorter-attempt correctness discrimination), supported by E-0040 (stored trace-signal experiment), reports 0.661 versus chance 0.5 on 276 MathConstruct problems using seeds 1–12, with simultaneous interval [0.545, 0.770]. Euler remained imprecise. This supports considering the distinction, not assuming the completion-restricted model is established. [OBS:knowledge/INDEX.md] [OBS:RESEARCH.md]

P01 (stored-row pilot) additionally reports MathConstruct correctness–shortness covariance of 0.0054 [0.0007, 0.0101] after controlling for termination state, versus 0.0103 before adjustment; Euler’s residual is approximately zero. This is pilot evidence, not a claim promotion or proof of causal mediation. [OBS:~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md]

Prior plausibility remains medium for MathConstruct and lower for Euler. If the residual relationship survives validated measurement, generation-side selection has information beyond submission status. [INFER]

### B: Attempt-level runaway versus problem-level difficulty

B supplies two distinct, potentially coexisting explanations:

- **Attempt-level runaway:** within a problem, an attempt’s submission hazard falls after prolonged generation.
- **Problem-level difficulty:** non-submission probabilities vary across problems, potentially producing a falling pooled hazard even when within-problem hazards do not fall. [SPEC]

With conditionally independent, identically distributed attempts, let \(\rho_i\) be non-submission probability at the cap, \(q_i\) correctness conditional on submission, and \(\tau_i\) expected capped token cost. B’s expressions

\[
E[\rho_i(1-\rho_i)q_i],\qquad E[\tau_i(1+\rho_i)]
\]

describe gross second-attempt rescue and total two-attempt RESTART cost, respectively. The first needs a lost-credit correction against the implemented ONE reader; the second is not incremental cost against uncapped ONE. [INFER]

B reports an approximate intra-class correlation of 0.44 and a Beta(0.31, 0.98) fit from recorded counts. Their interpretation requires conditional independence and stable execution conditions. They do not establish the within-problem hazard or rule out runaway behavior. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

A problem-stratified hazard analysis and held-out replay predictions can distinguish restrictions of these models. Six attempts per problem limit flexible hazard estimation, so inability to separate the models must be reported as imprecision. Their relative prior ranking remains contested. [INFER]

### B: Commitment failure

The commitment explanation says an unfinished attempt may already contain a correct answer but fail to submit it. B models recoverability as \(\kappa a\), where \(\kappa\) is the fraction containing the answer and \(a\) is recovery fidelity. This is distinct from a restart discovering an answer that was previously absent. [SPEC]

B’s proposed \(\kappa a\ge0.11\), gold presence in at least 15% of unfinished traces, and recovery of at least 27 of 242 cases remain speculative alternatives, not derived predictions. Its proposed falsification screens—less than 5% gold presence after removing censoring or fewer than 10 recoveries—also lack a validated effect model. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]

Prior plausibility is low to medium. G-0002 (longer-runtime Euler replays) recorded zero recoveries in 84 eligible replays, which is counterevidence to a broad “nearly finished” account but tests a different intervention. C-0050 (censored execution provenance), owned by thread T04, must be consulted before treating absent recorded answers as actual absence. No graveyard revival is proposed. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/INDEX.md] [INFER]

### B: Hints alter submission probability

The hint-termination explanation distinguishes changing submission probability from changing correctness conditional on submission. PHP’s implemented handling of missing base answers makes this relevant to RESTART’s mechanism, not just to completed-answer selection. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

B’s proposed absolute submission-rate improvement of 0.15, with a difference below 0.05 as a falsification screen, remains speculative. Historical seed comparisons do not identify a causal hint effect under matched execution conditions. Prior plausibility is medium. [SPEC]

This question overlaps C-0085 (hinted versus fresh Euler second attempts) and C-0088 (execution confounding of that comparison), owned by the main thread. T05 should use their results rather than duplicate the experiment. If supported, a termination channel would change interpretation of both threads’ frontier results. [OBS:knowledge/INDEX.md] [INFER]

The baseline itself is documented in [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797). The paper does not establish the proposed project-specific termination effect. [FACT:arXiv:2304.09797] [INFER]

### A and B: Comparator and measurement explanations

A’s comparator-budget hypothesis predicts \(g\le0\): apparent superiority disappears against measured baseline mixtures without changing labels or costs. A positive lower confidence bound for the prospective frontier gap falsifies that explanation for the registered population and baseline set. Its priority is high as an alternative to exclude, not as an established account. [INFER]

A’s artifact decomposition is

\[
\Delta U^{\mathrm{recorded}}-\Delta U^{\mathrm{validated}}
=100(\epsilon_c-\epsilon_b)+0.5(m_c-m_b),
\]

where \(\epsilon\) is recorded-minus-validated accuracy and \(m\) is omitted thousands of tokens. B adds infrastructure failure and offline-versus-online cancellation as concrete sources of discrepancy. [INFER]

B’s thresholds—at least 25% non-length failures, an online accuracy gain more than one point below replay, or a token difference exceeding 15%—are proposed screens, not consequences of the observed data. Evaluation artifacts remain plausible enough to require an audit; infrastructure failures must remain in the primary population, with prespecified stratified reporting. [SPEC] [INFER]

Online DeepConf requires per-prompt warmup, which must be charged; terminal-confidence selection alone is not the complete baseline. This is supported by [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/html/2508.15260v1). [FACT:arXiv:2508.15260]

## 3. Conflicts and cheapest resolving actions

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Which candidate provides the better basis? | One review prefers B’s recorded termination evidence; the other prefers A’s conditional models and novelty analysis. Neither preference establishes a mechanism. | Retain both contributions; no experiment can adjudicate editorial preference. Zero GPU-hours. |
| Runaway versus difficulty as the leading mechanism | B favors difficulty; review rejects using between-problem persistence as evidence against within-problem runaway. | Check record sufficiency, then problem-clustered submission-time and outcome analysis. Zero GPU-hours if fields are adequate; CPU effort unestimated. |
| Third-attempt gain | One review would retain approximately +1.0 point as a lower-bound scenario; the other rejects transporting the rescued-submission bound to third-attempt correctness. | Claude tabulates gross rescue, lost credit, and third-attempt outcomes on eligible stored rotations. Zero GPU-hours if records suffice. |
| Stored replay versus fresh generation first | A proposes fresh paired traces; B proposes stored hazard analysis and replay. | Inspect whether existing records preserve required finish, timing, cost, and provenance information. Zero GPU-hours; collect fresh data only for missing evidence. |
| Family-specific short-selection advantage | B predicts RESTART is preferable on Euler and short-selection on MathConstruct; reviews reject the token bound and unsupported fixed margins. | Coupled selector replay with frozen eligibility, tie, and length semantics. Zero GPU-hours for idealized replay; actual cancellation cost needs a timed dry run. |
| Numerical predictions satisfy the project standard | One review rejects A’s signs and identities; the other rejects B’s invented effect sizes. | S1 must freeze estimands and calibrate quantitative alternatives and detectable effects before running. No approval of either disputed forecast is implied. |

These are unresolved empirical or design questions, not grounds for choosing a winner by argument. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

## 4. Dropped or reassigned

| Item | Disposition and review reason |
|---|---|
| RESTART’s definition and evidence are unavailable | Dropped as an evidence-search failure. The policy code and scoring log are accessible. |
| Suffix deletion explains RESTART’s measured gain | Reassigned to a baseline implementation check: RESTART selects by submission, not shorter completed answer. |
| Shared-state reset explains E-0100 | Dropped from this target because the replay pairs fresh independent seed attempts; no shared-state intervention was performed. The general dependence question is not refuted. |
| Rescue correctness is approximately 0.26 and therefore much lower | Dropped as an identified estimate. The quantity was a bound derived from net gain, with reader asymmetry and population mixing. |
| A third attempt yields approximately +1.0 point for 3–5k tokens | Removed as an actionable forecast. The constant-\(q\), transport, and cost assumptions are unvalidated; the review disagreement remains recorded above. |
| Falling hazard guarantees equal accuracy with 2k fewer tokens | Dropped as a fatal theoretical transfer. Correct submission and submission are different events. |
| C-0012 establishes U-shaped termination difficulty | Dropped as misattribution. C-0012 concerns inability to distinguish success-model alternatives. |
| First wall-clock completion equals shortest token sequence | Dropped unless synchronized token progress and cancellation assumptions are established. |
| Fewer changed rotations guarantees better power | Dropped: contrast-specific problem-clustered variance is required. |
| Remove infrastructure failures after discovering them | Dropped because it changes the evaluation population. |
| Forced-commit and composed hint policies as current designs | Deferred beyond S3; their explanatory hypotheses remain. |
| Cutoff equivalence means the Euler successor cannot matter | Dropped as too strong. Equal accuracy to ALWAYS-SHORTER does not settle its unknown matched-cost position. |

The restart-theorem limitation is supported by [*Optimal speedup of Las Vegas algorithms*, doi:10.1016/0020-0190(93)90029-9](https://www.sciencedirect.com/science/article/pii/0020019093900299), whose algorithms produce correct answers when they terminate. It supplies no finite-budget accuracy guarantee for incorrect LLM submissions. [FACT:doi:10.1016/0020-0190(93)90029-9]

No fabrication finding or new graveyard entry is warranted; these dispositions remove invalid attributions and forecasts without claiming experimental falsification. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

## 5. Ranked shortlist and discrimination plan

This ranking prioritizes uncertainty reduction, not posterior belief in a mechanism. [INFER]

1. **Measurement and comparator explanations:** determine whether the reported gain survives complete accounting and matched-cost baselines. [INFER]
2. **Runaway and difficulty restrictions, jointly:** explain the actual submission-based policy without assuming they are mutually exclusive. [INFER]
3. **Completed-answer length information:** tests whether shorter selection adds information beyond termination, especially on MathConstruct. [INFER]
4. **Hint-driven termination:** potentially important, but obtain evidence from the owning main thread. [INFER]
5. **Commitment failure:** retain provisionally; quantitative predictions and uncensored evidence are missing. [INFER]

| Explanation | Submission-time/outcome analysis | Completed-pair length test | Matched frontier | Evaluation and execution audit |
|---|---|---|---|---|
| Attempt runaway | Falling within-problem hazard | No necessary prediction | Gain not guaranteed | Must survive failure classification |
| Problem difficulty | Between-problem persistence; flat hazard in the restricted model | No necessary prediction | Gain depends on heterogeneous rescue quality | Independence assumptions checked |
| Commitment failure | Correct content precedes missing submission | No necessary prediction | No established prediction | Full traces needed |
| Hint termination | Matched hinted submission exceeds fresh submission | Separate from conditional correctness | Requires matched PHP | Execution confounding checked |
| Length information | Submission alone insufficient | Positive length-gap discrimination | Family-specific gain possible | Effect survives label correction |
| Comparator mismatch | No necessary prediction | No necessary prediction | \(g\le0\) | Labels and costs can be valid |
| Measurement artifact | Recorded pattern may change | Recorded signal may change | Gap shrinks under correction | Corrections explain the gain |

The highest-priority candidate measurement is B’s stored submission-time/outcome analysis and cap/attempt replay, preceded by a bounded record-sufficiency check. It costs zero GPU-hours if the required fields exist; its ability to identify a flexible within-problem hazard is not established. A’s fresh paired table remains the fallback for missing traces, not an indefinitely deferred requirement. Claude executes any tabulation; Codex reviews it. [INFER]

B’s interval-based minimum detectable effect approximation of roughly 1.6 accuracy points applies only to RESTART versus ONE on the 170-problem Euler panel. Each new contrast needs its own problem-clustered estimate,

\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n.
\]

Neither a historical PHP comparison nor the existing interval supplies power for a new frontier or hazard contrast. If detectability exceeds the plausible effect, redesign before running. [OBS:candidates/B.md] [INFER]

Offline review must cover specification, gold labels, and disagreements in both directions, together with tokens, available logits or log-probabilities, finish reasons, truncation, provenance, and failure kinds. Report accuracy, fully charged tokens, utility, and active-parameters-times-tokens for comparisons across model sizes. [OBS:candidates/A.md] [OBS:process/directives.md]

## 6. Knowledge updates

Only the comparator and audit hypotheses receive new ledger entries here. The retained mechanistic explanations remain provisional synthesis candidates because their disputed effect sizes require S1 repair; no result is promoted to supported or refuted. [INFER]

```claims-jsonl
{"op":"update","id":"C-0100","status":"open","notes":"E-0100 records a fresh Euler RESTART accuracy gain over ONE on 170 problems and six cyclic seed rotations, but the inspected scoring log does not establish superiority over the strongest matched-cost baseline, complete cost accounting, or a paired utility advantage. Submission-based RESTART must be distinguished from shorter-attempt selection. Runaway, difficulty, commitment, hint-termination, length-information, comparator and artifact explanations remain under consideration; disputed numerical forecasts are not accepted."}
{"op":"add","id":"C-0113","kind":"hypothesis","title":"Matched-cost baselines explain apparent frontier gain","statement":"On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, apparent RESTART superiority over individual baseline configurations disappears against the strongest measured baseline mixture at RESTART's fully charged expected token cost.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["For each registered evaluation population and frozen baseline set, the accuracy gap g=A_RESTART-F(K_RESTART) is at most zero, where F is the maximum accuracy of answer-independent baseline mixtures whose expected cost does not exceed K_RESTART."],"falsified_by":"A prospective problem-clustered confidence interval with lower bound greater than zero for the matched-cost accuracy gap rejects the comparator-mismatch explanation for the registered population, with baseline and mixture selection uncertainty controlled.","source":"A"}
{"op":"add","id":"C-0114","kind":"hypothesis","title":"Evaluation artifacts explain apparent utility gain","statement":"On the registered Euler or MathConstruct no-check comparison, differential grading error or omitted token costs account for the apparent positive RESTART utility contrast against its comparator.","status":"hypothesized","evidence":[],"parents":["C-0100"],"predictions":["The recorded-minus-validated utility contrast equals 100 times the difference in recorded-minus-validated accuracy errors plus 0.5 times the difference in omitted thousands of tokens; the artifact-only explanation predicts a validated utility contrast at most zero."],"falsified_by":"An audit covering both directions of disagreement and complete costs rejects the artifact-only explanation when the lower confidence bound for the validated utility contrast exceeds zero.","source":"both"}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
```

```threads
threads:
  - problem: C-0100
    key_hypothesis: C-0113
    key_solution: null
    why: "The immediate question is whether RESTART exceeds measured baselines at matched cost; no successor is established as the solution to this frontier problem."
```

~~~brief
**What changed.** The recorded RESTART gain is now separated from the unresolved frontier claim and from unsupported explanations of why restarting helps.

**Question.** C-0100 (RESTART versus the measured accuracy–tokens frontier) asks whether restarting unfinished math attempts offers an advantage beyond existing baselines.

**Result.** E-0100 (fresh Euler RESTART confirmation) records +2.65 accuracy percentage points over one attempt for +3.75 thousand generated tokens, on 170 problems with six reused seed rotations. It does not establish superiority over the strongest matched-cost baseline or an audited utility advantage.

**Why we think so.** The policy and scoring log were inspected. The mechanism explanations remain reasoning or speculation. A verified paper already describes the shorter-attempt cutoff, so that cutoff belongs among baselines.

**What would prove it wrong.** A validated, adequately powered matched-cost comparison could show that baseline mixtures explain the apparent advantage. Conversely, a positive frontier gap would reject that explanation.

**Disagreements.** The reviews disagree about whether problem difficulty should lead the mechanism ranking and whether a third-attempt forecast is defensible. Neither question is resolved.

**Next.** Check whether existing records support a submission-time and outcome diagnostic, then register the smallest discriminating analysis. This requires zero GPU-hours if records suffice; CPU effort is not estimated. We do not know yet whether fresh traces are necessary.
~~~

~~~research-md
# Efficient LLM math without a checker — research overview

## Problem

The project seeks methods that maintain or improve mathematical accuracy while reducing computational cost. Part A changes inference, Part B trains models with reinforcement learning, and Part P addresses hard natural-language proofs.

The standard setting permits no answer-time external checker, self-built test, or model judge. Evaluation may use checks offline. Report accuracy, fully charged tokens, and active parameters × tokens; utility is U = 100·accuracy − 0.5·thousands of tokens.

C-0100 (the Part A frontier question) asks whether RESTART or a successor exceeds measured baselines and their matched-cost mixtures on Euler and MathConstruct.

## What is established

- C-0042 (stored hindsight opportunity), from audited E-0035 (hindsight comparison), establishes opportunity above fixed baselines under recorded labels and costs. It does not establish an implementable policy.
- C-0054 (shorter-attempt discrimination), from audited E-0040 (trace-signal comparison), reports correctness selection of 0.661 versus chance 0.5 on 276 MathConstruct problems using seeds 1–12, with simultaneous interval 0.545–0.770. Euler and OR remain imprecise.
- C-0058 (GATE-SHORT efficiency), from audited E-0047 (token-gated shorter selection), met its scoped MathConstruct criterion; no Euler advantage was established.
- C-0031 (corrected OR hint comparison), from audited E-0026 (grader-corrected comparison), established no utility advantage over the agreement baseline.
- The verified paper “Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning” (arXiv:2505.17813) already describes sequential shorter-attempt stopping. “Deep Think with Confidence” (arXiv:2508.15260) includes per-prompt warmup that must be charged.

## Current hypotheses

**Part A.** E-0100 (fresh Euler RESTART confirmation) records 53.3% accuracy at 14.28 thousand generated tokens, versus one attempt at 50.7% and 10.53 thousand tokens, on 170 problems using six cyclic seed rotations. These are inspected records, not an independent audit in this iteration. The strongest matched-cost frontier and fully charged utility advantage remain unknown.

C-0113 (comparator-budget explanation) is hypothesized: measured baseline mixtures may explain the apparent frontier advantage. A prospective positive frontier-gap interval would refute it. C-0114 (evaluation-artifact explanation) is hypothesized: grading or omitted costs may explain apparent utility improvement. A complete audit leaving a positive utility interval would refute it.

Other provisional explanations are attempt-level runaway, problem-level difficulty, failure to submit an already-found answer, hints improving submission, and useful length information among completed answers. Their disputed numerical forecasts are not accepted. Submission-time analysis, validated completion-stratified comparisons, and matched hint comparisons would discriminate them.

C-0085 (hinted versus fresh Euler attempts) remains with the main thread. C-0050 (provenance censoring) and C-0060 (selector ceiling) remain with their existing threads. The shortcut-mode thread is paused.

**Part B.** Reward transfer, wrong-mode reinforcement, termination effects, interference, degenerate rewards, difficulty and power remain unresolved. C-0103 (failure to transfer efficiency learning across unseen families) remains hypothesized. The latest recorded operating plan targets Qwen3-4B and smaller-model comparisons; the older C-0101 problem wording names Qwen3-8B and needs reconciliation by its owning thread. No training success is established here.

**Part P.** C-0102 (valid proofs per token without answer-time judging) remains open. C-0104 through C-0112 cover cap truncation, route choice, accumulated errors, wasted generation, problem difficulty, limited reselection opportunity, grading/cost artifacts, length-dependent grading, and wrong final answers. These are hypotheses, not established mechanisms. Offline grader validation and a fresh generation screen remain proposed discriminators.

## Tried and dropped

No graveyard item is revived. Existing exclusions cover reduction menus, longer timeout replays, operator/witness interventions, constraint compilation, zero-inflated failure explanations, hint-adoption mixtures, provenance-gated hints, proof-refutation gates, donor-lemma recombination, single-hole repair, numeric-root hints, and the infeasible proof resource ladder.

This iteration drops the claim that a submission-hazard theorem guarantees accuracy savings and the use of a rescue-accuracy lower bound as an identified third-attempt forecast.

## Open questions and next step

We do not know whether RESTART exceeds the complete baseline frontier or which termination mechanism matters most. The cheapest next step is a bounded check of existing record sufficiency, followed by a registered submission-time/outcome diagnostic costing zero GPU-hours if those records suffice. Fresh generation is required for missing evidence, with cost and detectable effect calibrated first.

The existing reward, selector-ceiling and provenance experiments continue in their owning threads. This iteration neither waits for them nor duplicates their measurements.
~~~

S1 is the cheapest valid next stage because the retained explanations need executable discriminators and repaired quantitative predictions. [INFER]  
Calibration is recorded as passed; this thread has no pending experiment or result inbox that would justify S8. [OBS:STATE.yaml] [OBS:PROMPT.md]  
Keep the explanations together because one outcome–cost diagnostic can distinguish several restrictions; do not split overlapping hint or provenance work. [INFER]

```vote
next: S1
focus: [C-0100, C-0113, C-0114]
reason: "Design the smallest executable diagnostic for the RESTART frontier problem, testing matched-cost baseline and evaluation-artifact explanations while repairing the disputed termination-model predictions."
est_cost_gpu_h: 0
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