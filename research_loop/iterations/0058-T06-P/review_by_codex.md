I reviewed the proposal, the registered experiment, retained dry-run logs, and relevant papers. The frozen-model frontier is a useful comparator, but the proposed mechanism tests need revision: the main ratio does not identify newly finishing attempts, and the shuffled control preserves a reward signal it claims to remove. These are mathematical identification problems, so I recommend **not passing this draft as written**. [INFER]

## C-0101: label-free efficiency training

C-0101 asks whether reinforcement learning can reduce mathematical reasoning cost while preserving accuracy. The proposed Qwen3-4B scope matches the recorded operator decision, although the existing claim still names Qwen3-8B. [OBS:knowledge/claims.jsonl] [OBS:process/directives.md]

### 1. Blocking: “marginal precision” is not a precision

Let subscripts 0 and 1 denote the frozen and updated policies. Assuming correctness requires the defined finished state, the exact decomposition is

\[
\Delta A_x=\pi_{0x}\Delta f_x+f_{1x}\Delta\pi_x.
\]

Consequently,

\[
\frac{\sum_x\Delta A_x}{\sum_x\Delta f_x}
=
\frac{\sum_x\pi_{0x}\Delta f_x}{\sum_x\Delta f_x}
+
\frac{\sum_x f_{1x}\Delta\pi_x}{\sum_x\Delta f_x}.
\]

The second term includes changes in correctness among finishing outputs. The ratio can therefore be negative or exceed one; it is not the accuracy of an identifiable group of “newly finishing attempts.” Keeping the problem mix fixed does not eliminate this ambiguity. [INFER]

**Counter-proposal:** Call this quantity the *accuracy-to-completion-change ratio*, make it secondary, and report \(\Delta A,\Delta f,\Delta\pi\) separately. Replace the summed finish-change threshold with a threshold on the **mean** finish-rate change so its meaning does not depend on sample size. Require denominator uncertainty to exclude zero before interpreting the ratio. [INFER]

C-0122 (precision-preserving completion transfer) also conflates finish-only reward \(F\) with shortness-weighted reward \(FS\). Exponential reweighting by \(F\) preserves the conditional finished distribution; reweighting by \(FS\) generally does not. In the idealized reweighting model,

\[
\left.\frac{d\pi_x}{d\eta}\right|_0
=\operatorname{Cov}(Y,S\mid F=1,x).
\]

Thus the proposed unchanged finished precision and length distribution do not follow for the actual shortness reward. [INFER]

**Counter-proposal:** Restrict completion-transfer predictions to \(F\)-only reweighting and retain a separate within-finished compression hypothesis for \(FS\). For that hypothesis, use the reward screen’s conditional correctness and token covariances as local predictions, explicitly conditional on the reweighting approximation. This covers useful compression even when completion rate barely changes. [INFER]

### 2. Blocking: the shuffled control retains termination information

C-0125 (reward-independent optimizer drift) proposes shuffling \(FS\) within problem and termination stratum. That removes within-stratum alignment but preserves different mean rewards across termination strata. It can still reward finishing and produce a first-order policy-gradient signal. Similar length changes would therefore not identify optimizer drift. [INFER]

