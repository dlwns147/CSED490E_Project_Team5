# Audit E-0242

## Recomputed verdict

**HOLD.** Neither Granite nor Nemotron won a task against the registered control hull. Only two of the ten cells met the futility rule, both on Granite. Gemma’s server failed to start, so the preregistered two-model minimum was met exactly.

| Registered row | Value | Reference scorer’s 95% interval | Decision |
|---|---:|---:|---|
| `models_generalizing > 1.5` | 0 | [0, 0] | WIN threshold missed by 1.5 |
| `cells_not_futile < 0.5` | 8 | [8, 8] | KILL threshold missed by 7.5 |

I recomputed both row values and their intervals from `per_unit.jsonl`. Each of the 2,320 problem–model units carries the same two experiment-wide counts, so every resample gives exactly 0 and 8. Those zero-width intervals are a consequence of the encoding. The uncertainty that matters for the decision is in the cell bounds below. I independently applied the registered thresholds to those bounds and recovered the same counts. I inspected the saved bootstrap bounds without rerunning the 2,000 draws.

## Per level and outputs

The reference scorer reports `by: {}`. The unit IDs identify model and task. The table gives the contribution of each cell to the two decision counts. Gains and bounds are in accuracy percentage points. The bounds are the builder’s simultaneous one-sided 95% lower and upper bounds. The token difference is mean input plus output for FB-1 minus SD-1.

| Model | Task | Problems | Control attaining hull | FB-1 − hull [lower, upper] | FB-1 − SD-1 | Extra tokens vs SD-1 | Cell decision |
|---|---|---:|---|---:|---:|---:|---|
| Granite | OptiBench | 202 | SD+C-1 | −1.65 [−4.34, +2.27] | −0.33 | 179 | Unresolved |
| Granite | MAMO | 656 | RESAMPLE-1 | −1.37 [−2.93, +0.90] | −0.97 | 76 | Futile |
| Granite | BWOR | 82 | SD-1 | −3.25 [−5.74, +0.37] | −3.25 | 76 | Futile |
| Granite | LogiOR | 92 | SD+C-1 | 0.00 [−2.17, +3.17] | +1.45 | 99 | Unresolved |
| Granite | optc | 128 | SD+C-1, SYM-C-1, RESAMPLE-1 tied | +2.08 [−0.39, +5.68] | +2.34 | 67 | Unresolved |
| Nemotron | OptiBench | 202 | SD+C-1 | −2.64 [−5.69, +1.80] | +6.60 | 182 | Unresolved |
| Nemotron | MAMO | 656 | SD+C-1 | −0.51 [−1.67, +1.18] | +0.10 | 142 | Unresolved |
| Nemotron | BWOR | 82 | SD+C-1 | 0.00 [−2.10, +3.05] | +1.22 | 326 | Unresolved |
| Nemotron | LogiOR | 92 | THINK | −2.90 [−6.00, +1.62] | −0.72 | 224 | Unresolved |
| Nemotron | optc | 128 | SYM-C-1 | −0.52 [−1.86, +1.43] | +0.52 | 298 | Unresolved |

Granite contributes zero wins and three non-futile cells. Nemotron contributes zero and five. By task, the non-futile counts are OptiBench 2, MAMO 1, BWOR 1, LogiOR 2 and optc 2. The +1-point margin falls inside the bounds of all eight unresolved cells. Granite optc alone clears +1 at the point estimate, but its lower bound crosses zero. No task meets the transfer rule.

**Nemotron OptiBench shows why the control matters.** FB-1 beats stderr alone by 6.60 points, with simultaneous bounds [+3.14, +10.07]. Adding the solver list and output contract to stderr gives 12.2% accuracy at 2,407 tokens, versus 9.6% at 2,464 tokens for FB-1. Of 606 CHEAP calls, 584 crashed and 21 hit the length limit. The mechanism record identifies 443 Nemotron first failures in the `import pywraplp: ModuleNotFoundError` stratum on this task. Granite OptiBench also had 86% of wrong answers classified as API failures, yet FB-1 and SD-1 each fixed about 25% of visible failures. A high API-error share alone did not identify a winning cell.

A paired unit illustrates what the aggregates count. On Granite `optibench-0`, FB-1 and SD-1 each scored 0/3, while SD+C-1 and SYM-C-1 each scored 1/3. The smoke record also distinguishes a readable wrong answer from a retry trigger. Granite printed `1900.0` against gold `5450.0` on a BWOR probe. That output is wrong and passes the format contract, so the policy accepts it without a repair.

**The mechanism remains unresolved for both families.** On shared failure strata, the reported FB-1 minus SYM-C-1 fix-rate gain was −3.64 points for Granite [−9.54, +2.92], with 301 family rows, and +1.36 for Nemotron [−0.76, +3.90], with 934. The respective family-minus-Qwen3-8B differences were −6.72 [−14.00, −0.02] and −4.67 [−14.38, +4.51]. Granite’s family-gain upper bound exceeds the +1-point specificity threshold despite its negative difference from Qwen. I inspected these intervals. The packet contains aggregate failure keys and token lengths, but no full-run generated programs, per-call stdout, logits, probabilities or token margins for independent inspection.

