# Synthesis — iteration 31, T03, S1 diagnosis

Both candidates propose fresh Euler attempts with full token logging to investigate C-0053, the hypothesis that a latent confident-shortcut mode produces fewer tool calls and higher confidence on wrong answers. Their shared contribution is a way to distinguish retained-message confidence from content confidence; neither proposal currently supplies a complete, endpoint-specific power gate. The reviews disagree about whether conditional correlation should lead the investigation, so that disagreement remains open. No new behavioural evidence or launchable preregistration is produced here. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### Fresh logging is needed for the content-confidence question

Both candidates propose Part A diagnostics with the frozen gpt-oss-120b model at medium effort in the standard no-check setting: attempts may use tools, but no external checker or self-built answer test selects the answer. Historical `final_lp` summaries can represent their logger-defined confidence statistic, but cannot generally recover the identities and unrounded probabilities of the retained content tokens. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl]

The relevant hypotheses remain distinct:

- **C-0053:** wrong attempts partly arise from a latent confident-shortcut mode.
- **C-0082:** more tool calls identify the correct member of a correctness-discordant pair when both attempts finish normally and submit parsable answers.
- **C-0083:** wrong attempts have higher retained final-message confidence within Euler pairs, without a corresponding whole-trace reversal.
- **C-0084:** taking the minimum confidence over sliding 1,024-token windows introduces length dependence. This is separate from structural-token contamination. [OBS:knowledge/claims.jsonl]

Both reviews report that the legacy logger drops missing probabilities, retains at most 64 values, and rounds them. The first review identifies `<|message|>` at the start of the relevant slice; its actual probability and contribution still require aligned real-token records. Inclusion of that token alone does not establish that it explains a correctness association. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

### Shared measurements and safeguards

The merged design retains token identities, aligned sampled-token log-probabilities with missing positions preserved, available alternative-token probabilities, complete final messages, tool-call positions and outputs, finish reasons, truncation, retries, and execution provenance. Missingness and failure kinds must be reported over all scheduled attempts. [OBS:candidates/A.md] [OBS:candidates/B.md]

The calls endpoint uses pairs with two parsable submitted answers and raw finish reasons equal to `"stop"`. Its restricted population must remain separate from the confidence endpoint’s eligible population. Correctness-discordant pairs contain exactly one correct answer; multiple pairs from one problem are dependent and must not be treated as independent replications. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

Before interpreting correctness associations, Claude must audit a predetermined sample against complete answers, gold labels, and problem specifications. Neither candidate supplies the complete sampling rule needed for launch. [OBS:candidates/A.md] [OBS:reviews/R2.md]

Both candidates request accuracy, tokens, and utility,
\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok},
\]
where `ktok` means thousands of charged tokens. Candidate A explicitly retains ONE, which keeps the first attempt, and CONF-TAIL, the existing tail-confidence selector, as measured diagnostic reference points. ONE is charged its own requests and retries; the two-attempt selector is charged both attempts. Total diagnostic expenditure is reported separately. These comparisons do not establish superiority over the full method-baseline suite. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

## 2. Divergent

### A: Exact confidence decomposition

Candidate A compares three statistics on the same attempts:

- \(L\): exact replay of the legacy rounded `final_lp` mean.
- \(C\): unrounded **retained final-message content confidence**, using content positions within the legacy retained window.
- \(T\): unrounded whole-trace sampled-token confidence. [OBS:candidates/A.md]

For wrong and right members \(W,R\), define
\[
r_X=P(X_W>X_R)+\tfrac12P(X_W=X_R).
\]
Thus \(r_X>0.5\) means the wrong member tends to have higher confidence. Pair scores are averaged within problems before averaging across problems. The proposed primary contrast is \(r_L-r_C\), accompanied by the individual rates. [OBS:candidates/A.md]

If the matched retained window contains \(m\) content values with mean \(c\) and \(b\) structural values with mean \(a\), then
\[
L_{\mathrm{raw}}-c=\frac{b(a-c)}{m+b}.
\]
This identity quantifies structural-token contamination under matching positions. Rounding, missing probabilities, and changes in retained positions require separate accounting. The identity does not predict a population ranking-rate effect of 0.20. [OBS:candidates/A.md] [OBS:reviews/R2.md]

