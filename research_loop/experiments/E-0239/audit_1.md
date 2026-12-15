# Independent audit of E-0239

**PROMOTE FB-1 on MAMO under the final registered comparison.** One repair with tool-sourced feedback beats the single-pass and one-repair frontier by **2.30 percentage points** at matched input-plus-output tokens. The registered lower bound is **+1.64 points**. The 4B and 8B models carry the win. All four other tasks meet the registered futility rule, including BWOR, where the interval crosses zero but ends below +1 point.

## Recomputed verdict

| Registered row | Value | Scorer 95% interval | Threshold | Result |
|---|---:|---:|---|---|
| WIN · `tasks_won` | 1 | [1, 1] | > 0.5 | Met |
| KILL · `tasks_not_futile` | 1 | [1, 1] | < 0.5 | Missed |

I recomputed both count intervals exactly. Each of the 3,480 entries for each metric contains the same global count of 1, so every resampled mean is 1. Those intervals convey no uncertainty about which task wins. The uncertainty that matters is in the five task comparisons below. I recomputed the task point gains from the cell gains in `per_unit.jsonl` and applied the thresholds to the recorded bounds. I inspected the bootstrap implementation, critical values, standard errors and paired intervals. I did not regenerate the 2,000 draws or independently rebuild every hull from the underlying arm rows. The decision rows, `metrics.json` and the primary table agree. [Per-unit records](./experiments/E-0239/results/per_unit.jsonl) · [Metrics](./experiments/E-0239/results/metrics.json) · [Primary table](./experiments/E-0239/results/table_e0239.md)

## Per level and outputs

All gains are percentage points. The model columns show FB-1 accuracy minus the best measured baseline mixture at that model’s FB-1 token cost. Each task has the same problems in all three model cells, so the task gain is the mean of those three gains. The final registration has one FB policy. The unit file carries task and model in its IDs and supplies no `by` fields or seed-level intervals.

| Task | Problems per model | 1.7B | 4B | 8B | Task gain | Registered max-t bounds | Won / non-futile |
|---|---:|---:|---:|---:|---:|---:|---:|
| OptiBench | 202 | −3.47 | −0.70 | −0.35 | −1.51 | [−2.42, −0.20] | 0 / 0 |
| MAMO | 656 | −0.30 | +2.21 | +5.00 | **+2.30** | **[+1.64, +3.25]** | **1 / 1** |
| BWOR | 82 | −1.09 | −1.22 | −0.89 | −1.07 | [−2.43, +0.89] | 0 / 0 |
| LogiOR | 92 | −1.67 | −1.51 | −3.54 | −2.24 | [−3.65, −0.22] | 0 / 0 |
| optc | 128 | −1.35 | −1.72 | −1.31 | −1.46 | [−2.46, −0.03] | 0 / 0 |

MAMO clears +1 point even at its lower bound. BWOR clears futility by only 0.11 point. Counting output tokens alone would change BWOR’s point estimate to +0.28, which illustrates why charging prompt tokens matters. The code calibrates each side of the max-t bounds at 95% across tasks. It does not establish joint 95% coverage of both sides together. [Bootstrap and decision code](./experiments/E-0239/code/build239.py) · [Band implementation](./experiments/E-0239/code/build234.py)

| Task | FB-1 minus symbol-names control, 95% paired interval | FB-1 minus stderr-only control, 95% paired interval |
|---|---:|---:|
| OptiBench | −0.22 [−1.10, +0.66] | +3.08 [+1.60, +4.62] |
| MAMO | **+2.57 [+1.88, +3.27]** | **+6.66 [+5.88, +7.47]** |
| BWOR | +0.81 [−0.14, +1.76] | +1.63 [+0.41, +2.98] |
| LogiOR | +0.12 [−0.72, +0.85] | +0.60 [−0.12, +1.45] |
| optc | −0.43 [−1.13, +0.17] | −0.69 [−1.65, +0.26] |

**Fact credit passes on MAMO.** Against the symbol-names control, the paired effects are +0.10 [0.00, +0.25] at 1.7B, +2.54 [+1.17, +3.96] at 4B and +5.08 [+3.46, +6.66] at 8B. The task also matters within MAMO. Counting seed outcomes from the per-unit accuracies, **150 of the 152 net additional correct answers** come from the 545 easy problems. The 111 complex problems contribute two net answers across three models and three seeds, about +0.20 point. No task meets the registered ±1-point equivalence rule for stderr-only feedback. [Per-unit records](./experiments/E-0239/results/per_unit.jsonl) · [Paired intervals](./experiments/E-0239/results/metrics.json)

