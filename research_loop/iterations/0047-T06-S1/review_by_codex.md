The fresh rollout panel is a useful first diagnostic for C-0101 (label-free training for cheaper MathConstruct solutions), but the proposal overstates what its power calculations and mechanism tests establish. Three conclusions need correction: population-wide impossibility of accuracy noninferiority, discrimination through within-modal-class correctness pairs, and identification of redundant reasoning from forced finalization. Retain the panel and controls, but revise those interpretations before execution. [OBS:candidate.md] [INFER]

**1. Fatal flaws in the stated conclusions**

**The claimed population-wide power limit does not follow from the assumed variance.** The candidate concludes that “MathConstruct alone cannot confirm” accuracy within a 1-percentage-point noninferiority margin. Its calculation instead concerns a proposed evaluation with 16 samples per policy per instance, an assumed correctness variance, an assumed unseen-family split, and unknown variation in treatment effects. Those assumptions can motivate a conditional planning estimate; they do not establish an irreducible population limit. [OBS:candidate.md] [INFER]

For independently sampled base and updated policies, a useful variance decomposition is

\[
\operatorname{Var}(\widehat D_i)
=
\operatorname{Var}_i(p_{1i}-p_{0i})
+
\mathbb E_i\!\left[
\frac{p_{1i}(1-p_{1i})}{m_1}
+
\frac{p_{0i}(1-p_{0i})}{m_0}
\right],
\]

where \(p_{ai}\) is policy \(a\)’s correctness probability on problem \(i\), and \(m_a\) is its evaluation sample count. Additional independent rollouts reduce the second term; they do not remove between-problem or between-family treatment-effect variation. Which component dominates is presently unknown. [INFER]

Noninferiority power also depends on the distance between the anticipated accuracy change and the negative noninferiority boundary. A minimum detectable effect against zero is not, without that specification, a complete noninferiority calculation. The appropriate conclusion is **“the proposed allocation has not demonstrated adequate power under these assumptions,”** not “the benchmark cannot support confirmation.” [INFER]

This problem also affects the execution gate. Requiring a minimum detectable effect of at most 3 percentage points does not justify running a test of an effect expected to be much smaller. The earlier synthesis’s +0.27-percentage-point prediction is explicitly a historical, conditional reweighting calculation, not a forecast for fresh Qwen training. The proposal needs endpoint-specific alternatives and variance calibration; P1’s untrained rollout panel cannot identify heterogeneity of actual training effects. [OBS:prev/synthesis.md] [INFER]

**The within-modal-class discriminator is generally undefined.** P1 defines \(r_{\mathrm{fin}}\) as the probability that the shorter attempt is correct among correctness-discordant pairs whose attempts both finished. It then proposes measuring that quantity “within the modal class.” For a fixed problem, if normalization identifies the same construction and the checker is deterministic, all members of that answer class have the same correctness. There are no correctness-discordant pairs within that class, so the statistic is undefined rather than approximately chance. If discordance occurs because normalization merges different constructions or parsing changes the verdict, that is an evaluation problem requiring investigation. [OBS:candidate.md] [INFER]

Consequently, the table does not yet discriminate C-0071 (correctness-aligned reward transfer) from shortness as a proxy for modal-answer membership. Preserve mode frequency and shortness–membership association as descriptive quantities, but remove the within-modal-class prediction unless a correctness-varying, precisely defined conditioning stratum exists. Even a valid residual association would not by itself establish causal mediation. [INFER]

**Forced finalization does not isolate removable redundancy.** P3 simultaneously shortens the reasoning context, inserts a finalization instruction, switches to greedy decoding, and imposes a 256-token answer budget. Its accuracy curve therefore measures the combined intervention. A loss can arise from answer serialization limits or the forced response format; a gain can arise from changed decoding or additional computation during answer generation. Neither outcome uniquely identifies whether the removed reasoning was redundant. [OBS:candidate.md] [INFER]

The full-prefix sanity check permits up to 5% answer disagreement with the original rollout, which can exceed the proposal’s 1-percentage-point accuracy tolerance. Moreover, conditioning “first-correct fraction” on eventual correctness selects a subset, and the earliest successful probe does not establish that all later stopping points remain correct. [OBS:candidate.md] [INFER]

Retain P3 as a **forced-finalization intervention diagnostic**. Compare shortened and full prefixes under the same finalization procedure, separately quantify the difference from natural completion, and resolve answer-budget truncation. Do not infer safe compression from a confidence interval containing zero, or treat a high recovery rate as independent evidence that a shortness reward will improve training. [INFER]

**2. Evidence problems**