| Explanation | Discriminating prediction |
|---|---|
| Structural contamination alone, with uninformative content confidence | Structural contributions explain the legacy shift, while \(r_C=0.5\). |
| Content-confidence reversal | \(r_C>0.5\) after structural tokens are removed. |
| No within-problem confidence information | \(r_C=r_T=0.5\). |
| Contamination and content reversal coexist | \(r_C>0.5\), and the legacy-to-content contrast is nonzero. |

These are prospective statistical alternatives, not mutually exclusive explanations of a latent computational mechanism. [OBS:candidates/A.md] [INFER]

Retain synthetic checks for structural tokens, missing values, rounding ties, retention boundaries, and long messages. Freeze tokenizer-specific identities for relevant structural tokens, including `<|message|>`, `<|end|>`, and `<|return|>`. Correct the label-swap fixture: a fixture and its label-swapped copy average to 0.5; swapping labels alone maps \(r\) to \(1-r\). Reversing arbitrary pair storage order must leave results unchanged. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B: Joint signals within correctness strata

Candidate B asks whether tool calls and confidence remain associated among attempts on the same problem with the same correctness. This question survives review, but its proposed identification of a binary shortcut mode does not. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Let \(N\) be tool-call count, \(Q\) content confidence, \(M\) a shortcut or deliberate mode, and \(Y\) correctness. With shortcut-minus-deliberate shifts \(\delta_N<0\), \(\delta_Q>0\), and \(\pi_{iy}=P(M=\mathrm{shortcut}\mid i,Y=y)\), the second review supplies the corrected decomposition:
\[
\operatorname{Cov}(N,Q\mid i,Y=y)
=
\pi_{iy}(1-\pi_{iy})\delta_N\delta_Q
+
E[\operatorname{Cov}(N,Q\mid M,i,Y=y)\mid i,Y=y].
\]
The mixture contribution is negative, but the residual term is not necessarily zero. Additional length adjustment needs additional assumptions. [OBS:reviews/R2.md]

| Explanation | Conditional association prediction |
|---|---|
| Restricted two-mode model with zero residual covariance | Negative covariance where both modes remain represented within a correctness stratum. |
| Correctness-only model with conditionally independent residuals | Zero conditional covariance. |
| Another shared latent influence, such as solution approach | Negative covariance is also possible. |
| Structural-token contamination | No general prediction for calls–content-confidence covariance. |

Consequently, a negative association could discriminate restricted statistical models without uniquely identifying C-0053. A near-zero estimate could also reflect sparse strata or nearly constant confidence. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

Retain B’s first-tool-call position, direct structural-token probability inspection, and separate numeric-answer-token confidence as exploratory measurements. The numeric-token statistic may be nearly constant; inspect its variation on the proposed five instrument-check attempts and retain A’s broader content statistic alongside it. Synthetic one-mode and two-mode generators remain useful implementation checks once the estimator and assumptions are fixed. [OBS:candidates/B.md] [OBS:reviews/R1.md]

### B: Follow-up questions retained, execution deferred

**Prefix-fork diagnostic.** B proposes four continuations from each of two origin prefixes on 30 discordant problems, costing an estimated 4–6 GPU-hours. It asks whether early prefixes predict subsequent correctness. This requires reconstructing tool state as well as text. Prefix persistence can reflect ordinary progress or an early error; it does not uniquely identify a shortcut mode. Independence of fresh attempts implies zero covariance only conditional on a fixed problem and independent sampling. [OBS:candidates/B.md] [OBS:reviews/R2.md]

