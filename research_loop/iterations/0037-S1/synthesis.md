Both candidates support a fresh, matched comparison of hinted and fresh Euler attempts, but the reviews disagree about execution readiness and permissible conclusions. This synthesis retains candidate B’s bounded calibration pilot, candidate A’s safeguards against overinterpretation, and both candidates’ trace and validation requirements. One pilot preregistration is proposed below; no experiment was run and no scientific claim status changes. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

The primary targets are **C-0085 (unresolved hinted-versus-fresh Euler behavior)** and **C-0088 (execution differences entirely explain the historical contrast)**. Both candidates propose Part A research—answering with a frozen model—in the standard no-check setting: no external checker or self-built test informs answer-time decisions. Correctness validation occurs offline. [OBS:candidates/A.md] [OBS:candidates/B.md]

For each first attempt \(A_1\), generate a reset-session hinted attempt \(H\) and a reset-session fresh attempt \(F\). Match checkpoint, sampling, tool limits, reader, and execution conditions. Repeated attempts remain clustered by problem. [OBS:candidates/A.md] [OBS:candidates/B.md]

Let \(Y_1,Y_H,Y_F\) denote correctness, \(p=P(Y_1=1)\), \(r_T=P(Y_T=1\mid Y_1=0)\), and \(b_T=P(Y_T=0\mid Y_1=1)\). Both candidates use

\[
\Delta a=E[Y_H-Y_F]=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

This separates rescue of wrong first attempts from preservation of correct first attempts. It does not identify a causal adoption mechanism, and opposing conditional effects can cancel in the average. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

| Restricted explanation | Quantitative restriction | Potential contradiction in a later adequate confirmation |
|---|---|---|
| Pure execution confounding | Matched \(\Delta a=0\). | A validated nonzero matched contrast. |
| Preservation-only behavior | \(r_H-r_F=0\). | A resolved rescue difference. |
| Rescue-only behavior | \(b_F-b_H=0\). | A resolved preservation difference. |
| Evaluation distortion explains the recorded contrast | Correction removes the contrast. | Valid correction bounds retain the contrast. |

These explanations can overlap; a small overall contrast does not establish execution confounding. [OBS:reviews/R2.md] [INFER]

**E-0049 (the stored Euler acquisition diagnostic)** cannot supply the missing full-cost or failure evidence: outputs were censored and retry costs were not retained. Its withdrawn endpoints remain infeasible, while its retained numbers are recorded-label, recorded-cost descriptions. Fresh logging cannot retroactively repair that experiment. [OBS:experiment/exec_stdout.md]

Both candidates require complete baseline trajectories, paired accuracy and token comparisons, and secondary utility

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok},
\]

where `ktok` denotes thousands of charged tokens. A raw hinted continuation is not the complete Progressive-Hint Prompting baseline, abbreviated **PHP**. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent

### A — Signed correction and conservative interpretation

Candidate A supplies the fixed-policy identity

\[
\Delta U_{\rm recorded}-\Delta U_{\rm validated}
=100E[e_\pi-e_b]+0.5E[m_\pi-m_b],
\]

where \(e\) is recorded minus validated correctness and \(m\) is omitted thousands of tokens. Defects need not inflate a particular contrast; their direction and contribution matter. Hindsight selections must be recomputed after corrections, and unresolved judgments must remain uncertain. [OBS:candidates/A.md] [INFER]

This protects **C-0048 (grading and omitted costs inflate apparent headroom)** from an invalid test: retained accuracy headroom alone cannot settle fully corrected utility headroom. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B — Bounded calibration and additional descriptive endpoints

Candidate B proposes **40 randomly selected Euler problems with two shared first attempts per problem**. Its planning model uses the hinted/fresh correctness-discordance rate \(q\), within-problem correlation \(\rho\), and repetitions \(m\):

\[
\mathrm{MDE}_a\approx
2.80\sqrt{\frac{q[1+(m-1)\rho]}{mn}}.
\]

The minimum detectable effect, abbreviated **MDE**, concerns the raw hinted-minus-fresh accuracy contrast. The approximation neglects the squared mean in \(\operatorname{Var}(Y_H-Y_F)\); direct problem-level variability must also be reported. [OBS:candidates/B.md] [INFER]

