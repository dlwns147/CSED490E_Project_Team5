I reviewed the candidate against the project records, solver and scoring code, and both cited papers. The audit-first priority and MathConstruct setting concern should survive synthesis, but the proposed replay, hazard interpretation, and self-test attribution cannot support their stated conclusions as written. These are design objections based on code inspection and mathematical reasoning; I performed no experiments or new measurements. [OBS:candidate.md] [INFER]

**1. Fatal flaws**

**The proposed accounting audit cannot establish fully charged utility from the specified rows.**

Proposal 1 targets C-0118, the hypothesis that evaluation errors or omitted execution costs explain the apparent gain in E-0100, the fresh Euler RESTART comparison. It treats terminal `error` rows with zero recorded tokens as the infrastructure-failure stratum and proposes adding an infrastructure-retry baseline. However, [`tir_submit.py`](~/SJ/POSTECH/nlp/poc/tir_submit.py) already retries exceptions inside `one(p)`. A successful retry retains only the successful execution’s accounting; repeated failure produces a zero-token error record. Consequently, omitted work can occur in successful rows as well as terminal error rows. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

The stored `prefill_tokens` and `tool_tokens` fields therefore do not recover all execution costs. Nor does counting terminal-error rescues measure the effect of the retry policy already deployed. Recovering a crash is also not intrinsically a grading artifact: it can be a real benefit against a baseline with a different retry budget. The audit must distinguish missing charges, comparator-policy differences, and incorrect answer credit. [INFER]

Auditing only rotations whose **recorded correctness** differs is insufficient for a population bound on differential grading error. Two distinct answers recorded as wrong can become discordant after normalization or gold correction. An audit restricted to existing correctness disagreements leaves that contribution unbounded. [INFER]

**Required repair:** Freeze the retry policy and obtain execution-level accounting, or explicitly restrict conclusions to recorded costs. Audit answer-disagreement strata beyond recorded correctness disagreements, with a bound for uninspected cases. Without that evidence, the outcome is “artifact explanation unresolved,” not “C-0118 falsified.” [INFER]

**The unconditional “exact replay” claim is unsupported.**

The candidate states that every lower-cap and extra-attempt policy can be scored exactly from `out_tokens` and `finish`. Those fields can support a restricted replay under explicit prefix-invariance and stopping assumptions, but the actual runner has additional semantics: a per-call context constraint, a minimum remaining-room guard, tool execution, and discarded exception retries. Endpoint summaries do not establish that changing the cap preserves the actual execution and its full cost. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

The parallel baseline is a separate problem. In *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813), short-m@k stops competing generations after enough thinking chains complete. For this project’s tool-using solver, final token totals do not identify concurrent completion order or the tokens other workers consumed before cancellation. The candidate must distinguish an idealized token-synchronous simulation from a measured parallel implementation. [Verified paper](https://arxiv.org/html/2505.17813v2). [FACT:arXiv:2505.17813] [INFER]

**Required repair:** Specify which replay quantities are identifiable, validate boundary behavior, and label approximations. Missing parallel timing or retry accounting must not become “exact” baseline points in the frontier used to evaluate C-0117, the hypothesis that matched-cost baseline mixtures explain RESTART’s apparent advantage. [INFER]

**The hazard model does not imply the proposed restart decisions.**

Proposal 2 compares C-0113, declining submission hazard within problems, with C-0114, constant within-problem hazard masked by difficulty mixing. Its claim that constant hazard **after** the landmark implies that earlier restarts cannot improve submissions per token is mathematically false without restrictions on the earlier trajectory. [OBS:candidate.md] [INFER]

Even in the simpler setting without competing exits, let \(S(t)=P(T>t)\), \(F(t)=1-S(t)\), \(H(t)=\int_0^t S(u)\,du\), and \(\rho(t)=F(t)/H(t)\). Then

\[
\rho'(t)=\frac{S(t)}{H(t)}\bigl(h(t)-\rho(t)\bigr).
\]

If \(h(t)=\lambda\) after \(t_0\), the derivative’s sign depends on \(\lambda-\rho(t)\); constancy alone does not determine it. A faster early submission phase followed by a slower constant tail can make \(\rho(t)\) decrease after the landmark. Likewise, a declining residual hazard does not guarantee an optimum below the current cap once startup costs, competing exits, and correctness are included. [INFER]

There is also a distinction between a residual-time model and left truncation of an elapsed-time model. If the original hazard is Weibull, conditioning on survival to \(t_0\) gives

\[
P(T-t_0>r\mid T>t_0,\lambda_i)
=\exp\{-\lambda_i[(t_0+r)^k-t_0^k]\},
\]

rather than the residual Weibull survival \(\exp(-\lambda_i r^k)\) implicit in the proposal. Either model can be investigated, but they impose different restrictions and cannot share an interpretation silently. [INFER]

Finally, a confidence interval covering \(k=1\) does not establish constant hazard or falsify declining hazard. The proposed ledger transition that closes lower-cap restarts on Euler is therefore unjustified both statistically and mathematically. [INFER]

**Required repair:** Define the time origin and competing-risk estimand, test the scoped hazard restriction, and keep policy value as a separate outcome. Use a prespecified equivalence margin if practically constant hazard is an intended conclusion; otherwise, an interval compatible with both hypotheses remains imprecise. [INFER]

**Fresh S0 alone cannot attribute the historical MathConstruct gain to self-testing.**

Proposal 3 compares fresh S0, the solver without the OWN self-test instruction, with historical OWN-EF attempts. But OWN-EF also uses a different harness with answer-format feedback. [`tir_submit_fmt.py`](~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py) explicitly adds the OWN instruction and can return parser feedback before accepting a submission. A difference from fresh S0 can therefore reflect instruction, harness, or execution differences; it does not identify the effect of self-testing. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]

