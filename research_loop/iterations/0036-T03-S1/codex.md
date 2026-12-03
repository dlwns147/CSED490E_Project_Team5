I reviewed the ledger, previous decision, and the actual confidence logger. The logger introduces a concrete distinction that the next diagnostic must preserve: it rounds individual final-token log-probabilities before downstream averaging, while its window-confidence statistic uses top-K probabilities rather than sampled-token probabilities. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] I recommend an exact logger-replay experiment first, followed conditionally by one fresh Euler panel; neither currently establishes a latent shortcut mode. [INFER]

## Scope and verified implementation details

These are Part A diagnostics in the standard **no-check setting**: gold answers are used only for offline evaluation. No inference-time method, training change, or graveyard revival is proposed.

The target is C-0053, the hypothesis that a latent confident shortcut state produces fewer tool calls, higher confidence, and more errors. Relevant alternatives are C-0090, logger composition; C-0093, no within-problem trace information; and C-0092, distortion from filtering on completion and submission. All remain hypotheses in the ledger. [OBS:knowledge/claims.jsonl]

The inspected logger:

- Starts the retained final slice immediately after the token following `<|channel|>`, rather than explicitly removing `<|message|>` and other structural tokens. Structural-token inclusion therefore depends on the actual returned token sequence. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- Drops missing log-probabilities, retains the first 64 remaining values, and rounds **each value** to three decimals. Reproducing this with a rounded mean would implement a different statistic. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- Computes minimum-window confidence from negative mean top-K log-probabilities, using 1,024-token windows with stride 128. This is distinct from mean sampled-token log-probability. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- Does not return aligned token identities or full probability arrays in its summary. Those cannot be recovered from summary scalars alone. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]

## 1. Exact logger replay and decomposition

**Rank:** first. This resolves an instrumentation ambiguity without GPU generation or correctness labels. [INFER]

**Target question.** Does the proposed measurement reproduce the actual logger, and which transformations can change confidence ordering? This tests prerequisites of C-0090, rather than its population-level explanation of wrong answers.

**Smallest setup.** Claude implements a CPU-only harness around the inspected logger, supplying synthetic completion responses with explicitly specified token identities, sampled log-probabilities, top-K dictionaries, and finish reasons. Cover structural markers, missing probabilities, the retention boundary, rounding ties, and interrupted completions. Codex reviews the harness and its retained outputs; Codex performs no measurements.

**Mathematical model and measurements.** Define:

- \(L\): mean of the individually rounded values retained by the legacy logger.
- \(L_{\rm raw}\): mean of those same values before rounding.
- \(Q\): mean of content-token values within that same retained slice.
- \(h\): structural-token fraction within that slice.
- \(\mu_s\): mean structural-token log-probability.

When both token classes are present,

\[
L_{\rm raw}-Q=h(\mu_s-Q).
\]

The rounding contribution obeys

\[
|L-L_{\rm raw}|\leq 0.0005
\]

apart from floating-point representation. These are algebraic predictions, not empirical effect estimates. [INFER]

The harness measures exact reconstruction error, the structural contribution, and ordering changes caused separately by structural-token inclusion and rounding. Content-only means over the **entire** final message are separate measurements, because changing the retained range introduces another effect. [INFER]

| Competing explanation | Predicted result |
|---|---|
| Structural composition changes the statistic | With identical content confidence and near-zero structural log-probabilities, increasing structural weight raises \(L_{\rm raw}\) by exactly \(h(\mu_s-Q)\). [INFER] |
| Rounding explains a changed ordering | The ordering changes between \(L_{\rm raw}\) and \(L\), while the structural contribution is unchanged. [INFER] |
| An implementation mismatch explains the discrepancy | Reconstruction fails even after matching token membership, missing-value handling, and per-token rounding. [INFER] |

**Known-answer sanity check.** Synthetic responses with identical content values and different structural-token fractions must recover the stated identity. With no structural tokens, \(L_{\rm raw}=Q\). Boundary cases must match the logger’s missing-value and retention order exactly. These are deterministic tests, so a sampling-based minimum detectable effect is inapplicable. [INFER]

**Estimated resources.** Zero GPU-hours; proposed CPU stop limit: one hour. This is an allocation, not measured runtime.

**Outcomes and next stage.**

- Exact reconstruction supplies the measurement specification for proposal 2; proceed to its pre-flight.
- Failed reconstruction blocks the affected endpoint until repaired.
- Structural effects on synthetic responses establish instrument behavior only. They neither support nor falsify C-0090’s explanation of real errors. No empirical claim changes follow.

## 2. Fresh paired Euler confidence panel

**Rank:** second, conditional on instrument validation and a prospective precision calculation.

