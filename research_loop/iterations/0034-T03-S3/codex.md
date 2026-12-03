I reviewed the claim ledger and the previous decision for T03, the thread investigating confident wrong attempts. The evidence does not yet establish a latent shortcut mode; confidence measurement and execution-state differences remain competing explanations. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] Below are five restricted hypotheses with quantitative predictions; the equations distinguish statistical explanations but do not by themselves establish causality. [INFER]

## Scope and definitions

This is **Part A, inference-time research in the standard no-check setting**: correctness is assessed offline for evaluation, never supplied to the answering model. No architecture or method change is proposed.

The targets are:

- **C-0053:** a latent confident-shortcut mode produces wrong answers with fewer tool calls and higher confidence.
- **C-0082:** more tool calls identify the correct attempt among discordant pairs whose members both submit parsable answers and finish with raw reason `"stop"`.
- **C-0083:** wrong answers have higher legacy retained-final-message confidence, without the same reversal in whole-trace confidence.
- **C-0084:** minimum-window confidence penalizes longer traces through an order-statistic effect. All four remain hypothesized. [OBS:knowledge/claims.jsonl]

Let \(i\) identify a problem, \(Y\) denote validated correctness, \(N\) denote tool-call count, \(Q\) denote unrounded retained-content mean log-probability, and \(L\) denote the exact legacy confidence statistic. Higher log-probability means higher confidence. For a pair containing one wrong attempt \(W\) and one right attempt \(R\), define
\[
r_Q=P(Q_W>Q_R)+\tfrac12P(Q_W=Q_R).
\]
Thus \(r_Q>1/2\) denotes reversed confidence. Pair scores must first be averaged within problems. [INFER]

The following hypotheses are **restricted alternatives, not mutually exclusive descriptions of reality**. Their distinguishing predictions concern joint patterns under stated assumptions; arbitrary mixtures can reproduce overlapping observations. [INFER]

## 1. A persistent latent shortcut state

**Mechanism.** An attempt enters a shortcut state before completion. That state reduces tool use, increases content confidence, and lowers success probability; its influence persists even among attempts with the same eventual correctness. [SPEC]

For each problem, let \(M\in\{0,1\}\) indicate the shortcut state, with probability \(\pi\), and assume
\[
N=n-aM+\epsilon_N,\qquad Q=q+bM+\epsilon_Q,
\]
where \(a,b>0\), \(E[\epsilon_N\mid M,Y]=E[\epsilon_Q\mid M,Y]=0\), and the residual covariance conditional on \(M,Y\) is zero. Let
\[
P(Y=1\mid M=1)=p_s<p_d=P(Y=1\mid M=0),
\quad p=\pi p_s+(1-\pi)p_d.
\]
Bayes’ rule gives
\[
d=P(M=1\mid Y=0)-P(M=1\mid Y=1)
=\frac{\pi(1-\pi)(p_d-p_s)}{p(1-p)}>0.
\]
Therefore
\[
E[N_W-N_R]=-ad,\qquad E[Q_W-Q_R]=bd,
\]
and, with \(\pi_y=P(M=1\mid Y=y)\),
\[
\operatorname{Cov}(N,Q\mid i,Y=y)=-ab\pi_y(1-\pi_y).
\]
These are quantitative conditional predictions, not fitted effects. [INFER]

**Distinctive prediction.** Negative calls–content-confidence covariance persists within problem and correctness strata when both modes remain represented. This separates the restricted model from Hypothesis 2’s zero residual covariance. [INFER]

**Falsifier.** A sufficiently precise nonnegative conditional covariance contradicts the model when independently justified bounds keep \(a\), \(b\), and mode overlap away from zero. Without those bounds, an arbitrarily weak mixture cannot be falsified by near-zero covariance. [INFER]

**Evidence and prior.** The ledger motivates the direction but records the shortcut claim as imprecise; the previous review explicitly rejects conditional association as unique identification of a shortcut mechanism. Prior plausibility: **medium**, because the mechanism is coherent but its latent-state and residual-independence assumptions are unsupported. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] [SPEC]

