The candidate offers a useful diagnosis of how grading errors can create apparent variation in proof validity, but its proposed experiments do not yet support several advertised conclusions. The main problems are a reversed contrast, an unidentified grader correction, and a prefix experiment whose predictions do not uniquely distinguish the competing mechanisms. These are design-level findings from reviewing the proposal and records; I performed no experiments or new measurements. [INFER]

**1. Fatal flaws**

**The coupled-cap contrast has the opposite sign from its prediction and decision rule.** C-0104 (valid proofs censored by the generation cap) is compared with C-0107 (long thinking wastes tokens) through R3, the proposed “coupled-cap shortfall.” The candidate defines R3 as observed accuracy gain minus the gain predicted from the early-completion validity rate, yet predicts R3 > 0 when late completions are worse. [OBS:candidate.md]

Let \(v_{E,i}\) and \(v_{L,i}\) denote validity among early and late completions on problem \(i\), and let \(\Delta F_i\) denote the additional completion probability between caps. At the population level, the proposed contrast is

\[
R3_i=\Delta F_i(v_{L,i}-v_{E,i}).
\]

Thus worse late completions imply **R3 < 0**, consistently with R4 < 0. The decision-table event “Shortfall > 0 and R4 < 0” reverses this relationship. Either reverse R3’s definition or reverse its predicted signs and downstream decisions. [INFER]

There is also a substantive problem beyond the sign: C-0107’s registered valid-output-yield inequality does not require lower validity among late completions. Restarting can improve valid outputs per token through the completion-time distribution even when completed-proof validity is constant. Consequently, R3 and R4 near zero cannot alone falsify C-0107; the candidate must distinguish its new late-validity hypothesis from the existing yield hypothesis. [INFER]

**The proposed correction does not identify true mixedness under the stated heterogeneous-error model.** C-0109 (limited opportunity for two-attempt reselection) concerns mixedness, \(E[p_i(1-p_i)]\), where \(p_i\) is true per-problem validity. The candidate’s homogeneous-error identity is correct under its assumptions. However, the subsequent correction using the false-accept intraclass correlation, \(\rho_f\), is derived only for problems with \(p_i=0\), then proposed as an input for the entire population. [OBS:candidate.md] [INFER]

With problem-specific false-accept and false-reject rates,

\[
p'_i=f_i+(1-f_i-g_i)p_i.
\]

Recovering true mixedness generally requires information about the joint variation of \(p_i,f_i,g_i\). An aggregate false-accept correlation does not identify those relationships, false-reject heterogeneity, or dependence between grader errors and problem difficulty. The proposed new claim C-0113 (mostly proof-specific grader errors) therefore overextends its special-case inflation formula. [INFER]

The measurement instrument also changes. The historical IND-1 grader—one whole-proof reading—used **no reference solution**. The screen introduces a reference and requires two accepting readings. The historical correlation cannot be treated as a fixed calibration parameter for that different grader on another generator’s proofs. The proposed calibration of the new configuration is useful, but uncertainty and transfer assumptions must remain explicit; Claude’s adjudication alone does not establish independent ground truth. [OBS:~/SJ/POSTECH/nlp/host/PROOF.md] [OBS:candidate.md] [INFER]

Repair this by retaining the homogeneous correction as a conditional sensitivity analysis and withholding true-mixedness claim decisions unless calibration identifies the required error structure or supplies bounds that resolve the decision. [INFER]

**Positive sibling covariance does not uniquely falsify local error accumulation.** Proposal 3 contrasts C-0105 (early route lock-in) with C-0106 (constant per-step local-error hazard). It predicts approximately zero sibling covariance for error-free prefixes under local errors and treats positive covariance as falsification of that mechanism. [OBS:candidate.md]

Even at a constant per-step error probability, error-free prefixes can leave different numbers of necessary steps. If \(L\) is remaining inferential exposure, a prefix can have continuation validity

\[
q(\text{prefix})=E[(1-\epsilon_i)^L\mid\text{prefix},i].
\]

Variation in remaining exposure produces variation in \(q\), and hence positive sibling covariance across prefixes, without an early latent success-or-failure state. Error-free annotation alone does not remove this alternative. [INFER]

The prediction that validity rises as \((1-\epsilon)^{M-s}\) also uses \(s\) as an inference-step index, whereas the forks occur at thinking-token positions. Those quantities are not interchangeable. The experiment needs an operational link between token position and remaining annotated exposure, and predictions conditional on that exposure, before covariance can distinguish the mechanisms. Otherwise it measures prefix predictiveness, which is useful but weaker. [INFER]

**2. Evidence problems**

- **Agreement is not a confusion matrix.** The historical PR-SEL5 comparison of proof graders reports 85.6% per-proof agreement for gpt-oss-120b on both S1 and S3. This supports the quoted agreement figure, but not the illustrative choices \(f=0.10\) and \(g=0.15\): overall agreement mixes both error rates with validity prevalence. Label the worked example as hypothetical rather than calibrated to that record. [OBS:~/SJ/POSTECH/nlp/host/PROOF.md] [INFER]

