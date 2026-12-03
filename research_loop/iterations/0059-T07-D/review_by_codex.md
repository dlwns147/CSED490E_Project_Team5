The proposed FORK16 experiment is worth retaining as a comparison of generation policies, but I would not admit the current registration to the queue. Its utility identity uses inconsistent weights, its intervention does not identify the claimed mechanism, and its grading and execution gates remain incomplete. These are design findings; I performed no measurements, labelled no proofs, and changed no files. [INFER]

### C-0107 — Long thinking wastes tokens on proof attempts

**1. Blocking: the intervention identifies a policy effect, not when useful reasoning occurred.**

FORK16 compares natural continuation to 48,000 tokens with forced final-channel generation from the same 16,000-token prefix, allowing 6,000 further tokens. This simultaneously changes reasoning duration, channel transition and available write-up budget. A positive continuation-minus-forcing validity difference could therefore reflect either useful later reasoning or poor forced write-up fidelity. A near-zero difference could also reflect both policies failing. [OBS:draft.md] [INFER]

The draft’s own model exposes this ambiguity:
\[
D_{\mathrm{cont}}=c\,p_L-\kappa.
\]
Here \(c\,p_L\) is continued-proof validity and \(\kappa\) is forced-proof validity. Neither quantity separately identifies the latent “settle” time or write-up fidelity \(\phi\); recovering planted values of \(D_{\mathrm{cont}}\) in simulation validates an estimator, not that identification assumption. [INFER]

**Counter-proposal:** retain the paired intervention, but register it as the effect of **forced termination plus a bounded write-up**. Preserve C-0107’s existing hazard-and-yield predictions. Do not reinterpret C-0121 (the registered association between thinking length and validity at matched proof length) as a causal claim, or introduce C-0122 (useful reasoning occurs after 16,000 tokens) as an identified mechanism. If mechanism identification remains an objective, first simulate observationally indistinguishable cases with different write-up fidelities and unsettled-prefix success rates. [OBS:knowledge/claims.jsonl] [INFER]

