Read-only review; no execution or measurements.

**Blocking fixes before launch:**

- **Logprob integrity:** [p03_gen.py:24](~/SJ/POSTECH/nlp/poc/p03_gen.py:24) needs `return_tokens_as_token_ids=True`: decoded-string keys can merge distinct tokens, corrupting top-five confidence. Sorting descending is otherwise correct, including excluding an extra low-probability sampled token. Reject missing/short logprob arrays and enforce IDs/logprobs/confidence/usage alignment. [vLLM implementation](https://raw.githubusercontent.com/vllm-project/vllm/v0.22.0/vllm/entrypoints/openai/completion/serving.py)
- **Persistence:** retries discard earlier records/costs; terminal exceptions report zero tokens despite partial generation. Resume trusts attempt rows alone; interruption between sidecar and attempt writes produces duplicate sidecars, and partial JSON breaks restart. Reconcile unique `(family,id,seed)` records across both files. Preserve full answers: grading precedes the 4,000-character truncation, so MathConstruct voting can disagree with stored correctness.
- **short-m@k:** with winner length \(L\), charge \(\sum_i\min(T_i,L)\), not \(kL\), when unsuccessful attempts terminate earlier. Define submission/failure eligibility explicitly. Generated-token order across tool turns is a replay adaptation, not actual parallel completion time or the paper’s thinking-length endpoint. [Paper](https://arxiv.org/html/2505.17813)
- **DeepConf:** Algorithm 2 uses warm-up filtering and a fixed threshold; an additional final top-η% filter changes it. Freeze vote weights, consensus population, short-trace handling, rounding/ties, empty-answer rules, and charge warm-ups plus rejected prefixes. At this K, top-10% commonly retains one warm-up, yielding immediate consensus—more than merely “noisier thresholds.” [Paper](https://arxiv.org/pdf/2508.15260)
- **ASC-2:** the confirmation scripts choose the latest nonempty answer after initial disagreement, not always majority: `A, empty, A` works, but `A, B, empty` returns B despite no majority. Specify the intended empty-vote/tie rule explicitly.
- **Budget enforcement:** lane startup is unbounded; EXIT cleanup does not stop the server, and command timeouts lack forced-kill escalation. The stated GPU-hour ceiling is not guaranteed.

**Non-blocking:** thread-local capture is sound for synchronous calls; seed arithmetic is deterministic, but `calls` counts tool calls, not every request. Record actual request seeds, pin configuration, retain precision, and require complete paired grids before analysis.

**Budget:** prefer **K=4 across all 446 instances**, extending to six only with headroom. It supports every fixed arm; eight adds repetitions, not independent problem clusters, and still cannot meaningfully reproduce DeepConf’s warm-up regime. Drop optional PHP first. No static review can establish that eight fits 12 GPU-hours.

VERDICT: NO-GO