The change from Qwen3-8B to Qwen3-4B is supported by the latest operator entry and the available merged Part B plan; it is not an unauthorized model substitution. However, both C-0101 and C-0103 (training-family efficiency gains accompanied by unseen-family accuracy loss) still specify Qwen3-8B in the ledger. Qwen3-4B observations need an explicitly revised scope before being attached to those claims. [OBS:process/directives.md] [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

The candidate misapplies the plan’s near-zero-validity kill rule. The plan says “valid proofs are near zero (no proof RL at that size),” whereas the candidate applies it to MathConstruct computation when accuracy is below 10% **or** fewer than 15% of problems have mixed outcomes. Those thresholds are proposed gates, not the recorded kill rule. Low mixed-outcome frequency can also occur near a capability ceiling, so it does not independently diagnose inability. [OBS:candidate.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [INFER]

The throughput source is real, but its configuration differs from the proposed experiment: the inspected log uses Qwen3-8B-Base with a loaded low-rank adapter and an 8,192-token maximum sequence length. Its server throughput supports a rough cost prior, not validated throughput for the proposed thinking-mode checkpoint, longer context, and logging configuration. Freeze the exact checkpoint and measure the intended workload in the dry run. [OBS:~/SJ/POSTECH/nlp/results/server_vllm_mathq8basecheckmc_eval.log] [INFER]

The historical panel’s presence in E-0040 (stored-attempt correctness-discrimination analysis) does not itself establish that every retained problem has a statement-and-checker validation certificate. The inspected registration identifies stored rows, while its audit discusses limitations of the synthetic checks. Supply the validation manifest before calling the entire panel validated. Likewise, C-0054 (historical shorter-attempt discrimination) motivates a fresh measurement but supplies no upper bound on Qwen3’s residual alignment. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/prereg.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json] [OBS:knowledge/INDEX.md] [INFER]

I found no basis for alleging fabricated citations. The early-exit reference is explicitly marked as unverified recollection. The relevant verified paper, [*Understanding R1-Zero-Like Training: A Critical Perspective*, arXiv:2503.20783](https://arxiv.org/abs/2503.20783), reports response-length inflation from Group Relative Policy Optimization and motivates an optimizer control; it does not establish that shortening in one shuffled-reward run identifies that mechanism. [OBS:candidate.md] [FACT:arXiv:2503.20783] [INFER]

**3. Fixable weaknesses**

- **Make the reward and covariance model executable.** Define the termination-controlled reward, rank orientation, normalization, ties, invalid outputs, and problem weighting. The termination decomposition should condition on problem identity before averaging; a pooled covariance can mix difficulty with termination. Association among finished attempts does not establish equivalence between shortness training and finish-only training. Preserve the finish-only control from the previous synthesis. [OBS:candidate.md] [OBS:prev/synthesis.md] [INFER]

- **Separate pilot description from mechanism attribution.** One training seed per arm can describe those realized runs. If the shuffled arm also shortens, that challenges attribution exclusively to meaningful reward alignment, but does not uniquely identify optimizer bias: finite permutation noise, regularization, and stochastic updates remain alternatives. The proposed constant-minus-length training check is also a learning experiment, not a guaranteed known-answer test. [OBS:candidate.md] [INFER]

- **Correct the first-order check.** Three times as many optimizer steps need not produce three times the token change because the update direction, optimizer state, and rollout distribution evolve. The local model \(\Delta K=\eta\nabla K^\top u+O(\eta^2)\) applies along a specified direction \(u\); step count is not automatically its scalar \(\eta\). Define the approximation and tolerated remainder before interpreting deviations. [INFER]

- **Protect unseen-family inference.** Freeze the actual family manifest and weighting before estimating power. Family heterogeneity in untrained shortness statistics is not evidence of harmful transfer after training. Families inspected through P1 and used to select rewards become development evidence; retain separate confirmation families if making a final generalization claim. The ledger’s C-0103 falsifier also requires the corresponding training-family improvements, not merely nonnegative unseen-family accuracy and reduced tokens. [OBS:knowledge/claims.jsonl] [INFER]

- **Complete costs and execution details.** P2’s evaluation estimate includes the trained checkpoints but omits its separately specified base-model evaluation at the larger sample count unless reuse is defined. Charge training rollouts, failed jobs, retries, prompt processing, and probe prefill; report accuracy, tokens, active-parameter tokens, and utility together. The executable design still needs the reward formula, update counts, split, decoding settings, provenance logging, and a hard compute stop. [OBS:candidate.md] [INFER]

- **Keep pilot ledger changes descriptive.** The project’s recorded pilot process does not promote hypotheses on pilot evidence. Replace automatic “supports” or “contradicts” status changes with scoped observations pending the appropriate confirmation and audit. [OBS:process/directives.md] [INFER]

**4. Unique value to preserve**

The proposal usefully prioritizes fresh, fully logged trajectories; separates completion from residual shortness association; includes accepted, rejected, and unparsed outputs in the grading audit; and makes the expensive training comparison conditional on capability and precision. It also recognizes that one training seed is not replication and that imprecision is not falsification. These features should survive synthesis. [OBS:candidate.md]

The prefix intervention is worth retaining after narrowing its interpretation. Reusing the rollout panel for capability, termination, and finalization diagnostics offers a coherent preparation sequence without claiming a new method or an established training benefit. [INFER]

**5. Clarity**

Define correctness-discordant pairs, the final-segment boundary for log probabilities, and the weighting of each covariance. Distinguish the variance of family-specific alignment from the variance of training effects instead of using similar \(\tau^2\) notation without explanation. Spell out low-rank adaptation and Group Relative Policy Optimization on first use, and distinguish illustrative power assumptions from measured quantities throughout. [OBS:candidate.md] [INFER]

The ranking should also separate dependency order from information per GPU-hour: the proposal calls P3 the best ratio while ranking P1 first because P3 depends on its traces. Both statements can be retained with those criteria made explicit. [OBS:candidate.md] [INFER]

```verdict
fatal:
  - "The population-wide noninferiority impossibility claim does not follow from the assumed variance and fixed rollout allocation."
  - "The within-modal-class correctness-discordance statistic is undefined when normalized answers have deterministic correctness."
  - "The forced-finalization probe does not isolate redundant reasoning and cannot support the stated compression-mechanism conclusions."
fabrication_suspected: []
unique_value:
  - "Fresh, fully logged rollouts provide a reusable capability and termination diagnostic."
  - "The grading audit includes accepted, rejected, and unparsed outputs."
  - "Training is gated on capability and precision, with imprecision distinguished from falsification."
  - "The prefix probe remains useful when interpreted as a controlled finalization intervention."
```