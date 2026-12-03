The candidate usefully separates control flow, termination, answer preservation, execution conditions, and evaluation errors. Its code-level observation about answer submission is supported, but several supposedly distinguishing predictions do not follow from the stated models. The hypothesis inventory should survive; the proposed mechanism-identification rules require revision before they can support conclusions. [OBS:candidate.md] [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [INFER]

## 1. Fatal flaws

### Selective preservation does not imply the proposed positive-gain test

H2, the selective-preservation hypothesis, assumes that a hinted round preserves correct first answers more often than wrong ones, \(\alpha_C>\alpha_W\). It then predicts positive accuracy change over retaining a submitted first answer and treats a precise nonpositive change as falsification. That implication is false when fresh attempts can fail to submit. [OBS:candidate.md] [INFER]

Using the candidate’s probabilities \(c\), \(w\), and \(n\) for correct submission, wrong submission, and non-submission, and its common independent fresh-attempt law, its own equation becomes

\[
E[(Y_H-Y_1)\mathbf1_S]
=c\left[w(\alpha_C-\alpha_W)-n(1-\alpha_C)\right],
\]

where \(S\) denotes a submitted first answer. Selective preservation makes the first term positive, but does not guarantee that it exceeds the loss from non-submission. A nonpositive contrast therefore cannot reject selective preservation generally. [INFER]

Conversely, positive change rejects the restricted blind-mixture benchmark only under its common-law and independence assumptions. It does not uniquely establish preservation: a hint-induced improvement in recomputation or submission could also violate that benchmark. Retain the equation, but distinguish the mechanism from the stronger parameter restriction needed for positive gain. [INFER]

### The replay cannot provide the claimed five-way discrimination

M1, the stored replay of hint-free PHP control flow, is ranked first because its stratum predictions allegedly distinguish all five generation hypotheses. The decisive separation from H5, execution confounding, rests on an unsupported prediction that an execution-era improvement produces an equal PHP-minus-replay gap across first-answer strata. [OBS:candidate.md]

Even a constant improvement in per-attempt correctness passes through nonlinear stopping and fallback rules. Correct and incorrect first answers encounter different stopping events, so their final accuracy responses need not be equal. Execution changes can also affect submission and tool failures differently. Consequently, a historical gap concentrated among non-submissions cannot distinguish termination effects from execution confounding. [INFER]

The candidate also proposes skipping the fresh panel when replay and PHP appear similar, despite acknowledging weak precision. Failure to detect a difference is not evidence of equivalence; skipping the panel requires a prespecified equivalence margin and an interval contained within it. M1 remains useful descriptive preparation, but the stated mechanism-discrimination and stopping conclusions are invalid. [INFER]

## 2. Evidence problems

- **The historical ONE reader is available.** The candidate describes ONE’s treatment of unsubmitted finals as unverified. In `experiment/results/euler_identification_diagnostic.py`, `load()` parses `final` and computes correctness without requiring `finish == "submitted"`; `m_report()` uses those labels for seed-5 ONE. Thus the reported historical baseline already credits parsed finals regardless of submission. This establishes reader behavior, not gold validity. [OBS:experiment/results/euler_identification_diagnostic.py]

- **The earlier hint findings are overstated.** The charter summary says that “any number” helps, but C-0014, the ledger claim about near, extreme, and absent hints, says neither registered correctness contrast separated those conditions. C-0013, the adoption-mixture result, records failed calibration. The candidate should acknowledge this conflict rather than use the charter shorthand as affirmative evidence for content-independent termination. [OBS:CHARTER.md] [OBS:knowledge/claims.jsonl]

- **Token ratios are not attempt counts.** “PHP spends about 2.35 attempts” is inferred from a token-cost ratio. Different attempt lengths and outcome-dependent stopping invalidate that conversion. The ratio describes recorded tokens; attempt counts require the stored round records. [OBS:candidate.md] [INFER]

- **Historical full-cost rescoring is not currently feasible.** E-0049, the stored Euler identification diagnostic, explicitly reports that failed-call retry usage was never recorded and cannot be recovered. M2’s proposed “full-cost rescoring” must therefore distinguish feasible reader/gold review from unavailable historical accounting. Fresh complete logging can address future comparisons; historical costs require explicit bounds or an infeasible designation. [OBS:experiment/exec_stdout.md]

Both cited papers exist with the stated titles. [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797) supports the description of iterative answer hints. [*Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798](https://arxiv.org/abs/2310.01798) supports the general caution about intrinsic self-correction, but supplies no direct evidence about this Euler model and procedure. No citation fabrication is suspected. [FACT:arXiv:2304.09797] [FACT:arXiv:2310.01798] [INFER]

## 3. Fixable weaknesses

1. **Separate mathematical predictions from proposed effect thresholds.** H1’s formula is a useful conditional model, but does not derive the historical accuracy target or replay token cost. H6’s prediction of at least a two-percentage-point scoring change likewise does not follow from its accounting identity. Label these as proposed practical thresholds or planning assumptions. [OBS:candidate.md] [INFER]

2. **Correct H4’s comparison with retaining the first answer.** Under its mixture model, commitment relay has accuracy \(\beta\pi_B+(1-\beta)f_N\). If ONE already credits the parsed first answer with accuracy \(\pi_B\), the difference is
   \[
   (1-\beta)(f_N-\pi_B).
   \]
   It need not be approximately zero and can be negative. Pure preservation cannot improve correctness on an already credited correct answer. [INFER]

3. **Do not impose equal termination gains across strata.** H3 assumes a common hazard multiplier, but its submission change
   \[
   1-(1-\sigma_F)^\kappa-\sigma_F
   \]
   depends on baseline submission probability \(\sigma_F\). Equal multipliers do not imply equal gains for empty versus non-empty unsubmitted finals. Condition predictions on baseline hazards and problem composition. [INFER]

4. **Freeze the hint control.** `unknown` and a random number of matched magnitude are different interventions. “True-answer hint” should mean “actual first-attempt answer hint,” since that answer may be wrong. Otherwise the proposed fresh panel is ambiguous about what information each arm receives. [OBS:candidate.md] [INFER]

5. **Keep the graveyard boundary explicit.** G-0006, the retired adoption-plus-recomputation explanation, remains closed pending held-out perturbed-hint calibration. The existing C-0085 record retains selective preservation as an observable rescue-minus-breakage decomposition, not a validated latent adoption mechanism. H2 should remain a restricted benchmark or behavioral hypothesis unless its distinction from the retired explanation is justified. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/claims.jsonl]

6. **Keep precision and trace requirements endpoint-specific.** The candidate appropriately calls its minimum detectable effect estimates provisional. Submission and stratum contrasts also need precision checks; they are not automatically well powered. The fresh panel should explicitly retain available logits or log probabilities, truncation, failure kinds, failed-call usage, and execution lineage, alongside accuracy, tokens, and utility. [OBS:candidate.md] [INFER]

## 4. Unique value

The strongest contribution is the distinction between **an answer appearing in parsed final text** and **an answer being submitted**. The PHP implementation genuinely treats first-attempt fallback differently from hinted rounds, giving a concrete reason to inspect reader semantics before attributing gains to reasoning. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py]

