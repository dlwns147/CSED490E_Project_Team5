**Prefer A for the next S1 revision.** Its conclusions respect the limits of the proposed diagnostics. B contributes useful implementation details, but its central derangement argument does not identify the claimed information decomposition. Neither candidate is ready for execution without further specification. [INFER]

**Candidate A**

**Fatal flaws:** None identified in its explicitly restricted conclusions. Its static-pool contrast measures operational selection value, and it expressly avoids claiming a unique within-problem mechanism. Its proof replay also distinguishes invalid artifacts from valid artifacts beyond the tested resource limits. [OBS:candidates/A.md] [INFER]

**Evidence problems**

- The statement that the C-0034/C-0035 rules “overlap” is inaccurate as written. C-0034’s support condition requires an upper confidence limit below the useful-effect threshold; C-0035 requires a point estimate at or above that threshold. For the stated percentile intervals, these are not overlapping decision regions. The actual issue is that a positive effect with a sufficiently large point estimate does not establish that the true effect exceeds the useful-effect threshold. Correct the diagnosis while retaining complete interval reporting. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [INFER]
- The CPU allowances are explicitly speculative. They should remain planning ceilings until the inventory establishes the cost of refitting, simultaneous inference, and synthetic calibration. A does not present them as measurements. [OBS:candidates/A.md] [INFER]

**Fixable weaknesses**

- **Specify the static control.** Freeze its features, fitting procedure, selector, tuning budget, and tie-breaking. Otherwise \(W\) could reflect differences in model flexibility or optimization rather than the incremental value of candidate signals. A correctly limits the interpretation, but the implementation still needs these controls. [OBS:candidates/A.md] [INFER]
- **Complete the inference and power specification.** Simultaneous comparator intervals are a sound direction, but the simultaneous procedure and its multiplicity scope remain unspecified. Define whether coverage applies within a cell or across families, classes, and endpoints. Contrast-specific power calculations must precede confirmatory execution; “diagnostic-only” must not become permission to interpret underpowered effects. [OBS:candidates/A.md] [OBS:PROMPT.md] [INFER]
- **Preserve registration history.** “Repair E-0027” should explicitly mean an auditable amendment or superseding registration that preserves the existing lock and records whether any outcomes were inspected. The previous decision requests repair and re-locking; it does not authorize silently replacing the locked document. [OBS:prev/decision.yaml] [OBS:experiment/prereg.lock] [INFER]
- **Finish the finite-set specifications.** The proof proposal needs exact artifact eligibility, ladder endpoints, and a failure-classification protocol. The OR proposal needs a verified cost cap and a precise coupling assumption. Neither limitation invalidates its present, conditional conclusions. [OBS:candidates/A.md] [INFER]

**Unique value**

Retain the simultaneous comparison against the strongest supported comparator; the matched-cost static selection contrast; sensitivity bounds for unresolved grading errors; the explicit “valid but beyond the ladder” outcome; and the distinction between reader-output divergence and actual policy-action divergence. Together these prevent several unsupported mechanism and population claims. [OBS:candidates/A.md] [INFER]

**Candidate B**

**Fatal flaws**

1. **Derangement does not remove all selection-relevant information.** Independence of each swapped signal from its own candidate’s correctness does not imply independence of the whole signal vector from the correctness vector. For two attempts with a perfect signal \(s_j=Y_j\), swapping yields \((\tilde s_1,\tilde s_2)=(Y_2,Y_1)\). Selecting the candidate with the larger swapped signal selects the wrong candidate whenever exactly one is correct; an appropriately informed selector could invert the swap. Thus the claimed universal identity that deranged selection equals random selection is false, even under independent attempts conditional on difficulty. Its proposed real-data sanity check can reject a correct implementation. [OBS:candidates/B.md] [INFER]

   Prefix policies have an additional problem: assigning a later attempt’s signal to the first attempt exposes information from an unpurchased future attempt. Agreement features also depend on multiple attempts and do not satisfy the asserted independent-draw construction. Consequently, \(G_{\mathrm{within}}\) and \(G_{\mathrm{between}}\) are algebraic contrasts, but not the identified mechanisms B claims. [OBS:candidates/B.md] [INFER]

