# Weak Duality: First Local Model Experiment

Date: 2026-11-29 (Asia/Seoul).

**Outcome:** neither of the two unassisted model attempts produced a verified
proof. Cheap mode produced a syntactically invalid, unfinished candidate; think
mode exhausted its output budget without producing a final proof body.
The existing reference proof passed the identical target and kernel audit.

This is one development theorem with one seed per condition, not a benchmark
success-rate estimate. It is a completed experiment with unsuccessful model
outcomes.

## 1. Understand and fix the target

Weak duality says that every matching M is no larger than every vertex cover
(CL, CR):

`M.card ≤ CL.card + CR.card`.

The graph is an arbitrary finite edge set. No maximality, minimality, or numerical
example is assumed. The matching contains graph edges and has injective endpoint
projections. The cover touches every graph edge.

The [walkthrough](WEAK_DUALITY_WALKTHROUGH.md) explains the partition proof and its
Lean correspondence. The tutorial contains excerpts from the pre-existing
reference proof; it was not supplied to the model.

## 2. Freeze the experiment before generation

The [protocol](../experiments/weak_duality_v1/protocol.json) was written before
either generation. It fixes the exact declaration, source commit and hashes,
model identity, configuration, two trials, and stopping rule.

- Source commit: `b15085f`.
- Lean 4.15.0; all nine dependency revisions verified.
- Mathlib: `9837ca9d65d9de6fad1ef4381750ca688774e608`.
- Model: original hybrid `qwen3:4b-q4_K_M`, Q4_K_M.
- Model digest: `2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0`.
- Runtime: local Ollama 0.40.19 on the existing RTX 4070 SUPER.
- Both trials: seed 0, temperature 0.6, top_p 0.95, top_k 20, context 16,384.
- Cheap output cap: 2,048 tokens. Think output cap: 8,192 tokens.

Both prompts contained the same Basic definitions and frozen declaration.
They contained no reference proof, proof outline, compiler feedback, or retrieved
domain lemma. The Qwen assistant prefix differed to select the requested mode.
The Basic module imports only generic finite-set material.

The stopping rule was exactly one independent generation per mode, followed by
checking each extracted candidate unchanged. No retries, repairs, or manually
substituted proofs were used. Source hashes were checked again after the runs;
the frozen inputs were unchanged.

## 3. Generate proof bodies

| Condition | Input tokens | Output tokens | Request wall time | Generation outcome |
| --- | ---: | ---: | ---: | --- |
| cheap, seed 0 | 733 | 325 | 7.045 s | Candidate extracted; normal stop |
| think, seed 0 | 729 | 8,192 | 79.371 s | Token limit reached; no final answer |

Token figures are reported by Ollama. Output cost includes the reported thinking
generation, not only visible proof text. Each request also included model-loading
time: approximately 4.107 seconds for cheap and 3.724 seconds for think.

Cheap output contained 614 answer characters. Think output contained 30,124
characters in the runtime's thinking field and zero characters in the final
response field. Its `done_reason` was `length`. Thus no candidate proof was
available for Lean; it was not reported as a Lean rejection.

## 4. Check the actual generated output

### Cheap candidate

The [exact candidate](../experiments/weak_duality_v1/cheap.candidate.leanproof)
was submitted unchanged to the isolated checker.

Result: **PARSE_REJECTED**, after 3.549 seconds. The diagnostic was:

```text
PROOF_AUDIT_REJECTED /input/body.leanproof:3:15: unknown tactic
```

The third line uses `cases hM with hM1 hM2 hM3`, which is not the required
Lean 4 branch syntax. The source also repeats cover facts without completing the
counting argument and ends in an unfinished expression containing `sorry`.

The actual run stopped at full-term parsing. It did not reach elaboration or
kernel replay, so the record does not claim that those later stages ran.
Even a syntactically valid unfinished proof would not satisfy the axiom audit.

The [check report](../experiments/weak_duality_v1/cheap.check.json) preserves the
diagnostic and hashes.

### Think attempt

Result: **generation failed at the token limit**. There was no extracted
candidate and no Lean check. A longer budget or a more guided prompt might
behave differently; this run does not settle that question.

### Verifier positive control

After both model attempts finished, the pre-existing reference proof was checked
as a separate positive control. No additional model query was made.

Result: **ACCEPTED**, after 4.006 seconds. Parsing, elaboration, exact-type
comparison, independent kernel replay, and axiom auditing all passed.
Dependencies were limited to `propext`, `Quot.sound`, and
`Classical.choice`.

The [reference control report](../experiments/weak_duality_v1/reference.check.json)
is explicitly excluded from the model-success count. It demonstrates that the
specified theorem and working reference are accepted by this verification path.

## 5. Account for successes, failures, and costs

- Distinct theorem tasks: 1.
- Model generation attempts: 2.
- Verified model proofs: **0**.
- Total reported input tokens: 1,462.
- Total reported output tokens: **8,517**.
- Sum of generation request wall times: 86.416 seconds.
- Sum of generation pipeline times, including setup: 86.440 seconds.
- Model-candidate checking time: 3.549 seconds.
- Sum of model-generation pipeline and checking stages: **89.989 seconds**.
- Additional reference-control check: 4.006 seconds, with no model tokens.

These are summed measured stage times, not the total elapsed experiment time.
Cheap verification overlapped think generation; human analysis and documentation
are excluded. The two modes also have different output caps, so this comparison
does not isolate the effect of thinking alone.

All costs of the unsuccessful attempts are retained. No cost-per-success value
is reported because the number of verified model proofs is zero.

## 6. What to investigate next

The observed obstacles differ: cheap mode failed to form a valid Lean proof;
think mode spent its entire budget before producing a final proof. Neither
outcome refutes the mathematical theorem.

A useful next experiment is a separately labelled **proof-hint-assisted**
condition:

1. Supply the partition into left-covered and remaining matching edges.
2. Give the signatures of a small, declared set of generic finite-set lemmas.
3. Ask the model to fill the injectivity and inclusion steps.
4. Allow a fixed number of compiler-feedback repairs, counting every attempt.
5. Compare against these unchanged unassisted results.

This proposal has not been run here. It is different from giving the model a
complete reference proof. The user's combinatorial-optimization knowledge can
contribute by choosing the decomposition, identifying the needed invariants, and
classifying mathematical versus Lean-library errors.

## Artifacts and reproduction

The [machine-readable results](../experiments/weak_duality_v1/results.json)
record raw-artifact hashes and costs. Full local requests, responses, thinking,
and metadata remain in Git-ignored paths:

- `runs/proofs/wd-v1-cheap-s0/`
- `runs/proofs/wd-v1-cheap-s0-check/`
- `runs/proofs/wd-v1-think-s0/`
- `runs/proofs/wd-v1-reference-control/`

The committed experiment bundle contains the protocol, result summary, exact
failed cheap candidate, and both actual checker reports. A failed candidate is
evidence, not a trusted library theorem.

From the experiment root, using fresh run IDs:

```bash
source .venv/bin/activate
python scripts/proof_model.py --task weak_duality --mode cheap --seed 0 --run-id wd-repeat-cheap-s0
python scripts/proof_model.py --task weak_duality --mode think --seed 0 --run-id wd-repeat-think-s0
```

For any generation that actually creates `candidate.leanproof`, submit that file
to `scripts/proof_check.py check --task weak_duality --source ... --run-id ...`.
Do not create a proof file for a failed generation by copying the reference.
Existing run IDs are deliberately refused. Matching a seed and configuration
does not guarantee bitwise-identical GPU inference across environments.