The outputs support a specific mechanism. On 8B MAMO, FB repaired 49% of 555 category-A failures, versus 30% for symbol names, 24% for stderr and 39% for a fresh draw. Among the 346 failures with an identified symbol, that symbol failed again in 9% of FB repairs and 45% of symbol-names repairs. On `mamo_easy-102`, the original program called `SumArray.Value()`. FB supplied the available method `solution_value` and the repair printed the gold value `1300`. The symbol-names repair produced no answer. On the 323 category-D failures, FB and the names control fixed 69% and 71%, respectively. The advantage is concentrated where the traceback supplies a library fact the model can use. [Mechanism rows](./experiments/E-0239/results/table_e0239.md)

### Why Qwen3-1.7B CHEAP scored zero

**The four zeros are exact under the registered reader. Most attempts crashed, and some of the programs that ran computed the right objective but printed it in the wrong format.** I found no evidence of a model-wide chat-template or code-extraction failure. All 3,234 attempts on these four tasks reached program execution. The source lane identifies `Qwen/Qwen3-1.7B`, invokes CHEAP without `--think`, and invokes THINK separately. The same reader accepted one 1.7B CHEAP answer on BWOR and accepted 1.7B THINK answers on OptiBench.

| Task | Attempts | Runtime errors | Ran to completion | Hit generation length limit | Mean output tokens | Strict correct |
|---|---:|---:|---:|---:|---:|---:|
| OptiBench | 606 | 562 | 44 | 0 | 676 | 0 |
| MAMO | 1,968 | 1,935 | 33 | 5 | 618 | 0 |
| LogiOR | 276 | 262 | 14 | 20 | 1,729 | 0 |
| optc | 384 | 363 | 21 | 17 | 2,151 | 0 |

For example, `optibench-75` crashed on nonexistent `solver.INFINITY`, `mamo_easy-44` passed `None` where `NumVar` required a numeric bound, and `logior-prob_032` failed on `import pywraplp`. Of the programs that ran, `optibench-51` printed `Optimal profit: 14.0`, `mamo_easy-508` printed `Optimal total cost: 100`, `logior-prob_053` printed `Optimal total distance: 48`, and `optc-129` printed the gold objective `62` followed by the selected locations. All four contained the correct objective and violated the bare-final-line contract. Other completed programs were substantively wrong, including `optc-44`, which printed 65 against gold 127.

Even crediting **every** completed program would recover at most 112/3,234, or 3.46%, across the four tasks. Changing the stdout reader cannot recover the 3,122 runtime errors. The raw records preserve extracted programs, stdout, stderr, token counts and finish reasons. Full pre-extraction replies, rendered chat prompts and token probabilities were unavailable, so the effect of a different chat template cannot be quantified. [Raw run records](~/SJ/POSTECH/nlp_data/rloop_raw/E-0239/raw) · [Source generation log](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0236/results/logs/E-0236-full-q17b-optibench-s123.log) · [Strict reader](./experiments/E-0239/code/feedback.py)

## Validity

