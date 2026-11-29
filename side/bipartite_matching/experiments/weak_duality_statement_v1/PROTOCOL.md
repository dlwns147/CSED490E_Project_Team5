# Weak-Duality Statement Translation Pilot v1

Registered before model generation on 2026-11-29 (Asia/Seoul).
The implementation commit and hashes are recorded in protocol.json before calls.

## Question and scope

Can the pinned local model translate an English matching theorem into a faithful
declarative statement which the existing symbolic backend proves and Lean accepts?
Does real grammar-constrained reformatting plus structural feedback make this
interface work where whole-proof generation failed?

This is a development integration pilot on one known theorem, not a held-out
benchmark, a new mathematical discovery, or evidence of broad method superiority.
One paired seed per mode is intentionally insufficient for a positive research
claim under PROJECT.md's three-seed policy. A later confirmation must preregister
at least three seeds and a broader set of original task statements.

## Fixed inputs and acceptance

- Task: statements/weak_duality.txt. The model sees definitions and the English
  theorem, not the audited JSON answer, reference proof, Lean target, partition
  hint, proof-plan language, search results, or faithfulness mismatch messages.
- Model and runtime: the existing configs/model-lock.json and configs/model.json;
  Qwen3 4B Q4_K_M and the pinned lab-local Ollama with official raw Qwen3 template.
- Free draft: seed 0, temperature 0.6, top_p 0.95, top_k 20, context 16384.
  Cheap draft: 2048 output tokens; thinking draft: 8192 output tokens.
- Formatter: a second real model call, nonthinking, temperature 0, cap 1024,
  same seed/model/context, supplied the actual complete draft and generic JSON
  schema through Ollama's format field. All calls and tokens count.
- JSON schema constrains syntax, types and predicate choices, not the answer.
  Wrong goals, missing premises, and extra premises remain representable.
- Structural feedback is capped at 2,200 UTF-8 bytes, with marked 1,400-byte
  candidate and 500-byte diagnostic excerpts. A full draft above 4,096 bytes
  stops before formatting; it is not silently truncated.
- Structural validation: strict data-only JSON; finite size, identifier/type,
  reference, and field checks; no already-assumed goal. Feedback comes only from
  this guard. It never consults the reference.
- Faithfulness: a separate, offline, conservative canonical agreement test
  accepting alpha-renaming, order changes, and commutation of cover-cardinality
  addition. It rejects extra premises and unsupported equivalent encodings.
  Persist this verdict before proof search. It is not a general semantic oracle.
- Search: same 13 typed rules and four membership-filter constructions as the
  prior CPU control; 5000 attempted bindings, 128 new facts, 20 rounds, 10 seconds.
  Compile the actual accepted model statement to roots/goal. No reference fallback.
- Certificate checking, deterministic export, full-term parsing, fixed declaration,
  Basic-only imports, isolated Lean and independent kernel/axiom audit unchanged.
- Success requires actual model lineage AND faithful translation AND Lean ACCEPTED.

## Four independent trajectories and budgets

| ID prefix | Draft mode | Grammar formatting | Structural repairs |
| --- | --- | --- | --- |
| wd-stmt-v1-free-cheap-s0 | cheap | No | 0 |
| wd-stmt-v1-free-think-s0 | think | No | 0 |
| wd-stmt-v1-grammar-cheap-s0 | cheap | Yes | At most 2 |
| wd-stmt-v1-grammar-think-s0 | think | Yes | At most 2 |

Each trajectory generates its own initial draft. No outputs or token counts are
shared across arms. Stop after the first structurally valid candidate even if
offline faithfulness subsequently fails. Incomplete drafts do not become proofs
or get silently recovered from thinking. Infrastructure failures remain recorded;
they do not justify unregistered retries. Maximum 14 calls across this pilot.
At the output caps this is at most 47,104 generated tokens, including formatters.
A per-call wall timeout of 1800 seconds is an infrastructure limit, not free cost.

This bundled grammar+repair arm cannot isolate the effect of grammar from repair.
If a formatter succeeds without repairs, that observation can be reported;
otherwise a separate ablation is required to attribute a gain.

## Predictions and decision rule

Development predictions, recorded before generation:
- At least 2 of 4 trajectories will be structurally valid.
- At least 1 of 2 grammar trajectories will be faithful and Lean accepted.
- Any faithful translation will reach the exact goal within the frozen search
  budget and pass the unchanged Lean gate.
- If no faithful model translation is obtained, classify the failure by stage
  and plan a separately versioned interface change; do not loosen faithfulness
  or substitute the reference during this pilot.

Passing the pilot establishes that the full model-to-Lean connection works on
weak duality. It does not establish cheaper general theorem proving.

## Controls and accounting

Before generation, run structural/mutation/lineage unit tests and the unchanged
search/plan unit tests. An explicitly human-reference input control must compile to
the search context and pass Lean; it is excluded from model success counts.

Report per trajectory: calls, all input/output tokens (including thinking and
formatter/repair calls), completeness of usage, stage outcomes, search attempts,
plan size, and generation/search/verification time. Missing usage is unknown,
never zero. Preserve raw failures locally under ignored runs/.

Historical direct Lean, hint/repair, and whole-plan JSON experiments are
development baselines with different prompts/interfaces and adaptive versions.
Compare observed totals transparently; do not call this a controlled causal
comparison. Prior CPU-only success has zero model tokens and remains a control.

Keep small aggregate results and hashes in Git; keep raw model responses, model
weights, and generated run artifacts ignored.
