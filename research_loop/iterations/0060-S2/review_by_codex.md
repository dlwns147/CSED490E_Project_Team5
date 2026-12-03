I reviewed the draft against the claim ledger, independent scan, current Part B plan, reward-screen preregistration, and cited papers. **The discovery gate should not pass as written:** the highest-ranked problem overgeneralizes a historical power estimate, the truncation claim confuses utility improvement with accuracy preservation, and the reward discussion misstates a cited paper. The useful questions should mostly strengthen existing threads; the independent scan contributes one conditional construction-size question. [OBS:draft.md] [OBS:your_own_scan.md] [INFER]

The existing focus remains unresolved: **C-0048 (grading and accounting distortion)** lacks validated full-cost evidence; **C-0085 (hinted versus fresh Euler attempts)** and **C-0088 (execution confounding)** lack a decisive matched comparison. **E-0049 (stored Euler acquisition diagnostic)** remains infeasible for its registered failure-partition and fully charged endpoints. Preserve these statuses and do not reopen historical recovery. [OBS:knowledge/claims.jsonl] [OBS:experiment/audit_codex.md] [OBS:experiment/exec_stdout.md]

1. **Blocking: the proposed Euler power ceiling is not established.**

   The approximately 4.7-utility-unit minimum detectable effect belongs to **G-0007 (retired provenance-gated hint policies)**. It is not a dataset constant transferable to RESTART, MathConstruct, or OR. The draft acknowledges that RESTART’s paired variance is unknown, but removes that qualification from proposed **C-0122 (Euler too small for frontier claims)** and the PI brief. [OBS:knowledge/graveyard.jsonl] [OBS:draft.md]

   More seeds do not create independent problems, but fresh independent repetitions can reduce within-problem Monte Carlo uncertainty. Under conditionally independent repetitions, with per-problem mean effect \(\mu_i\), variance \(\sigma_i^2\), and \(m\) repetitions,
   \[
   \operatorname{Var}(\bar D_i)
   =\operatorname{Var}(\mu_i)+E(\sigma_i^2)/m.
   \]
   Therefore, “whatever the number of seeds” does not follow. Overlapping rotations cannot be treated as independent repetitions either. [INFER]

   **Counter-proposal:** withdraw the universal ceiling and retain an endpoint-specific precision requirement within **T05 (inference-time frontier)**. Claude should estimate paired uncertainty from its fresh, fully logged calibration, preserving problem clusters and execution dependence. Calculate detectability separately for accuracy, utility, and the strongest measured baseline-frontier contrast. Do not turn the historical variance scenario into a new discovery claim or revive G-0007. [INFER]