- **The citation identities check out.** I fetched and verified [“The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs,” arXiv:2506.21621](https://arxiv.org/abs/2506.21621), [“Reliable Fine-Grained Evaluation of Natural Language Math Proofs,” arXiv:2510.13888](https://arxiv.org/abs/2510.13888), and [“Lost at the Beginning of Reasoning,” arXiv:2506.22058](https://arxiv.org/abs/2506.22058). Their abstracts support the respective broad descriptions of human-evaluated proofs, fine-grained proof evaluation, and first-step filtering using a reward model. They do not establish the candidate’s project-specific power estimates or mechanism thresholds. [FACT:arXiv:2506.21621] [FACT:arXiv:2510.13888] [FACT:arXiv:2506.22058] [INFER]

- **The reconciliation concern is documented.** The previous decision records the iteration-44 synthesis as unapproved while recording nine claim additions. Treating those entries as working hypotheses is appropriate, but the proposed reconciliation note still needs an approved resolution rather than an assertion that the earlier defects are fixed. [OBS:prev/decision.yaml] [INFER]

**3. Fixable weaknesses**

- **The policy comparison remains incompletely specified.** “Restart until one completes or the total budget runs out” does not fix the total budget, the final partial-attempt allowance, or what is submitted when nothing completes. Define these before replaying policies, fix attempt order independently of labels, and derive submitted-proof accuracy and fully charged cost for that finite policy. Otherwise the claimed repair of C-0107 remains incomplete. [OBS:candidate.md] [INFER]

- **Power calculations do not yet justify decision gates.** Proposal 2’s stated minimum detectable effect of approximately six percentage points does not establish power to distinguish a ten-point false-accept gap from a five-point gap. The paired, problem-clustered estimand needs its own variance calculation. Proposal 1 also anticipates calibration uncertainty large enough to obstruct its primary mixedness decision. That warrants redesign or an explicitly descriptive calibration objective before the main run, rather than merely promising an “imprecise” label afterward. [OBS:candidate.md] [INFER]

- **Selection and reuse affect the prefix experiment.** Selecting problems with intermediate observed success counts and then counting the original completions as additional siblings conditions those outcomes on the selection event. Their exchangeability with fresh continuations cannot simply be assumed. Use fresh evaluation continuations or explicitly account for selection. Moreover, a population-level noise correction does not produce individually “corrected labels” for the proposed eligibility gate. [INFER]

- **The target population must remain explicit.** Choosing additional problems only when another model already produced a human-valid proof selects for observed solvability. The screen can describe that selected population, but it cannot establish an unrestricted capability floor on hard competition proofs. Reducing the screen to S1 for cost reasons also changes the population and requires revised precision calculations. [OBS:candidate.md] [INFER]

- **Annotation and censoring require operational definitions.** Including valid proofs in the at-risk population repairs the earlier failure-only hazard calculation. However, the design still needs reproducible inference-step units, annotation agreement, and a distinction between abandoned thinking errors and invalid dependencies retained in the submitted proof. It must also specify whether capped, unfinished attempts count as invalid deployment outputs or censored eventual-validity observations; these are different estimands. [INFER]

- **Resource accounting needs an executable dry run.** The generation throughput is explicitly speculative, and grading cost omits a firm allowance for long inputs, retries, annotation, and prefix-experiment grading. Exact-prefix continuation also needs validation of model state, tokenization, decoding configuration, and finish behavior; echoing the supplied prefix is insufficient. Keep feasibility unknown until those checks pass. [OBS:candidate.md] [INFER]

- **Outcome labels and ledger actions need restraint.** A low truncation rate does not by itself make a successfully executed experiment infeasible or establish that budget effects lack practical relevance. An insufficient contrast is usually imprecise. Likewise, pilot findings should inform follow-up decisions rather than immediately promote or falsify ledger claims under the project’s pilot-tier convention. [OBS:process/directives.md] [INFER]

**4. Unique value**

The homogeneous grader-noise identity is worth preserving: it demonstrates why observed within-problem disagreement need not imply genuine selection opportunity. Coupled continuation of the same trajectories is also a useful diagnostic once its contrast is corrected. Finally, including valid proofs in the hazard risk set, keeping grading offline, and explicitly acknowledging that Claude adjudication is not independent ground truth are substantive improvements that should survive synthesis. [INFER]

**5. Clarity**

Define the Open Proof Corpus split names S1–S4 and the stored IND-1 grader at first use. Correct R2’s description, which calls \(F_i(b_1)\) both a truncation fraction and a completion fraction. Distinguish thinking tokens, total generated tokens, submitted-proof length, and annotated inference steps throughout; the current transitions between these units obscure which predictions are actually being tested. [OBS:candidate.md] [INFER]

```verdict
fatal:
  - "The coupled-cap contrast has reversed signs, and equal early and late validity does not falsify the registered yield hypothesis."
  - "Historical false-accept correlation does not identify true mixedness for the new grader configuration under heterogeneous errors."
  - "Positive sibling covariance from error-free prefixes does not uniquely distinguish route lock-in from local error accumulation."
fabrication_suspected: []
unique_value:
  - "The homogeneous grader-noise identity exposes a confound in observed mixedness."
  - "Coupled continuation preserves a useful comparison between generation caps."
  - "Including valid proofs repairs the failure-only hazard risk set."
  - "Offline grading and explicit adjudication limitations preserve the no-check setting."
```