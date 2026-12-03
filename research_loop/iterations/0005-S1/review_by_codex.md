**Candidate A**

**Fatal flaws**

- **The proposal is not executable as a locked preregistration.** It leaves the provenance extractor, calibration partition, disagreement-audit sample, simultaneous-interval construction, and complete token-accounting rule unspecified. These choices determine the features, evaluation population, power, and utility endpoint. A acknowledges these dependencies, but the current task explicitly treats an unexecutable preregistration as fatal; they must be resolved before locking. [OBS:candidates/A.md] [OBS:process/directives.md] [INFER]

**Evidence problems**

- A says `STATE.yaml` “instead records S3.” Its top-level `stage` is S1; S3 appears in a historical transition. The claimed conflict misreads the current-state field. [OBS:candidates/A.md] [OBS:STATE.yaml]
- The cited source code supports the availability of output-token totals, finish reasons, execution outputs, and submissions, and does not return token logprobs. However, A’s feature name `out_tokens_total` needs an explicit mapping: `solve()` returns `out_tokens`. Source-code availability also does not establish completeness of every historical input file. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]
- The stated E-0035 populations and the existence of a frozen E-0036 proof ladder are supported by the inspected records. No fabricated citation is apparent. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0035/results.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0036/prereg.md]

**Fixable weaknesses**

- **The Bayes-optimality statement needs stronger conditioning.** A calibrated singleton score \(P(Y_j=1\mid X_j)\) need not rank answers optimally after both traces are observed. That requires \(P(Y_j=1\mid X_1,X_2)\), or a sufficient-information assumption equating the two rankings. Keep the logistic model as a fixed diagnostic probe without claiming general optimality. [OBS:candidates/A.md] [INFER]
- **“Useful stopping without useful selection” overinterprets the thresholds.** \(W<2\) does not mean selection information is absent. A gate can concentrate selection gains in a subset while avoiding losses elsewhere. Positive \(G\) against ONE, with nonnegative acquisition costs, necessarily involves positive correctness gains on acquired pairs. The defensible interpretation is “useful gated conversion despite static selection value below the useful-effect threshold.” [OBS:candidates/A.md] [INFER]
- The probe omits agreement and an agreement-only comparator, although C-0029 asks about value *beyond agreement*. Its results can inform a narrower question but cannot resolve that part of C-0029. Likewise, comparison against ONE cannot establish superiority over the strongest measured baseline; A correctly acknowledges this limitation. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [INFER]
- The nested refitting bootstrap needs a CPU feasibility check. Declining to invent its runtime is appropriate, but the proposed workload still needs a concrete execution budget before lock. [OBS:candidates/A.md] [INFER]

**Unique value**

A cleanly separates matched-cost answer selection, \(W\), from fully priced acquisition, \(G\); prevents future-trace leakage into acquisition; and distinguishes infeasibility, imprecision, and scoped exclusion. Its explicit refusal to infer policy power from oracle uncertainty, and its preservation of C-0042’s recorded-label scope, should survive synthesis. [OBS:candidates/A.md] [INFER]

**Candidate B**

**Fatal flaws**

- **The power justification is invalid.** A policy’s utility gain is bounded *above* by hindsight headroom, but its absolute gain is not bounded by that headroom. On a pair where both answers are wrong, oracle headroom over ONE is zero, while purchasing the second attempt incurs a loss. Consequently, the variance of \(H_2(i)\) is not a conservative substitute for the variance of the fitted-policy contrast. B’s MDE gate cannot authorize the proposed claim decisions. [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/poc/headroom.py] [INFER]
- **The real-data null cannot validate exchangeability as claimed.** Across all ordered seed pairs, swapping the pair preserves the other-seed difficulty gate and exchanges rescue with harm. Gate asymmetry therefore cancels algebraically, even for a nonexchangeable seed panel. Passing this check cannot support C-0043’s empirical premises; failure would first indicate implementation or weighting problems, not establish rejection of C-0038. [OBS:candidates/B.md] [INFER]
- **P2 does not identify corrected headroom from its proposed defect fractions.** Lost rescues have different token-weighted contributions, and hidden rescues require corresponding weights. Correcting \(H_3\) additionally requires attempt-level labels and the fixed ASC-2 decisions across the relevant tuples. Neither unweighted \(\phi,\phi'\) nor \(1-2/H_2\) supplies that estimator. No sampling-weight, uncertainty, or undersized-stratum rule is specified, so the proposed corrected-headroom decisions are not executable. [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/poc/headroom.py] [INFER]
- **The proposed ledger promotions exceed the estimands.** Positive gate asymmetry does not establish utility beyond agreement, yet B would answer C-0029 positively from \(A_g>0\). Its output-token-only endpoint also cannot establish the required full-cost utility claim. Finally, supporting C-0035 “in-sample only” conflicts with that claim’s held-out prediction. These are substantive decision-rule errors, not merely reporting limitations. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]