B’s illustrative best listed case is **6.6 accuracy percentage points** for 170 problems, four repetitions, assumed \(q=0.20\), and assumed \(\rho=0.3\). This already exceeds its proposed six-point expansion screen. Thus stopping after calibration is a plausible—and under those illustrative assumptions expected—outcome, not wasted execution. [OBS:candidates/B.md] [OBS:reviews/R1.md]

Retain both endpoints highlighted by the first review:

- **Termination:** hinted-minus-fresh rates of no parsable submitted answer and truncation, reported separately and jointly.
- **Answer adoption share:** the fraction of hinted answers equal to the first answer, reported conditional on a nonempty first answer and separately by recorded first-answer correctness.

Neither endpoint establishes a mechanism by itself. Adoption is undefined when there is no first answer to adopt. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B — Secondary questions and grading audit

**C-0059 (failure-associated rescue)** predicts a fresh-attempt rescue advantage of at least ten percentage points after documented process failure versus submitted-wrong first attempts. **C-0047 (useful acquisition information arrives after payment)** proposes a restricted early/late partition comparison. Their observations can be retained without additional generation, but their scientific decisions need separate precision contracts. [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md]

For a fixed shorter-attempt selector \(S\), second-attempt cost \(K_F\), and partition \(\mathcal P\),

\[
D=100S(Y_F-Y_1)-0.5K_F,\qquad
A(\mathcal P)=E[\max(E[D\mid\mathcal P],0)].
\]

A small ceiling for a coarse partition does not bound every richer first-attempt decision rule. Evidence for late information also requires a useful late ceiling, not merely an unhelpful early one. [OBS:candidates/B.md] [OBS:reviews/R2.md]

B’s proposed stored audit—30 discordant and 30 concordant pairs, costing zero generation GPU-hours and an estimated few hours of labeling—is retained as a lower-priority descriptive option. Its historical cost component remains unrecoverable. [OBS:candidates/B.md] [OBS:experiment/exec_stdout.md]

## 3. Conflicts

| Conflict | Cheapest resolving action and cost |
|---|---|
| R1 prefers B because its calibration and stop rule address the previous planning gaps; R2 prefers A and considers B’s operational contract incomplete. | A concrete bounded pilot contract appears below, using inspected baseline source to freeze missing behavior. Its implementation still requires one Codex pre-flight; source review uses zero generation GPU-hours. Reviewer agreement is not asserted. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A leaves completion cost unknown; B estimates approximately 1–2 GPU-hours for calibration. | Measure actual allocated-GPU time and complete branch costs in the bounded pilot. B’s estimate remains speculative because server throughput is not per-GPU throughput. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] |
| B interprets a precise zero average as execution confounding; A permits narrower interpretation. | Measure rescue and preservation separately, then assess whether a separately registered confirmation can distinguish them. Calibration adds no generation beyond the main pilot; adequate confirmation cost remains unknown. [OBS:reviews/R2.md] |
| B gives acquisition and failure diagnostics scientific decision roles; A defers them. | Retain descriptive denominators and partition inputs, then compute endpoint-specific precision before registering decisions. Incremental generation cost is zero; analysis cost is included in the pilot cap. [OBS:candidates/A.md] [OBS:candidates/B.md] |

The six-point MDE screen remains a planning screen, not a derived useful effect. For any fixed pair of deployable arms, utility improvement above two requires \(100\Delta a>2+0.5\Delta K\); a raw continuation contrast does not automatically transfer to those complete arms. [OBS:reviews/R1.md] [INFER]

## 4. Dropped

| Removed conclusion or execution claim | Review reason |
|---|---|
| A zero raw hinted-minus-fresh average proves execution confounding or explains the whole PHP gain. | Fatal inference error: conditional effects can cancel, and complete PHP has additional stopping and fallback behavior. [OBS:reviews/R2.md] |
| Execution confounding necessarily implies equal rescue, preservation, and submission rates. | The ledger predicts a zero standardized average, not all these stronger conditional equalities. [OBS:reviews/R2.md] |
| A low early partition ceiling rules out useful pre-purchase gates generally. | Fatal scope error: the ceiling applies only to the frozen partition and payoff. [OBS:reviews/R2.md] |
| Discordant-pair defect enrichment necessarily removes useful headroom, or retained corrected accuracy falsifies total distortion. | Fatal decision rule: correction direction and missing costs matter. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Both stages are established to fit within 16 GPU-hours. | Unsupported feasibility assertion based on speculative throughput and branch costs. [OBS:reviews/R2.md] |
| Historical PHP-versus-ONE improvement justifies the raw hinted-versus-fresh effect prior. | Different estimands; the historical difference cannot supply the required power justification. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Adoption share or termination association establishes a causal mechanism or a cheaper effective selector. | Association does not identify either conclusion. **G-0006 (retired adoption-only/closeness mechanism)** remains unrevived. [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl] |
| A blocked placeholder presented as a runnable preregistration. | The previous format-repair block lacked an executable contract. It is replaced below. [OBS:check_feedback.md] |

