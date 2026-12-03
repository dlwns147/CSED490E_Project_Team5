**Yes—model size should be an experimental axis. Start with Qwen3-1.7B/4B, but benchmark against frozen gpt-oss-120b: its 5.1B active parameters make it a serious efficiency baseline.** “Untrained” below means no additional task-specific training.

**1. Cost accounting**

Report each result as **accuracy, raw input/output tokens, active-parameter tokens, GPU-seconds, dollars, and p50/p95 latency**.

\[
C_{\rm proxy}=\sum_{\text{calls}}P_{\rm active}(T_{\rm input}+T_{\rm output}).
\]

Approximately \(2C_{\rm proxy}\) estimates parameter-multiplication FLOPs; attention, memory traffic, quantization and MoE routing make it an imperfect runtime predictor. Charge discarded attempts and repeated prefill. Use measured serving dollars or GPU-seconds as the primary cross-model cost, with latency separately.

| Candidate | Approximate active parameters/token |
|---|---:|
| Qwen3-0.6B / 1.7B / 4B / 8B | Nominal dense sizes: 0.6 / 1.7 / 4 / 8B |
| gpt-oss-20b | 3.6B |
| gpt-oss-120b | 5.1B |

The gpt-oss figures are verified in [OpenAI’s architecture description](https://openai.com/index/introducing-gpt-oss/). Qwen entries use nominal model sizes, not audited exact parameter counts.

At equal token counts, Qwen3-4B offers only about **22% less parameter compute** than gpt-oss-120b; Qwen3-8B offers none. Hardware measurements could rank them differently.

Keep training, teacher generation, grading and tuning costs separate; report amortized cost \(C_{\rm serve}+C_{\rm train}/N\). Optimize cost subject to an accuracy floor, rather than letting accuracy-per-dollar reward an unusably weak model.

**2. When small trained models could win**

These are **predictions, unverified on our sets**:

| Set | Most plausible opportunity | Main obstacle |
|---|---|---|
| OR | 1.7B/4B learns recurring formulation and calculation patterns | Grader defects and template leakage can manufacture gains |
| MathConstruct | 4B learns reusable construction strategies from offline-validated examples | Sparse success and poor transfer to unseen families |
| Euler | Small model wins on familiar mathematical subroutines | Novel algorithms and long exact calculations remain capability bottlenecks |
| Hard natural-language proofs | 4B/8B specialization or teacher distillation on restricted proof families | Fluent invalid proofs; whole-proof correctness may remain near zero |

Use 0.6B as a cheap capability screen, not the default training investment. Train where baseline rollouts already contain some correct solutions; when successes are absent, test teacher distillation before spending on sparse-reward RL. Include frozen gpt-oss-20b as a practical intermediate baseline.

Relevant verified precedent: [*DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning* — arXiv:2501.12948](https://arxiv.org/abs/2501.12948). It supports testing reasoning distillation into smaller models, but does **not** establish superiority on our datasets.

**3. Generation-only small-to-large cascades**

Generate with the small model; escalate using token-logprob/entropy summaries, repetition, elapsed tokens or failure to finish. Freeze the rule using offline development data. No self-critique, correctness question or candidate judge. On escalation, initially restart the large model from the original problem.

Let \(E\) indicate escalation and \(Y_s,Y_L\) denote correctness:

\[
C_{\rm cascade}=\mathbb E[C_s+E C_L],\qquad
A_{\rm cascade}-A_L=\mathbb E[(1-E)(Y_s-Y_L)].
\]

For constant costs, with escalation rate \(q\) and \(r=C_s/C_L\), savings are \(1-r-q\). **Illustration, not a forecast:** \(r=0.15,q=0.60\) gives 25% savings. At \(q=0.90\), it costs 5% more. Accuracy preservation requires retaining cases where the small model loses little relative to the large one—not merely identifying low confidence.

My prediction is modest opportunity on heterogeneous computation sets, and little or negative gain on uniformly hard proofs. No defensible numerical gain is established yet.

Closest verified work:

- **Closest cascade mechanism:** [*Language Model Cascades: Token-level uncertainty and beyond* — arXiv:2404.10136](https://arxiv.org/abs/2404.10136). Studies deferral using generation uncertainty and its length bias.
- **Closest reasoning-side signal:** [*Deep Think with Confidence* — arXiv:2508.15260](https://arxiv.org/abs/2508.15260). Uses internal confidence during reasoning, including Qwen3/GPT-OSS; its reported savings concern parallel thinking, not our two-model cascade.
- **Broader antecedent:** [*FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance* — arXiv:2305.05176](https://arxiv.org/abs/2305.05176). Learned cost-aware cascades; its scoring machinery is not automatically admissible under our strict generation-only constraint.

A confidence-threshold cascade alone is therefore a baseline, not a novelty claim.

**4. Cheapest decisive PoC**

First run a **paired inference screen**, before training: approximately 64 audited problems per computation set and 32 hard proofs, with offline proof grading. Separate gate calibration from evaluation; retain traces and token statistics. Screen all candidates briefly, then select one small model using development results only.

Use these arms:

1. Frozen selected small model.
2. Frozen gpt-oss-120b, plus the best measured cheaper baseline.
3. Small→large generation-only cascade.
4. Random small/large routing at matched expected cost.
5. One small-model training pilot: offline-validated teacher SFT, then matched-budget gold RL versus gold RL with a cost penalty. Evaluate standalone and cascaded.

Split training/evaluation by problem family. Replay gates over stored independent generations to minimize further inference; confirm latency with actual cascade execution.

**Prediction:** 1.7B/4B improves the computation frontier first; hard proofs fail the capability screen. A useful continuation target is **≥20% measured serving-cost reduction with ≤1 percentage-point observed accuracy loss**, followed by adequately powered confirmation.

**Kill it** if the cascade cannot beat matched-cost random routing, escalation consumes all savings, training gains disappear on unseen families, or the trained small model remains dominated by frozen gpt-oss. Near-zero valid proofs kills proof RL at that size. Wide confidence intervals mean inconclusive—not preserved accuracy.