# Frozen preservation guidance: new-seed paired replication

Registered date: 2026-12-04 (Asia/Seoul).
Classification: prospective seed-robustness replication on known development tasks.
No training or fine-tuning.

## Question and boundary

Does the observed preservation-guidance result survive different generation seeds
when both prompt variants are run again under matched settings?

The preceding study found original one-shot success 3/18 at 50,775 input+output
tokens and preservation success 2/18 at 50,307. Guidance gained two cases and
lost all three original successes. Its wording was informed by development
failures. This replication freezes that wording; it does not tune it again or
test unseen theorem families. The model must translate the actual task, after
which Python searches for a proof and Lean verifies it.

## Tasks, arms and execution order

Use exactly the existing three tasks in this order:

1. submatching_projections: preserve the subset matching's two endpoint-count
   equalities under matching and subset assumptions.
2. submatching_cover_bound: bound a submatching's size by a cover of the ambient
   graph, retaining both matching membership and subset assumptions.
3. expanded_left_cover_bound: retain the matching and original cover and the
   left-cover inclusion when proving the enlarged-cover bound.

Two new one-shot arms are one_shot and preservation_guide. There are no retained
outcomes in the primary comparison. For each task, use seeds 3, 4, 5 in that
order and cheap then think mode. This makes eighteen paired conditions and
thirty-six new model calls. Seeds 3/4/5 were absent from the prior relevant
generation artifacts when selected.

Within each pair, run baseline then guide if
(task_index + seed_index + mode_index) is even, and guide then baseline otherwise.
Indices are zero-based. This counterbalances which arm runs first: nine pairs
each. Run both arms regardless of the first outcome. A successful first arm does
not terminate the second. Do not stop early for apparent method superiority.

IDs are kprv1-{sp,sc,ec}-{cheap,think}-s{3,4,5}-{base,guide}.
Every ID must be unused. Existing artifacts cannot be overwritten.

## Exactly fixed intervention and settings

Use the unchanged bytes of prompts/statement_preservation_v1.txt
(SHA-256 180b176a0410c173c1c96ff15eeefd46b106c57ec4d70812382074cc730e67ea).
The guide is the same common object/assumption/conclusion preservation checklist
for every task. Its input cost is charged. The baseline has no appendix.
Neither arm gets worked examples, reference answers, semantic errors, structural
feedback, grammar-formatting calls, repairs or additional samples.

Use qwen3:4b-q4_K_M, digest
2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0,
Ollama 0.40.19, official raw template, context 16384, temperature 0.6,
top_p 0.95, top_k 20 and keep_alive 0. Cheap output cap is 2048; thinking
cap is 8192 including thinking. Per-call timeout is 1800 seconds.

Each arm has eighteen calls and 92,160 maximum output tokens. Combined maximum:
36 calls and 184,320 output tokens. Maximum output allowance is matched; actual
input+output use is measured, not forced equal. Preserve all failures, thinking,
capped output and any known partial usage. Unknown costs remain unknown.

For each new baseline, reconstruct the retained request for the same task/mode
and old seed equal to new seed minus three. Prove exact request equality after
changing only options.seed. Then prove the paired guide changes only the
registered appendix in the user prompt, preserving system text and all other
request fields. Register all 36 canonical request hashes before inference and
check actual requests against them afterward. Same seeds under different
prompts do not imply identical random token draws.

## Unchanged correctness gates

Preserve v2 language/schema, parser, task definitions, unused_symbols_v2 audit,
actual-response binding, mathematical rules, symbolic search, certificate
checker, deterministic exporter and the full Lean audit. Search limits remain
5000 bindings, 128 facts, 20 rounds and ten seconds.

The conservative reference-based faithfulness audit is offline evaluation
assistance. It is neither sent to the model nor a general semantic-equivalence
oracle. Some mathematically valid reformulations remain unsupported. Do not
relax this contract after outcomes, silently repair statements, or substitute
human references for failed model outputs.

Success requires a faithful actual model statement, searched certificate,
exact-target Lean acceptance, independent kernel replay and the allowed axioms
under Basic-only imports. Human controls are historical backend evidence, not
new model successes. General Konig remains pending.

## Registration, failure handling and evidence

Commit the runner, focused CPU tests and this protocol before inference.
Record exact current source, task, reference request and model hashes plus
planned requests and commit protocol.json before generation.

The prior preservation runner was hardened after its result commit. Freeze the
current versions for this replication; do not rewrite the old protocol or
claim that its current source bytes produced its old results.

On infrastructure/API/request-audit failure, preserve raw artifacts and known
usage and halt before further calls. An infrastructure status returned by the
verification pipeline also halts after saving the charged row. Ordinary
translation/faithfulness/search/proof failures count without retries.
No hidden rerun or adaptive additional seed is authorized by this registration.

Save all prompts, responses, thinking, usage, candidates, stage reports,
certificates and Lean evidence locally. Commit compact results, final candidate
snapshots and successful proof evidence. Full model archives remain ignored.

## Endpoints and predictions

Primary endpoints are exact success /18 for each arm and complete input/output
and total tokens across all eighteen attempts. Also report /9 per mode, /6 per
task, paired gains/losses/shared successes/shared failures, stage acceptance,
actual call counts, model time and verification time. Inspect exact candidate
hash repetition within task/mode/arm as descriptive output diversity.

Predictions frozen before outputs:

1. Guided exact success is no greater than baseline exact success in the new
   eighteen pairs.
2. Guided cheap success remains zero of nine.

There is no directional total-cost prediction: added input is certain, while
output changes were variable. Report the observed cost delta even if it
contradicts a favorable interpretation. Retain refuted predictions.

A secondary descriptive table combines seeds 0-5 using the original 36 rows
plus these 36 distinct calls: 36 outcomes per arm, not 36 independent tasks.
Keep original and replication tables separate before pooling. The original
guide was designed after prior failures, so pooled results are developmental.
Do not count historical spending as new spending or duplicate shared calls.

The earlier repair/resampling policies have additional call opportunities and
are not matched-budget controls here. A combined-prompt solver would require
its own policy, budget and reference-free selection rule; the union of stored
successes is not such a solver. No new prompt or selector is tested here.

## Decision after completion

Preserve this finite result regardless of outcome. Assess whether the prior
ordering and failure patterns recur; do not promote an arm merely for reducing
cost while losing accuracy. Independently selected theorem families are needed
for broader claims. Write documentation in English and explain steps in Korean.
Commit coherent work on codex/side-work; do not push without a new request.