## Validity

- **PASS — coverage.** Each applicable arm has 202, 656, 82, 92 and 128 problem units across the five tasks for each running model. Three seeds are averaged per problem. Granite has six arms and Nemotron seven, including THINK. The registered architecture exception covers Gemma.
- **PASS — production scoring path.** Smoke and full finalization use `build242.py` and `scripts/score.py`. I traced strict final-line parsing, the shared CHEAP trigger, repair substitution, token charging, hull construction and the max-t decision. The builder pairs problem resamples across arms and models within task and rebuilds the hull on each draw.
- **PASS — fit/evaluation separation in the supplied code.** There is no fitted component. The generator selects registered evaluation IDs. Gold enters correctness scoring and retrospective failure classification. The repair prompt receives the problem, failed program and execution diagnostics.
- **PASS — matched baselines and registered rival.** All repair arms share the first pass and failure trigger. The registered controls, including RESAMPLE-1 and eligible THINK, enter each decision hull. The mechanism comparison uses FB-1 versus SYM-C-1 with common pooled stratum weights and Qwen3-8B as reference.
- **FAIL — independent job-stamp verification.** All 14 launches have terminal records. The eight full jobs returned 0, as did four probe/smoke jobs. The two Gemma attempts returned 1. The 12 gpu-server records agree with the separate gpu-server end-record file. The underlying START/EXIT logs and Slurm accounting records for jobs 1746662 and 1746668 are absent from the packet.
- **PASS — preregistration lock.** The independently calculated SHA-256 is `4f25ecdd58e7dea945f0dfe7c6b0c84aa0d9d2ed4398fa9d03de0ee8dd36e93c`, exactly matching `prereg.lock`.
- **FAIL — literal sanity criteria.** Granite produced a readable CHEAP answer. Nemotron’s recorded CHEAP probe crashed, although its arithmetic probe succeeded in both reasoning modes. Both models passed all five prompt fixtures after masking random sandbox paths. All ten raw shared-stderr prefix checks were false. The common program and request framing passed.
- **PASS — smoke scope and code continuity.** Both feasible models ran BWOR and optc, five problems each, three seeds and every applicable arm through production scoring. The 20 smoke units yielded decision rows 0 and 1. The smoke record reports 11/11 builder self-tests. The four supplied generation-file hashes match the smoke prefixes, and all eight full launch records cite the smoke-scoring code revision `d60914e1e867`.
- **PASS — decision aggregate and table.** Per-unit FB-1 accuracy counts and stored hull gains agree with `metrics.json` and the decision table at displayed precision in all ten cells. The two futile flags and both experiment counts agree. The packet contains a Markdown table and no separate figure.
- **FAIL — Qwen3-8B reference cost accounting.** All ten decision cells report zero unmeasured input charges. All five Qwen3-8B reference cells have missing charges. This limits the cross-family token comparison.
- **PARTIALLY VERIFIED — citations.** The three named model repositories exist under the registered identifiers. The prereg cites internal experiments by ID and supplies no paper titles. Copied source identifies E-0231, E-0232, E-0234 and E-0239. The packet does not establish their original record titles or independently verify E-0238 and the earlier interim measurements. [Google model card](https://huggingface.co/google/gemma-4-E4B-it) · [IBM model card](https://huggingface.co/ibm-granite/granite-4.1-8b) · [NVIDIA model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)

## What I could not check

The generator parses full stdout and then stores only its final 300 characters. Routing and grading reparse that suffix. A labeled last line with enough whitespace before a terminal number can therefore fail the full-line contract but pass after truncation. Without the full-run rows I could not compare the original parsed answer with the stored-suffix parse, establish an affected case, or quantify an effect on repair eligibility or accuracy. The imported gold comparator and original answer keys are also outside the packet. The verdict above is reproducible from the supplied scored units.

```audit
pass: true
verdict: hold
interval: "models_generalizing 0 [0, 0]; cells_not_futile 8 [8, 8]. These are exact intervals for repeated counts. Eight of ten simultaneous cell bounds include the +1-point margin."
blocking: []
nonblocking:
  - class: V
    flip: "hold -> hold"
    bound: "Qwen3-8B has 1,212, 656, 492, 552 and 256 unmeasured input charges across the five tasks, 3,168 total. OptiBench CHEAP and THINK both show zero mean input tokens."
    finding: "build242.py supplies an empty prompt-token lookup to Tok, which converts missing legacy input measurements to zero. The Qwen3-8B token totals and cost-matched hull comparisons cannot support the registered cross-family cost comparison. The two decision models have complete input charges."
    fix: "Load the E-0239 per-template intok measurements as build239.py does and rebuild the Qwen3-8B reference cells. Mark any remaining unmeasured cost comparison unavailable."
```