**Evidence problems**

- The reported E-0035 headroom, comparator utilities, populations, and flagged-row counts are supported by its results file. The historical confidence and selector rates also have support in the inspected computation record. These are not fabrication concerns. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0035/results.md] [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]
- “Without a gate, selection cannot convert the headroom” is stronger than the evidence. The derived break-even thresholds constrain a specified static selector under specified assumptions; historical selectors on different panels do not rule out all static selectors. Similarly, calling Euler unexposed to grading defects is unsupported and cannot exempt it from the evaluation audit. [OBS:candidates/B.md] [INFER]
- Both cited papers exist: [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260), supports filtering traces during or after generation; [*Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation*, arXiv:2611.06372](https://arxiv.org/abs/2611.06372), concerns repeated-attempt allocation. The checked abstracts do not establish B’s negative novelty claim about what DeepConf does not analyze. [FACT:arXiv:2508.15260] [FACT:arXiv:2611.06372] [INFER]

**Fixable weaknesses**

- The difficulty-only lemma is valid under its strong independence assumptions, but \(A_g=0\) does not characterize absence of useful selection information. An uninformative or always-open gate can have zero asymmetry while the second trace enables useful selection. B’s hypothesis table must separate gate informativeness from selector informativeness. [OBS:candidates/B.md] [INFER]
- The exact prefix-headroom identity needs the positive part:
  \[
  H_2=E[(1-Y_1)Y_2(100-c_2)_+].
  \]
  B’s version requires a verified cost ceiling. Its known-answer check also needs an explicit gate convention and comparator: an oracle selector that is forced to acquire still pays on unsuccessful continuations. [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/poc/headroom.py] [INFER]
- P1 does not fully specify its training-fold gate-selection objective, tie handling, or multiplicity family. P3 leaves the abort rule undefined; its abort-value formula omits token savings from aborted correct trajectories. These prevent reproducible execution and interpretation. [OBS:candidates/B.md] [INFER]

**Unique value**

Preserve B’s rescue–harm–cost decomposition, separate reporting of \(r_{01}\) and \(r_{10}\), and warning that some apparent headroom reflects a weaker comparator. Its targeted grading audit is valuable after replacing defect-rate shortcuts with a defined weighted estimator. [OBS:candidates/B.md] [INFER]

**Head-to-head judgment**

A is the more useful basis for the next step because its central contrasts and uncertainty limits are better aligned with what the data can establish. Neither candidate is ready to lock. Complete A’s execution specification, incorporate B’s rescue–harm decomposition, and retain B’s audit motivation without its invalid power and claim-promotion rules. [INFER]

```verdict
preferred: A
fatal:
  A:
    - "Preregistration leaves essential feature, calibration, audit, and inference choices unresolved."
  B:
    - "Oracle-headroom variance does not conservatively bound policy-contrast variance."
    - "Ordered-pair null is algebraic and cannot validate exchangeability."
    - "Audit fractions do not identify corrected H2 or H3; estimator is unspecified."
    - "Ledger promotions exceed held-out, beyond-agreement, and full-cost estimands."
fabrication_suspected:
  A: []
  B: []
```