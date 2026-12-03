The candidates converge on fresh Euler attempts with complete token logging to separate confidence measurement artefacts from behavioural associations. They disagree on whether conditional correlation can identify a latent confident-shortcut mode, and the reviews explicitly disagree about the severity of that problem. Neither submission supplies an endpoint-specific power calculation and complete launch specification, so this synthesis retains the diagnostic proposals without presenting them as executable registrations or new findings. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

**Scope and question.** Both candidates address Part A—inference with a frozen model—in the standard no-check setting. The motivating claim is C-0053: some wrong attempts arise from a latent mode with fewer tool calls and higher answer confidence. Its component hypotheses are C-0082, that more calls identify the correct member of a normally finished, parsable, correctness-discordant pair, and C-0083, that wrong Euler attempts have higher retained final-message confidence without corresponding whole-trace reversal. All remain hypothesized. [OBS:knowledge/claims.jsonl]

**Fresh logging is necessary for the proposed distinction.** Both candidates distinguish the historical logger statistic from confidence in identifiable content tokens. The reviews report that the logger drops missing probabilities, retains at most 64 values, and rounds its summary; historical summaries lack the token identities required for content-only reconstruction. This limits content interpretation, not measurement of the historical logger-defined statistic itself. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Shared measurements.** Retain complete final messages, aligned token identities and unrounded sampled-token log-probabilities, tool calls, finish reasons, token costs, and execution records. Compare legacy and content confidence on the same attempts, and measure the more-calls-is-right rate separately on pairs whose members both submit parsable answers and finish with raw reason `"stop"`. Report missingness and failures over all scheduled attempts. [OBS:candidates/A.md] [OBS:candidates/B.md]

**No scientific result has been obtained.** Synthetic checks validate an instrument; they do not establish model behaviour. New attempts test prospective counterparts of the historical hypotheses, and pilot outcomes do not promote claims. Infeasible execution, imprecise estimates, and a failed quantitative prediction must remain distinct. [OBS:candidates/A.md] [OBS:reviews/R2.md]

## 2. Divergent

### A — Exact confidence decomposition and matched measurements

Retain three separate statistics:

- \(L\): exact replay of the legacy rounded retained-confidence statistic.
- \(C\): unrounded confidence over content tokens at the positions retained by the legacy logger.
- \(T\): unrounded mean sampled-token log-probability across the generated trace. [OBS:candidates/A.md]

For a retained window with \(m\) content values of mean \(c\) and \(b\) structural values of mean \(a\),

\[
L_{\mathrm{raw}}-c=\frac{b(a-c)}{m+b}.
\]

This identity predicts the structural contribution exactly under the stated partition. Rounding, missing probabilities, and retention-window changes require separate accounting. It does not predict the population magnitude of a ranking-rate change. [OBS:candidates/A.md] [OBS:reviews/R2.md] [INFER]

For a wrong/right pair \(W,R\), define the tie-adjusted reversal rate

\[
r_X=P(X_W>X_R)+\tfrac12P(X_W=X_R),
\]

averaging contributing pair scores within each problem before averaging problems. A proposes \(r_L-r_C\) as the primary contrast. [OBS:candidates/A.md]

| Explanation | Prediction retained after review |
|---|---|
| Structural contamination alone, with uninformative content confidence | The structural contribution reconstructs the unrounded measurement shift, while \(r_C=0.5\). The latter requires the explicit uninformative-content assumption. |
| Content-confidence reversal | \(r_C>0.5\) persists after structural-token removal. |
| Uninformative content and whole-trace confidence | \(r_C=r_T=0.5\). |
| Contamination and content reversal coexist | \(r_C>0.5\), together with a nonzero legacy-to-content ranking contrast. |

These are competing statistical explanations; none identifies a latent computational mode by itself. [OBS:candidates/A.md] [INFER]

Retain A’s fixtures for structural tokens, missing values, rounding ties, retention boundaries, long messages, and orientation invariance. Apply the second review’s correction: label swapping maps \(r\) to \(1-r\); **a fixture combined with its label-swapped copy**, rather than each fixture separately, must average to \(0.5\). Token identities, including the structural strings `<|message|>`, `<|end|>`, and `<|return|>`, require a frozen tokenizer mapping. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Retain ONE, which keeps the first attempt, and CONF-TAIL, the existing tail-confidence selector, as measured diagnostic references. Report accuracy, mean charged tokens, paired differences, and \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\), where ktok means thousands of tokens. ONE incurs its own first-attempt and retry costs; the two-attempt selector incurs both attempts. Total diagnostic expenditure is reported separately. These references do not establish superiority over the full project baseline suite. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### B — Joint signals and follow-up questions

