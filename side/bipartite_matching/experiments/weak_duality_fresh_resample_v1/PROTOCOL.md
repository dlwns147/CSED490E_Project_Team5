# Weak duality: fresh sampling without error feedback

Registered 2026-11-30 (Asia/Seoul), before new model calls.

## Question and comparison

Compare two complete continuation policies on the same frozen no-examples v2
initial responses: structural-error feedback versus fresh sampling that receives
no earlier answer or error. Measure final verified success and all-attempt
cumulative input/output tokens. No training or fine-tuning occurs.

The primary control matches the previous policy's maximum new calls and output
allowance, not its realized token spending. Early stopping and generation length
make actual spending differ; report it explicitly. The retained repair arm used
7 new calls / 13,446 tokens, or 13 calls / 29,760 tokens including initial calls.

## Cohort, fixed model and budgets

Reuse the six exact initial runs wd-noexamples-v2-{cheap,think}-s{0,1,2}.
The same five initial STRUCTURE_REJECTED trajectories are eligible: cheap seeds
0/1/2 and thinking seeds 0/1. Thinking seed 2 is already structurally valid,
receives zero new calls, and retains its unfaithful outcome.

Keep qwen3:4b-q4_K_M, its pinned digest, Ollama 0.40.19, v2 language/task/schema,
official raw template, temperature 0.6, top_p 0.95, top_k 20 and context 16384.
Cheap mode disables thinking with output cap 2048. Thinking cap is 8192 including
thinking. Use up to three NEW calls per eligible trajectory; global maximum
15 new calls / 67,584 new output tokens. Timeout remains 1800 seconds per call.
Freeze order as initial seed 0 cheap/think, seed 1 cheap/think, seed 2 cheap/think.

The initial cohort seed remains 0/1/2. Each fresh call uses a predeclared distinct
sampling seed: 1000 + 10 * initial_seed + new_round, with rounds 1, 2, 3.
Thus the schedules are 1001/1002/1003, 1011/1012/1013 and 1021/1022/1023.
The same schedule is used within each mode, but all within-trajectory draws have
distinct seeds. Unused scheduled seeds incur no call.

Each new request must equal its actual saved original request byte-for-byte in
prompt and structurally in all request fields, except options.seed. No previous
answer, error, failure notice, example appendix, hint, reference or extra reminder
is appended. No grammar formatter or selection call is used. Different seeds
permit fresh draws; they do not guarantee distinct outputs or statistical
independence across prompts/modes.

The earlier repair arm retained the initial seed on every repair, whereas this
fresh policy varies it. This is therefore a comparison of complete policies,
not an isolation of feedback text alone. Reusing both the old prompt and old
seed would risk regenerating the exact old failure.

## Stopping and unchanged verification

Match the earlier structural-repair controller: stop at the first structurally
valid response, even if a subsequent semantic audit rejects it. Stop on an
incomplete/no-final generation or infrastructure failure and preserve its cost.
Otherwise stop after three fresh calls. Do not inspect later unused seeds or
continue on semantic failure. Do not recover answers from thinking text.

Keep unused_symbols_v2, actual-response provenance, the existing conservative
reference-based faithfulness audit, Python proof search, certificate validation,
Lean export and final Basic-only kernel audit unchanged. Faithfulness is recorded
before search. Only faithful model statements enter proof search. A successful
trajectory must pass the exact theorem-type and independent kernel checks;
structural validity alone is not success. No failed output is replaced with a
human reference.

## Secondary historical-call-cap analysis

Before seeing fresh outputs, freeze a second analysis using the previous repair
arm's realized new-call counts in the above interleaved order: [3,1,1,1,1,0].
For each fresh trace, retain at most that many new calls plus its initial call,
stopping at first structural validity as usual. If a trace stopped earlier, use
that stopped result. If the prefix ends before a later successful candidate,
the prefix remains failed and that later candidate and its cost are excluded.

This analysis requires no additional inference or answer selection. Every
truncated prefix necessarily contains structural failures only, so no new
downstream check is needed. Preserve unknown usage as unknown.

It matches historical call opportunities and per-call output caps (at most seven
new calls / 26,624 new output tokens), not exact realized tokens. It is a
predeclared sensitivity view using outcome-dependent historical allowances,
not an independently randomized trial. Never add its costs to primary spending.

## Metrics, accounting and predictions

Report both modes separately (accepted/3) and all six together, along with:
- Structural validity, faithfulness, search and full Lean acceptance.
- Actual new calls/seeds, failures, output caps, and stop reasons.
- Input, output including thinking, total tokens, and measured times.
- Cumulative costs including each reused initial call once.
- Incremental costs newly incurred for this fresh arm.
- The secondary historical-call-cap results and costs, clearly labelled.

Initial costs remain 6,936 input + 9,378 output = 16,314 tokens. When combining
arms, count those shared initial calls once; do not count derived prefix costs
as new spending. Preserve every failed call and any known partial usage.

Also report project-aligned mean output tokens per trajectory and mean utility:
100 * accepted_fraction - 0.5 * mean_cumulative_output_tokens / 1000.
A lower-cost zero-success result is not a successful solver.

Before generation, predict:
- At least one thinking trajectory will be accepted under the full fresh policy.
- At least four of six final fresh statements will be structurally valid.
- The historical-call-cap fresh view will use fewer cumulative input+output
  tokens than the repair arm's 29,760.

Predictions are descriptive hypotheses, not stopping rules. Do not change prompts,
seeds, limits or acceptance after inspecting fresh results.

## Validation and provenance

Validate all six initial raw artifacts, source/configuration/model fingerprints
and recomputed guard findings before any inference. Compare all planned requests
to their actual originals, allowing only the registered seed change. Run focused
CPU controls for seed schedule, feedback absence, stopping, incomplete/unknown
usage, provenance, cumulative/new cost and historical-prefix accounting.

Commit implementation, tests and this design. Then freeze source/input hashes,
initial artifacts, historical repair results, model identity, trial IDs and
seeds in protocol.json and commit it before new model calls.

Run from side/bipartite_matching:

```bash
.venv/bin/python scripts/run_statement_resample_comparison.py --protocol experiments/weak_duality_fresh_resample_v1/protocol.json
```

Raw requests, responses, thinking, candidates and diagnostics remain in ignored
runs; tracked English results retain costs, hashes and compact evidence. Exact
continuation requires the original raw archive, not only a fresh Git checkout.
Existing IDs cannot be overwritten. Commit coherent results on codex/side-work;
preserve sibling files and do not push.

## Scope of the conclusion

One repeatedly tuned theorem, one small model and three initial decoding seeds
per mode provide development evidence. The initial output cohort is deliberately
shared, not a fresh held-out sample. Prior repair outcomes informed the choice
of this control and secondary call caps. Neither a positive nor a negative
result establishes broad superiority.

The comparison tests whether fresh opportunities can match the observed repair
success/cost in this setting. It does not prove the general Konig theorem,
measure broad theorem-solving capability, or establish that every semantic
translation error can be detected without a reference.