The verified paper [*Spurious Rewards: Rethinking Training Signals in RLVR*, arXiv:2506.10947](https://arxiv.org/abs/2506.10947) supports investigating clipping bias under uninformative rewards; it does not make this termination-preserving control uninformative. [FACT:arXiv:2506.10947]

**Counter-proposal:** Keep the within-stratum shuffle as a control for *residual shortness information*. To test reward-independent drift, separately shuffle complete reward values across all eligible trajectories within each problem, without termination stratification. Match initialization, update budget, normalization, clipping and regularization. Interpret this as a control for trajectory–reward association, rather than proof of a particular optimizer mechanism. [INFER]

### 3. Major: low continuation yield does not establish unsolvability

C-0126 (runaway attempts concentrate on unsolvable problems) goes beyond its measurements. Low frozen-policy continuation yield does not bound what parameter updates can learn, and missing finished precision on all-capped problems is precisely missing information about the proposed hard population. The continuation success probability also differs from correctness conditional on finishing. [INFER]

The graveyard already records failure to identify an unreachable-success component from finite samples. The proposed universal “cannot raise accuracy” interpretation risks reviving that conclusion without meeting its revival condition. [OBS:knowledge/graveyard.jsonl]

**Counter-proposal:** Narrow C-0126 to: “Under the frozen checkpoint and specified continuation budget, capped trajectories have low additional correct-completion yield.” Report both completion probability and correctness conditional on completion. Retain all-capped problems in the target population, with unidentified quantities bounded rather than silently omitted. Remove claims about *any* termination reward and equal savings from a lower cap; the latter requires a measured frontier comparison. [INFER]

The verified [*You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models*, arXiv:2511.04902](https://arxiv.org/abs/2511.04902) motivates capability-sensitive hypotheses, but does not establish an impossibility result for this checkpoint or population. [FACT:arXiv:2511.04902]

### 4. Major: the frozen frontier is useful, but does not uniquely identify mechanism

C-0124 (no gain beyond frozen mode and budget settings) is the strongest proposed comparator. However, beating a problem-independent mixture can reflect learned problem-dependent budget allocation, without demonstrating improved reasoning within a mode. Conversely, falling below that frontier does not identify premature commitment or optimizer drift. [INFER]

**Counter-proposal:** Retain the frontier as a performance null, separate from mechanism hypotheses. Freeze mixture weights using development data and evaluate the resulting policies on held-out families. Describe superiority narrowly as beating the registered frozen policy class. If mode allocation becomes a mechanism claim, add a development-trained, generation-only routing comparator. [INFER]

The verified [*PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning*, arXiv:2610.17900](https://arxiv.org/abs/2610.17900) already studies label-free learning between long and short modes. Any novelty claim must therefore concern the specific reward mechanism or demonstrated frontier improvement, not mode learning alone. [FACT:arXiv:2610.17900]

## C-0103: accuracy loss on unseen families

### 5. Blocking: the proposal pools protected partitions and overstates discrimination

C-0103 concerns training-family improvement coupled with unseen-family deterioration. Neither completion transfer nor low frozen continuation yield implies equal effects across families. The draft’s claimed unique signature therefore needs direct accuracy contrasts, not the disputed ratio. [INFER]

The draft’s precision discussion combines approximately 38 held-out families. The retained manifest instead assigns **19 families to diagnostic evaluation and 19 to untouched confirmation**; the experiment registration explicitly separates those roles. [OBS:experiment/prereg.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/manifest4_20261202214312.log]

**Counter-proposal:** Preserve confirmation bucket 0. Use bucket 1 for diagnostic unseen-family evaluation and fresh evaluation problems from training families for the comparison. State predictions directly in terms of accuracy and token changes in each partition, and their interaction. Rescope both C-0101 and C-0103 explicitly to Qwen3-4B. [INFER]

The proposed minimum detectable effect is an assumption, not a computed gate; changing the primary endpoint to token savings or a ratio cannot establish stable accuracy. [OBS:draft.md] [INFER]

**Counter-proposal:** At design stage, have Claude compute endpoint-specific precision using the actual eligible partition and clustering. If the accuracy margin is unresolved, report an exploratory cost result with accuracy uncertainty; do not declare accuracy preservation or loosen the objective. [INFER]

## Evidence and next-step priority

### 6. Major: preserve the distinction between logs, scientific observations and deployment comparisons

I located the underlying logs for E-0102 (the fresh Qwen3-4B capability and reward screen). They report one dry-run attempt on each of ten problems: three correct, three finished and parsable, six capped, one unparsed, and no recorded token-count mismatch. The manifest log also reports checker errors and incomplete mutation rejection. These support a descriptive, unaudited record—not a population capability conclusion. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/grade_dry_20261202215414.log] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/jobs/manifest4_20261202214312.log]

C-0127 (the dry-run observation) incorrectly makes later sample rates a falsifier of historical counts. The cross-model escalation also compares this small selected panel against a historical baseline under different accounting. [OBS:draft.md]

**Counter-proposal:** Cite the actual retained logs in C-0127; make record or grading corrections its possible revision basis. Resolve checker discrepancies before mechanism attribution. Retain the matched, fully charged small-model comparison as the deployment test, and remove the current recommendation to change the target or lower the bar. [INFER]

My recommended priority is the corrected frozen frontier and one matched-update proposal, with continuation retained only as a narrowly scoped auxiliary probe. The ladder alone cannot settle the training mechanisms. No supported, refuted or killed status change is justified by this review. [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: The accuracy-to-finish-change ratio does not identify the correctness of newly finishing attempts, and finish-only reweighting predictions do not apply unchanged to a shortness-weighted reward."
    counter_proposal: "Report accuracy, finish rate and finished precision separately; retain the ratio only as a secondary descriptive statistic with a resolved denominator. Restrict precision-preserving completion transfer to finish-only reward and add a distinct within-finished compression hypothesis for the shortness-weighted reward."
  - issue: "Blocking: Shuffling rewards within termination strata preserves termination information and cannot identify reward-independent optimizer drift."
    counter_proposal: "Use the within-stratum shuffle only to test residual shortness information. Test reward-independent drift with complete reward values shuffled across eligible trajectories within each problem, without termination stratification, under matched update settings."
  - issue: "Major: Low frozen continuation yield does not establish unsolvability or an accuracy ceiling for every termination-based training reward."
    counter_proposal: "Narrow the claim to correct-completion yield under the specified frozen policy and continuation budget, report completion and conditional correctness separately, retain unidentified all-capped strata, and remove universal training-ceiling claims."
  - issue: "Major: Beating a problem-independent frozen mixture does not uniquely identify improved reasoning, and the listed mechanisms can coexist."
    counter_proposal: "Treat the frozen frontier as a performance null, freeze mixture policies on development data, and limit conclusions to the measured policy class. Add a generation-only routing comparator only if claiming a mechanism beyond adaptive budget allocation."
  - issue: "Blocking: The precision discussion combines diagnostic and untouched confirmation families, while the proposed alternative endpoints cannot establish accuracy preservation."
    counter_proposal: "Preserve confirmation bucket 0, use bucket 1 for diagnostic transfer evaluation, explicitly rescope the parent claims to Qwen3-4B, and require endpoint-specific precision calculations before running a discriminating experiment."
  - issue: "Major: The dry-run observation has an invalid future-sample falsifier, and the historical cross-model comparison cannot support a target change."
    counter_proposal: "Attach the underlying logs to the descriptive observation, revise it only for record or grading corrections, resolve evaluation discrepancies before attribution, and defer deployment decisions to matched fully charged comparisons."
endorse: []
```