The hint-free control-flow comparator is also valuable. It isolates an otherwise neglected alternative explanation—additional sampling with stopping and fallback—provided its historical replay is presented descriptively and its transport assumptions remain explicit. [INFER]

Finally, separating content-independent termination from relay of an unsubmitted answer creates useful contrasts for a matched fresh panel. The candidate correctly connects the termination question to C-0116, the existing hint-assisted submission hypothesis owned by thread T05, rather than registering a duplicate. [OBS:candidate.md] [OBS:knowledge/claims.jsonl]

## 5. Clarity

Define \(p\) and \(s\) where the inherited sign bound appears, distinguish stratum-conditional means from population-weighted contributions, and define “within replay error” as an actual interval-based criterion. Replace “the hint carries nothing” with a scoped statement about the tested endpoint and precision. These changes prevent readers from confusing restricted statistical predictions with established mechanisms. [OBS:candidate.md] [INFER]

```verdict
fatal:
  - "H2's nonpositive-gain falsifier can reject genuine selective preservation under the candidate's own model."
  - "M1's claimed mechanism discrimination relies on unsupported uniform execution effects and treats inconclusive similarity as equivalence."
fabrication_suspected: []
unique_value:
  - "The PHP code exposes a meaningful distinction between parsed finals and submitted answers."
  - "A hint-free control-flow replay is a useful descriptive comparator."
  - "Separating termination from answer relay motivates informative matched fresh contrasts."
```