No fabrication finding is carried forward; both reviews reported none. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 5. Ranked shortlist

1. **Bounded matched calibration:** highest expected information per generation cost because it measures whether a larger discrimination is affordable and sufficiently precise while producing complete baseline traces. B estimates approximately 1–2 GPU-hours, speculatively; stopping and parking the expansion is a useful likely outcome under B’s illustrative variance assumptions. [OBS:candidates/B.md] [OBS:reviews/R1.md]
2. **Fresh-panel validation companion:** no additional generation; protects interpretation of the primary comparison and retains signed correction information. It is included in the same pilot rather than queued separately. [OBS:candidates/A.md]
3. **Failure-rescue and restricted information-timing descriptions:** no additional generation, but lower immediate information value because sparse conditional denominators and partition uncertainty may prevent discrimination. Historical label auditing remains a fallback rather than a replacement for fresh logging. [OBS:candidates/B.md] [OBS:reviews/R2.md]

This is an expected-value ranking, not a measured information-per-GPU-hour result. The top proposal creates the missing observations on which the other diagnostics depend. [INFER]

```concept
flowchart LR
  P[Euler problem] --> A[Shared first attempt]
  P --> F[Fresh reset attempt]
  P --> H["Hint conditioning (changed)"]
  A --> H
  A --> B[Complete baseline trajectories]
  F --> B
  H --> B
  B --> L[Full traces and charged tokens]
  F --> L
  H --> L
  L --> V[Offline validation]
  V --> R[Variance cost and trade-off report]
```

## 6. Knowledge updates

No claims, references, or graveyard entries are added or changed. The following is a proposed pilot registration, not a statement that the queue was modified or execution occurred. The reinforcement-learning, selector-ceiling, shortcut-mode, and historical censoring analyses remain with their existing threads. [INFER]

~~~prereg
# Preregistration — E-0053: Matched Euler calibration pilot

- Type: diagnostic.
- Tier: pilot; descriptive calibration only.
- Part and setting: Part A, frozen-model inference, standard no-check.
- Target claims: C-0085 (unresolved hinted-versus-fresh Euler behavior), C-0088 (execution-confounding explanation).
- Secondary context: C-0048 (evaluation and accounting distortion), C-0059 (failure-associated rescue), C-0047 (late acquisition information).
- Question: What are the paired variability, complete trajectory costs, and descriptive rescue/preservation patterns of matched hinted and fresh attempts?
- Execution owner: Claude implements, generates, labels, and measures; Codex reviews implementation and retained artifacts.
- Registration identity: E-0053 is proposed here; the executor must reject an existing conflicting registration rather than overwrite it.
- Boundary: No automatic expansion, hypothesis promotion, refutation, or trained answering method.

## Hypotheses under test & predictions

The pilot measures planning quantities for competing explanations; it does not adjudicate population hypotheses. Pure execution confounding predicts a zero matched mean, preservation-only behavior predicts zero rescue difference, and rescue-only behavior predicts zero preservation difference. The exact decomposition is

Delta_a = (1-p)*(r_H-r_F) + p*(b_F-b_H).

A near-zero mean can coexist with nonzero opposing components. All scientific contrasts remain descriptive. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## Design

### Population, sample, and randomization

Use the existing 170 set-qualified Euler/eulert problem identifiers and their original statements. Freeze the complete population manifest before sampling. Select 40 problems uniformly without replacement using NumPy PCG64 seed 20261237, then assign two independent shared first attempts per selected problem. Do not select on previous correctness or trace availability.

Generate distinct deterministic request seeds from the frozen master seed and the tuple (set, problem_id, repetition, branch, call_index). Retain the mapping. Randomize H/F execution order within each first-attempt block using the same frozen randomization generator. The two repetitions are within-problem observations, not independent population replications.

