~~~prereg
# Preregistration — Confidence measurement and shortcut-mode diagnosis

status: deferred
iteration: 31
thread: T03
stage: S1
queue_admission: false
active_experiment: null
authorized_gpu_h: 0
claim_status_changes: none

## Question
Does wrong-answer confidence reflect structural-token contamination, a content-confidence reversal, or both? Can conditional tool-call–confidence association distinguish restricted statistical models without uniquely identifying a latent confident-shortcut mode?

## Proposed measurements
Collect fresh independent Euler attempts using frozen gpt-oss-120b at medium effort in the standard no-check setting. Preserve aligned token identities and unrounded sampled-token log-probabilities, missing positions, available alternative-token probabilities, complete final messages, tool-call positions and outputs, finish reasons, truncation, retries, and execution provenance.

Compare exact replay of legacy rounded final-message confidence (L), unrounded content confidence within the legacy retained window (C), and unrounded whole-trace confidence (T).

For correctness-discordant pairs, define:
r_X = P(X_wrong > X_right) + 0.5 P(X_wrong = X_right).

Average pair scores within problems before averaging across problems. Candidate A proposes r_L − r_C as primary; prioritization against Candidate B’s conditional association endpoint remains unresolved.

The calls endpoint requires two parsable submitted answers and raw finish reasons equal to "stop". Confidence eligibility must be specified separately.

## Prospective predictions
- Structural contamination alone with uninformative content confidence predicts r_C = 0.5.
- Content-confidence reversal predicts r_C > 0.5.
- No within-problem confidence information predicts r_C = r_T = 0.5.
- Contamination and content reversal may coexist.
- A restricted two-mode model with zero residual covariance predicts negative calls–content-confidence covariance within problem and correctness strata where both modes remain represented.
- A correctness-only model with conditionally independent residuals predicts zero conditional covariance.
- Other shared latent influences can also produce negative covariance; this result would not uniquely identify C-0053.

## Required pre-launch work
Freeze the problem manifest, seed lineage, panel design, isolated initial-attempt entry point, model and tokenizer revisions, structural-token mapping, empty-content handling, exact confidence and selector rules, predetermined grader-audit sample, clustered inference procedure, meaningful effects or equivalence margins, endpoint-specific power assessment, throughput-backed budget, execution records, and cleanup procedure.

Validate synthetic fixtures for structural tokens, missing probabilities, rounding ties, retention boundaries, long messages, and storage-order invariance. Label swapping maps r to 1 − r; balancing original and label-swapped fixtures yields 0.5.

Do not reuse the existing disagreement runner unchanged because it launches additional referee, judge, and small-instance continuations.

## Reporting and interpretation
Report missingness and failure kinds over all scheduled attempts. Report accuracy, charged tokens, and U = 100 × accuracy − 0.5 × ktok. Retain ONE and CONF-TAIL as diagnostic reference points with their respective request and retry costs; report total diagnostic expenditure separately.

Chance-containing intervals do not establish equivalence or falsification. A legacy–content difference alone does not establish an artefact-only explanation or invalidate the historical logger-defined claim. A completed uncertain comparison is imprecise; failed logging, grading, or resource requirements make the design infeasible. Falsification requires a valid test contradicting a specified prediction.

## Decision and budget
No experiment is admitted to the queue. The next step is analytical specification and variance-source review, requiring zero GPU-hours. Candidate generation allocations remain alternatives, not an approved execution budget. Teacher-forced answer scoring and prefix-fork diagnostics remain deferred.

No new behavioural evidence has been obtained. C-0053, C-0082, C-0083, and C-0084 remain hypothesized. This block records deferred design status and does not authorize launch.
~~~