E-0177, the Qwen3-4B experiment on whether recurring translation errors limit plurality voting, passes re-audit. The revised analysis groups ballots without the reference and uses the reference only to grade the winner. None of the five preregistered decision thresholds was met, so the result remains imprecise and neither hypothesis changes status. [OBS:experiment/code/analyze177.py:25] [OBS:experiment/results/metrics.json] [OBS:experiment/prereg.md:87] [INFER]

### Previous blockers

- **Truncated signatures.** The new code hashes both complete finite-model signatures, one for the assumptions and one for the goal, under a single symbol renaming. In the stored audit for the right-endpoint cardinality theorem, the two merged forms express the same premise. Saying that \(K\) is a matching in \(E\) is equivalent to saying that \(K\) is itself a matching and \(K \subseteq E\). The separate renaming search uses a 400-instance prefix, so ties there can still split equivalent classes. [OBS:experiment/code/sigclass.py:19] [OBS:experiment/results/merge_audit.json:3] [OBS:experiment/inputs/manifest.json:986] [INFER]
- **Reference-dependent voting.** The vote now counts candidate-derived class identifiers and selects a unique plurality before applying the faithfulness test. The evaluation merge audit records no class containing both faithful and unfaithful members. For the right-endpoint theorem, the old vote pooled all faithful variants, whereas the corrected vote keeps a smaller-frame variant in a separate class. The reported eight-draw success estimate falls from 100% to 94% across 200 subsets of the same 32 draws. [OBS:experiment/code/analyze177.py:69] [OBS:experiment/results/merge_audit.json] [OBS:experiment/results_before_fix1_logic/per_theorem.json] [OBS:experiment/results/per_theorem.json]
- **Figure and guide.** The regenerated figure labels the eligible cohorts separately and shows the paired vote-gain intervals. Its plotted values and reading guide agree with the corrected summary. The final analysis, sanity rerun, and figure generation have matching job records and durable logs. [OBS:experiment/results/figures/vote_and_Y.png] [OBS:experiment/results/figures.yaml:3] [OBS:experiment/results/summary.json] [OBS:experiment/results/jobs.jsonl:15]

### Registered decision

The cross-fitted score \(Y\) compares the leading wrong class selected in the first half of the draws with the faithful class in the second half, giving ties half credit. With 32 draws per theorem, the exact-key result is **0.404** with a 95% cluster-bootstrap interval of **[0.275, 0.550]** across 57 eligible theorems. The merged result is **0.354 [0.243, 0.484]** across 65 eligible theorems. The preregistered rule for rejecting C-0316, the concentrated-error hypothesis, uses the exact-key upper endpoint. The merged upper endpoint therefore does not trigger that rule. [OBS:experiment/results/summary.json] [OBS:experiment/prereg.md:37] [INFER]

On the 65 eligible theorems, strict-plurality accuracy with merged classes rose from **51.6% at about 27,915 total tokens per theorem** for eight draws to **55.4% at about 111,661 total tokens per theorem** for 32 draws. The paired gain was **3.7 percentage points [−2.4, 9.9]**, leaving C-0320, the diffuse-error hypothesis, unresolved. The lower endpoint for 32-draw accuracy was **39.6%**, below the registered 70% threshold for rejecting C-0316. Across all 111 evaluation theorems, the corresponding accuracy estimates were **31.3% at about 30,054 tokens** and **33.3% at about 120,215 tokens** per theorem. [OBS:experiment/results/summary.json] [OBS:experiment/results/metrics.json] [OBS:experiment/prereg.md:45] [INFER]

```verdict
pass: true
redesign: false
redesign_reason: ""
blocking: []
nonblocking:
  - "The renaming search in experiment/code/sigclass.py:22-42 breaks ties using enumeration order after comparing the first 400 instances. Using the remaining instances to break those ties would make the finite-model grouping less sensitive to enumeration order. The reported equivalence remains finite-model evidence."
  - "The final3 job failed on a missing fit-class mapping despite a recorded zero exit code. The final4 log records the successful replacement after the fit mapping was added. The executor's machine-readable summary still contains the original merged Y interval. Use the corrected interval of [0.243, 0.484] in experiment/results/summary.json."
  - "The rerun known-answer tests passed, including all 12 reference fixtures and both planted distributions. The planted fixtures supply class labels directly, so the stored merge audit provides the evidence for the changed class construction."
prereg_deviations:
  - "The pre-scaling smoke ended after guard and label processing, before the registered half split, Y, plurality accuracy, and per-theorem output."
  - "The descriptive fit split reused 16 stored original-wording draws per theorem and omitted the registered separate Y and plurality summaries."
  - "The original hand audit sampled ten theorems with Y equal to one instead of the registered disagreement sample. The repair added a targeted audit of merged classes."
  - "The accuracy–tokens figure charges prompt plus completion tokens. The preregistration specifies completion tokens. This changes the cost axis while leaving the draw-count decision thresholds unchanged."
```