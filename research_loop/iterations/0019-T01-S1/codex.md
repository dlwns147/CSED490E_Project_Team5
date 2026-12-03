I reviewed the claim ledger, the rejected diagnostic, and the existing loader. The immediate uncertainty is whether the stored MathConstruct attempts support the proposed termination-matched comparison at all; the loader demonstrably discards information needed to answer that question. I recommend one bounded, zero-GPU feasibility diagnostic before another statistical registration, with no claim about reinforcement-learning benefit. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] [OBS:~/SJ/POSTECH/nlp/poc/discord.py]

## Ranked proposal 1 — Can the stored panel support termination matching?

**Part B: reinforcement learning; standard no-check setting.** This diagnostic examines existing records. It introduces neither a reward nor an answer-selection method.

### 1. Target question and scope

The primary target is **C-0080 (availability of termination, token and session-lineage fields)**. Its answer determines whether the planned tests of **C-0073 (termination explains the shortness signal)**, **C-0075 (evaluation and accounting artifacts)** and the information premise of **C-0071 (correctness-aligned reward transfer)** are executable. [OBS:knowledge/claims.jsonl]

The prior **E-0040 (stored-attempt trace-discrimination experiment)** loader overwrites repeated instance–seed keys, converts missing MathConstruct output-token counts to zero, and reduces the finish field to a submitted/not-submitted Boolean. These are verified code behaviors; they do not establish that the underlying records actually contain duplicates or missing values. [OBS:~/SJ/POSTECH/nlp/poc/discord.py]

This proposal addresses record feasibility only. It does not repeat the Euler selector, shortcut-mode or provenance-censoring investigations assigned to other threads.

### 2. Smallest setup and measurements

Claude should inspect the frozen MathConstruct OWN-EF panel—the stored inference recipe represented by `tirsubf_OWN_mcong_medium_s{1..12}.jsonl`—plus its task manifest, generation configuration and session records. The previous synthesis describes 276 instances and 12 inference seeds; those are expected manifest dimensions, not newly verified counts. [OBS:prev/synthesis.md]

Use a new strict reader, proposed at `poc/t01_fields.py`; do not call the old loader. The proposed reader should produce:

| Record component | Required diagnostic output |
|---|---|
| Identity | File hashes, expected versus observed instance–seed keys, missing keys, byte-identical duplicates and conflicting duplicates. |
| Generated length | Presence, type and validity of `out_tokens`; distinguish missing values from genuine zero. |
| Termination | Exact stored finish values, explicit truncation status and recorded failure categories, retaining “unknown” separately. |
| Execution conditions | Checkpoint identity, model size, recipe, reasoning effort and tool budget, with the source of each value. |
| Session lineage | Evidence that attempts began in separate sessions; identify continuations and unresolved lineage. |
| Evaluation evidence | Availability of the exact problem statement, final answer, recorded correctness and grader version. Do not create or revise labels. |
| Other traces | Availability of tool-call counts, token log probabilities or logits, and execution logs; absence is reported explicitly. |
| Accounting | Availability and definitions of every charged token component, including retries and failed work. |

Run-level metadata may supply a field only when an explicit mapping connects that metadata to the particular row. Neither a seed filename nor a normal-looking finish value establishes independent sessions or absence of truncation. [INFER]

The full mirror is identified in `context/code_pointers.md` as `/NAS/SJ/POSTECH/nlp/results/x44`, unavailable from the supplied workspace. Consequently, this answer does not assert that the required fields exist. [OBS:context/code_pointers.md]

### 3. Mathematical definition and competing predictions

For attempt \(j\) on instance \(i\), define a metadata-eligibility indicator

\[
A_{ij}
=
1\{\text{unique identity, valid length, documented termination,
execution conditions and lineage}\}.
\]

Define the matching key

\[
K_{ij}
=
(i,\text{exact finish},\text{truncation},
\text{recorded failure category},\text{execution conditions}).
\]

Missing failure categories remain explicitly unknown; any subsequent scientific claim must be limited to the observed controls. Missing exact finish, truncation or lineage cannot silently become a valid matching value. [INFER]

A candidate pair exists only when two eligible attempts share \(K\) and have documented separate session starts. Pair construction must not consult correctness, answer agreement or which attempt is shorter. This makes the feasibility population independent of the outcome being investigated. [INFER]