**Solution space if true.** Attempt-state information could support principled decisions about computation, subject to its acquisition cost. [SPEC]

## 2. Successful computation and fluent wrong conclusions create separate signals

**Mechanism.** Successful trajectories require more computational work, while wrong conclusions are expressed more fluently. Those two differences explain marginal calls–confidence association without a persistent shared shortcut state within correctness strata. [SPEC]

Use the restricted observational model
\[
N=n+aY+\epsilon_N,\qquad Q=q-bY+\epsilon_Q,\qquad a,b>0,
\]
with zero conditional residual means and covariance. This parameterization describes outcome-conditioned trajectories; it does not assert that a future correctness label causes earlier calls. It predicts
\[
E[N_W-N_R]=-a,\qquad E[Q_W-Q_R]=b,
\]
\[
\operatorname{Cov}(N,Q\mid i)=-abp(1-p),\qquad
\operatorname{Cov}(N,Q\mid i,Y)=0.
\]
[INFER]

**Distinctive prediction.** Content-confidence reversal and more-calls-is-right coexist, but the negative calls–confidence covariance disappears after conditioning on correctness within problems. Unlike Hypothesis 3, removing structural tokens does not remove the content difference. [INFER]

**Falsifier.** Reproducible residual covariance outside a prespecified equivalence region contradicts conditional independence; absent or reversed mean contrasts contradict the directional model. [INFER]

**Evidence and prior.** The previous synthesis explicitly retained a correctness-conditioned independent-residual alternative. No supplied result tests its conditional-independence restriction. Prior plausibility: **medium**, because it explains the marginal pattern with fewer latent assumptions, although the proposed fluency mechanism remains speculative. [OBS:prev/synthesis.md] [SPEC]

**Solution space if true.** Confidence would require interpretation by trace segment and outcome-related behaviour rather than as a universal measure of correctness. [SPEC]

## 3. Legacy confidence reversal is entirely a logging-composition artifact

**Mechanism.** Near-deterministic structural tokens contribute disproportionately to short final messages. Retention, missing probabilities, and rounding then alter the ranking of otherwise uninformative content confidence. This is the principal boring explanation. [SPEC]

For the same retained positions, let \(m\) content tokens have mean \(Q\), and \(b\) structural tokens have mean \(A\). Before rounding,
\[
L_{\mathrm{raw}}=Q+\frac{b}{m+b}(A-Q).
\]
Writing \(h=b/(m+b)\),
\[
L_{\mathrm{raw},W}-L_{\mathrm{raw},R}
=(Q_W-Q_R)+h_W(A_W-Q_W)-h_R(A_R-Q_R).
\]
If content-confidence distributions are identical for wrong and right attempts, then \(r_Q=1/2\); a legacy reversal must be explained by the remaining terms and the exact rounding/missingness procedure. [INFER]

**Distinctive prediction.** On unchanged generated attempts, exact logger replay reproduces the legacy reversal while content-only confidence is equivalent to chance; the structural contribution accounts for the mean confidence difference. This directly separates an artifact-only account from both behavioural models above. [INFER]

**Falsifier.** A validated content-confidence reversal outside a prespecified equivalence region falsifies the **artifact-only** account. It does not exclude a simultaneous structural-token contribution. [INFER]

**Evidence and prior.** The ledger states that historical summaries retain at most the first 64 probabilities, drop missing values, round values, and lack token identities. The previous synthesis reports possible structural-token inclusion but explicitly leaves its probability and effect unverified. Prior plausibility: **medium** for a contribution, **low** for a complete explanation until aligned tokens are available. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] [SPEC]

**Solution space if true.** Confidence-based decisions would need a measurement model that separates answer content from serialization artifacts. [SPEC]

## 4. Lowest-window reversal comes from taking more minima

**Mechanism.** Longer traces offer more opportunities for a low-confidence window, even when the distribution of local confidence is unrelated to correctness. This concerns C-0084, not the final-message statistic in C-0083. [SPEC]