**Teacher-forced answer scoring.** B proposes comparing the log-probability of an attempt’s own answer with sibling answers after its analysis, at an estimated 1–2 GPU-hours. This could distinguish message confidence from relative answer preference, but the predicted wrong-versus-right margin is not derived, and scoring capability is unverified. Answer formatting, length, and candidate-set construction must be fixed. Neither a sampled correct answer nor a gold answer is guaranteed to outscore a random integer, so the proposed gold-wins check is not an implementation oracle. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Positions that remain | Cheapest resolving action and cost |
|---|---|---|
| **Which endpoint should lead?** | A prioritizes measurement decomposition. B prioritizes conditional correlation. Review 1 prefers B with repairs; Review 2 prefers A and judges B’s identification, power, and decision rules fatal as written. | Specify the restricted joint model, residual assumptions, estimator, and eligible correctness strata; validate the estimator using synthetic generators. Zero GPU-hours for this analytical and CPU pre-flight; CPU duration is not supplied. Real observational association may still leave the mechanism unidentified. |
| **Which panel should be generated?** | A proposes two independent attempts per problem without outcome-based selection, with an allocation up to 8 GPU-hours. B proposes eight attempts on a historically mid-difficulty subset, expected—not measured—to contain about 60 problems, with an estimated 8–12 GPU-hours and a 14 GPU-hour cap. | Freeze manifests and obtain endpoint-specific variance, eligibility, and throughput evidence before selecting a design. Review 1’s illustrative arithmetic for A is **\(2.80\cdot0.5/\sqrt{40}\approx0.22\)**, or 22 percentage points, exceeding A’s provisional 20-percentage-point effect. This is a worst-case calculation for a bounded rate, not an empirical power estimate or a justified variance for \(r_L-r_C\). For B, the analogous approximately 0.18 rate calculation does not establish power for correlation. These checks require zero GPU-hours if suitable records exist; otherwise the information-acquisition design remains unspecified. |
| **Should historical difficulty select the panel?** | A avoids historical outcome selection; B uses estimated success between 0.15 and 0.85 to concentrate repeated attempts. | If B’s selection is retained, freeze it before generation and require **stored selection seeds to be disjoint from newly generated attempts**. Claims remain restricted to that selected population. Manifest and seed-lineage review costs zero GPU-hours; historical extremes can still produce future discordant pairs. |
| **Can conditional correlation justify support or falsification?** | B proposes claim changes from negative correlation or chance-containing intervals. A and Review 2 retain uncertainty; Review 1 also requires narrower interpretation and an equivalence margin. | Prespecify a meaningful effect or equivalence margin and validate uncertainty for the actual correlation estimator. Zero GPU-hours for specification; empirical variance availability is unresolved. A confidence interval containing chance does not establish absence. |
| **What does a legacy–content difference establish?** | A permits contamination and content reversal to coexist. B proposes rewriting C-0083 as an artefact. | Replay the exact logger and inspect aligned structural-token probabilities on the same attempts. B’s five-attempt check is the smallest proposed real-data check; its separate GPU cost was not supplied. A nonzero difference alone cannot establish an artefact-only explanation or invalidate the historical logger-defined claim. |

All costs above are candidate allocations or estimates, not measured runtimes. Increasing B’s attempts per problem from eight to twelve has neither a justified correlation-power benefit nor a complete resource costing, and is not an accepted fallback. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

| Removed item | Source | Review reason |
|---|---|---|
| Conditional correlation uniquely identifies a confident-shortcut mode. | B | Fatal identification flaw in Review 2; Review 1 also identifies alternative shared latent causes. |
| The incomplete ranking-rate formula and the original conditional-correlation magnitude. | B | Missing denominator, incorrect sign/conditioning treatment, and omitted residual covariance. |
| Ranking-rate variance establishes correlation power; increasing attempts automatically repairs it. | B | Endpoint mismatch and dependence among attempts and pairs. |
| Chance-containing intervals falsify C-0053. | B | Non-significance is not equivalence or falsification. |
| A legacy–content difference proves C-0083 is an artefact. | B | Contamination can coexist with content reversal; C-0083 already defines a logger statistic. |
| C-0084 is the structural-boundary-token hypothesis. | B | Incorrect attribution: C-0084 concerns a minimum over confidence windows and length. |
| Label swapping alone forces every rate to 0.5. | A | The balanced original-plus-swapped construction is required. |
| Prefix persistence or gold-answer preference is a guaranteed known-answer test. | B | These are model behaviours, not guaranteed implementation outcomes. |
| Pilot results promote claims or automatically rewrite historical endpoints. | B; portions of A’s outcome language | Neither pilot evidence nor a new population automatically supplies the required confirmation. |
| The trailing “rloop: format repair” preregistration. | Rejected synthesis | The checker identifies missing predictions, frozen execution details, and a single valid budget. It is removed, not replaced with another incomplete preregistration. |