Retain B’s question of whether calls and confidence remain associated within a problem and correctness stratum. Also retain first-tool-call position, numeric-answer-token confidence, and synthetic one-mode/two-mode fixtures as proposed exploratory measurements. Numeric-answer confidence must remain distinct from retained final-message content confidence; little variation can make its correlation uninformative or undefined. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The second review supplies the relevant covariance decomposition. Let \(N\) denote calls, \(Q\) confidence, \(M\) shortcut or deliberate mode, and \(\pi_{iy}=P(M=\mathrm{shortcut}\mid i,Y=y)\). Under the stated mixture assumptions,

\[
\operatorname{Cov}(N,Q\mid i,Y=y)
=
\pi_{iy}(1-\pi_{iy})\delta_N\delta_Q
+
E[\operatorname{Cov}(N,Q\mid M,i,Y=y)\mid i,Y=y].
\]

Here the shifts are shortcut minus deliberate, so \(\delta_N<0\) and \(\delta_Q>0\). The mixture contribution is negative, but residual dependence can change the total, and another shared influence can produce the same sign. Additional adjustment for output length requires additional assumptions. [OBS:reviews/R2.md] [INFER]

Preserve two further questions, without their rejected causal conclusions:

- **Prefix forks:** Does a shared early prefix predict continuation correctness? Prefix dependence could reflect mathematical progress or an early error, rather than a shortcut mode. [OBS:candidates/B.md] [OBS:reviews/R2.md]
- **Teacher-forced answer scoring:** Does final-message confidence agree with relative preference for the attempt’s own answer over sibling answers? Sampled-token confidence alone does not derive the proposed direction of that margin. [OBS:candidates/B.md] [OBS:reviews/R2.md]

C-0084, the hypothesis that a minimum over sliding confidence windows penalizes longer traces, remains separate from structural-token contamination. Its descriptive length comparison is not a causal test of that hypothesis. [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Positions preserved | Cheapest resolving action and cost |
|---|---|---|
| Does conditional correlation discriminate the shortcut mechanism? | B and the first review favor the joint-signal test after repairs. A limits interpretation to associations; the second review regards B’s identification argument as fatal. | Specify residual-independence assumptions and test the estimator on the proposed synthetic generators, including an alternative shared-factor case. This requires no GPU; implementation time is unestimated. It can test statistical discrimination, not establish which mechanism operates in the model. |
| Which panel should be generated? | A proposes two independent attempts per problem without historical-success selection, reserving up to 8 GPU-hours. B proposes eight attempts on a historically selected mid-difficulty subset, estimating 8–12 GPU-hours with a 14 GPU-hour cap. | Freeze eligible manifests and estimate each endpoint’s problem-clustered precision and runtime using compatible records. Record review requires no GPU; a new throughput or variance calibration has no validated cost in the submissions. |
| Which confidence quantity is informative? | A prioritizes retained final-message content. B prioritizes numeric-answer tokens. The first review warns that the latter may have little variation. | On B’s proposed five fully logged attempts, inspect both distributions and actual structural-token probabilities. This is an instrument check, not a behavioural test; its standalone GPU cost remains unestimated. |

The power disagreement cannot be resolved by choosing the more optimistic bound. For A’s primary contrast, the required variance is that of the **paired difference** between legacy and content ranking scores. Historical legacy-only scores do not provide it. For B, the variance of a ranking rate does not establish power for a partial correlation. More within-problem pairs are dependent and do not automatically supply more independent problem clusters. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

For each retained endpoint, the minimum detectable effect must use an appropriate problem-clustered uncertainty calculation, summarized where applicable by

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n.
\]

A’s 0.20 rate-unit planning effect is an assumption, not a derived behavioural prediction. B’s 0.15 correlation threshold lacks a completed justification. Neither establishes a passed launch gate. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

## 4. Dropped

