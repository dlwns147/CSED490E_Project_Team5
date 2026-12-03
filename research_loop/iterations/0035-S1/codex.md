I recommend one matched, fully logged Euler diagnostic of hint conditioning, with evaluation and accounting validation built into the same panel. E-0049—the stored Euler acquisition diagnostic—cannot answer the question because its registered failure and full-cost endpoints were withdrawn as infeasible. [OBS:experiment/exec_stdout.md] The proposed comparison can distinguish execution confounding from a genuine conditional-generation difference, but its power and GPU-hour feasibility remain unknown; it is a design proposal, not a run-ready registration. [INFER]

## Ranked proposal 1: Matched hint conditioning versus fresh generation

**Part A, standard no-check setting.** This experiment compares existing generation conditions; it introduces no answering method, external checker, or self-built test. Correctness validation occurs offline. [INFER]

### Target question and claims

The primary target is **C-0088 (execution confounding explains the historical hinted-versus-fresh contrast)**, addressing **C-0085 (the unresolved Euler hint-conditioning question)**. The comparison also measures **C-0048 (grading and accounting distortion)** without assuming that documented omissions necessarily favor either arm. [OBS:knowledge/claims.jsonl]

The essential correction is to distinguish a single hinted second attempt from the complete historical **Progressive-Hint Prompting (PHP)** baseline. The inspected PHP implementation can generate two additional rounds, stops on consecutive answer agreement, and falls back to an earlier answer if necessary; a one-round hinted intervention is therefore not the complete PHP baseline. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py]

### Smallest setup

Use the existing 170-problem Euler population and frozen gpt-oss-120b checkpoint, with one newly generated first attempt per problem and independent, reset execution sessions for the two continuations. This is one proposed paired panel, not multiple independent replications. [SPEC]

For each problem:

1. Generate a shared first attempt.
2. Generate a **fresh second attempt** from the original problem.
3. Generate a **hinted second attempt** using the existing PHP hint construction and the shared first answer.
4. Match checkpoint, sampling parameters, generation cap, tool limits, reader, and backend across the two conditions; randomize execution order within problem. [SPEC]

Use the PHP implementation’s existing `"unknown"` convention when the first answer is absent, and report that stratum separately. Do not discard non-submissions or select problems using correctness. [OBS:~/SJ/POSTECH/nlp/poc/php_eul.py] [INFER]

The primary endpoint compares the two second attempts directly, with absent answers scored as incorrect. Separately report final-output results under each baseline’s actual fallback and stopping rules. This prevents fallback copying from being mistaken for improved second-attempt computation. [INFER]

### Mathematical model and discriminating predictions

Let \(Y_1\) denote validated first-attempt correctness, and \(Y_H,Y_F\) correctness of hinted and fresh second attempts. Define

\[
p=P(Y_1=1),\qquad
r_T=P(Y_T=1\mid Y_1=0),\qquad
b_T=P(Y_T=0\mid Y_1=1).
\]

Then the hinted-minus-fresh accuracy contrast is exactly

\[
\Delta a=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

The first term measures differential rescue of wrong first attempts; the second measures differential preservation of correct first attempts. This is an accounting decomposition, not an adoption mechanism. [INFER]

| Competing explanation | Quantitative prediction | What would contradict it |
|---|---|---|
| Pure execution confounding | Matching execution conditions gives \(E[Y_H-Y_F]=0\). | An adequately precise, validated matched contrast excludes zero. |
| Preservation-only explanation | \(r_H-r_F=0\), so \(\Delta a=p(b_F-b_H)\). | A resolved nonzero rescue contribution contradicts preservation as the sole explanation. |
| Rescue-only explanation | \(b_F-b_H=0\), so \(\Delta a=(1-p)(r_H-r_F)\). | A resolved nonzero preservation contribution contradicts rescue as the sole explanation. |
| Evaluation/accounting-only explanation | The apparent advantage disappears after specification validation and full charging. | Correction bounds leave a positive validated contrast. |

The first row operationalizes C-0088; the remaining rows are restricted diagnostic models, not newly established claims. Both rescue and preservation may contribute, and a positive accuracy effect can coexist with negative utility. [OBS:knowledge/claims.jsonl] [INFER]

No numerical alternative effect is justified by the supplied record. The previously proposed four-percentage-point effect and two-percentage-point equivalence margin remain provisional, not derived predictions or approved gates. [OBS:prev/synthesis.md]

### Measurements and measured baselines

Report paired accuracy differences, mean fully charged tokens, and

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}.
\]

Show each arm’s accuracy–tokens point and uncertainty before interpreting utility. Charge the shared first attempt to every deployed arm that requires it, even though that cost cancels in the paired hinted-versus-fresh contrast. [INFER]

Use the shared panel to measure these existing comparators:

- **ONE:** retain the first attempt.
- **PHP:** execute the full existing stopping and fallback rule.
- **ASC-2:** agreement-based continuation, including its possible third attempt.
- **PROV2:** the existing provenance selector.
- **CONF-TAIL:** the existing tail-confidence selector. [SPEC]

Freeze the latter selectors’ implementations before generation. Shared trajectories may reduce physical generation cost, but each reported baseline must be charged for every attempt its own rule purchases. Historical unmatched rows are contextual references, not substitutes for these paired measurements. [INFER]