No fabrication finding or graveyard revival is made. The follow-up questions remain deferred rather than killed. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:check_feedback.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Fresh panel with exact confidence replay and joint-signal logging — A and B.** This shared prerequisite addresses the measurement ambiguity and preserves data for the disputed joint-signal question; panel size and primary endpoint remain unresolved. A reserves up to 8 GPU-hours; B estimates 8–12 GPU-hours with a 14 GPU-hour cap. These are alternative designs, not one approved budget. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Teacher-forced relative-answer scoring — B, deferred.** Its estimated 1–2 GPU-hours makes it the cheaper follow-up, but capability, directional predictions, and implementation fixtures must be established first. [OBS:candidates/B.md] [OBS:reviews/R2.md]
3. **Prefix-fork persistence diagnostic — B, deferred.** It investigates early dependence at an estimated 4–6 GPU-hours, but needs executable state restoration and a narrower interpretation than latent-mode identification. [OBS:candidates/B.md] [OBS:reviews/R2.md]

The first item leads because both follow-ups depend on its complete traces, and neither resolves an incorrectly measured confidence signal. The ordering is provisional: information gain per GPU-hour has not been measured. [INFER]

### Design status: no queue admission

No preregistration block is emitted. Before launch, Claude must supply the frozen problem manifest and seeds, isolated initial-attempt entry point, model and tokenizer revision, structural-token mapping, empty-content handling, exact confidence and selector rules, grader-audit sample, clustered inference procedure, endpoint-specific detectable effect, throughput-backed budget, execution records, and cleanup procedure. The existing disagreement runner must not be reused unchanged because the reviews report that it launches referee, judge, and small-instance continuations. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

A completed but uncertain comparison is **imprecise**; failed logging, grading, or resource requirements make the design **infeasible**; **falsified** requires a valid test contradicting a specified prediction. None of those experimental outcomes has occurred in this synthesis. [OBS:candidates/A.md] [OBS:reviews/R2.md]

```concept
flowchart LR
  P[Euler problems] --> A[Independent no-check attempts]
  A --> L["Full aligned logging (changed)"]
  L --> R[Legacy confidence replay]
  L --> C[Retained content confidence]
  L --> T[Whole-trace confidence]
  L --> S[Calls and first-call position]
  A --> G[Offline grading audit]
  R --> D[Within-problem contrasts]
  C --> D
  T --> D
  S --> D
  G --> D
```

## 6. Knowledge updates

There are no new observations, claim-status changes, references, or graveyard entries. C-0053, C-0082, C-0083, and C-0084 remain hypothesized. No paper is cited or added because this synthesis makes no session-verified literature claim. [OBS:knowledge/claims.jsonl]

A future calls/confidence result may inform the reinforcement-learning thread’s reward investigation and the selector thread’s signal assessment, but this iteration changes neither thread’s evidence. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

~~~brief
**What changed.** We separated a test of confidence measurement from a test of joint behavioural signals, without obtaining new behavioural evidence.

**Question.** Does C-0053, the latent confident-shortcut hypothesis, explain wrong Euler attempts with fewer tool calls and higher confidence, or does the confidence signal partly reflect logging?

**Result.** Both models propose fresh independent attempts with complete token logging. The shared design compares legacy confidence, retained final-message content confidence, and whole-trace confidence. A conditional calls–confidence association remains useful to investigate, but cannot uniquely identify a shortcut mode.

**Why we think so.** The support is code inspection reported by the reviewers and mathematical reasoning, not an audited behavioural experiment. Structural-token contamination has an exact decomposition; its actual effect is still unknown.

**What would prove it wrong.** A properly powered content-confidence comparison could contradict a specified reversal prediction. Logging failure would make the test infeasible; wide intervals would leave it imprecise.

