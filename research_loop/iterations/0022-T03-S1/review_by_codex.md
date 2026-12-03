I reviewed both candidates against the claim ledger, stored experiment reports, and confidence-recording code. **A is preferable:** it limits conclusions to an observable signature and explicitly stops when measurement or precision is inadequate. B contributes a useful length-artifact hypothesis, but its proposed diagnostic relies on missing data and several invalid decision rules. Neither proposal is ready for execution. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## Candidate A

### Fatal flaws

None in its explicitly conditional recommendation. A acknowledges that its diagnostic cannot establish a discrete latent mode and is not execution-ready; those limitations are consistent with the proposed evidence. [OBS:candidates/A.md]

### Evidence problems

- **The proposed answer-confidence endpoint is not yet recoverable from the documented output.** The confidence logger stores a capped list of final-message log-probabilities without corresponding token identities, while the attempt writer retains final text separately. Complete alignment to normalized answer tokens therefore needs evidence beyond the presence of `final_lp`; a nonempty list does not establish feasibility. A recognizes this issue but should make the required alignment evidence explicit. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]
- The cited tool-call result is supported by **E-0040 (the stored-attempt trace-discrimination experiment)**, and A correctly describes it as imprecise rather than positive evidence for a shortcut mechanism. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md]

### Fixable weaknesses

- **Two positive marginal effects do not establish a joint per-attempt mode.** More calls identifying correct attempts and lower confidence identifying correct attempts could occur on different pairs. A appropriately disclaims latent-mode identification, but “joint shortcut signature” should mean “both marginal signatures on the same eligible panel,” unless a separately justified joint endpoint is added. [INFER]
- Mean answer-token log-probability removes the mechanical dependence of a sum on token count; it does not remove differences in token identity, answer formatting, or answer difficulty. The prediction that an “answer-length or logging artifact” disappears is consequently too broad. [INFER]
- A replaces the ambiguous confidence endpoint in **C-0053 (the confident-shortcut hypothesis)** with normalized-answer mean log-probability. The synthesis must explicitly distinguish that new operational endpoint from the ledger’s lowest-group-confidence falsifier, rather than treating them as interchangeable. [OBS:knowledge/claims.jsonl] [INFER]
- The manifest, matching rules, defensible effect size, computed minimum detectable effect, and implementation remain unspecified. These are prerequisites for a lock, although their absence does not invalidate A’s conditional preparation recommendation. [OBS:candidates/A.md] [INFER]

### Unique value

Preserve A’s evaluation-label audit, missingness rules, session-lineage checks, problem-level weighting, joint-power requirement, and separation of infeasible, falsified, and imprecise outcomes. Its exclusion of provenance-based eligibility also avoids depending on the separate provenance-censoring thread. [OBS:candidates/A.md] [INFER]

### Clarity

Define “comparable initial execution conditions” operationally and specify whether a “problem” is an exact instance or a source problem. Clarify that feature availability determines eligibility first, while correctness-discordance defines the subsequent diagnostic subset; otherwise “do not define eligibility using correctness” appears contradictory. [INFER]

## Candidate B

### Fatal flaws

1. **The advertised stored-row decomposition is unavailable through the documented writers.** B says body-versus-answer analysis remains executable if per-token arrays are absent. However, Euler stores scalar summaries and capped final-message log-probabilities, while MathConstruct’s separate writer stores scalar summaries without final-answer log-probabilities. Neither preserves the arrays and boundaries needed for the proposed body-confidence decomposition. This invalidates the claimed zero-GPU discrimination among the three explanations unless independent retained logs are demonstrated. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_lp.py] [INFER]

2. **The joint-sign null is unjustified.** B assigns probability 0.25 to “wrong member makes fewer calls and has higher body confidence.” Chance marginal discrimination does not imply independence between call-count and confidence directions; ties further change that probability. A joint rate above 0.25 therefore need not support shortcut mode. [INFER]

