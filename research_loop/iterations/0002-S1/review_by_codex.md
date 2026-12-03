**Prefer B.** [INFER] Its restricted estimands and conditional run gates better support defensible decisions. A contributes valuable historical evidence, but several proposed conclusions do not follow from its diagnostics.

**Candidate A — fatal flaws**

- [INFER] **The claimed oracle ceiling is not an upper bound for the proposed policy class.** Always buying another attempt when the first is wrong can lose utility on unrecoverable problems; a utility oracle could skip those purchases. Its cost also requires the conditional second-attempt cost given first-attempt failure, rather than the unconditional mean used in the table. Consequently, this quantity cannot justify closing gate-plus-selector policies. Comparing its point estimate with an MDE further conflates low power with absence of useful headroom. [OBS:candidates/A.md, Proposal 1]

- [INFER] **The “exact” difficulty/instance decomposition lacks identifying assumptions.** A pooled selector success rate \(w\) need not equal its success rate separately when the first versus second attempt is correct, particularly after gating. Conditional-logit coefficients are not within-pair selection rates, and noisy leave-one-out estimates of problem difficulty do not establish conditional independence. Reproducing aggregate gains would not uniquely validate this mechanism. These defects invalidate the proposed attribution of observed gains to a small instance component. [OBS:candidates/A.md, Proposal 1]

- [INFER] **The supplied-lemma experiment cannot establish C-0027 or revive G-0010 as proposed.** Solving a theorem after receiving its hard lemma for free does not demonstrate that generating a true residual obligation is easier than proving its parent at matched total cost. It tests application conditional on privileged assistance. Successful application is also not a mathematical upper bound on decomposition success without an additional dominance argument. [OBS:candidates/A.md, Proposal 2; knowledge/claims.jsonl, C-0027; knowledge/graveyard.jsonl, G-0010]

- [INFER] **The proof run has not passed its stated power gate.** The supplied MDE uses an assumed Bernoulli variance for pooled statement accuracy, while the prediction requires performance at every size tier. It does not establish power for those tier-specific claims or for fully charged utility; dependence across matched template variants also needs justification. Thus “B is powered” cannot authorize the proposed run under PROMPT’s computed-gate requirement. [OBS:candidates/A.md, Proposal 2]

**Candidate A — evidence problems**

- [OBS:knowledge/claims.jsonl, C-0029] C-0029 asks whether trace information improves held-out decisions enough to pay its cost; it does not assert that logits were never measured. [INFER] The recovered confidence experiments are relevant historical evidence, but they do not falsify the ledger question.

- [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md, CONF-E2, GATE-J, JUDGE-MC2, selection map] The historical confidence and judge results cited by A are present in the record. [INFER] Their absence from the imported ledger merits reconciliation, not a fabrication allegation.

- [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0026/results.md] The record reports 107 problems with two rounds; it does not report that only 107 problems changed round count relative to the old policy. [INFER] That count cannot bound the trajectory effect without matched old/new trajectories. Subtracting rescore and rerun effects also requires controls for generation randomness and other protocol changes.

- [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md, OEIS-REF result] The record explicitly says the prompt correction changes the earlier OEIS headroom interpretation. [INFER] A’s pre-correction OEIS figures cannot support closing selection on the corrected population.

