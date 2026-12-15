# Preregistration — Frozen continue-or-force on capped Qwen3-4B attempts (exploratory policy measurement)

- Type: discriminative
- Target claims: C-0129, C-0178, C-0179, C-0180 (also measures baseline inputs for C-0125 and C-0127)
- Code change: small (new client script e0108_contforce.py reusing the e0102_gen.py request code and the e0102_grade.py grader, with reconstructed-transcript grading; a paired policy-analysis script)
- Depends on: none
- Question (one sentence): On the same frozen Qwen3-4B attempts cut at 16,384 tokens, how do the policies CAP16, CAP32 (exact-prefix resumption), FORCE16 and RESTART compare on paired accuracy and fully charged tokens, and does that trade-off justify a confirmation run?

## Machine-readable predictions
```predictions
- claim: C-0178
  role: win
  metric: U
  group: cap32
  vs: cap16
  direction: above
  threshold: 0.0
  why: "resuming to 32k pays for its charged tokens on the same attempts; advance to confirmation only, no status change"
- claim: C-0178
  role: kill
  metric: U
  group: cap32
  vs: cap16
  direction: below
  threshold: -2.0
  why: "the extra budget costs more utility than it buys; deprioritize only, no status change"
- claim: C-0129
  role: win
  metric: U
  group: cap32
  vs: cap16
  direction: below
  threshold: -2.0
  why: "the doomed-tail reading predicts a charged utility loss from raising the cap"
- claim: C-0129
  role: kill
  metric: U
  group: cap32
  vs: cap16
  direction: above
  threshold: 0.0
  why: "a utility gain from raising the cap contradicts the doomed-tail reading"
- claim: C-0179
  role: win
  metric: accuracy
  group: force16
  vs: cap16
  direction: above
  threshold: 0.02
  why: "forced completion at the cut recovers correct answers cheaply"
- claim: C-0179
  role: kill
  metric: accuracy
  group: force16
  vs: cap16
  direction: below
  threshold: 0.005
  why: "forced completion recovers essentially nothing"
```

## Hypotheses under test & predictions
This is an exploratory policy measurement. No claim changes status from this run; every claim stays hypothesized.

| Hypothesis | If true | If false |
|---|---|---|
| C-0129 doomed tail | ΔU(cap32 − cap16) ≤ −2; resumed yield small | ΔU ≥ 0 |
| C-0178 late solvers | ΔU ≥ 0; ≥ 3 of 31 all-capped problems gain a correct continuation | ΔU < −2 with the detectable-effect gate passed |
| C-0179 forced-completion recovery | FORCE16 − CAP16 accuracy ≥ +0.02 at under 0.6k added tokens | gain < +0.005 |
| C-0180 reader artifact | audit finds ≥ 20% of continuation "wrong" answers valid and accuracy shifts ≥ 1 point | < 5% valid and shift < 0.5 points |

## Design
- **Manipulated variable:** what happens to a capped attempt at its cut.
  - CAP16: measured E-0102 outcome.
  - CAP32: exact-prefix resumption to a 32,000-token total. Each request's max_tokens is limited by remaining context after the prompt and prefix.
  - FORCE16: for capped attempts whose thinking is still open, prefix + Qwen's documented stop text + "\n</think>\n\n", at most 2,048 answer tokens. Capped attempts whose thinking already closed keep their CAP16 outcome. Naturally stopped attempts are retained.
  - RESTART: a complete policy that pays for the first (capped) attempt and uses a fresh attempt's answer, valued from the problem's leave-one-out E-0102 rows. Its cost is measured, with uncertainty propagated from the reused rows. It is not assumed matched in cost to CAP32.
- **Same selection and weights for all arms:** a selected-prefix manifest (up to 4 capped attempts per problem, lowest seed numbers, fixed before any continuation is read) with declared weights c_x per problem.
- **Controlled:** checkpoint `/SSD/huggingface/Qwen/Qwen3-4B` (same SHA-256 as E-0102), temperature 0.6, top-p 0.95, top-k 20; vLLM `/v1/completions` with token-ID prompts; max-model-len 32,768; continuation seed 1000 + original seed; E-0102 grader with 60 s timeout.
- **Population:** 61 of 64 E-0102 problems. Three timed-out references are excluded a priori and reported separately: imo-shortlist-2023-c2__g4, imo-shortlist-2017-n6__g4, imo-shortlist-2017-n6__g5.
- **Strongest simple baseline:** CAP16 (measured). The cheap rival is FORCE16 (s1-style budget forcing, arXiv:2501.19393). The restart rival is RESTART.
- **Endpoint:** paired panel ΔA and ΔU, with ΔU = 100·ΔA − 0.5·ΔK. ΔK charges all prompt and output tokens of every request in the implemented multi-request policy, including the resent prefix. An uninterrupted-policy estimate is reported separately. Continuation yield is a diagnostic.
- **Power gate (before the main run):** the executor computes the minimum detectable effect, about 2.80·s_D/√n, for the paired ΔA and ΔU from the planned manifest. It uses family clustering (about 38 clusters) and a range of outcome-variance values. If the MDE exceeds the effect the decision needs, the run is narrowed to a large-effect screen (≥ ~4 points) and reported as such. If even that is infeasible, redesign rather than run.
- **Stage 0 gates, all before any generation:**
  1. Find E-0102 `gen/*.json.gz`. Selected rows must have 16,384 token IDs and prompt IDs equal to the re-rendered chat template. If missing: infeasible as designed, go to D.
  2. Checker fixtures: every reference accepted and a provably invalid mutation rejected. The four instances (tot-2018-1 __g5/__g6, imc-2018-6 __g5/__g6) whose mutation stayed valid get a second invalid mutation.
  3. Token echo: 10 prefixes with max_tokens 1 and prompt log-probabilities, prompt token count = prompt + 16,384 with exact ID match.
  4. Grader replay: 20 stored finished answers re-graded identically.
  5. Transcript fixtures: a continuation-only suffix graded alone fails, the reconstructed transcript passes, and an already-closed-thinking prefix is handled by the FORCE16 rule.
  6. Analysis known-answer test: synthetic rows with planted ΔA and κ recovered within their 95% intervals.
  7. Dry run: charged-token accounting and per-request context caps verified on 5 attempts.