3. **The proposed model-selection result cannot identify the claimed mechanism.** B says a two-class mixture that predicts error after problem fixed effects “is the shortcut mode.” Continuous heterogeneity, execution-state differences, or model misspecification can also favor two fitted components. Conversely, a one-class result cannot falsify every shortcut mechanism. The Bayesian information criterion comparison requires a specified likelihood and discriminating alternatives before it can support the stated conclusion. [INFER]

4. **The outcome rules confuse lack of detection with explanation.** A length-matched rate near chance does not establish an order-statistic artifact without an adequately precise raw-to-adjusted contrast and a justified equivalence criterion. Likewise, excluding a call-discrimination rate of 0.55 does not refute a hypothesis predicting merely a rate above 0.5. Both rules could retire a claim while its stated prediction remains compatible with the evidence. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]

### Evidence problems

- **The MathConstruct panel is misclassified as standard no-check.** Its recorded OWN-E recipe uses the model’s own check, and the record explicitly discusses submissions after that check. Those attempts can inform a secondary self-test diagnostic, but cannot be pooled into a headline standard-setting result without qualification. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_lp.py] [INFER]
- B’s final-answer AUROC figures, 0.437 and 0.378, refer respectively to **minimum and summed log-probabilities on the same Euler seeds 14/15 panel of 340 attempts**. The slash notation leaves this distinction unclear; these are not two family-level replications. The figures also do not establish fluent fabrication as their cause. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [INFER]
- The same record reports lowest-group within-pair discrimination of **0.59 against chance 0.5 on 27 discordant Euler pairs from seeds 16/17**, following 0.33 on 24 pairs from seeds 14/15. B includes the later panel in its proposed setup but omits its contrary direction from the motivating narrative. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]
- B’s cluster counts, retained-stratum sizes, and GPU costs are planning assumptions rather than verified feasibility evidence. Its minimum-detectable-effect calculations therefore do not satisfy a computed execution gate. No fabricated paper citation was identified. [OBS:candidates/B.md] [INFER]

### Fixable weaknesses

- The minimum-window approximation needs stronger assumptions than exchangeability. The actual logger uses overlapping windows with a stride smaller than the window width, so treating trace length divided by window width as the number of independent windows does not justify the proposed residual. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [INFER]
- Equal-length prefixes also compare different stages of reasoning. Disappearance of a signal could reflect removing late reasoning rather than correcting an order-statistic artifact. [INFER]
- Proposal 3 compares a within-pair-rate precision calculation with a between-class error-rate effect. Those are different endpoints. Its exception allowing generation after a sufficiently large earlier effect does not demonstrate adequate power for the proposed new experiment. [OBS:candidates/B.md] [INFER]
- Require grader and specification validation before interpreting disagreements, and explicitly report accuracy, fully charged tokens, and utility. B currently lacks A’s concrete evaluation-validity safeguards. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

### Unique value

Preserve the distinction between lowest-window, body, and answer confidence, and the hypothesis that minimum-window statistics depend on trace length. These are useful competing explanations once the measurements, null assumptions, and retained-data requirements are corrected. [INFER]

### Clarity

Define “LP” as log-probability, “AUROC” as area under the receiver operating characteristic curve, and “BIC” as Bayesian information criterion. Replace “silent wrong/right attempts” with explicit eligibility conditions, and distinguish sampled-token log-probability from the logger’s top-token confidence statistic. Use one consistent naming scheme for proposed claim splits. [OBS:candidates/B.md] [INFER]

## Head-to-head judgment

Prefer **A** as the basis for bounded feasibility preparation, not an execution lock. Preserve B’s length-artifact alternative, but remove its unsupported joint null, latent-class identification claim, and chance-equals-artifact decision rule. The next concrete requirement is evidence that the selected confidence endpoint can actually be recovered from retained records. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "The proposed stored-row body and answer decomposition requires fields absent from the documented writers."
    - "The joint-sign null of 0.25 assumes independence and tie behavior that the hypotheses do not establish."
    - "Two-class model selection does not identify a shortcut mechanism, and one-class selection does not falsify it."
    - "Chance-level adjusted estimates and exclusion of 0.55 do not justify the proposed artifact and falsification decisions."
fabrication_suspected:
  A: []
  B: []
```