2. **Blocking: the truncation question needs a correct endpoint and narrower ownership.**

   Proposed **C-0123 (accuracy-neutral savings below one attempt)** derives a utility condition, which permits accuracy loss. For a frozen return rule, let \(Y_\tau,Y\) denote correctness under cutoff and full generation, and \(K_\tau,K\) their fully charged costs in thousands of tokens. The general identity is
   \[
   \Delta U=100E(Y_\tau-Y)+0.5E(K-K_\tau).
   \]
   Only under additional assumptions—unchanged prefixes, correct answers counted solely at terminal submission, and savings equal to removed generated tokens—does the draft’s expression follow. [INFER]

   Under those assumptions, the finite-cutoff break-even condition is
   \[
   \frac{P(Y=1,T>\tau)}{E[(T-\tau)_+]}<0.005,
   \]
   with \(T,\tau\) measured in thousands of tokens and a positive denominator. This is a tail-benefit-per-saved-token ratio, not an unspecified pointwise submission density. Accuracy preservation additionally requires controlling the accuracy loss. [INFER]

   **Counter-proposal:** frame the question as whether a frozen cutoff preserves accuracy within a prespecified margin while reducing fully charged cost. Fix the parser, fallback, cutoff-selection procedure, and held-out evaluation before testing. Missing submission timestamps make retrospective evaluation infeasible; they do not make the scientific problem disappear. [INFER]

   Assign this comparison to T05: **C-0100 (inference-time frontier)** already includes stopping, and the Part B plan explicitly includes capped frozen-model baselines. A mixture of ONE and more-expensive restart arms cannot furnish a comparator below ONE’s expected cost. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [INFER]

   The closest work also requires precise characterization. [*Dynamic Early Exit in Reasoning Models*, arXiv:2504.15895](https://arxiv.org/html/2504.15895v3), induces trial answers and uses their token probabilities; it is not simple prefix truncation. Specify that implementation and charge induced and discarded branches before classifying it under the project’s no-check definition. Its published savings do not establish a new scientific gap merely because our model and datasets differ. [FACT:arXiv:2504.15895] [INFER]

3. **Blocking: retain the training-control concern, but correct its evidence and interpretation.**

   [*Spurious Rewards: Rethinking Training Signals in RLVR*, arXiv:2506.10947](https://arxiv.org/abs/2506.10947), supports examining gains under uninformative rewards. However, the current version of [*Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward*, arXiv:2512.16912](https://arxiv.org/abs/2512.16912), says clipping bias reduces entropy and develops an explanation for benefits **beyond contaminated settings**. The draft’s contamination-only interpretation and literature-matrix entry misrepresent that version. [FACT:arXiv:2506.10947] [FACT:arXiv:2512.16912]

   **E-0102 (fresh Qwen3-4B capability and reward screen)** already includes shortness scores shuffled within problem and termination strata. This is a frozen-rollout diagnostic, not a trained random-reward arm. The draft must distinguish these two controls. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md]

   **Counter-proposal:** route proposed **C-0124 (random-reward training control)** to **T06 (efficiency training)** as a mechanism-attribution requirement for actual updates. For the incremental effect of shortness beyond termination, compare the intended reward with a control that preserves termination rewards and permutes shortness scores within problem and completion strata. Match checkpoint, optimizer, rollout budget, and update schedule; use independent training repetitions and paired held-out evaluation. Re-evaluating the untrained checkpoint estimates evaluation noise, not training variability. [INFER]

   Replace the unspecified \(\operatorname{Cov}(\text{reward},\text{advantage})\) claim with the existing parameter-update formulation:
   \[
   \Delta A\approx\eta\,\nabla_\theta A^\top P g_R,
   \]
   where \(A\) is accuracy, \(g_R\) the reward-driven gradient, and \(P\) the optimizer’s local preconditioning. Reward–correctness independence alone does not establish zero movement under clipping and shared parameters. A successful shuffled control would weaken reward-specific attribution; it would not erase a measured accuracy–cost improvement. [OBS:knowledge/claims.jsonl] [INFER]

4. **Blocking to registration: the small-model “ceiling” is neither universal nor new.**

   [*gpt-oss-120b & gpt-oss-20b Model Card*, arXiv:2508.10925](https://arxiv.org/html/2508.10925v1), verifies the draft’s active-parameter counts. Their ratio describes that model pair’s per-token cost proxy. It does not bound all smaller models, total savings when token counts change, or selective cascades. The current plan already includes Qwen3-1.7B and identifies Qwen3-4B as the training target. [FACT:arXiv:2508.10925] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

   **Counter-proposal:** drop proposed **C-0125 (small-model savings bounded near 1.4×)** as a new claim. Keep model-specific cost accounting in the existing screen. For a small-to-large cascade, evaluate
   \[
   E[C]=E[P_sT_s+\mathbf1_{\mathrm{escalate}}P_\ell T_\ell],
   \]
   including all input, output, retry, and escalation work, alongside accuracy. Neither population-wide small-model accuracy parity nor the draft’s stronger cost-reduction threshold follows from this identity. Report active-parameter tokens as the agreed proxy alongside measured runtime, rather than an exact universal hardware-cost law. [INFER]

5. **Major: compare the independent scan explicitly and revise the ranking.**

   The independent scan’s **construction-size question**, also provisionally numbered C-0122, asks whether larger required output objects reverse correctness–shortness alignment among normally completed attempts. It is absent from the draft and must be reconciled before allocating identifiers. [OBS:your_own_scan.md] [OBS:draft.md]

   [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197](https://arxiv.org/html/2502.10197v3), already studies deterioration at extreme sizes. [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*, arXiv:2504.21370](https://arxiv.org/html/2504.21370v4), already reports collapse under indiscriminate shortest-response targets. The potentially distinct question is the interaction between required output size and within-problem reward alignment—not either broad phenomenon. [FACT:arXiv:2502.10197] [FACT:arXiv:2504.21370]

   **Counter-proposal:** retain this as the sole conditional candidate for a new discovery thread. First have Claude review task specifications for a justified output-size contrast; a reference answer’s length is not a lower bound on valid answers. Proceed to fresh generation only if that contrast is distinct from E-0102’s completion-controlled diagnostic. Otherwise fold it into T06. The independent scan’s 2–4 GPU-hour estimate remains provisional pending throughput and precision calibration. [OBS:your_own_scan.md] [INFER]

   For practical follow-up, prioritize the training-control clarification, then the conditional construction-size screen, then the capped-baseline comparison within T05. Treat precision and model-cost accounting as requirements attached to those comparisons, not new research threads. No new proof gap is established, and no graveyard revival or claim-status promotion is justified. [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: Proposed C-0122 treats a historical policy-specific detectable effect as a universal Euler ceiling and incorrectly excludes precision gains from independent repetitions."
    counter_proposal: "Withdraw the ceiling claim and its unconditional PI summary. Require endpoint-specific paired precision calculations within T05 using fresh calibration, problem clustering, and explicit execution dependence."
  - issue: "Blocking: Proposed C-0123 confuses positive utility with accuracy preservation, leaves return semantics unspecified, and duplicates existing stopping and capped-baseline work."
    counter_proposal: "Move the cutoff comparison into T05. Freeze the return rule and held-out cutoff evaluation, use fully charged costs, and separately test the prespecified accuracy margin and token reduction. Treat absent timestamps as evaluation infeasibility."
  - issue: "Blocking: The reward-control discussion mischaracterizes arXiv:2512.16912 and overlooks the shuffled-score control already registered in E-0102."
    counter_proposal: "Correct the citation and literature matrix. Distinguish frozen-rollout permutation diagnostics from actual training controls, and attach a matched termination-preserving shuffled-shortness training comparison to T06 with independent training repetitions."
  - issue: "Blocking to registration: Proposed C-0125 generalizes one model pair's parameter ratio into a universal savings ceiling and duplicates the current small-model plan."
    counter_proposal: "Remove C-0125 from the discovery shortlist. Evaluate model-specific and cascade costs in the existing screen, including all stages, and update the discussion to the current Qwen3-4B training target."
  - issue: "Major: The draft omits the independent scan's construction-size question and ranks existing design requirements as unowned research problems."
    counter_proposal: "Compare both scans explicitly. Retain construction-size-dependent shortness alignment only as a conditional new question after specification review; otherwise fold it into T06. Resolve the provisional C-0122 identifier collision before registration and keep precision, capped baselines, and cost accounting with their existing owners."
endorse: []
```