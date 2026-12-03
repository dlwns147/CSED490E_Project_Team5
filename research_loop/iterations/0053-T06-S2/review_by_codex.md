The candidate identifies useful distinctions between inference-time selection, reward alignment, and actual training, but its leading recommendations are not justified as written. The strongest problems are unsupported certainty about statistical power and reliance on historical records whose suitability remains unresolved. The cited papers exist; the main weaknesses concern interpretation and experimental scope, rather than fabricated references. [OBS:candidate.md] [OBS:experiment/prereg.md] [INFER]

Host-project references below are relative to `~/SJ/POSTECH/nlp/`.

**1. Fatal flaws affecting the main recommendations**

1. **The two “near-certain” power contradictions are conditional calculations, not established impossibility results.** Problem 1 treats the historical covariance of 0.0054 as the plausible fresh effect and reconstructs variance from a planning minimum detectable effect (MDE). However, E-0102—the fresh Qwen3-4B capability and reward screen—explicitly targets effects of magnitude 0.010, includes an equivalence outcome, and requires fresh variance calibration before completing the panel. Its registration explicitly disclaims transferring historical power across model and generation settings. Low power to distinguish the historical effect from zero does not establish that this different screen “cannot decide anything.” The legitimate criticism is that the scientific relevance and plausibility of the larger target need justification; the historical calculation alone does not justify cancelling calibration. [OBS:experiment/prereg.md] [INFER]

   Problem 2 likewise assumes a problem-level standard deviation and rollout allocation, then concludes that MathConstruct fundamentally cannot test accuracy preservation. Noninferiority depends on the paired variance, actual accuracy difference, independent evaluation units, and rollout allocation. A two-sided MDE calculation is not itself a noninferiority power calculation. Additional independent rollouts can reduce generation noise, although they do not eliminate variation between families or training runs. Moreover, C-0103—the hypothesis of harmful transfer to unseen families—does not fix a one-percentage-point effect; its ledger explicitly leaves the numerical margin and detectable effect for a later experiment. Retain a conditional precision warning, not a population-wide impossibility claim. [OBS:knowledge/claims.jsonl] [INFER]

2. **The recommended historical-data pass is not established as executable for the requested estimands.** Problems 1 and 4 ask for the same termination/submission/failure state and fully charged utility derivatives on historical MathConstruct attempts. E-0050—the historical matching-metadata inventory—reports missing literal failure categories and incomplete cost components. Its audit additionally leaves session lineage and configuration provenance unresolved. Consequently, a historical calculation could at most use an explicitly weaker, descriptive endpoint; it cannot automatically reproduce the fresh registration’s state definition, independence assumptions, or full-cost utility. [OBS:host/rloop/experiments/E-0050/exec_stdout.md] [OBS:host/rloop/experiments/E-0050/audit_codex.md] [INFER]

   Splitting those historical seeds also does not establish the paired variance of a future trained-versus-untrained comparison. The proposed checks therefore cannot serve as the definitive, zero-GPU prerequisites on which the ranking relies. The latest project record instead calls for fresh generation after stopping the historical-data threads. [OBS:process/directives.md] [INFER]

**2. Evidence problems**

- **The execution diagnosis is stale.** The latest record says E-0102 never executed because an execution bridge rejected inserted command-line flags; that defect was fixed and the experiment requeued. The blocked artifacts survive under `.bridgebug` filenames. “No experimental results” remains correct, but the missing-directory message from a repair workspace does not establish current design infeasibility. [OBS:process/directives.md] [OBS:experiment/exec_stdout.md.bridgebug]

- **The candidate misstates the covariance denominator.** Problem 6 says the pilot averages within-state covariance only over mixed-outcome problems. The registration instead specifies the all-problem mean and separately reports the contributing mixed-problem count. Constant-correctness groups contribute zero covariance but remain in the denominator. Likewise, one must not replace the problem count by the mixed count while retaining a variance already estimated across all problem contributions. [OBS:experiment/prereg.md] [INFER]