Retain full tool inputs and outputs, token identities and available sampled-token log probabilities, raw finish reasons, truncation, submission events, retry records, model/server configuration, session lineage, and job exit status. Missing metadata must remain unknown; absence of an error in a truncated log cannot establish normal completion. [OBS:experiment/audit_codex.md] [INFER]

### Evaluation audit

Claude should validate the grader, gold answers, and specification before attributing any contrast to hint conditioning. Include both arm disagreements and concordant outcomes; retain sampling probabilities and unresolved judgments. A disagreement-only audit cannot bound population distortion. [INFER]

For a fixed arm contrast, define \(e_T\) as recorded minus validated correctness and \(m_T\) as omitted thousands of tokens. Then

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

Report the signed correction, not merely the number of discovered defects. Unresolved labels or costs require bounds; if those bounds cross the decision threshold, the result remains validation-limited. [INFER]

### Known-answer sanity checks

Before model generation, Claude should run the production analysis on synthetic fixtures with known outcomes:

- Identical hinted and fresh outcomes must yield zero paired contrast.
- A preservation-only fixture must put the entire accuracy difference in \(p(b_F-b_H)\).
- A rescue-only fixture must put the entire difference in \((1-p)(r_H-r_F)\).
- Injected retry tokens must change utility while leaving accuracy unchanged.
- Empty rescue denominators must return “undefined,” not zero.
- An injected prerequisite failure must prevent downstream execution, including when an old passing artifact exists. [SPEC]

These checks test the instrument; they do not establish scientific power. [INFER]

### Precision, GPU-hours, and stop conditions

**Estimated GPU-hours: unknown. Proposed hard ceiling: 16 GPU-hours for the complete experiment.** The supplied materials do not establish throughput for this fully logged, multi-arm panel; presenting the ceiling as an estimate would be misleading. [OBS:context/code_pointers.md] [INFER]

Before generation, Claude must supply an endpoint-specific planning calculation:

\[
\mathrm{MDE}_{a}\approx 2.80\,s_{D_a}/\sqrt n,
\qquad
D_{a,i}=100(Y_{H,i}-Y_{F,i}),
\]

with a separate calculation for paired utility. Here \(n\) counts independent problems, and the minimum detectable effect (MDE) for accuracy is in percentage points. Whole-problem bootstrap resampling must preserve all arms and attempts within each problem. E-0049’s failure-cell variance cannot justify this comparison’s power. [INFER]

If matched planning variance is unavailable, Claude must first provide a defensible sensitivity calculation rather than substitute historical failure-cell estimates. Do not run the discrimination experiment when its detectable effect exceeds the justified plausible effect, or when projected execution exceeds the cap. [INFER]

Stop on broken lineage, unreconciled charging, failed prerequisite enforcement, or exhausted budget. Preserve incomplete runs as such; do not silently replace failed problems. [SPEC]

### Outcome → ledger implication → next stage

| Outcome | Ledger implication and next stage |
|---|---|
| A validated matched difference survives correction with adequate precision. | Record a pilot observation against pure execution confounding; retain hypothesis statuses. Proceed to S2 to examine the rescue/preservation decomposition. |
| The matched contrast satisfies a prospectively justified equivalence criterion. | Record evidence compatible with negligible hint conditioning under these conditions, without claiming the historical discrepancy’s cause is proven. Proceed to S2. |
| Corrections remove the apparent advantage. | Record the measured differential distortion relevant to C-0048. Proceed to S2 before further mechanism proposals. |
| Confidence intervals remain too wide. | Record an imprecise result, not falsification. Return to S1 only for a costed redesign. |
| Required traces, accounting, or execution guards fail. | Record infeasibility of the affected endpoint. Return to S1 for the specific repair. |

Pilot results do not promote or refute scientific claims automatically. [INFER]

## Deferred diagnostics and thread boundaries

**C-0047 (useful information arrives after acquisition)** needs prespecified information partitions and estimator-specific precision; adding exploratory checkpoints would not establish an information ceiling. **C-0059 (failure-associated rescue)** needs sufficient wrong-first-attempt denominators in both failure strata. Preserve the necessary traces now, but do not make either a decision endpoint of this minimal comparison. [OBS:knowledge/claims.jsonl] [INFER]

The other threads already own reinforcement-learning rewards, selector ceilings, confident-shortcut signals, and provenance censoring. This proposal does not duplicate their experiments. It also does not revive G-0006, the retired adoption-only hint mechanism: no evidence supplied here satisfies its held-out calibration condition. [OBS:knowledge/threads.json] [OBS:knowledge/graveyard.jsonl]

## Why the top proposal beats the others

The matched comparison directly manipulates the unresolved factor—hint conditioning—while holding the first attempt and execution conditions fixed. Another stored-row cross-tab cannot repair discarded retry costs, and another failure-partition analysis risks repeating E-0049’s identification failure. [OBS:experiment/exec_stdout.md] [INFER]

Sharing first attempts and baseline trajectories makes this the strongest candidate for information gain per GPU-hour, but that ranking remains conditional on measured throughput and adequate precision. The next concrete deliverable is Claude’s costed, power-checked execution contract; no new measurement, file modification, or claim-status change was made here. [INFER]