- **PASS — Coverage.** Each of the ten final arms has 3,480 accuracy rows. All 15 model-task cells have their registered problem counts, zero reported missing problems and zero unmeasured input-token entries.
- **PASS — Production scorer.** I traced the successful-status check, full-line numeric or `No Best Solution` reader, gold comparison, visible-failure trigger, repair replacement, token charges and hull interpolation. I found no scoring bug that flips the registered rows. [Arm builder](./experiments/E-0239/code/build239.py) · [Reference scorer](./scripts/score.py)
- **PASS — Fit/evaluation separation for the measured policies.** The policies perform no fitting on evaluation units. DOC indexes installed-library documentation. Prompts use the question and observed execution failure. Gold enters grading and retrospective failure classification. The baseline frontier is rebuilt on paired problem draws as registered.
- **PASS — Matched baseline and registered rival.** The final comparison includes CHEAP, THINK, SC-3, DIFF, fresh resampling, stderr, stderr plus contract and solver list, symbol names, and document retrieval. Repair arms share the initial program and visible-failure trigger. Both input and output tokens enter the frontier. Amendment 3 removed SD-10 and OptiMind-5 after generation. I verified their exclusion. The claim that nobody had inspected their results before the amendment cannot be independently verified. The verdict covers the final one-repair and single-pass comparators.
- **FAIL — Every job exit agrees with its record.** The primary `jobs.jsonl` gives 4B smoke return code −1 and end stamp `1796585277`. Its log and the gpu-server exit ledger both give return code 3 at `1796585172`. The two moved Slurm smoke submissions also lack terminal scheduler evidence in the packet. The finalized production lanes have terminal records, including failed partial lanes followed by successful completion runs. [Job ledger](./experiments/E-0239/jobs.jsonl) · [4B smoke log](./experiments/E-0239/results/logs/E-0239-smoke-q4b.log)
- **PASS — Preregistration lock.** The SHA-256 of the supplied final preregistration matches `prereg.lock` and the full score record, `962945b4a8be00a2a7fe69b2588df6c5e3bce22687175ec0d5efd448c98f0562`.
- **PASS — Prompt and retrieval sanity.** All ten fixture prompts passed the detail-block comparison. Four of ten DOC retrievals named the failing symbol. [Fixture results](./experiments/E-0239/results/sanity01.json)
- **FAIL — Exact max-t sanity fixture.** The smoke record says 15/15 passed. In the supplied source, the hand calculation interpolates the largest two of five ordered values with weight 0.6. For the production routine’s 0.95 linear quantile the weight is 0.8. The fixture therefore cannot certify this exact source. Production uses `np.quantile(..., 0.95)` directly. [Fixture](./experiments/E-0239/code/build239.py:176) · [Smoke record](./experiments/E-0239/results/smoke/smoke.md)
- **FAIL — Exact smoked-code identity.** The successful smoke covered 1.7B and 4B × BWOR and optc × five problems, through the production scorer. Smoke-r3 rechecked cached outputs. The initial full lanes share its `7b1d0f2602bb` revision, but the successful 4B completion lanes record `1de8bf9e864d`, and the final hull was amended after smoke. Exact end-to-end identity is unverified.
- **PASS — Primary table and figures.** The 15 reported cell gains, five task gains and decision counts agree with the per-unit summaries at displayed precision. No standalone result figure was supplied.
- **PASS — External citation titles.** I verified the papers behind OptiCycle, OptiMind, DAG++, Self-Debug and ReAct. The internal E-series results cited as motivation were outside this blind audit’s evidence set. [Harnessing Language Models as Optimization Modeling Agents](https://arxiv.org/abs/2610.30917) · [OptiMind: Improving Small Language Models for Optimization Modeling through Formulation Guidance and Multi-Turn Learning](https://arxiv.org/abs/2509.22979) · [On Mitigating Code LLM Hallucinations with API Documentation](https://arxiv.org/abs/2407.09726) · [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128) · [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)

```audit
pass: true
verdict: promote
interval: "MAMO +2.30 pt [+1.64, +3.25], registered simultaneous directional bounds inspected. tasks_won 1 [1,1] and tasks_not_futile 1 [1,1], count intervals recomputed exactly."
blocking: []
nonblocking:
  - class: V
    flip: "promote -> promote on MAMO under the final comparator set"
    bound: "MAMO frontier gains are −0.30, +2.21 and +5.00 pt at 1.7B, 4B and 8B. Easy problems contribute 150 of 152 net correct seed outcomes over the names-only control."
    finding: "The pooled MAMO win supports the 4B and 8B cells. Evidence for the added library facts concentrates on easy MAMO problems."
    fix: "Record the task win with its three model gains and the easy/complex split for fact credit."
  - class: V
    flip: "promote -> promote under the strict executable-output contract"
    bound: "1.7B CHEAP had 0/3,234 strict successes on the four queried tasks. Each task contains a completed program with the correct objective in noncompliant stdout. The other 3,122 attempts crashed."
    finding: "Zero strict accuracy understates how often the model computed a correct objective, while runtime failures explain most of its performance loss."
    fix: "Label the metric strict executable-output accuracy and retain the crash counts beside the zeros."
```