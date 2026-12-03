The code confirms a mechanism for losing provenance: the submission pipeline retains only the first 300 characters of each tool response, and the stored-row analysis recomputes provenance from those prefixes. This establishes the possibility of censoring, not its frequency or its effect on correctness discrimination. I recommend one zero-GPU diagnostic that compares retained prefixes with authenticated longer responses from the same executions; replay alone cannot identify what originally happened. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [OBS:~/SJ/POSTECH/nlp/poc/discord.py] [INFER]

## 1. Paired logging-layer diagnostic

**Scope:** Part A, inference-time research, standard no-check setting. This is an offline measurement diagnostic, with no new answer-selection method or answer-time checker. It targets **C-0050**, the hypothesis that stored provenance negatives mix absent printed support with support lost through logging. [OBS:knowledge/claims.jsonl]

### What the code establishes

There are distinct information-loss layers that the experiment must separate:

- The execution driver retains a suffix of captured output; `Tool.call` can then shorten that response by keeping its beginning and end. Therefore even a complete tool response need not be complete execution output. [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py]
- The submission pipeline subsequently stores `o[:300]` for each response and `c[:3000]` for each code cell. Replaying these stored cells may omit code and session state. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]
- E-0040, the stored-attempt trace-discrimination experiment, computes Euler provenance from numbers found in these stored responses. In contrast, the native pipeline computes its own `prov` field before shortening stored responses. Those fields cannot be treated as interchangeable measurements. [OBS:~/SJ/POSTECH/nlp/poc/discord.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_native.py]

### Mathematical model and measurements

For an attempt with a parsable final answer, define:

- \(P\): the frozen answer matcher detects the answer in retained response prefixes.
- \(S\): the same matcher detects the answer in authenticated tool responses **before the 300-character storage cut**.
- \(Y\): independently validated correctness.
- \(B\): retention of detectable support, so \(P=SB\), provided the matcher passes the boundary controls below.

These definitions concern printed-value matching, not proof that code computed or justified the answer. [INFER]

Within a fixed stratum, let \(q_y=\Pr(P=1\mid S=1,Y=y)\) and \(s_y=\Pr(S=1\mid Y=y)\). Then

\[
\Pr(P=1\mid Y=y)=q_y s_y.
\]

If \(q_0=q_1=q\), the model implies

\[
\operatorname{Cov}(P,Y)=q\,\operatorname{Cov}(S,Y).
\]

If retention differs by correctness, that simple attenuation identity need not hold. Consequently, finding missed support does not by itself establish nondifferential attenuation or stronger correctness discrimination after restoration. [INFER]

The primary endpoint is the equal-problem-weighted frequency of \(S=1,P=0\), averaging eligible attempts within each problem first. Secondary endpoints are \(q_1-q_0\) and the paired change in support–correctness covariance. Correctness-dependent endpoints require validated labels; the primary logging endpoint does not. [INFER]

### Competing predictions

| Explanation | Predicted outcome on authenticated paired records |
|---|---|
| Storage censoring is absent on the frozen panel. | Every eligible attempt has \(S=P\); the missed-support frequency is zero. |
| Storage censoring is present and nondifferential within the registered strata. | Some attempts have \(S=1,P=0\); \(q_1=q_0\), and the covariance attenuation identity holds. |
| Storage censoring depends on correctness or execution characteristics. | Some attempts have \(S=1,P=0\), but retention differs across correctness or execution strata; a single retention factor does not explain attenuation. |
| Parser or record-linkage defects explain apparent recovery. | Prefix agreement, answer-boundary controls, or execution identities fail; the affected comparison is invalid. |

These are discriminating predictions, not measured outcomes. A confidence interval containing zero for \(q_1-q_0\) does not establish independence. [INFER]

### Smallest setup

Use the Euler panel already specified by E-0040: 170 problems and inference seeds 1–6, drawn from `tirsub3_S0_{euler,eulert}_medium_s{seed}.jsonl`. These are recorded panel specifications, not newly verified availability counts or independent replications. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/prereg.md]

Claude should execute the diagnostic in this order:

1. **Freeze the manifest.** Record source hashes, problem identifiers, seeds, execution identities and duplicate conflicts before inspecting endpoint values. Preserve missing fields rather than replacing them with zero.
2. **Establish paired evidence.** Locate original longer tool responses and verify their linkage to the exact stored attempts and calls. Require agreement between each retained prefix and the corresponding longer response.
3. **Freeze the matcher.** Use E-0040’s Euler extraction and normalization consistently at both logging layers. Test whether cutting a response can create a spurious numeric match; if so, the one-sided model \(P=SB\) is unsuitable without resolving boundary ambiguity.
4. **Compute paired endpoints.** Report matched coverage over the frozen panel, with unknown support explicitly retained for unmatched attempts. Do not select only provenance negatives: supported positives are necessary to estimate retention.
5. **Validate correctness before interpretation.** Claude audits statement, gold and grader disagreements before computing correctness-dependent conclusions. Unresolved labels remain unknown.

These are proposed execution steps, not actions performed in this review. [INFER]

If only some original responses are recoverable, report the recoverable subset separately and give worst-case bounds for missing attempts. Selected recoverability does not license a full-panel or population claim. If no authenticated longer responses exist, record the historical comparison as **infeasible**; do not replace it with speculative reconstruction. [INFER]

### Known-answer sanity check

Use synthetic response fixtures with a unique answer printed before the cut, after the cut, and nowhere; include a numeric token split at the boundary, digit-grouping variants, multiple calls and a submission that prints only `submitted`. The detector must recover the stipulated cases and flag boundary ambiguity or mismatched execution identities. These fixtures test measurement plumbing, not the prevalence of censoring in actual attempts. [INFER]

### Precision and execution gate

The eligible problem count, endpoint variance and plausible censoring prevalence are currently unknown. A numerical minimum detectable effect cannot honestly be supplied from the reviewed code. [INFER]

Before a confirmatory run, Claude must register a plausible effect using independent calibration evidence and calculate

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

where \(D_i\) is the per-problem paired logging contrast and \(n\) counts problem clusters. Resample problems with all their attempts together. If the minimum detectable effect exceeds the plausible effect, restrict the work to finite-panel identification or redesign; do not declare a powered hypothesis test. A zero-event bootstrap must not be interpreted as zero population uncertainty. [INFER]

An authenticated missed-support example can establish that the mechanism occurred in that execution without establishing its population frequency. Conversely, zero missed-support cases on a partially recovered subset cannot falsify the general claim. [INFER]

### Resources and trace accounting

**Estimated GPU cost: 0 GPU-hours**, with no model generation or code replay. Proposed CPU allocation is at most one CPU-hour for manifest linkage and paired-response analysis; archive recovery time is unknown. These are planning estimates, not measured runtimes. [SPEC]

Retain generated-token counts, tool-input tokens, prefill accounting, finish reasons, truncation indicators, execution lineage and failure kinds; mark unavailable logits as unavailable. Report baseline accuracy, mean charged tokens and \(U=100\,acc-0.5\,ktok\) for the analyzed panel using its established accounting convention. Comparing logging layers changes neither the original answers nor their incurred tokens, so it creates no accuracy or utility gain. [INFER]

### Ledger consequences and next stage

- **Authenticated missed support:** support only C-0050’s censoring component on the demonstrated executions; retain uncertainty about prevalence and attenuation. Proceed to S2, observation and gap analysis. [INFER]
- **Complete frozen-panel comparison with no missed support:** reject the 300-character-censoring explanation for that panel, while leaving earlier output-loss layers separate. Proceed to S2 with the narrowed result. [INFER]
- **Correctness-dependent retention:** retain censoring evidence but revise the nondifferential attenuation model. Proceed to S2. [INFER]
- **Insufficient precision:** record **imprecise**, without supporting independence or absence of censoring. [INFER]
- **Missing originals or failed linkage:** record **infeasible**, not falsified. [INFER]

Any supported logging correction should be communicated to T03, the shortcut-mode thread, because provenance-based failure strata may be misclassified. It does not independently establish selector value in T02. [INFER]

## Why the top proposal beats the others

Paired original responses isolate the storage transformation while holding the attempted solution and execution fixed. Replay introduces code truncation, state reconstruction and environment differences; new model generation changes the trajectories being studied. The paired diagnostic therefore offers the clearest attribution at zero GPU cost, conditional on archive availability. No policy from the graveyard is revived, and no new method is proposed. [INFER]