- [FACT:arXiv:2508.15260] [*Deep Think with Confidence*](https://arxiv.org/abs/2508.15260) exists. [FACT:arXiv:2504.03048] [*LLM Library Learning Fails: A LEGO-Prover Case Study*](https://arxiv.org/abs/2504.03048) exists, but its LEGO-Prover findings do not establish A’s numerical predictions for Goedel lemma use.
- [FACT:arXiv:2611.06372] [*Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation*](https://arxiv.org/abs/2611.06372) exists. [FACT:arXiv:2506.15707] The exact title is [*Every Rollout Counts: Optimal Resource Allocation for Efficient Test-Time Scaling*](https://arxiv.org/abs/2506.15707). [FACT:arXiv:2506.12721] A’s untitled reference is [*Strategic Scaling of Test-Time Compute: A Bandit Learning Approach*](https://arxiv.org/abs/2506.12721). [INFER] These are incomplete bibliographic entries, not fabricated papers.

**Candidate A — fixable weaknesses**

- [INFER] Separate continuation feasibility from censoring assumptions. Matching sampling settings does not establish exact continuation support, and successful-completion rates before the cap do not identify rates after it without a substantive assumption about completion length and success. Restoring a recorded suffix is a better plumbing check than generating beyond an already finished response. [OBS:candidates/A.md, Proposal 3]
- [INFER] The assertion that every 16k proof arm has negative utility does not follow from the cap alone: utility depends on actual charged tokens and the success denominator. Preserve accuracy and utility as separate endpoints. [OBS:candidates/A.md, Proposal 2]
- [INFER] Replace thresholds on within-pair rates and “half the gain” with derived predictions or explicitly exploratory criteria; the current mixture model does not derive them. [OBS:candidates/A.md, Proposal 1]

**Candidate A — unique value**

[INFER] Preserve its recovery of omitted confidence/judge experiments, explicit distinction between difficulty prediction and within-problem selection, tactic-swap intervention, and inspection of thinking markers and repetitive tails. These sharpen the diagnostic agenda once their inferential limits are corrected. [OBS:candidates/A.md]

**Candidate B — fatal flaws**

[INFER] None identified in its restricted conclusions. Its prospective continuation experiment remains conditional, rather than being presented as already powered. [OBS:candidates/B.md]

**Candidate B — evidence problems**

- [OBS:knowledge/claims.jsonl, C-0031] The corrected OR record explicitly excludes discarded failed-attempt work. [INFER] B correctly requires complete costs, but should state that the existing OR utility values cannot automatically satisfy that requirement.
- [OBS:candidates/B.md; ~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md, selection map] B omits the existing confidence and within-pair analyses. [INFER] This risks redundant analysis and leaves the nonduplicative estimand insufficiently specified. It makes no external citation claims requiring a fabrication finding.

**Candidate B — fixable weaknesses**

- [INFER] Proposal 1 still needs an operational useful-effect threshold, named baseline, row inventory, and uncertainty procedure. Its conditional-probability distinction is not yet a quantitative prediction of decision improvement: probabilities can change without changing the best action. [OBS:candidates/B.md, Proposal 1]
- [INFER] Proposal 2 should use separate resource coordinates for recursion depth, heartbeats, and wall time. A scalar \(h(N)\) is interpretable only while other limits are fixed and nonbinding. No recovery cannot distinguish missing structural reasoning from other invalid-proof causes; B appropriately acknowledges that limitation. [OBS:candidates/B.md, Proposal 2]
- [INFER] Proposal 3’s accuracy identity requires a protocol that preserves earlier accepted completions. Define the checker evaluation points and stopping rule; a longer generated response need not retain an earlier valid final answer. [OBS:candidates/B.md, Proposal 3]
- [INFER] Unknown prospective cost is honestly reported, but means the third proposal remains a preflight plan. Both candidates should explicitly account for uncovered computation families rather than implying complete coverage. [OBS:candidates/A.md; candidates/B.md]

**Candidate B — unique value**

[INFER] Preserve its pathwise utility bound over supported actions, explicit prohibition on future-information leakage, unchanged-artifact execution replay, full-population continuation accounting, and separation of infeasibility, falsification, and imprecision. These directly prevent unsupported claim updates. [OBS:candidates/B.md]

**Head-to-head**

[INFER] B is more useful for the next step because its zero-GPU diagnostics support narrower, valid conclusions and keep unpowered generation conditional.  
[INFER] Incorporate A’s verified historical evidence and targeted trace interventions into B, but reject A’s current ceiling, decomposition, power, and graveyard-revival conclusions.

```verdict
preferred: B
fatal:
  A:
    - "Purported oracle ceiling does not bound the proposed policy class."
    - "Difficulty/instance attribution is not identified by the stated model."
    - "Free-lemma application does not establish matched-cost residual ease or revive G-0010."
    - "Proof power calculation does not validate the claimed endpoints."
  B: []
fabrication_suspected:
  A: []
  B: []
```