The proposed forecasts—gain disappearing under the self-test explanation or remaining near the historical gain under generic recovery—are not derived from a model. Both mechanisms can coexist, and neither fixes the fresh effect’s magnitude. [OBS:candidate.md] [INFER]

**Required repair:** Retain S0-only generation as a standard-setting measurement, with no causal attribution to OWN. If self-test attribution is essential, it needs a matched comparison that controls the other harness differences. Historical OWN-EF evidence should be classified by its generation procedure regardless of the fresh result. [INFER]

**2. Evidence problems**

- **The MathConstruct setting concern has strong implementation support.** P01, the stored-row restart pilot, calls the loader in `stratledger.py`, whose MathConstruct inputs are `tirsubf_OWN_mcong_medium_s*.jsonl`. The corresponding runner explicitly requests self-testing. This supports correcting P01’s “standard no-check” description, although I have not audited the remote rows or their execution provenance. It does not establish the broader claim that no other standard-setting MathConstruct evidence exists. [OBS:~/SJ/POSTECH/nlp/poc/pilot_restart_screen.py] [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py]

- **The reported utility margin is a derived point estimate, not an audited utility result.** The candidate’s approximately \(+0.78\) utility units follows from the recorded accuracy and generated-token differences against ONE, the one-attempt baseline. The E-0100 log covers 170 Euler problems and six overlapping seed rotations; it does not report a utility confidence interval or complete retry accounting. The “about eight rescues” argument is consequently a sensitivity illustration, not evidence that artifacts explain the gain. [OBS:candidate.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]

- **The frontier power calculation is hypothetical.** The candidate assumes the spread of Progressive-Hint Prompting (PHP) differences and their covariance with RESTART differences. That is a useful sensitivity calculation, but it is not an empirically computed minimum detectable effect for the matched frontier contrast. Moreover, adding MathConstruct instances does not automatically yield the claimed independent sample size: the existing loader clusters MathConstruct variants by source problem. Pooling also changes the target population and requires declared weights. [OBS:candidate.md] [OBS:~/SJ/POSTECH/nlp/poc/headroom.py] [INFER]