**Targets.** Test C-0083, wrong-higher final-message confidence, against C-0090’s artifact-only explanation and C-0093’s no-information alternative. Also report C-0082, more-calls-is-right among normally finished submitted pairs. C-0053 remains a possible explanation, not an identifiable conclusion from this design. [INFER]

**Smallest setup.** Generate two independent, clean-session attempts per problem under one frozen Euler recipe and model checkpoint. Use the charter’s 170-problem Euler frame, with a manifest and generation order fixed before results. Record full outputs, aligned probability arrays, token identities, raw finish and stop reasons, tool calls, truncation, retries, session lineage, and all request costs. No checker output enters generation.

For a validated pair with exactly one correct member, denote the wrong member by \(W\), the right member by \(R\), and define

\[
w(x,y)=\mathbf1[x>y]+\tfrac12\mathbf1[x=y].
\]

The primary endpoint is the problem-averaged paired contrast

\[
D_i=w(L_W,L_R)-w(Q_W,Q_R).
\]

Report its components \(r_L=E[w(L_W,L_R)]\) and \(r_Q=E[w(Q_W,Q_R)]\), alongside whole-trace sampled-log-probability rate \(r_T\). A positive \(D\) alone cannot establish an artifact-only account. [INFER]

| Restricted explanation | Quantitative prediction |
|---|---|
| Artifact-only, with exchangeable content scores between wrong and right members | \(r_Q=0.5\); a positive legacy reversal is attributable to the reconstructed logger transformations. [INFER] |
| Genuine content-confidence reversal | \(r_Q>0.5\); a logger contribution may coexist. [INFER] |
| No within-problem information under exchangeable independent attempts | \(r_L=r_Q=r_T=0.5\). [INFER] |
| Restricted shortcut mixture | With \(N=n-\alpha M+\epsilon_N\), \(Q=q+\beta M+\epsilon_Q\), and zero conditional residual means, \(E[N_W-N_R]=-\alpha d\) and \(E[Q_W-Q_R]=\beta d\), where \(d=P(M=1\mid Y=0)-P(M=1\mid Y=1)>0\). This does not by itself imply a specified ranking-rate effect. [INFER] |

**Evaluation and sanity checks.** Claude audits complete outputs, answer extraction, gold answers, and specifications on a prespecified probability sample of disagreements before interpreting correctness-linked signals. Unresolved labels remain unresolved. Replay fixtures from proposal 1 must pass, and synthetic pairs with planted orderings must recover the intended rates.

**Precision gate.** The previous decision supplies neither an endpoint-specific variance estimate nor a justified material effect. Consequently, a powered launch is not established. [OBS:prev/decision.yaml]

Before generation, Claude must supply independent calibration evidence for \(s_D\), the expected number \(n\) of eligible problem clusters, and a defensible effect \(\delta_D\), then compute

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n.
\]

Require MDE no larger than \(\delta_D\). Here \(D_i\in[-1,1]\); the previous bound for a single rate must not be reused. If calibration evidence is unavailable, a separately declared instrument/variance pilot is needed; its results cannot retroactively make the same sample confirmatory. [INFER]

**Secondary measurements.** Report filtered and unfiltered call rates separately, preserving their different populations. Do not describe their difference as a causal selection effect. Minimum-window results remain descriptive until the overlapping-window dependence model is justified. [INFER]

**Costs and baselines.** Report accuracy, mean fully charged thousands of tokens, and \(U=100\,acc-0.5\,ktok\) for the frozen existing baselines. Keep-the-first-attempt and the existing tail-confidence selector can use the paired trajectories if their implementations match. The project’s agreement baseline must retain its actual stopping rule, including any additional attempt; two attempts alone cannot silently substitute for it. [OBS:knowledge/claims.jsonl]

**Estimated resources.** The previous synthesis offers an unverified allocation of approximately eight GPU-hours. Actual cost remains unknown; Claude must provide throughput evidence before launch and fit the experiment within the 16 GPU-hour cap. [OBS:prev/synthesis.md]

**Outcomes and next stage.**

- Validated content reversal would contradict the artifact-only explanation, while leaving mixed explanations open; proceed to S2 observation-and-gap analysis.
- A legacy contrast without informative content precision remains inconclusive.
- Missing instrumentation makes the affected endpoint **infeasible**; wide intervals make it **imprecise**.
- Pilot results do not promote ledger claims. Formal falsification requires the powered, audited follow-up.
- The selector thread should receive the exact statistic mapping if its tail-confidence implementation shares these transformations; no contamination is assumed.

## Why the top proposal beats the others

Exact replay removes a verified measurement ambiguity at zero GPU cost and produces a reusable instrument check. The fresh panel then asks a meaningful empirical question on identical trajectories. Adding covariance estimation, route labels, or continuation forks now would increase requirements without resolving the missing precision and budget evidence. [INFER]