These are prospective design choices, not measured sample statistics. [INFER]

### Generation contract

Use gpt-oss-120b, medium effort, temperature 1.0, top_p 0.95, and the existing S0 submission harness. Freeze checkpoint and tokenizer revision, server configuration, source hashes, prompt bytes, and dependency versions before the quick implementation pre-flight.

Preserve the inspected S0 limits: 38,000 generated tokens per attempt, 64,000-token context, its existing 200-call stopping condition, and 60-second tool timeout. Preserve its submission reminders and model-visible tool-output behavior. Instrumentation stores complete raw outputs separately before existing presentation truncation; it must not silently change what the model sees. Request top-five token log probabilities uniformly across all branches.

Use no answer-time verifier, self-test requirement, or correctness feedback. Disable automatic client and whole-attempt retries. A failed request is retained as a failed attempt; if its consumed tokens cannot be reconciled from server records, mark full-cost endpoints unavailable rather than charging zero.

Source behavior was inspected in poc/tir_submit.py and poc/tir_native.py; Claude must implement logging in an experiment-local successor without editing other sessions’ files. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py]

### Hinted and fresh branches

F receives exactly the original first-attempt task prompt in a reset session.

H receives the original task prompt plus the existing PHP suffix:

`"\n\n(Hint: The answer is near to {h}.)"`

For a parsable submitted first answer, h is that normalized answer. Otherwise h is the literal string `unknown`. Thus no-answer cases remain included and their H/F prompts differ explicitly.

For the raw contrast, a missing parsable submitted answer scores incorrect. Preserve any unsubmitted final text separately. All branches use the same submitted-answer reader for the primary matched comparison.

The hint template and `unknown` behavior come from the existing PHP implementation. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py]

### Complete baseline trajectories

All policies operate on the same shared first attempt, with policy-specific cost accounting:

| Arm | Frozen behavior |
|---|---|
| ONE | Retain A1, including an empty answer. Charge A1. |
| PHP | H is the first hinted round. Stop when a nonempty new answer equals the immediately preceding answer; otherwise generate a second hinted round. Its hint lists the nonempty answer history in order, comma-separated, or `unknown` if none exists. Return the last nonempty hinted answer, falling back to A1 if both rounds are empty. Charge A1 and every executed hinted round. |
| ASC-2 | Adaptive self-consistency: buy F; stop on nonempty normalized agreement with A1. Otherwise buy a third fresh attempt and return the last nonempty answer in third/F/A1 order. Charge every purchased attempt. |
| PROV2 | Flag an attempt if it lacks answer support in its model-visible tool outputs or lacks normal submitted completion. If A1 is unflagged, retain it without purchasing F. Otherwise purchase F and replace A1 only if F is unflagged. Missing provenance is flagged; both flagged means retain A1. |
| CONF-TAIL | Purchase F. If both answers are nonempty and disagree, select F only when both tail-confidence values exist and F’s value is strictly larger; ties or missing confidence retain A1. Otherwise retain A1 if nonempty, else F. |
| ALWAYS-SHORTER | Purchase F and retain it only if its generated-token count is strictly smaller than A1’s; ties retain A1. No answer-based override. |

Tail confidence uses the existing arithmetic mean over the last 2,048 available token-confidence positions, where token confidence is minus the mean of returned top-five log probabilities. Preserve the existing direction of comparison.

PHP and ASC-2 stopping/fallback logic, and PROV2/CONF-TAIL selection logic, are grounded in the inspected implementations. Applying those selector rules to the common S0 submitted-answer harness is explicitly a matched-harness baseline evaluation, not reproduction of their historical generation environment. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [OBS:~/SJ/POSTECH/nlp/poc/headroom.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]

### Logging and accounting

Retain full request/response records, generated token IDs, returned log probabilities, raw and model-visible tool outputs, submission records, finish reasons, timeouts, code errors, truncation, server request IDs, session lineage, and allocated GPU time.

For U, charge generated tokens from every purchased stage and any consumed failed work. Separately report prompt/prefill and tool-input tokens; do not silently change the historical U convention. Shared physical generation does not make an attempt free for a policy that purchases it.

Store immutable manifest.json, sanity.json, attempts.jsonl, calls.jsonl, trajectories.jsonl, corrections.jsonl, report.json, report.md, jobs.jsonl, complete logs, and a change inventory. Bind prerequisites to the registration hash and run identity. Execute through a wrapper preserving command, timestamp, exit code, elapsed time, and logs. [INFER]