| Item | Review reason |
|---|---|
| B’s incomplete ranking-rate formula and original conditional-correlation magnitude | The denominator is unfinished; the correlation expression uses inappropriate mixing weights and sign conventions. Retain the reviewed covariance decomposition instead. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Negative conditional correlation automatically supports C-0053 | Other shared influences can produce the same observation, and residual covariance is unspecified. This is fatal to the proposed identification conclusion, not to exploratory measurement. [OBS:reviews/R2.md] |
| Intervals containing chance falsify the shortcut hypothesis | Non-significance does not establish equivalence. No justified equivalence margin was supplied. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A legacy/content difference proves C-0083 is an artefact and requires rewriting it | Contamination and reversal can coexist; C-0083 explicitly concerns the retained logger statistic. [OBS:reviews/R2.md] |
| Automatically increase attempts from eight to twelve when power fails | The resource estimate and independent-cluster precision do not justify this fallback. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Discordance occurs only in historically mid-difficulty problems | Historical success estimates do not exclude future discordance elsewhere. Selected-panel conclusions remain selected-panel conclusions. [OBS:reviews/R2.md] |
| Gold must outscore a random integer as an implementation sanity test | This is a model-behaviour assumption, not a known-answer test of scoring code. [OBS:reviews/R2.md] |
| An early prefix necessarily fixes the mode, and pooled fresh-attempt correctness correlation is zero | Both require assumptions absent from the proposal; tool-state reconstruction is also unresolved. [OBS:reviews/R2.md] |
| Reuse the disagreement runner unchanged | Its referee, judge, and small-instance continuations violate the proposed no-check diagnostic setting. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

Neither review reports suspected fabricated citations. No graveyard entry is revived or added by these design-level exclusions. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Fresh confidence-instrument comparison, with joint signals retained as exploratory measurements.** Both candidates support the underlying logging panel; exact legacy/content decomposition provides the clearest shared diagnostic, while the mechanism-identification dispute remains open. A reserves up to 8 GPU-hours; B’s richer alternative estimates 8–12 GPU-hours. These are competing plans, not validated runtime forecasts. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Teacher-forced relative-answer scoring, deferred.** B estimates 1–2 GPU-hours after the logged panel; the question survives review, but scoring capability, normalization, a quantitative prediction, and a valid sanity test remain unresolved. [OBS:candidates/B.md] [OBS:reviews/R2.md]
3. **Prefix-fork continuation diagnostic, deferred.** B estimates 4–6 GPU-hours after the panel; reconstruction of tool state, conditional comparison, and a narrower interpretation are prerequisites. [OBS:candidates/B.md] [OBS:reviews/R2.md]

The top item comes first because it resolves a measurement ambiguity shared by both candidates and supplies traces needed by the follow-ups. The follow-up ordering reflects B’s lower estimated scoring cost, not demonstrated information gain per GPU-hour. [INFER]

**Registration outcome:** No launchable `prereg` block is emitted. The reviews leave the exact manifest, seed specification, runner entry point, confidence-empty handling, grader-audit sampling, endpoint-specific power, and throughput unresolved. Emitting an executable registration would require inventing those missing commitments or weakening the stated gates. The next step remains S1 design repair by Claude, followed by Codex pre-flight; no measurement or code execution was performed here. [OBS:reviews/R2.md] [INFER]

```concept
flowchart LR
  P[Euler problems] --> A[Independent no-check attempts]
  A --> L["Full aligned logging (changed)"]
  L --> R[Legacy confidence replay]
  L --> C[Content confidence]
  L --> T[Whole-trace confidence]
  L --> N[Calls and first-call position]
  A --> G[Offline grading audit]
  R --> D[Paired problem-level contrasts]
  C --> D
  T --> D
  G --> D
```

## 6. Knowledge updates

No claim status changes, new hypotheses, references, or graveyard entries are warranted. The following updates record interpretation limits rather than experimental evidence. [INFER]

```claims-jsonl
{"op":"update","id":"C-0053","status":"hypothesized","notes":"Iteration 31 supplies no new behavioural evidence. Both candidates propose fresh, fully logged no-check Euler attempts. Conditional association between tool calls and confidence remains an exploratory question because the proposed correlation does not uniquely identify a latent confident-shortcut mode. The reviews disagree on the severity of that identification failure, and endpoint-specific power and launch specifications remain unresolved."}
{"op":"update","id":"C-0082","status":"hypothesized","notes":"Iteration 31 retains the more-calls-is-right diagnostic on correctness-discordant pairs with two parsable final answers and both raw finish reasons equal to 'stop'. Fresh attempts would test a prospective counterpart of the stored-panel prediction. No new restricted-population rate or power estimate was measured."}
{"op":"update","id":"C-0083","status":"hypothesized","notes":"Iteration 31 retains separate measurements of exact legacy rounded confidence, unrounded content confidence on matching retained positions, and whole-trace confidence. A difference between legacy and content ranking rates would not alone establish an artefact-only explanation or refute the historical logger-defined hypothesis. The paired contrast requires its own variance estimate, and no executable registration was completed."}
```