- **The majority reward is defined even when answers do not collide.** The registration selects a modal canonical answer class using a lexicographic tie-break and rewards membership in that class. When all parsable answers differ, the selected singleton still receives reward. The concern is arbitrary pseudo-label reinforcement and weak correctness alignment, not necessarily an undefined or all-zero reward. Frequent collisions would not settle the concern either: repeated wrong constructions can also form a mode. [OBS:experiment/prereg.md] [INFER]

- **The historical Euler mechanism needs an audit qualification.** E-0052—the stored Euler selector-ceiling diagnostic—reports that its confidence-selector ceiling comes from answer fallback. Its audit nevertheless rejects the full endpoint because evaluation validation, provenance, loader testing, and complete cost accounting remain unresolved. The decomposition can motivate a question; it should not be presented as an audited population-level mechanism. [OBS:host/rloop/experiments/E-0052/exec_report.md] [OBS:host/rloop/experiments/E-0052/audit_codex.md]

I located the candidate’s cited papers during this review:

| Verified paper | Assessment |
|---|---|
| [ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning](https://arxiv.org/abs/2504.21370), arXiv:2504.21370 | The abstract supports the reported shortening and accuracy-maintenance summary. It does not establish performance for the proposed label-free construction task. [FACT:arXiv:2504.21370] |
| [The Art of Efficient Reasoning: Data, Reward, and Optimization](https://arxiv.org/html/2602.20945v3), arXiv:2602.20945 | The full text supports length adaptation, correctness-dependent rewards, and the short-is-correct concern. The inspected version reports a 15%–47.3% reduction, rather than the candidate’s 14.5% lower endpoint; verify the version before retaining that number. [FACT:arXiv:2602.20945] |
| [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084), arXiv:2504.16084 | Majority-derived rewards are supported; the paper does not establish that the registered MathConstruct reward becomes undefined. [FACT:arXiv:2504.16084] |
| [Hi-TTRL: Regulating Consensus with Hints for Test-Time Reinforcement Learning](https://arxiv.org/abs/2608.03545), arXiv:2608.03545 | The consensus-strength sensitivity claim is supported by the abstract. [FACT:arXiv:2608.03545] |
| [Can Large Reasoning Models Self-Train?](https://arxiv.org/html/2505.21444v2), arXiv:2505.21444 | The full text supports template-answer collapse and mitigation through labeled validation. Secondary summaries are unnecessary. [FACT:arXiv:2505.21444] |
| [How Far Can Unsupervised RLVR Scale LLM Training?](https://arxiv.org/abs/2603.08660), arXiv:2603.08660 | The abstract supports the reported sharpening and prior-dependence account; applicability to this particular reward still requires checking the theory’s assumptions. [FACT:arXiv:2603.08660] |
| [Spurious Rewards: Rethinking Training Signals in RLVR](https://arxiv.org/abs/2506.10947), arXiv:2506.10947 | The abstract supports random-reward gains, clipping bias, and model dependence. [FACT:arXiv:2506.10947] |
| [Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination](https://arxiv.org/abs/2507.10532), arXiv:2507.10532 | The abstract supports the clean-arithmetic finding. Different evaluation populations make this a boundary question rather than a direct contradiction of the preceding paper. [FACT:arXiv:2507.10532] [INFER] |

**3. Fixable weaknesses**

- **Restrict the token-derivative sign claim.** Shortness rank \(S\) is nonincreasing in generated length, but the registered reward is \(R=F S\), where \(F\) indicates normal completion with a parsable answer. Across completion states, multiplying by \(F\) destroys the general monotonicity guarantee: a short failed attempt receives zero reward while a longer completed attempt can receive positive reward. Thus the total token derivative need not be negative. The within-state generated-length covariance is nonpositive under the stated ranking, but need not be strictly negative. [OBS:experiment/prereg.md] [INFER]

- **Do not equate finishing with an accuracy gain.** Rewarding completion can increase parsable wrong answers. Similarly, imposing a lower generation cap need not reproduce a policy that learns to finish correctly within that budget. The capped base model is an important comparator, but its equivalence to learned termination is an empirical question. [INFER]

- **Keep trajectory reweighting separate from parameter updates.** The covariance identity describes a frozen-reward exponential reweighting of trajectories. Actual reinforcement learning changes shared parameters; its local accuracy change depends on the alignment between the accuracy gradient and the realized update direction. The previous synthesis already makes this distinction and retains later finish-only, shuffled-reward, and gold-reward controls. Problem 6 should explain what remains unresolved rather than imply these controls were never considered. [OBS:host/rloop/iterations/0047-T06-S1/synthesis.md] [INFER]

- **Treat the frontier calculation as provisional.** The Part B plan defines active-parameter cost using input and output tokens, whereas the historical MathConstruct inventory lacks complete accounting. The candidate’s cost crossover therefore is not an established all-in frontier threshold. A ten-problem dry run can assess instrumentation and throughput, but cannot establish dominance across the target population. Nor does initial dominance by a larger model prove that training cannot create an advantage. [OBS:host/rloop/review/PARTB_PLAN.md] [OBS:host/rloop/experiments/E-0050/exec_stdout.md] [INFER]

- **Separate pilot screening from confirmation.** The Part B plan targets an *observed* accuracy loss of at most one percentage point and explicitly postpones confirmation. A pilot can fail to establish noninferiority without being useless for screening. Conversely, a favorable point estimate cannot certify preservation. Family-generalization claims additionally require an explicit family-level target and dependence structure. [OBS:host/rloop/review/PARTB_PLAN.md] [INFER]

**4. Unique value to preserve**

- **Selection value and training value differ.** Buying another attempt incurs inference cost that a deployed trained policy may avoid. A negative selection utility does not settle whether the same signal is useful for training. [INFER]
- **Completion-related alignment can be useful without proving residual reasoning improvement.** Decomposing total alignment into within-state and between-state components helps state exactly what a future gain would mean. [INFER]
- **Answer-class occupancy matters for constructive tasks.** Preserve the question of whether canonical-answer agreement supplies meaningful supervision, reformulated around reward alignment and tie behavior. [INFER]
- **Frozen reward diagnostics cannot identify optimizer effects.** Preserve the need for actual-update controls before attributing a gain specifically to correctness information in the reward. [INFER]

**5. Clarity**

Define \(W\) as the problem-averaged covariance within completion states, \(B\) as the between-state component, \(F\) as completion/submission status, and \(S\) as shortness rank before using them. Distinguish percentage points from covariance units, planning assumptions from measured variances, and inference seeds from independent training runs. [OBS:candidate.md] [INFER]

Replace “opposite verdicts” with “different estimands,” “undefined majority reward” with the precise tie-induced supervision concern, and “near-certain power contradiction” with a conditional precision statement. Historical comparisons also need their model, seed scope, cost convention, and audit status alongside the numbers. These changes preserve the useful questions without presenting them as established failures. [INFER]

```verdict
fatal:
  - "The leading power conclusions treat assumed variances and a historical effect as establishing fresh-screen inadequacy and population-wide noninferiority impossibility."
  - "The recommended historical-data checks cannot establish the registered state definitions, independent sampling, and fully charged utility with the available unresolved metadata."
fabrication_suspected: []
unique_value:
  - "Inference-time selection utility and reward-driven training benefit are different estimands."
  - "Completion-related alignment should be distinguished from residual correctness alignment without dismissing its possible practical value."
  - "Constructive-answer diversity makes modal-reward alignment and tie behavior important baseline questions."
  - "Actual-update controls are needed before attributing training gains to reward correctness information."
```