- **Both cited papers exist; fabrication is not suspected.** I verified *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813), including its sequential stopping variant, and *Optimal speedup of Las Vegas algorithms* (doi:10.1016/0020-0190(93)90029-9). The latter assumes correctness whenever the algorithm terminates; the candidate correctly acknowledges that submitted model answers do not satisfy that assumption. The invalid hazard-to-policy implication is an application error, not a fabricated citation. [Short-chain paper](https://arxiv.org/html/2505.17813v2), [Las Vegas paper](https://www.sciencedirect.com/science/article/pii/0020019093900299). [FACT:arXiv:2505.17813] [FACT:doi:10.1016/0020-0190(93)90029-9] [INFER]

**3. Fixable weaknesses**

- **More timeline points do not create more independent submission events.** Exact endpoint time and event status already encode the survival contribution of an attempt. Per-call logging can resolve context limits, interruption semantics, costs, and time-varying covariates, but it does not automatically repair low power in the same endpoint-hazard model. Fresh MathConstruct attempts also do not increase precision for an Euler-specific claim. [INFER]

- **The hazard estimator and calibration need specification.** A closed-form marginal likelihood is not a closed-form maximum-likelihood estimate. The uncensored Weibull log-time variance identity cannot be applied directly to only observed submissions under censoring. The simulation must reproduce the observation process and assess repeated-simulation coverage and power, rather than require one simulated interval to contain its planted value. [OBS:candidate.md] [INFER]

- **The fresh proposal lacks its own pre-run detectable-effect calculation.** The separate hypothetical PHP calculation does not establish power for S0 RESTART versus ONE, a hazard contrast, or an OWN comparison. The dry run estimates throughput; it does not replace contrast-specific power calibration. [OBS:candidate.md] [INFER]

- **Frontier uncertainty needs an explicit procedure.** A problem-clustered bootstrap must account for uncertainty in costs, mixture weights, and the maximizing baseline. Reusing weights selected on the evaluation panel without accounting for that selection would understate uncertainty. Define the comparator set, weight-fitting procedure, and treatment of missing baseline arms before interpreting a positive frontier gap. [INFER]

- **The proposed logger is too narrow for the stated audit goals.** Cumulative tokens and finish states alone omit failed-call usage, retry lineage, full tool outputs, token probabilities, and execution metadata. Missing fields should have a declared consequence—restricted analysis or infeasibility—rather than another recovery effort. Report active-parameter-weighted tokens alongside tokens, as requested in the project record. [OBS:candidate.md] [OBS:process/directives.md] [INFER]

- **Pilot outcomes must not automatically promote claims.** The ledger tables currently turn several diagnostic patterns into “supported” or “falsified.” Preserve those as possible conclusions only after the relevant design, uncertainty, and audit requirements are met; pilot-tier results themselves leave claims unchanged. [OBS:process/directives.md] [INFER]

**4. Unique value**

The candidate makes three contributions worth preserving:

- It identifies a concrete setting mismatch in the historical MathConstruct evidence. That correction also matters to T06, the fresh-rollout reinforcement-learning thread, wherever historical shortness signals are used as motivation. [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]
- It prioritizes accounting and separates gross restart rescues from answer credit lost when ONE accepts free-text fallback answers but RESTART requires submission. The inspected scoring code supports that distinction. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]
- It distinguishes a restricted replayable frontier from the complete baseline frontier and proposes reporting every cap-grid cell instead of presenting the best evaluation cell as confirmation. Those safeguards should remain after replay validity is repaired. [OBS:candidate.md] [INFER]

**5. Clarity**

“The RESTART cap does nothing” should become “the registered cap matches the runner’s existing generated-token ceiling, so this policy does not impose an earlier cutoff.” The present wording obscures the continuing role of cap and submission eligibility. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py] [INFER]

Define OWN-EF as the self-test instruction plus the environment and format-feedback harness; define PHP, the agreement-stopping baseline, and the early-stopping self-consistency baseline on first use. Distinguish an attempt, an internal retry, a cyclic rotation, an instance, and a source-problem cluster. Finally, label each numerical statement as a stored result, a derived sensitivity calculation, or an untested forecast; the prediction tables currently blur those categories. [OBS:candidate.md] [INFER]

```verdict
fatal:
  - "The specified stored-row audit cannot bound omitted retry costs or all differential grading errors."
  - "Exact lower-cap and parallel-frontier replay is asserted without sufficient execution information."
  - "The hazard model does not imply the stated restart-policy conclusions or ledger decisions."
  - "Fresh S0 versus historical OWN-EF cannot identify a causal self-test effect."
fabrication_suspected: []
unique_value:
  - "The MathConstruct loader and runner reveal a historical self-test setting mismatch."
  - "The audit priority and rescue-versus-lost-answer-credit decomposition should survive."
  - "The restricted frontier scope and reporting of all cap-grid cells are useful safeguards."
```