# Audit E-0232

## Recomputed verdict

**KILL for the registered five-task mixture.** At matched input-plus-output tokens, OURS scored **3.7725 percentage points below** the problem-weighted baseline frontier. The registered paired 95% interval was **[−4.4623, −3.1244] points**. Its upper endpoint would have to rise by **3.1244 points** to change KILL to HOLD.

| Registered row | Value, percentage points | 95% interval reported by `score.py`, points | Decision |
|---|---:|---:|---|
| WIN if `gain_vs_hull` > +0.99 | −3.7725 | [−3.9543, −3.5897] | Misses by 4.7625 points. The prose threshold of +1.00 gives the same result. |
| WIN if `gain_lcb` > 0 | −4.4623 | [−4.4623, −4.4623] | Misses |
| KILL if `gain_ucb` < 0 | −3.1244 | [−3.1244, −3.1244] | Met |

I reconstructed the point estimate from the 15 distinct cell gains and their multiplicities in `per_unit.jsonl`. Each endpoint occurs 3,480 times with a single value. The narrow first-row interval comes from resampling repeated cell gains. The decision interval comes from resampling problem IDs within task, carrying the three models together and rebuilding each cell’s hull. Both zero and the WIN margin lie outside that interval. I checked the bootstrap implementation and the stored endpoints without executing the 2,000 draws independently.

## Validity

- **PASS — coverage.** All ten arms have 3,480 distinct problem-by-model accuracy units. The five task counts are 202, 656, 82, 92 and 128 per model. The builder averages three seeds per unit and checks for every triggered repair before admitting the problem.
- **PASS — production scoring path.** Finalization reads the corrected `raw2` rows. The builder applies the common answer parser and `run_nlopt.correct`, charges reached calls, and evaluates all eight registered baseline points plus the origin. All 15 cells report zero unmeasured input counts. The raw generations, full stdout and external key files were unavailable for independent regrading. The remaining parser issue is quantified below.
- **PASS — fit/evaluation separation for the registered estimand.** The router uses execution status and agreement. Gold enters grading and retrospective failure classification. The sanity fixtures include evaluation IDs, but the code shows no fitted router or gold-conditioned repair prompt. The hull is selected on the evaluation cells as expressly registered. It measures performance against that empirical frontier.
- **PASS — matched baselines.** DIFF and OURS share the two CHEAP branches, agreement tolerance and THINK fallback. The decision cost includes each reached branch’s input and output. The hull interpolates within model and task before pooling.
- **PASS — registered rivals.** RESAMPLE uses the original prompt and seed `100+s`. REVISE includes the failed program and fixed revision request without execution detail. Both enter the decision hull. The mechanistic comparison is narrower than the frontier result, as detailed below.
- **FAIL — independent job-exit reconciliation.** All 106 distinct run IDs in `jobs.jsonl` have a completion, failure or cancellation entry. The packet lacks the referenced per-run logs and scheduler records needed to verify every START, EXIT and pre-start cancellation. Finalization checks successful exits for the selected runs.
- **PASS — preregistration lock.** The SHA-256 of `prereg.md` matches `prereg.lock` exactly: `ff8b15ce6e9e6e8f8ea5943ba0bb6c99feae60fc35a9445f8c9c8ac400d70580`.
- **PASS — sanity and smoke.** The ten stored-crash checks passed. The corrected smoke records 24/24 scorer fixtures, including the weighted-hull fixture, and covers one model, two tasks, five problems per task, three seeds and every arm. It exercised a real labelled output that routed to repair, plus fixtures for exact terminal `No Best Solution` and a diagnostic without an answer. All three prediction rows scored.
- **PASS — smoked code and repair provenance.** The original full shards used the smoke4 generation/scoring subset. The 16 selected fix runs and final build used the smoke5 subset. The supplied final parser, generator and builder hashes match the recorded fix hashes. The reread reports 850 answer-to-visible transitions among 36,409 evaluated stage rows and one example-bearing repair dropped for regeneration. The correction moved the pooled gain from −3.91 to −3.77 points and the upper endpoint from −3.31 to −3.12.
- **FAIL — literal answer and feedback specifications.** The final parser enforces a whole-line match on the *stored suffix* of stdout. The feedback builder also caps extracted symbols at five and can supply public-name lists for missing attributes. Those details limit the claim about the exact registered implementation. The recorded 50.75 GPU-hours also exceeded the 40-hour budget, which does not enter the token frontier.
- **PASS — task and key scope, with one qualification.** The builder uses the registered full OptiBench third and audited MAMO set. The inherited reader documents original keys for all 202 OptiBench items, with 127 covered by the cited key audit and identical on that overlap. Independent key verification for the other 75 was unavailable.
- **PASS — aggregate and displayed results.** The weighted per-unit decision agrees with `metrics.json` and `table_e0232.md` to their displayed precision. The output-only result is −2.12 points [−2.77, −1.61]. MAMO alone is −0.43 [−0.98, +0.07], so the pooled KILL cannot be applied to every constituent task. The packet contains tables and no separate plotted figure. The per-unit file does not contain the raw traces needed to reconstruct the mechanism table independently.
- **PASS — external citations.** I verified the four papers identified by author, year and method. The packet includes code copied from E-0228 and E-0231 and an E-0230 reuse manifest. The complete predecessor records were unavailable for independent verification. [Chen et al., *Teaching Large Language Models to Self-Debug*](https://arxiv.org/abs/2304.05128) · [Shinn et al., *Reflexion: Language Agents with Verbal Reinforcement Learning*](https://arxiv.org/abs/2303.11366) · [Yue et al., *Large Language Model Cascades with Mixture of Thoughts Representations for Cost-efficient Reasoning*](https://arxiv.org/abs/2310.03094) · [Snell et al., *Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters*](https://arxiv.org/abs/2408.03314)

```audit
pass: true
verdict: kill
interval: "Pooled input-plus-output gain −3.7725 percentage points, registered paired 95% interval [−4.4623, −3.1244]."
blocking: []
nonblocking:
  - class: D
    flip: "kill -> kill on supplied evidence; hold if correction raises the upper endpoint by 3.1244 points"
    bound: "A final stdout line containing 'objective:' followed by 298 spaces and '34' is invalid under the registered contract. Its stored 300-character suffix parses as 34. This can change correctness, repair triggers, fallback calls and hull costs."
    finding: "gen.py parses full stdout at generation but stores out[-300:]. Routing and final grading parse that suffix again. The corrected smoke establishes ordinary labelled-line handling. The preserved rows cannot establish how often truncation changed a terminal line, and there is no demonstrated shift large enough to reverse KILL."
    fix: "Persist the contract answer parsed from full stdout and use it for both routing and grading. For existing ambiguous truncated rows, recover the complete terminal line and rebuild affected branches and hulls."
  - class: V
    flip: "kill -> kill for the pooled frontier"
    bound: "OURS scored 72.95% at 6,531 tokens versus DIFF at 71.42% and 6,194 tokens. On category A, FEEDBACK fixed 31% at 2,189 tokens versus THINK at 53% and 8,821 tokens. The observed accuracy and cost differences point in opposite directions."
    finding: "The frontier establishes that the registered allocation loses at matched cost. It does not establish the rival's specific prediction that OURS falls at or below DIFF, or that cheap repair has no value on visible failures."
    fix: "Record the five-task frontier KILL. Report the direct DIFF comparison with both costs and the visible-failure comparisons with both fix rates."
```