**Disagreements.** The reviewers disagree about prioritizing measurement decomposition or conditional correlation. They also leave unresolved whether to generate two attempts across Euler or eight on a historically selected subset.

**Next.** Complete the execution specification and endpoint-specific power assessment. We do not know yet whether either panel is adequately powered. The cheapest next check is a zero-GPU specification and variance-source review. Proposed generation allocations range from up to 8 GPU-hours to a separate 14 GPU-hour cap; neither is approved for launch. No runnable preregistration or claim promotion is emitted.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Confidence measurement and shortcut-mode diagnosis

status: deferred
iteration: 31
thread: T03
stage: S1
queue_admission: false
active_experiment: null
authorized_gpu_h: 0
claim_status_changes: none

## Question
Does wrong-answer confidence reflect structural-token contamination, a content-confidence reversal, or both? Can conditional tool-call–confidence association distinguish restricted statistical models without uniquely identifying a latent confident-shortcut mode?

## Proposed measurements
Collect fresh independent Euler attempts using frozen gpt-oss-120b at medium effort in the standard no-check setting. Preserve aligned token identities and unrounded sampled-token log-probabilities, missing positions, available alternative-token probabilities, complete final messages, tool-call positions and outputs, finish reasons, truncation, retries, and execution provenance.

Compare exact replay of legacy rounded final-message confidence (L), unrounded content confidence within the legacy retained window (C), and unrounded whole-trace confidence (T).

For correctness-discordant pairs, define:
r_X = P(X_wrong > X_right) + 0.5 P(X_wrong = X_right).

Average pair scores within problems before averaging across problems. Candidate A proposes r_L − r_C as primary; prioritization against Candidate B’s conditional association endpoint remains unresolved.

The calls endpoint requires two parsable submitted answers and raw finish reasons equal to "stop". Confidence eligibility must be specified separately.

## Prospective predictions
- Structural contamination alone with uninformative content confidence predicts r_C = 0.5.
- Content-confidence reversal predicts r_C > 0.5.
- No within-problem confidence information predicts r_C = r_T = 0.5.
- Contamination and content reversal may coexist.
- A restricted two-mode model with zero residual covariance predicts negative calls–content-confidence covariance within problem and correctness strata where both modes remain represented.
- A correctness-only model with conditionally independent residuals predicts zero conditional covariance.
- Other shared latent influences can also produce negative covariance; this result would not uniquely identify C-0053.

## Required pre-launch work
Freeze the problem manifest, seed lineage, panel design, isolated initial-attempt entry point, model and tokenizer revisions, structural-token mapping, empty-content handling, exact confidence and selector rules, predetermined grader-audit sample, clustered inference procedure, meaningful effects or equivalence margins, endpoint-specific power assessment, throughput-backed budget, execution records, and cleanup procedure.

Validate synthetic fixtures for structural tokens, missing probabilities, rounding ties, retention boundaries, long messages, and storage-order invariance. Label swapping maps r to 1 − r; balancing original and label-swapped fixtures yields 0.5.

Do not reuse the existing disagreement runner unchanged because it launches additional referee, judge, and small-instance continuations.

## Reporting and interpretation
Report missingness and failure kinds over all scheduled attempts. Report accuracy, charged tokens, and U = 100 × accuracy − 0.5 × ktok. Retain ONE and CONF-TAIL as diagnostic reference points with their respective request and retry costs; report total diagnostic expenditure separately.

Chance-containing intervals do not establish equivalence or falsification. A legacy–content difference alone does not establish an artefact-only explanation or invalidate the historical logger-defined claim. A completed uncertain comparison is imprecise; failed logging, grading, or resource requirements make the design infeasible. Falsification requires a valid test contradicting a specified prediction.

## Decision and budget
No experiment is admitted to the queue. The next step is analytical specification and variance-source review, requiring zero GPU-hours. Candidate generation allocations remain alternatives, not an approved execution budget. Teacher-forced answer scoring and prefix-fork diagnostics remain deferred.

No new behavioural evidence has been obtained. C-0053, C-0082, C-0083, and C-0084 remain hypothesized. This block records deferred design status and does not authorize launch.
~~~