2. **The preliminary headroom calculation cannot falsify C-0033.** The oracle cost requires the conditional quantity
   \[
   E[t_2\,\mathbf1\{Y_1=0,Y_2=1\}],
   \]
   not the unconditional mean token cost multiplied by the recovery probability. B also combines pass-rate summaries and comparator gains from different stored sample sets and settings. Its Bernoulli-based spread approximation is not an upper bound for the fully costed, paired oracle-minus-comparator contrast. The resulting lower-confidence-limit claim does not establish the registered falsifier. [OBS:candidates/B.md] [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]

3. **Zero proof recoveries do not bound the valid-artifact fraction as claimed.** Valid artifacts can require resources beyond the finite ladder. Moreover, \(3/m\) presumes an appropriate independent sampling model; repeated attempts on the same statements do not supply independent population units. A positive control establishes that one known proof can recover, not that every valid target artifact would recover. Zero recoveries can describe the frozen ladder outcome, but cannot establish structural invalidity or the proposed population bound. [OBS:candidates/B.md] [INFER]

**Evidence problems**

- B explicitly says its literature references were not fetched that session, contrary to PROMPT’s citation rule. I verified that both named references exist: [*Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation*](https://arxiv.org/abs/2611.06372), arXiv:2611.06372, and [*Strategic Scaling of Test-Time Compute: A Bandit Learning Approach*](https://arxiv.org/abs/2506.12721), arXiv:2506.12721. Fabrication is not suspected. However, the former’s abstract concerns allocation gains under particular information conditions; it does not establish B’s conditional-independence null for attempt signals. [OBS:candidates/B.md] [FACT:arXiv:2611.06372] [FACT:arXiv:2506.12721] [INFER]
- The record supports many quoted observations, but reveals consequential mismatches. The headroom table uses MathConstruct samples distinct from the later OWN-EF comparator population. Also, the second Euler static-headroom calculation uses **CONF-MEAN**, whereas B names **CONF-TAIL** as its fixed comparator. These are supported numbers combined into unsupported estimands, not fabricated observations. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [OBS:candidates/B.md] [INFER]
- “The lock cannot be edited” does not establish that closure and a new experiment ID are mandatory. The supplied previous decision explicitly calls for repair and re-locking. Preserve the historical lock, but do not invent a blocking rule from its existence. [OBS:prev/decision.yaml] [OBS:candidates/B.md] [INFER]

**Fixable weaknesses**

- The OR static comparator is PL-3 in an \(S_2\) column, violating the same-class comparison. Naming one comparator also narrows the estimand; it does not establish superiority over the strongest supported comparator. [OBS:candidates/B.md] [INFER]
- The synthetic “prior-only” world makes token length depend on correctness while token length belongs to the signal vector. It therefore does not instantiate the proposed prior-only null. [OBS:candidates/B.md] [INFER]
- Reader divergence need not cause a utility difference, and a CI covering zero does not establish score-only correction. The power calculation treats repeated continuations as independent through \(|D|r\), despite shared problems and prefixes. Use problem-clustered uncertainty and distinguish trajectory changes from their net utility effect. [OBS:candidates/B.md] [INFER]
- A disagreement-only grading audit and a permissive defect threshold do not protect a small utility effect against remaining label errors. Likewise, matching seed-level accuracy and token distributions cannot establish conditional independence or exchangeability. [OBS:candidates/B.md] [INFER]

**Unique value**

Retain error unmasking after resource increases; concrete positive and negative Lean controls; exact accounting replay against stored rows; and the proposal to verify that the reader is the sole protocol difference before considering a paired continuation experiment. These details strengthen A’s more defensible framework once their assumptions are checked. [OBS:candidates/B.md] [INFER]

**Head-to-head judgment**

A is more useful because it repairs the active experiment while keeping operational contrasts separate from causal mechanisms. B’s leading proposal relies on an invalid derangement control, and its headroom and non-recovery conclusions exceed their evidence. Synthesize around A, retain B’s concrete replay controls and error-unmasking observations, and remain in S1 until registration and power specifications are complete. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "Derangement does not identify within- versus between-problem utility; its universal random-selection null is false."
    - "Unmatched aggregate headroom and unsupported variance bounds cannot falsify C-0033."
    - "Finite-ladder non-recovery cannot establish invalidity or a 3/m bound on valid artifacts."
fabrication_suspected:
  A: []
  B: []
```