~~~brief
**What changed.** We separated a useful confidence-measurement diagnostic from an unresolved claim that correlation identifies a latent shortcut mode.

**Question.** Does C-0053, the confident-shortcut hypothesis, explain wrong Euler attempts with fewer tool calls and higher confidence, or does the confidence logger create part of the pattern?

**Result.** Both models propose fresh attempts with complete token logging. The shared diagnostic compares the historical confidence statistic with content-only and whole-trace confidence. Joint calls–confidence correlation remains exploratory. No experiment was run or registered for launch.

**Why we think so.** Support comes from candidate and reviewer code inspection and mathematical reasoning, not a new audited experiment. The logger mixes structural and content tokens, but the size of the resulting behavioural distortion is unknown.

**What would prove it wrong.** A precise content-only reversal would contradict an artefact-only explanation. A confidence interval containing chance would not establish absence of reversal.

**Disagreements.** One model and one review favor conditional correlation as the main test; the other model and review limit its interpretation because other shared influences can produce the same sign.

**Next.** Claude should complete the measurement definitions, execution specification, and endpoint-specific power calculation. We do not know yet whether either panel is adequately powered. The cheapest first check uses compatible records and synthetic fixtures without GPUs; the proposed fresh panels reserve up to 8 GPU-hours or estimate 8–12 GPU-hours, without validated throughput.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Euler confidence measurement diagnostic

status: design_repair_required
launch_authorized: false
iteration: 31
stage: S1
focus: [C-0053, C-0082, C-0083]

## Scope
Part A, frozen-model inference in the standard no-check setting. Retain the proposed fresh Euler confidence-instrument comparison; no experiment is registered for launch, and no new behavioural evidence or claim-status changes are reported.

## Proposed measurements
Record complete final messages, aligned token identities and unrounded sampled-token log-probabilities, tool calls, finish reasons, charged tokens, and execution records. Report missingness and failures over all scheduled attempts.

Keep three confidence statistics separate:
- L: exact replay of the legacy rounded retained-confidence statistic.
- C: unrounded content-token confidence at positions retained by the legacy logger.
- T: unrounded mean sampled-token log-probability across the generated trace.

For correctness-discordant pairs, define r_X = P(X_wrong > X_right) + 0.5 P(X_wrong = X_right), averaging pair scores within problems before averaging problems. Retain r_L − r_C as the proposed primary contrast.

Measure the more-calls-is-right rate separately among correctness-discordant pairs whose members both submit parsable answers and have raw finish reason "stop".

## Interpretation commitments
Content-confidence reversal predicts r_C > 0.5. Structural contamination alone predicts r_C = 0.5 only under an explicit assumption that content confidence is uninformative. Contamination and content reversal may coexist.

A legacy/content ranking difference does not alone refute C-0083, which concerns the historical logger-defined statistic. Conditional calls–confidence association remains exploratory and cannot uniquely identify a latent confident-shortcut mode. Intervals containing chance do not establish equivalence or falsify that mechanism.

## Instrument validation
Retain fixtures covering structural tokens, missing probabilities, rounding ties, retention boundaries, long messages, and orientation invariance. A fixture combined with its label-swapped copy must average to 0.5; an individual fixture need not. Freeze the tokenizer mapping before implementation.

## Diagnostic references
Retain ONE and CONF-TAIL. Report accuracy, mean charged tokens, paired differences, and U = 100 × accuracy − 0.5 × ktok. ONE incurs its first-attempt and retry costs; the two-attempt selector incurs both attempts. Report total diagnostic expenditure separately.

## Unresolved launch gates
The exact problem manifest, seeds, runner entry point, confidence-empty handling, grader-audit sampling, endpoint-specific power, and throughput remain unresolved.

The two-attempt unselected panel and eight-attempt historically selected panel remain competing proposals. Their resource estimates are unvalidated: up to 8 GPU-hours for the former; 8–12 GPU-hours with a 14 GPU-hour cap for the latter.

Power for the primary contrast requires variance of the paired legacy/content ranking-score difference. Historical legacy-only scores cannot supply it. Correlation endpoints require their own power analysis, and dependent within-problem pairs do not create additional independent problem clusters. Neither proposal has passed its launch gate.

## Deferred work
Teacher-forced relative-answer scoring and prefix-fork continuation diagnostics remain deferred pending their measurement, execution, and interpretation repairs.

## Next step
Continue S1 design repair by Claude, followed by Codex pre-flight. No measurement or code execution was performed in the synthesis. All three focus claims remain hypothesized.
~~~