## Known-answer / sanity tests

Before generation, Claude runs deterministic production-path fixtures:

1. H contains the normalized submitted answer exactly; with an empty answer, H contains `unknown`; F is byte-identical to the original task prompt.
2. Zero, rescue-only, and preservation-only fixtures reproduce their planted contrasts and decomposition; use B’s proposed eight-percentage-point nonzero fixtures.
3. Exercise every baseline agreement, tie, empty-answer, missing-confidence, flagged-provenance, stopping, and fallback case.
4. Inject consumed failed-call tokens: utility changes while correctness does not.
5. Empty conditional denominators return undefined.
6. A deliberately failed prerequisite blocks dependent execution despite a stale passing artifact.
7. Five blinded planted label swaps are detected and excluded from scientific estimates.

On the first 20 generated attempts in frozen dispatch order, reconcile call-level token totals with server usage exactly under the same scope. These attempts belong to the pilot and are charged; they are not an additional sample. A reconciliation failure stops further generation. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## Metrics and validation

Primary calibration outputs are q, the H/F correctness-discordance rate; rho, within-problem correlation of H/F correctness differences; problem-level paired variance; measured GPU-hours; and charged tokens for every complete arm.

Report recorded accuracy, mean charged ktok, U, and paired accuracy/token/U differences against ONE and PHP, with whole-problem bootstrap intervals. These intervals describe pilot uncertainty, not confirmatory decisions.

Also report rescue and preservation separately, no-answer and truncation rates, their union, adoption share conditional on a nonempty A1, finish reasons, process-failure kinds, and confidence availability. For fresh-attempt rescue after failure versus submitted-wrong A1, give both denominators and report undefined if either is empty. No acquisition-ceiling hypothesis decision is made.

Before attributing any observed gain, Claude audits up to 30 H/F recorded-discordant and 30 recorded-concordant pairs, sampled uniformly within each stratum with frozen PCG64 seed 20261238. Audit all available pairs in a smaller stratum without redistributing unused places. Retain inclusion probabilities and blind arm identity. Validate specification, gold answer, A1, and both branch outputs; unresolved judgments remain null.

Report recorded estimates, partially corrected estimates, and conservative bounds allowing unaudited or unresolved labels to vary. Apply corrections consistently wherever an attempt recurs. The validation target is the H/F contrast; do not describe every baseline label as independently validated. Any subsequently reported hindsight selection must be recomputed after correction. [INFER]

## Precision and expansion rule

Use 2,000 whole-problem bootstrap resamples, retaining both repetitions within each sampled problem, with PCG64 seed 20261239. Report 95% intervals for q and rho; if rho is not estimable, report that explicitly.

Calculate direct approximate MDE = 2.80*s_D/sqrt(n), where D is the within-problem average paired difference. Also report projected MDEs for 170 problems and m in {1,2,4}, using B’s dependence model and conservative upper uncertainty limits for q and rho. Treat negative estimated dependence conservatively as zero for expansion planning.

The pilot is not a powered discrimination run: it has no justified numerical biological or model-effect prior. Its outputs establish whether a later comparison is worth proposing. A projected MDE above six percentage points fails B’s practical screen; passing that screen alone does not authorize expansion. A later registration must additionally justify a plausible endpoint-specific effect, complete-arm utility implications, validation uncertainty, and full serving cost.

Calibration observations are retained for planning and descriptive reporting only. They will not be pooled into a later confirmatory test selected using these results. No larger panel starts under this registration. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

```predictions
predictions:
  - metric: matched_hinted_minus_fresh_accuracy
    direction: equal
    threshold: 0.0
    interpretation: "Pure execution confounding predicts zero; this pilot reports the contrast without a claim decision."
  - metric: discordance_q_and_within_problem_rho
    direction: report
    threshold: null
    interpretation: "Report estimates and 95 percent problem-clustered intervals; retain undefined estimates explicitly."
  - metric: charged_tokens_per_complete_arm
    direction: report
    threshold: null
    interpretation: "Report complete trajectory costs, including consumed failed work."
  - metric: token_reconciliation_absolute_error
    direction: equal
    threshold: 0
    interpretation: "Any mismatch in the frozen first-20-attempt check stops generation."
  - metric: projected_mde_accuracy_percentage_points
    direction: less_than_or_equal
    threshold: 6.0
    interpretation: "Exceeding six stops expansion consideration; passing requires a separate justified confirmation design."
  - metric: allocated_gpu_hours
    direction: less_than_or_equal
    threshold: 16.0
    interpretation: "The hard budget includes startup, calibration, all branches, logging overhead, and cleanup."
```

