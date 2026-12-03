I reviewed both proposals against the claim ledger, the previous rejection, and the stored-attempt loader. B is more useful for the immediate next step because it isolates record feasibility without claiming that the unresolved statistical test is ready. A preserves useful follow-up ideas, but its label bounds and proposed gradient-model discrimination cannot support the stated conclusions as written. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:prev/decision.yaml] [INFER]

## Candidate A

### Fatal flaws

**1. The proposed “extreme assignments” do not define valid label bounds.** A proposes assigning unresolved labels “all favouring shorter” and “all favouring longer,” then using those results to validate the matched shorter-attempt correctness rate. An attempt can be the longer member of one pair and the shorter member of another, so pairwise favorable assignments need not correspond to consistent attempt-level labels. Relabeling also changes which pairs contain exactly one correct attempt, each instance’s denominator, and which instances enter the average. Two unspecified assignments therefore do not establish extrema of this estimator. [OBS:candidates/A.md] [INFER]

The audit samples only instances eligible under recorded labels. It cannot discover newly eligible instances outside that selection unless the target is explicitly restricted to the original selected population. This invalidates the proposed validated falsification of **C-0073 (termination explains shortness)** and the dismissal of **C-0075 (evaluation and accounting artifacts)**. A repair must define the target population and optimize over consistent unresolved attempt labels, recomputing eligibility, or use another justified validation estimator. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [INFER]

**2. The gradient experiment does not identify the claimed competing dynamics.** Proposal 3 says that the slope of local gradient alignment against difficulty distinguishes **C-0081 (replicator covariance reward screening)** from **C-0071 (correctness-aligned reward transfer)**. Replicator dynamics specify an update to a probability distribution; a gradient inner product in low-rank adapter parameters specifies a different geometry. Neither yields the other without an additional bridge assumption. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [INFER]

For example, let correctness probability be \(p=\sigma(z)\), where \(z\) is a binary logit, and use correctness itself as reward. Ordinary gradient ascent in \(z\) gives
\[
\dot p=[p(1-p)]^2,
\]
whereas replicator dynamics give
\[
\dot p=p(1-p).
\]
These are different update rules, not rival predictions for the same unspecified adapter update. A must specify the optimizer, parameterization and reward calibration before interpreting curvature as model discrimination. The proposed logarithmic regression is also undefined for nonpositive alignment, and empirical correctness probabilities at either boundary make its predictor undefined. [INFER]

### Evidence problems

- **The claimed repair is incomplete.** A says every specific fatal objection has been fixed, but replacing median assignments with unnamed “extreme assignments” leaves the previous objection about label-dependent eligibility unresolved. [OBS:candidates/A.md] [OBS:prev/decision.yaml]
- **The experiment identifier is misleading.** A calls its proposal “E-0049-min,” but **E-0049 (the main thread’s active experiment)** already has a lock, while this thread has no active experiment. The matched diagnostic needs a fresh identifier and its own approval; the existing lock cannot establish readiness. [OBS:STATE.yaml] [OBS:knowledge/prereg_locks.jsonl]
- **The loader criticism is supported.** Direct inspection confirms repeated-key overwriting, zero-filling of missing MathConstruct token counts, and conversion of finish strings into a submitted-status Boolean. Those code behaviors do not establish how frequently affected records occur. [OBS:~/SJ/POSTECH/nlp/poc/discord.py]
- Neither candidate supplies a new formal paper citation. I found no basis for a citation-fabrication allegation. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Fixable weaknesses

**The power gate is retrospective.** A obtains its minimum detectable effect from Phase 1’s bootstrap, after performing the proposed comparison. Relabeling an underpowered result “descriptive” does not implement the required advance planning gate. Furthermore, the unmatched effect is an optimistic planning alternative for a test expressly investigating whether matching removes that effect. Separate precision planning from confirmatory interpretation and justify the residual effect being targeted. [OBS:candidates/A.md] [INFER]

**Execution matching remains incomplete.** Phase 0 inventories lineage and checkpoint metadata, but Phase 1 explicitly matches only finish and truncation. The proposal needs rules for continuation sessions and heterogeneous execution conditions; collecting metadata alone does not control those differences. [OBS:candidates/A.md] [INFER]

**The modal-reward screen needs tighter semantics.** Proposal 2 must specify mode ties, malformed answers, the scale of the shorter-attempt reward, and the covariance estimator. Its prediction cells overlap: a positive covariance ratio can also be below one. More fundamentally, near-zero covariance for a frozen target is evidence about that offline reward screen, not a demonstrated failure of adaptive majority-reward training. The required training baseline should remain required regardless of the screen. [OBS:candidates/A.md] [INFER]