Forced termination is already part of [*s1: Simple test-time scaling*, arXiv:2501.19393](https://arxiv.org/abs/2501.19393). Frame this pilot as testing that intervention on full-proof outcomes, with novelty still unestablished. [FACT:arXiv:2501.19393]

**2. Blocking: the advertised exact utility identity is not exact for the registered estimator.**

The draft averages \(D_{\mathrm{cont}}\) equally across problems with an alive trajectory, but multiplies that average by the overall fraction of alive attempts. Those weights differ when problems have different alive fractions. The separate writing-at-16k contribution is also not known to be small. [OBS:draft.md] [INFER]

For problem \(i\), define:

- \(a_i\): fraction of attempts still thinking at the fork;
- \(d_i\): mean continued-minus-forced validity among those attempts;
- \(s_i\): mean continuation-minus-forcing cost among those attempts, in thousands of charged tokens;
- \(w_i\): unconditional utility contribution from changing already-writing attempts.

For equally weighted problems and the same attempt averaging in both policies, the accounting identity is
\[
\Delta U=\frac1n\sum_i\left[a_i(0.5s_i-100d_i)+w_i\right],
\]
with the alive contribution zero where no attempt is alive. Replacing the mean of these products with products of differently weighted means requires additional assumptions. [INFER]

**Counter-proposal:** calculate paired policy accuracy, cost and utility directly for every problem. For the simplest intervention, leave already-writing attempts unchanged through the natural 48k cap, eliminating \(w_i\); otherwise retain and price their 22k truncation explicitly. Average single-attempt policies over the same registered attempts, while retaining problem-level clustering. Report the conditional fork contrast separately. [INFER]

A continuation advantage of 15 percentage points does **not** automatically kill forcing: viability still depends on saved cost and the accuracy–cost frontier. Replace that decision row with the measured policy comparison against every registered baseline. [INFER]

### C-0104 — Generation cap censors valid proof completions

Generating once to 48k and inspecting the exact 16k prefix is a useful coupling for a policy defined as stopping that generation at 16k. The late-minus-early validity contrast remains an association among observed completion groups; it cannot establish independence of completion time and validity beyond the observed horizon. [INFER]

**3. Major: cap definitions and exceptional outcomes are not frozen.**

The automatic switch from 16k to 8k changes the registered claim’s comparison. “Every 16k becomes 8k” also leaves related policy budgets ambiguous. Separately, failure of a same-seed replay does not establish the draft’s fallback assertion of “statistical equivalence.” [OBS:draft.md] [INFER]

**Counter-proposal:** keep the fork and censoring comparison at 16k for this ticket. If eligible prefixes are too scarce, report insufficient information for that contrast; treat an 8k experiment as a separately specified design. Define the short-cap policy explicitly by logged-prefix stopping. If a separate serving configuration is claimed to implement the same policy, validate that configuration without treating failed deterministic replay as evidence of distributional equivalence. [INFER]

For the late-minus-early contrast, preregister handling of problems without both completion groups, report the resulting restricted population, and compute precision using its actual support. Mark the gain ratio undefined when its predicted-gain denominator is zero. An interval within the registered equivalence band makes pure censoring **consistent with these observations**, rather than establishing the entire mechanism. [INFER]

### C-0109 — Two-attempt reselection limited by few mixed problems

The estimator
\[
\widehat Q'=\frac1n\sum_i\frac{S_i(8-S_i)}{56}
\]
is appropriate for recorded mixedness from eight independent baseline attempts per problem. Specify that \(S_i\) uses only natural 48k outcomes; forced branches are a different generation distribution. [INFER]

**4. Blocking for interpretation: low recorded mixedness does not establish a true-validity ceiling.**

A grader that consistently rejects valid proofs can produce low recorded mixedness despite substantial true mixedness. Homogeneous, independent error assumptions do not cover problem-specific or correlated errors, and estimates from other generators do not automatically transfer to these proofs. The ledger already limits C-0109’s ceiling to true validity under the unchanged two-attempt distribution. [OBS:knowledge/claims.jsonl] [INFER]

**Counter-proposal:** report recorded mixedness with its problem-clustered interval and explicitly conditional sensitivity scenarios. Require an upper confidence bound below the threshold before describing recorded mixedness as convincingly low. Leave the true-validity ceiling unresolved unless grading-error bounds justify it; neither the low nor high recorded-mixedness branch should change C-0109’s status in this pilot. [INFER]

The recalled June 2024 cutoff is verified in [*gpt-oss-120b & gpt-oss-20b Model Card*, arXiv:2508.10925](https://arxiv.org/html/2508.10925v1). Use dates as descriptive strata; publication date alone cannot establish whether a problem was memorized. [FACT:arXiv:2508.10925] [INFER]

### Shared admission fixes

**5. Blocking: the grading rubrics demonstrably differ.**

The inspected grader code’s `JUDGE` prompt requires complete, rigorous correctness, whereas `OPCJ` permits some slips and omissions. The human-label instructions in [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*, arXiv:2506.21621](https://arxiv.org/html/2506.21621v3) likewise permit limited defects under their competition-score criterion. Thus strict-grader disagreement with those labels is not automatically a false-accept or false-reject error under the strict target. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] [FACT:arXiv:2506.21621] [INFER]

**Counter-proposal:** freeze strict proof validity as the primary target and use the same rubric for both judges. Treat existing human labels as a rubric-compatibility diagnostic unless strict reference labels are available. Report fresh model judgments as grader-recorded strict validity. Sample complete paired outputs with known inclusion probabilities from both concordant and discordant strata, propagate adjudication uncertainty, and retain Claude’s adjudication as model evidence rather than independent ground truth. A second judge changing the conclusion establishes grading sensitivity, not proof that C-0110 (grading or accounting artifacts explain the gain) is true. [INFER]

**6. Blocking: precision rules do not support the decision table.**

The minimum detectable effect (MDE) calculation does not distinguish a problem-level standard deviation from the bootstrap standard error of the estimated mean. Dividing a bootstrap standard error by \(\sqrt n\) again would understate uncertainty. The projection also needs the number of eligible problem clusters, not automatically all 100 problems. Point estimates inside ±8 percentage points do not establish equivalence, and comparing interval width with “±MDE” is not a valid classification rule. [OBS:draft.md] [INFER]

**Counter-proposal:** define
\[
\mathrm{MDE}\approx2.80\,\widehat{\mathrm{SE}}_{\mathrm{cluster}}.
\]
Use \(2.80s_D/\sqrt n\) only when \(s_D\) explicitly denotes the corresponding problem-level standard deviation. Project precision for the actual policy contrast and eligible conditional contrast separately. Require the full interval inside the equivalence band for an equivalence conclusion; otherwise report imprecision or the supported directional effect. Do not let a degenerate dry-run bootstrap establish perfect precision. Remove all supported/refuted status transitions from the pilot table. [INFER]

**7. Blocking: execution and baseline replay remain underspecified.**

The pseudocode places the dry run and main manifest in one generation loop before the admission gates. No completed dry-run evidence accompanies the proposed admission. The budget lacks bounded grader, secondary-judge, replay and retry allocations, while first-finished selection has no precise replay clock or all-failed behavior. [OBS:draft.md]

The published [*Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/html/2505.17813v2) stops competing thinking processes when the selected thinking processes finish. Selecting the first **complete proof** is a distinct adaptation when proof-writing lengths vary. [FACT:arXiv:2505.17813] [INFER]

**Counter-proposal:** have Claude provide one runnable entry point with this explicit sequence:

1. Freeze the grading configuration and disjoint dry-run/main manifests.
2. Execute only the bounded dry run, including forced-channel and accounting checks.
3. Compute precision and aggregate GPU-hour projections, including every measurement stage.
4. Exit before main generation if either admission condition fails.
5. Otherwise execute the frozen main design.

Define first-finished replay using either a token-synchronous scheduler or measured concurrent execution, with cancellation costs, ties and failure fallbacks specified. Include the faithful thinking-completion comparator, or clearly label the whole-proof adaptation. Add the single-attempt cap matching the forced policy’s maximum total budget as a cheap replay baseline, and compare against baseline mixtures at matched expected cost. [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: FORK16 changes reasoning duration, channel transition and write-up budget together, so its validity contrast does not identify when useful reasoning occurred or justify rewriting C-0107 and C-0121. [OBS:draft.md] [INFER]"
    counter_proposal: "Retain FORK16 as a paired policy-effect pilot, preserve the registered hazard-and-yield and associational claims, and remove causal mechanism conclusions unless simulations distinguish variable write-up fidelity and unsettled-prefix success."
  - issue: "Blocking: The claimed exact utility identity combines an attempt-weighted alive fraction with an equally weighted conditional problem effect and omits an unbounded writing-at-cap contribution. [OBS:draft.md] [INFER]"
    counter_proposal: "Compute paired policy accuracy, charged cost and utility directly per problem using consistent attempt averaging. Leave already-writing trajectories unchanged or include their full contribution. Decide method viability from measured accuracy-cost comparisons rather than a fixed validity-loss threshold."
  - issue: "Major: The fallback fork changes the registered cap comparison, replay failure is incorrectly treated as statistical equivalence, and secondary estimators lack explicit exceptional-case handling. [OBS:draft.md] [INFER]"
    counter_proposal: "Keep the fork at 16k, define short-cap outcomes through logged-prefix stopping, specify eligibility and undefined ratios, and report insufficient support as imprecise rather than silently changing the target."
  - issue: "Blocking for interpretation: Low grader-recorded mixedness does not establish low true mixedness under correlated, heterogeneous or transferred grading errors. [OBS:knowledge/claims.jsonl] [INFER]"
    counter_proposal: "Compute mixedness only from the eight natural baseline attempts, report clustered intervals and conditional error-sensitivity scenarios, require an upper-bound criterion for low recorded mixedness, and leave the true-validity ceiling and claim status unresolved."
  - issue: "Blocking: The strict primary grader, the secondary grader configuration and the Open Proof Corpus human labels do not share one correctness rubric. [OBS:~/SJ/POSTECH/nlp/host/proof/opc_sel.py] [FACT:arXiv:2506.21621]"
    counter_proposal: "Freeze strict validity and use the same rubric for both judges. Treat unmatched human labels as compatibility evidence, sample complete pairs from concordant and discordant strata, propagate adjudication uncertainty, and describe conclusions as grader-recorded validity unless independent strict reference labels justify more."
  - issue: "Blocking: The MDE definition, eligible-cluster projection and equivalence rules are ambiguous or invalid, and the pilot decision table proposes claim-status transitions. [OBS:draft.md] [INFER]"
    counter_proposal: "Define MDE as 2.80 times the clustered standard error, project the actual policy and conditional estimators separately, guard against degenerate dry-run variance, require interval containment for equivalence, and remove pilot claim promotions and refutations."
  - issue: "Blocking: The execution sequence can generate the main sample before admission, the complete resource bill is not bounded, and baseline replay does not specify an executable stopping policy. [OBS:draft.md] [INFER]"
    counter_proposal: "Provide a runnable entry point and completed dry-run evidence before main admission. Place all gates before the main loop, enforce one aggregate resource cap, and freeze baseline stopping clocks, cancellation costs, ties, failures and matched-cost comparisons."
endorse: []
```