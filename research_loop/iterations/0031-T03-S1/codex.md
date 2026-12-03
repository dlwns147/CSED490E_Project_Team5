I reviewed the claim ledger, prior decision, and confidence-logging code. The next useful diagnostic is a fresh, fully logged Euler panel that separates confidence measurement artefacts from within-problem behavioural signals; the existing summaries cannot establish that distinction. This is a proposed experiment, not a measured result, and the latent shortcut explanation remains uncertain. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]

## Ranked proposal 1 — Separate final-confidence reversal from logging artefacts

**Scope:** Part A, standard no-check setting. Target C-0083 (wrong attempts have higher retained final-message confidence), with C-0082 (more tool calls identify the correct attempt) as a secondary endpoint and C-0053 (a latent confident shortcut mode) as the motivating explanation. Fresh observations test prospective counterparts of these claims; they do not retroactively settle their specified historical seed panels. [OBS:knowledge/claims.jsonl] [INFER]

### Question and mathematical prediction

For each correctness-discordant pair, let \(W\) denote the wrong attempt and \(R\) the right attempt. Define
\[
r_X=P(X_W>X_R)+\tfrac12P(X_W=X_R),
\]
where \(X\) is a confidence statistic oriented so that larger means higher sampled-token probability. Average pair scores within each problem before averaging across problems. [INFER]

Compare three statistics on the **same attempts**:

- \(L\): an exact replay of the legacy rounded `final_lp` mean.
- \(C\): the unrounded mean over final-message content tokens occupying positions retained by the legacy logger, excluding identified structural tokens.
- \(T\): the unrounded mean sampled-token log-probability across the generated trace. [INFER]

The legacy code drops missing values, retains at most 64 values, and rounds them; consequently, these statistics must remain separate estimands. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]

If a retained window contains \(m\) content values with mean \(c\) and \(b\) structural values with mean \(a\), its unrounded mean satisfies
\[
L_{\rm raw}-c=\frac{b(a-c)}{m+b}.
\]
This predicts the exact structural-token contribution for each observed window. Rounding, missing values, and window changes require separate accounting rather than attribution to that identity. [INFER]

| Competing explanation | Discriminating prediction |
|---|---|
| Structural-token contamination alone produces reversal. | The observed structural contribution reconstructs the legacy confidence difference; content confidence has \(r_C=0.5\) under the additional assumption that content confidence is uninformative. [INFER] |
| Wrong answers have genuinely higher final-content confidence. | \(r_C>0.5\), persisting after exact removal of structural tokens; C-0083 additionally predicts no corresponding whole-trace reversal. [SPEC] |
| Confidence is uninformative within problems. | \(r_C=r_T=0.5\); pooled confidence–accuracy associations need not vanish. [INFER] |
| Both behavioural reversal and contamination contribute. | \(r_C>0.5\), while the paired legacy-to-content change is nonzero. [SPEC] |

“Genuine” here concerns an observed content-confidence association, not proof of a latent psychological or computational mode. [INFER]

### Smallest setup

Claude would generate **two fresh, independent attempts per problem** using the existing gpt-oss-120b medium-effort configuration. Freeze the Euler problem manifest, seed pair, model revision, prompts, generation limits, parser, and grader before generation; do not select problems using historical success or confidence. Use the complete frozen panel if it fits the resource gate below. [SPEC]

Use an isolated initial-attempt runner based on `LPSession`. **Do not execute `tir_dispute2.solve` unchanged:** it launches a referee, judge, and small-instance continuations after disagreements, which would introduce checking and unnecessary expenditure. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

Retain complete request/response records, token IDs and strings, aligned sampled-token log-probabilities including missing entries, available top-token probabilities, tool inputs and outputs, finish and stop reasons, truncation, retries, and execution provenance. Preserve complete final messages rather than character suffixes. [SPEC]

