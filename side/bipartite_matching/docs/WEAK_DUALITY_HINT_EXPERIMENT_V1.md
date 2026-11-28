# Weak Duality with a Partition Hint: Experiment V1

Date: 2026-11-29 (Asia/Seoul).

**Result:** both hinted attempts produced candidate proof bodies, but both failed
Lean parsing. Verified model proofs remained **0 out of 2 attempts**. Compared
with the unassisted experiment, think mode now produced a final answer before
its token limit. Total output tokens fell by 830 (9.75%), while input tokens
increased by 442 (30.23%). These observations do not establish an improvement
in verified correctness.

## 1. Add mathematical guidance

The [exact hint](../prompts/weak_duality_partition_hint.txt) is an 885-byte English
outline. It describes the following argument:

1. Partition M into ML, whose left endpoints belong to CL, and MR, the remaining
   matching edges.
2. The left projection injects ML into CL, giving |ML| <= |CL|.
3. Every edge in MR belongs to E, so the cover condition forces its right
   endpoint into CR. The right projection injects MR into CR.
4. Add the two bounds and use |M| = |ML| + |MR|.

This supplies the proof strategy. The model must still formalize it in Lean.
No Lean proof skeleton, completed reference proof, library-lemma name, or compiler
feedback was included. The [mathematical walkthrough](WEAK_DUALITY_WALKTHROUGH.md)
remains separate teaching material.

The generation tool now accepts `--hint-file`. It stores the exact bytes in each
run's `hint.txt` and records the source, hash, and assistance condition. The
original no-hint prompt remains byte-identical. Nineteen no-GPU generation tests
passed, including prompt preservation, hint inclusion, hash/snapshot retention,
invalid-input rejection, unchanged budgets, and truncated-generation accounting.

## 2. Freeze a comparison with the previous run

The [protocol](../experiments/weak_duality_hint_v1/protocol.json) was saved before
either generation. The source revision is `a5c8d6f`.

The task and all inference/verification settings match the
[unassisted experiment](WEAK_DUALITY_EXPERIMENT_V1.md):

- Exact `weak_duality` declaration and Basic-only imports.
- Lean 4.15.0 and Mathlib revision
  `9837ca9d65d9de6fad1ef4381750ca688774e608`.
- Local original hybrid `qwen3:4b-q4_K_M`, Q4_K_M, digest
  `2bfd38a7daaf4b1037efe517ccb73d1a3bbd4822cf89f1a82be1569050a114e0`.
- Ollama 0.40.19, seed 0, temperature 0.6, top_p 0.95, top_k 20.
- Context 16,384; output caps 2,048 for cheap and 8,192 for think.
- System message, raw Qwen formatting, checker limits, exact-type audit, and
  permitted foundational axioms.

After generation, each actual API request was compared with its corresponding
baseline request. All fields except the prompt were identical. Removing the
single labelled hint block restored the exact baseline prompt. Source and hint
hashes also matched their frozen values.

The stopping rule was one independent generation per mode, checking each
extracted body unchanged. No retries, manual proof edits, increased budgets, or
reference substitution were performed.

## 3. Generate and account for tokens

| Mode | Assistance | Input tokens | Output tokens | Request time | Completion |
| --- | --- | ---: | ---: | ---: | --- |
| cheap | None, previous | 733 | 325 | 7.045 s | Candidate produced |
| cheap | Partition hint | 954 | 329 | 6.798 s | Candidate produced |
| think | None, previous | 729 | 8,192 | 79.371 s | Token limit; no final answer |
| think | Partition hint | 950 | 7,358 | 71.143 s | Candidate produced; normal stop |

The hint adds 221 input tokens per request. Cheap output increases by 4 tokens.
Think output decreases by 834 tokens and now includes a final proof body.

Ollama reported 886 final-answer characters and 22,683 thinking-field characters
for the hinted think trial. Output token totals retain the runtime-reported
thinking cost; they are not merely a count of visible Lean proof tokens.

Request time includes model loading and response handling. Loading took about
3.800 seconds for hinted cheap and 3.396 seconds for hinted think. Timing
differences should not be attributed solely to the hint.

## 4. Verify the exact candidates

Both extracted candidates were sent unchanged to the same isolated Lean checker.

### Cheap: partition visible, syntax rejected

The [cheap candidate](../experiments/weak_duality_hint_v1/cheap.candidate.leanproof)
introduces ML and MR, asserts a partition/cardinality relation, and attempts the
two cardinality bounds. This differs from the repeated cover statements in the
previous cheap output.

Actual outcome: **PARSE_REJECTED**. The checker reported:

```text
/input/body.leanproof:5:21: expected '|'
```

The corresponding source line is:

```lean
have h1 : ML ∪ MR = m, by simp [ML, MR]
```

This is not valid Lean 4 proof syntax. The generated file stopped at parsing;
elaboration and kernel replay did not run. The visible resemblance to the hint
is an observation about the output, not a verified mathematical result.

### Think: final answer produced, syntax rejected

The [think candidate](../experiments/weak_duality_hint_v1/think.candidate.leanproof)
uses two filters and tries to bound their cardinalities, following the outline.
Unlike the baseline think attempt, it supplies a complete final response field.

Actual outcome: **PARSE_REJECTED**. The checker reported:

```text
/input/body.leanproof:2:25: expected '↦', '=>'
```

The corresponding source line uses comma-style lambda syntax:

```lean
let ML := M.filter (λ e, e.1 ∈ CL),
```

The parser requires Lean 4 lambda syntax at this location. No edited version
was submitted. Fixing a syntax error alone would not establish that subsequent
types, library applications, or the completed argument are correct.

### Acceptance policy

Acceptance still requires one complete proof term, successful elaboration of the
fixed declaration, independent kernel replay, and the axiom audit. Neither model
candidate reached those later stages. The previous accepted reference control is
still relevant because the target and checker sources are unchanged, but it was
not rerun or counted as a model result in this experiment.

The exact diagnostics and source hashes are preserved in
[cheap.check.json](../experiments/weak_duality_hint_v1/cheap.check.json) and
[think.check.json](../experiments/weak_duality_hint_v1/think.check.json).

## 5. Compare total cost and correctness

| Quantity | No hint | Partition hint | Change |
| --- | ---: | ---: | ---: |
| Model attempts | 2 | 2 | Same |
| Verified model proofs | 0 | 0 | Same |
| Reported input tokens | 1,462 | 1,904 | +442 (+30.23%) |
| Reported output tokens | 8,517 | 7,687 | -830 (-9.75%) |
| Summed generation request time | 86.416 s | 77.941 s | -8.475 s |
| Summed candidate-checking time | 3.549 s | 5.516 s | +1.967 s |
| Summed generation pipeline plus checking | 89.989 s | 83.481 s | -6.508 s |

This time comparison excludes the previous reference-control run. The extra
checking time in the hinted condition includes checking the newly produced think
candidate; there was no think candidate to check in the baseline.

Stage times are summed measurements, not total experiment elapsed time. Cheap
checking overlapped think generation in both experiments. Human/assistant hint
authoring, source changes, tests, and analysis are excluded. Input and output
tokens are reported separately; their resource costs are not assumed equal.

Across both historical experiments, four model attempts used 3,366 reported
input tokens and 16,204 output tokens. All attempts remain in the record.
Because no verified model proof was obtained, cost per verified success is
undefined.

## 6. Interpret the observation

The hint appears in the structure of both generated candidates. Think mode
reaches a final answer with fewer output tokens. However, the correctness result
is unchanged: both attempts fail at syntax.

This is one familiar theorem and one seed per condition. It supports a small
development observation, not a general claim that hints improve accuracy,
reduce total research cost, or make thinking mode more efficient.

The next distinct experiment could provide bounded Lean compiler feedback, or a
small target-independent example of valid Lean 4 syntax. The partition hint and
all budgets should remain fixed, and any additional assistance or repair cost
must be labelled and counted. That repair experiment has not been run here.

## Reproduce and inspect

Use a new run ID for every attempt:

```bash
source .venv/bin/activate
python scripts/proof_model.py --task weak_duality --mode cheap --seed 0 --hint-file prompts/weak_duality_partition_hint.txt --run-id wd-hint-repeat-cheap-s0
python scripts/proof_check.py check --task weak_duality --source runs/proofs/wd-hint-repeat-cheap-s0/candidate.leanproof --run-id wd-hint-repeat-cheap-s0-check
```

For think mode, change the mode and use distinct run IDs. Only invoke the checker
when a candidate file was actually created. Existing run IDs are refused.

The committed [results](../experiments/weak_duality_hint_v1/results.json) include
paired deltas, artifact hashes, and the request-equivalence checks. Full raw
requests, responses/thinking, hint snapshots, and metadata remain locally under:

- `runs/proofs/wd-hint-v1-cheap-s0/`
- `runs/proofs/wd-hint-v1-cheap-s0-check/`
- `runs/proofs/wd-hint-v1-think-s0/`
- `runs/proofs/wd-hint-v1-think-s0-check/`

The committed candidate files are exact failed model outputs, not additions to
the trusted Lean theorem library.