## Decision rule

| Outcome | Interpretation | Claim change | Next action |
|---|---|---|---|
| Fixture, provenance, or accounting failure | Affected endpoints are infeasible as designed. | None. | Stop and report the concrete failed condition. |
| Budget exhausted before complete panel | Completion was infeasible at this budget; partial data are not the planned complete panel. | None. | Preserve partial artifacts and measured cost. |
| Complete pilot but wide or unstable precision estimates | Calibration is imprecise. | None. | Stop; compare a bounded redesign with parking expansion. |
| Projected MDE exceeds six points | The proposed expansion fails B’s practical screen. | None. | Do not expand; retain measured planning quantities. |
| Screen passes and a descriptive baseline advantage appears | A confirmation proposal may be worthwhile. | None. | S2 review, followed by a separate effect-and-cost-justified registration. |

## Budget

- Candidate B’s estimated calibration cost: approximately 1–2 GPU-hours, explicitly speculative.
- Hard cap: 16 aggregate allocated GPU-hours, including startup and cleanup.
- Serving allocation: one four-GPU gpt-oss-120b server; no additional replica.
- Maximum allocated wall-clock: four hours.
- Maximum offline analysis: four CPU-hours.
- Maximum offline validation: four person-hours.
- Run only the frozen 40-problem, two-repetition panel and required baseline branches; no discretionary extra generation.

The four-GPU allocation is a fixed pilot design choice, not a verified throughput claim. If the checkpoint cannot serve under that allocation, stop and report resource infeasibility. A watchdog enforces the aggregate cap, cancels outstanding pilot requests, preserves partial logs, closes tool sandboxes, and releases the pilot’s server resources. [SPEC] [INFER]

## Pseudocode

```text
freeze population, randomization, checkpoint, dependencies and baseline rules
implement experiment-local logging; obtain one Codex pre-flight
run known-answer fixtures and run-bound failure guards
start budget watchdog and frozen server allocation
for each randomized problem/repetition block:
    generate A1
    generate H and F in randomized order
    execute required PHP and ASC-2 extra branches
    derive all fixed policy decisions and charge purchased trajectories
    retain complete trace and request records
    enforce first-20-attempt token reconciliation
stop at panel completion or the fixed resource cap
Claude performs the frozen blinded validation sample
report descriptive trade-offs, trace endpoints, correction bounds and precision
preserve failures and unknowns; make no claim changes and launch no expansion
clean up experiment-owned resources
```
~~~

~~~brief
**What changed.** Both models’ matched Euler diagnostic is now expressed as one bounded calibration pilot with explicit baseline behavior, logging, and stopping rules.

**Question.** Does showing the first answer change a fresh attempt’s correctness through rescue or preservation, and can a larger comparison answer that precisely enough?

**Result.** E-0053 (proposed matched Euler calibration) uses 40 randomly selected problems and two shared first attempts per problem. It compares hinted and fresh continuations, measures complete baselines, and retains termination and answer-adoption descriptions. No experiment has run or been queued by this response.

**Why we think so.** This is design reasoning and source inspection, not a new empirical finding. E-0049 (the stored Euler acquisition diagnostic) cannot recover missing retry costs or censored outputs.

**What would prove it wrong.** Failed accounting fixtures would invalidate the instrument. Excessive cost or wide uncertainty would make the larger comparison impractical. A zero average alone would not establish execution confounding.

**Disagreements.** One review considered the calibration proposal sufficient progress; the other identified operational and inference gaps. The contract addresses operational details without claiming those scientific disagreements are resolved.

**Next.** Claude implements the pilot for one quick Codex pre-flight. The previous synthesis again registered no runnable experiment despite an available calibration proposal and the pilot-tier directive. This replacement estimates approximately 1–2 GPU-hours, uncertain, with a hard 16-GPU-hour cap. We do not know actual cost or precision yet; this calibration is the cheapest proposed check. Stopping without expansion is a plausible useful outcome.
~~~