| Competing explanation for the current uncertainty | Predicted census result | Consequence |
|---|---|---|
| The old loader loses information that remains recoverable in raw records. | Required fields can be recovered with documented row-level mappings, and candidate matched pairs exist. | The matched diagnostic is technically feasible on the resulting manifest. |
| The necessary information was never retained or cannot be linked reliably. | Required fields remain unknown, or candidate matched pairs cannot be established. | The proposed matched endpoint is infeasible on those records. |
| Information is available only for a restricted subset. | A nonempty eligible subset exists, with explicit exclusions elsewhere. | Only a subset-scoped diagnostic can be considered; full-panel conclusions remain unsupported. |

These alternatives predict different observable record structures. None predicts the sign of the validated shortness effect. [INFER]

### 4. Known-answer sanity check

Before reading the real panel, Claude should test the reader on a hand-specified fixture containing:

- An identical duplicate and a conflicting duplicate.
- A missing token count and a genuine zero-token count.
- Distinct finish strings that the old Boolean conversion would collapse.
- Unknown truncation and an explicitly truncated attempt.
- Different seed identifiers belonging to one continued session.
- A run-metadata mapping that applies to only part of a file.
- Matching and nonmatching execution conditions.

The expected census and eligible-pair list must be specified directly in the fixture. Every output must match exactly; changing correctness labels must leave the metadata-eligible pair list unchanged. A failed check stops real-data execution.

### 5. Power, accuracy and utility

**No effect-size test is authorized by this census.** It enumerates a fixed record inventory rather than estimating a correctness effect, so a minimum detectable effect is not applicable to its primary endpoint. In particular, counting many overlapping pairs cannot establish statistical power. [INFER]

Before a subsequent matched-effect run, Claude must compute

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n
\]

for the actual registered estimator using a bootstrap that resamples whole source-problem clusters. The planning effect must be declared separately, and the run must be redesigned if its MDE exceeds that effect. No numerical MDE is available from this review.

The next registration must also repair the previous proposal’s unresolved-label bounds and permutation assumptions. Its median-based label assignments were not established as extrema, and independently permuting attempts within strata does not automatically preserve dependence across instances of one source problem. [OBS:prev/decision.yaml]

This census produces no new accuracy or utility estimate. Its report should state both as **not evaluated**, and separately state whether the evidence needed to compute accuracy, fully charged tokens and \(U=100\,acc-0.5\,ktok\) is available. Missing costs must never become zero costs.

### 6. Cost and execution boundary

**Estimated GPU cost: 0 GPU-hours.** Proposed resource limit: two CPU-hours, excluding queue time, with no generation, training, checker execution or relabeling. This is a planning cap, not measured throughput. [SPEC]

Claude writes and executes the reader after registration and review. Retain the manifest, census, fixture results, code hash and execution log. Budget exhaustion yields a partial inventory and an infeasible-as-run outcome, rather than a claim that the records lack the required information.

Use a fresh experiment identifier. **E-0049 is already the main thread’s active experiment**, while the previous T01 synthesis reused that identifier for its rejected matched test; the existing lock must not be interpreted as approval of the T01 proposal. [OBS:STATE.yaml] [OBS:knowledge/prereg_locks.jsonl] [OBS:prev/synthesis.md]

### 7. Outcomes, ledger changes and next stage

| Outcome | Ledger consequence | Next stage |
|---|---|---|
| Required records support matched pairs. | Answer C-0080 positively for the exact frozen manifest; retain the scientific hypotheses as hypothesized. | S1: finish the validated endpoint and its computed power gate. |
| Required records support only a subset. | Record the supported scope and exclusions under C-0080; do not generalize to the original panel. | S1: assess whether the restricted population answers a useful question. |
| Required metadata are demonstrably absent or unresolvable. | Answer C-0080 negatively for this stored panel; do not refute C-0073 or C-0071. | S1: identify a recoverable panel before designing further inference. |
| Reader checks fail or the resource cap interrupts inspection. | Record instrument failure or incomplete inspection, not scientific falsification. | S1: repair the specific failure. |

No graveyard entry is revived, no new claim identifier is needed, and no training benefit is inferred.

## Why the top proposal beats the others

A reward-covariance census or gradient experiment would still depend on trustworthy execution histories, labels and costs. The proposed inventory resolves a concrete prerequisite without importing the rejected diagnostic’s invalid bounds or power assumptions. Its value is that it can produce a definitive record-feasibility answer at zero GPU cost; if feasibility passes, the next iteration can address one statistical endpoint rather than reopening the entire design. [INFER]