Let \(V_1,\ldots,V_J\) be window-confidence values and \(Z_J=\min_j V_j\). Under an explicit independent, identically distributed window approximation with cumulative distribution \(F_i\),
\[
P(Z_J>z\mid i)=[1-F_i(z)]^J.
\]
For two independent traces with continuous, identically distributed windows,
\[
P(Z_{J_R,R}>Z_{J_W,W}\mid J_R,J_W)
=\frac{J_W}{J_R+J_W}.
\]
Thus the right trace wins more often merely when it has fewer windows; equal window counts predict \(1/2\). [INFER]

The project’s sliding windows overlap, so independence cannot be assumed for the legacy statistic. Without independence, adding windows to the same trace still cannot increase its minimum, but the distributional formula above need not hold. [OBS:knowledge/claims.jsonl] [INFER]

**Distinctive prediction.** Window-count dependence follows the minimum’s opportunity count, and a fixed-count comparison removes correctness discrimination under the pure model. Structural-token removal alone need not remove this effect. [INFER]

**Falsifier.** Correctness discrimination persists at matched window counts under the specified exchangeable-window model, or held-out minimum distributions contradict its predicted count dependence. Failure of the independent-window approximation alone does not falsify every length effect. [INFER]

**Evidence and prior.** C-0084 records a minimum over sliding 1,024-token windows; no supplied result establishes its causal contribution. Prior plausibility: **high** for some mechanical length dependence, **low** for the independent-window model as an exact description. [OBS:knowledge/claims.jsonl] [SPEC]

**Solution space if true.** Confidence comparisons would need to account for the number and dependence of opportunities to observe a low value. [SPEC]

## 5. Execution-state composition creates apparent within-problem discrimination

**Mechanism.** Attempts from different recipes, continuation states, or execution blocks differ in both success and trace statistics. Pairing within a problem does not eliminate these differences. [SPEC]

Let \(B\) identify execution state and \(X=(N,Q,L)\). The restricted model is
\[
P(Y=1\mid i,B,X)=p_{iB}.
\]
The law of total covariance gives
\[
\operatorname{Cov}(X,Y\mid i)
=\operatorname{Cov}_{B}\!\left(E[X\mid i,B],p_{iB}\right),
\]
because within-state covariance is zero. For independent, exchangeable attempts matched on \(i,B\), any fixed trace ranking has tie-adjusted discordant-pair correctness rate \(1/2\). [INFER]

**Distinctive prediction.** Apparent discrimination disappears after matching execution state, while exact content-token reconstruction alone does not necessarily remove it. The across-state association is reconstructed by state-specific trace means and success probabilities. [INFER]

**Falsifier.** Validated trace discrimination within genuinely matched execution states contradicts the pure state-composition model. State matching must include session lineage; a seed identifier alone is insufficient. [INFER]

**Evidence and prior.** C-0051, the execution-state confounding hypothesis, already records this alternative. The prior decision notes unresolved execution provenance and panel specification. Prior plausibility: **medium** as a historical confound, with unknown contribution to this particular pattern. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] [SPEC]

**Solution space if true.** Any transferable trace-based decision rule would require evidence of invariance across execution conditions. [SPEC]

## Discrimination table

The cells give predictions of the restricted models above; “unrestricted” means that the hypothesis supplies no additional prediction for that measurement. [INFER]

| Hypothesis | Exact legacy/content replay | Calls–content covariance within problem and correctness | Fixed-count minimum-window comparison | Execution-state matching |
|---|---|---|---|---|
| Persistent shortcut state | Content mean reversal remains | \(-ab\pi_y(1-\pi_y)<0\) with overlap | Unrestricted | Behavioural differences remain under the model |
| Separate outcome-related signals | Content mean reversal remains | \(0\), despite negative marginal covariance | Unrestricted | Mean differences remain under the model |
| Logging artifact only | Legacy reversal; \(r_Q=1/2\); replay accounts for shift | Unrestricted | Unrestricted | Artifact can remain |
| Minimum-window artifact only | No final-message prediction | Unrestricted | Rate becomes \(1/2\) under exchangeable windows | Window-count effect can remain |
| Execution-state composition only | Reconstruction need not remove association | No extra restriction on \(N,Q\) dependence | Unrestricted | Trace correctness ranking becomes \(1/2\) |