**The GPU follow-up lacks an endpoint-specific power gate.** Proposal 3 offers a timing pilot but no prospective detectable alignment effect. Timing also cannot determine variability between independently trained models, so it cannot by itself resolve **C-0078 (training-comparison underpower)**. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [INFER]

### Unique value

Preserve the separation between samples that construct a frozen modal target and samples that evaluate it, the reward–token covariance readout, and the distinction between within-problem and cross-problem gradient contributions. These are useful follow-up components after reward definitions, execution provenance and inference are repaired. [OBS:candidates/A.md] [INFER]

### Clarity

“Problem-weighted” is ambiguous when the estimator averages instances but resamples source problems; write the weighting explicitly. Define the gradient estimators, reward-calibration parameter, unresolved-label set and exact Phase 0 pass criteria. Also distinguish generated output length—the proposed signal—from fully charged tokens used in utility accounting. [OBS:candidates/A.md] [INFER]

## Candidate B

### Fatal flaws

**None identified for its stated record-feasibility conclusion.** B asks whether metadata support construction of candidate matched pairs. It does not claim that those pairs contain sufficient correctness variation, adequate statistical power or evidence of reinforcement-learning benefit. Its exemption from an effect-size gate is appropriate for a fixed inventory rather than an effect test. [OBS:candidates/B.md] [INFER]

### Evidence problems

The loader observations are supported by direct code inspection, and B correctly distinguishes code behavior from demonstrated defects in actual rows. Its warning about the occupied experiment identifier is supported by the state and lock records. [OBS:~/SJ/POSTECH/nlp/poc/discord.py] [OBS:STATE.yaml] [OBS:knowledge/prereg_locks.jsonl]

The full-row mirror’s unavailability is documented in the supplied context; the records themselves were not inspected in this review. B appropriately makes field availability an open question rather than an observation. [OBS:context/code_pointers.md] [OBS:candidates/B.md]

### Fixable weaknesses

**The inventory needs a stopping rule that prevents optional fields from blocking the core answer.** B includes exact termination, lineage, accounting, evaluation artifacts, logits and execution logs. Distinguish fields required to construct the metadata-matched pairs from fields whose availability is merely reported. Otherwise the bounded diagnostic could expand into another broad provenance investigation. [OBS:candidates/B.md] [INFER]

**“Technically feasible” needs a narrower label.** Nonempty metadata-matched pairs do not guarantee unequal lengths or correctness-discordant pairs. A successful census should establish “metadata prerequisites available,” while explicitly leaving endpoint existence and power unresolved. B’s later caveats largely make this distinction, but its outcome table should do so too. [OBS:candidates/B.md] [INFER]

**Execution provenance should name the required wrapper.** Retaining a generic execution log is less precise than requiring the project’s job wrapper and its command, return-code and duration records. Add that requirement to the registration without expanding the scientific scope. [OBS:candidates/B.md] [OBS:process/directives.md] [INFER]

**Future calibration should remain conditional.** B says the next registration must repair permutation assumptions. If the eventual test uses only a justified source-problem bootstrap, repairing an abandoned permutation procedure is unnecessary. Require validation of whichever inference procedure is actually retained. [OBS:candidates/B.md] [INFER]

### Unique value

Preserve the outcome-independent candidate-pair manifest, explicit row-to-run metadata mappings, separate treatment of unknown lineage, and fixture checks distinguishing missing tokens from genuine zero. Also preserve the distinction between demonstrated metadata absence and an inspection interrupted by its resource cap. These safeguards make a negative feasibility result interpretable. [OBS:candidates/B.md] [INFER]

### Clarity

B is largely self-contained and explains the relevant claim identifiers. Define “documented separate session starts” operationally and specify which execution-condition fields must agree. State prominently that this diagnostic advances **C-0080 (availability of fields needed for termination matching)** only; it does not yet test whether shorter attempts are more often correct. [OBS:candidates/B.md] [INFER]

## Head-to-head judgment

Prefer **B**: it resolves a concrete prerequisite with bounded cost and interpretable outcomes. [INFER]  
A offers valuable follow-up measurements, but its label bounds and gradient-model comparison remain invalid as specified. [INFER]  
Use B as the immediate registration basis; retain A’s frozen-target and gradient components as deferred designs requiring separate review. [INFER]

```verdict
preferred: B
fatal:
  A:
    - "Unspecified favorable label assignments do not bound the matched-rate estimator with shared attempts and label-dependent eligibility."
    - "The proposed gradient-slope test conflates replicator dynamics with parameter-gradient geometry and cannot identify the claimed competing models."
  B: []
fabrication_suspected:
  A: []
  B: []
```