Eligibility for the primary confidence comparison requires two parsable final answers and recoverable aligned probabilities. Report missingness and failures over **all scheduled attempts**. For the calls endpoint, additionally require both raw finish reasons to equal `"stop"`; keep that restricted population distinct from the primary population. [INFER]

### Measurements and baselines

Primary measurement: the paired problem-level change \(r_L-r_C\), accompanied by \(r_L\), \(r_C\), and \(r_T\). Secondary measurement: the tie-adjusted rate at which more calls identifies the correct member on the explicitly restricted population. Report their joint occurrence descriptively; marginal associations alone do not identify a shared latent mode. [SPEC] [INFER]

Measure ONE (keep the first attempt) and the existing CONF-TAIL selection rule on these same fresh pairs. Report accuracy, mean charged tokens, paired differences, and
\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}.
\]
Charge every model request, including discarded work and retries; retain prompt, completion, and tool-token components separately and freeze the accounting convention before execution. These are diagnostic reference points, not a claim of superiority over the project’s full baseline suite. [SPEC]

Before interpreting correctness associations, Claude audits a predetermined sample of parser/grader disagreements against complete answers and problem specifications. Unresolved grading ambiguity yields a sensitivity analysis, not silently corrected labels. [SPEC]

### Known-answer checks

Claude’s implementation must pass synthetic fixtures containing structural tokens, missing probabilities, rounding ties, retention-window boundaries, and long final messages. The legacy replay must reproduce the actual logger’s output exactly; the structural contribution must satisfy the identity above when its assumptions hold. [SPEC]

A second fixture exchanges correct/wrong labels within otherwise identical pairs: all tie-adjusted rates must equal \(0.5\). Reversing pair orientation must leave every reported statistic unchanged. These checks validate implementation, not the behavioural hypothesis. [INFER]

### Power, cost, and stop conditions

**No numerical minimum detectable effect is established in this session.** Before a behavioural run, Claude must calculate the planning variance from an eligible prior paired-score panel, averaging within problems and preserving seed-block dependence, then report
\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n.
\]
The expected number of eligible problem clusters must also be justified; total scheduled problems cannot substitute for discordant eligible problems. If the required variance or eligibility estimate is unavailable, the behavioural power gate remains unresolved. [INFER]

Use **0.20 in rate units as a provisional planning effect**, inherited from the previous design, explicitly not an empirical estimate. If the computed MDE exceeds that assumption, redesign before running the behavioural comparison. A worst-case variance bound neither demonstrates actual underpowering nor establishes adequate power. [OBS:prev/synthesis.md] [OBS:prev/decision.yaml] [INFER]

Planning allocation: **up to 8 GPU-hours**, below the 16 GPU-hour experiment cap. This is a budget reservation, not a measured runtime forecast; Claude must check throughput against the frozen panel before launch. Stop on failed logging fixtures, irrecoverable probability alignment, or the resource cap. An incomplete panel is reported as incomplete, without extending the budget or selecting completed problems by outcome. [SPEC]

### Ledger consequences and next stage

- **Content reversal persists:** record a prospective observation after audit and proceed to S2, the observation-and-gap stage. Keep C-0053 hypothesized because the association does not identify a latent mode. [INFER]
- **Only legacy reversal remains:** record evidence favouring a measurement explanation on this panel. Do not describe the historical logger-defined C-0083 endpoint as disproved. [INFER]
- **Intervals remain broad:** report **imprecise**, with no claim-status change. [INFER]
- **Logging, grading, or resource requirements fail:** report **infeasible as designed**, not falsified. [INFER]

No pilot outcome promotes a claim to supported. The calls result may inform the separate reinforcement-learning thread, but this experiment neither trains a model nor duplicates its reward investigation. [INFER]

## Why the top proposal beats the others

A further stored-summary census cannot recover token identities that were never retained. A calls-only diagnostic is cheaper but leaves the confidence ambiguity unresolved. One fresh panel supplies the paired measurements needed for both questions, while exact logger replay separates measurement artefacts from behavioural associations without introducing a new method or checker. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [INFER]