No single cell proves a causal mechanism. In particular, a negative conditional covariance rejects Hypothesis 2’s restriction but remains compatible with shared influences other than a binary shortcut state. [INFER]

## Highest-value next measurement

**Prioritize the paired legacy-versus-content confidence contrast on freshly generated, fully aligned attempts**, with
\[
D_i=\operatorname{mean}_{\text{eligible pairs within }i}
\left[
\operatorname{win}(L_W,L_R)-\operatorname{win}(Q_W,Q_R)
\right],
\]
where \(\operatorname{win}(x,y)=1[x>y]+\tfrac12 1[x=y]\). Report its problem-average alongside the two component rates and the exact structural contribution. [INFER]

This is the strongest provisional choice per GPU-hour because the two confidence measurements reuse identical generated trajectories, require no extra model continuation, and directly test whether the motivating confidence observation survives reconstruction. It does not distinguish all five hypotheses, and a nonzero contrast alone does not establish the artifact-only account. Actual information gain per GPU-hour is unknown because no verified throughput or endpoint variance is supplied. [INFER] [OBS:prev/decision.yaml]

The same fresh panel can support three subsequent diagnostic questions without proposing a new answering method:

1. **Logger composition:** Does content-confidence reversal survive exact reconstruction?
2. **Minimum-window opportunity:** Does fixed-count comparison remove the lowest-window association?
3. **Behavioural versus state-conditioned association:** Do content and call differences persist within execution states, and does conditional covariance distinguish the two behavioural models? [INFER]

Before correctness attribution, Claude must audit a predetermined disagreement sample against complete outputs, gold answers, and specifications. Logging must retain token identities, aligned probabilities, finish reasons, truncation, complete tool outputs, retries, and execution provenance; missing probabilities must not silently become zeros. These requirements follow from the documented measurement ambiguities. [OBS:prev/synthesis.md] [INFER]

### Precision and reporting boundary

The equations provide conditional effect predictions, but **the supplied record does not identify their parameters or a defensible numerical effect size**. In particular, an exact logging identity does not imply any particular change in pair-ranking accuracy. [OBS:prev/decision.yaml] [INFER]

For the paired endpoint above, the prospective minimum detectable effect is
\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]
with \(n\) independent problem clusters and \(s_D\) justified for this endpoint. Conditional covariance and minimum-window endpoints need their own precision assessments; pair counts cannot substitute for independent problem counts. No powered launch is established here. [INFER]

Any later experimental report must include accuracy, fully charged thousands of tokens, and
\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok},
\]
with each measured comparator charged for its own requests and retries. These hypotheses imply no method-level utility gain. Missing instrumentation makes an endpoint **infeasible**; a wide interval makes it **imprecise**; **falsification** requires contradiction of a specified prediction. [INFER]

No claims are promoted, no graveyard idea is revived, and no experiment or new measurement was performed. The training thread may eventually use validated signal information, but the present analysis establishes neither reward quality nor training benefit.

~~~brief
The confident-shortcut explanation remains unresolved. C-0053, the hypothesis that wrong attempts enter a state with fewer tool calls and higher confidence, competes with separate outcome-related behaviours, confidence-logging artifacts, minimum-window length effects, and execution-state differences.

The main advance is mathematical: the restricted shortcut model predicts negative calls–content-confidence covariance even among attempts with the same correctness, while a simpler outcome-conditioned model predicts zero covariance there. This distinction is reasoning only; neither model has been established experimentally.

The best next measurement is exact legacy-versus-content confidence on the same freshly logged attempts. It can determine whether the motivating confidence reversal survives removal of structural-token contributions. We do not know yet how large that contrast is or whether a proposed panel can detect it. The cheapest prerequisite is an endpoint-specific variance and logging review; historical scalar summaries cannot recover missing token identities.

No experiment was run, no method change is proposed, and no claim status changes.
~~~