- **Logging:** token IDs, top-5 log-probabilities, finish reason, thinking-close position, timing, and request-level charged tokens.

## Metrics
- **Primary:** paired accuracy, charged thousand tokens per problem and U for CAP16, CAP32, FORCE16 and RESTART; ΔA and ΔU with 95% intervals.
- **Diagnostics:** continuation yield; completion rate and precision given completion; r16, κ16 and r16·κ16; number of all-capped problems with a correct continuation; unparsed share; last-1,000-token log-probability, entropy and loop score of continuations ending correct, wrong or capped.
- **Reader validity:** the disagreement audit separates valid-but-rejected answers, invalid constructions and unresolved cases. One validated primary reader is applied to all arms. The original E-0102 reader is a sensitivity run and unresolved cases are bounded. Parser-bias work (C-0154, C-0163) is reused from T08.
- **Intervals:** paired, clustered by source family, 20,000 bootstrap resamples.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any Stage 0 gate fails, or the MDE gate says the screen cannot resolve any useful effect | Infeasible or underpowered as designed | none | D (redesign, such as a fresh-generation 32k run) |
| ΔU(cap32 − cap16) upper 95% bound < 0 | Raising the cap loses utility on this panel | none (C-0129 deprioritized-for-confirmation signal) | P: Part B uses an easier population or a different cap; confirmation not needed |
| ΔU(cap32 − cap16) ≥ 0, or lower bound ≥ −2 with a positive point estimate | Budget plausibly binds | none (advance C-0178 to a confirmation run) | P: confirmation on fresh generations at 32k; recompute C-0124's reweighting estimate |
| Interval straddles the thresholds | Imprecise | none | P, sizing a fresh run from the measured SD |
| FORCE16 − CAP16 accuracy ≥ +0.02 | Forced completion recovers answers | none (C-0179 advances; FORCE16 becomes a frozen rival every efficiency-RL arm must beat) | P |
| FORCE16 − CAP16 accuracy < +0.005 | Forcing recovers little | none (C-0179 deprioritized) | P |
| Audit shows ≥ 20% of wrong continuations valid | Reader artifact material | none (C-0180 advances) | fix the reader before any reward uses late finishes |

A policy that raises accuracy while spending more tokens is a trade-off point and does not meet the project's accuracy-preserving cost-reduction goal unless it wins on U.

## Budget
- **Max GPU-hours:** 4.0 on gpu-server (4 lanes), hard stop. Expected 1.5–3 GPU-h from about 3.5M continuation tokens plus about 0.5M forced-answer tokens. Stage 0 is CPU plus 0.05 GPU-h.
- **Max wall-clock:** 3 hours including Stage 0. Partial results at the stop are analysed as incomplete.

## Pseudocode
```
rows = load E-0102 graded.jsonl; excl = {c2__g4, n6__g4, n6__g5}
gate0: locate gen/; ids; fixtures (+2nd mutations); echo; grader replay; transcript fixtures; synthetic KA; dry run
power gate: MDE for paired dA, dU under family clustering; narrow or stop if needed
sel = for each problem not in excl: capped attempts by seed, first 4; freeze manifest and weights
for a in sel:
    P = prompt_ids(a) + gen_ids(a)[:16384]
    CAP32[a] = complete(P, max_tokens=min(32000-16384, ctx_left(P)), seed=1000+a.seed)
    if not a.think_closed:
        FORCE16[a] = complete(P + ids(STOP + "\n</think>\n\n"), max_tokens=2048)
    else: FORCE16[a] = CAP16[a]
grade reconstructed full transcripts (prefix + intervention + suffix) with validated reader and original reader
charge all requests' prompt+output tokens; report uninterrupted estimate separately
policies: cap16, cap32, force16, restart -> paired dA, dU, cluster bootstrap by family
cleanup: stop servers by exact PID, delete caches, log GPU memory
```
