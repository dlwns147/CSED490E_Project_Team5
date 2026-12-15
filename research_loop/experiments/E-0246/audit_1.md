# Audit E-0246

## Recomputed verdict

**HOLD.** Qwen3-4B on MAMO was the sole winning cell. Its gain over the cost-matched hull was **+4.53 percentage points**, with simultaneous lower and upper bounds of **+1.92 and +7.86**. Promotion required a second winning model and at least one non-Qwen winner. KILL required all 40 cells to be futile. Only nine met that rule.

| Registered row | Recomputed value | Reference scorer’s 95% interval | Decision |
|---|---:|---:|---|
| `models_winning` | 1 of 8 | [1, 1] | Below 1.5. Zero non-Qwen winners. |
| `cells_not_futile` | 31 of 40 | [31, 31] | Above 0.5. KILL fails. |

I checked all 9,280 distinct problem-model units for each decision row. Every unit carries the same experiment-wide count. The two reference intervals therefore follow exactly from the data: every resample has mean 1 or 31. Those intervals measure no uncertainty about how many models would win on a new problem sample. The same duplication explains why `score.py` prints 1 and 31 within *every* model and task.

I separately matched all 40 stored cell gains in `per_unit.jsonl` to `metrics.json` and reapplied the registered thresholds to the cell gains and bounds. The resulting counts agree with the Markdown table. I recomputed the constant-row intervals analytically and inspected the 2,000-draw cell bounds and clustered mechanism intervals. I did not rerun the bootstrap or independently reconstruct every hull from the underlying arm means.

## Per level and outputs

Each entry below is the FRESH+FB gain over its cost-matched hull, in percentage points. **W** marks a win and **F** marks registered futility. An unmarked cell is unresolved. The margins give the actual factor-level counts.

| Model | OptiBench | MAMO | BWOR | LogiOR | optc | Winning / non-futile cells |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B | −1.93 F | −0.06 F | −0.86 F | −1.36 F | −0.94 | 0 / 1 |
| Qwen3-4B | −2.03 | **+4.53 W** | +1.04 | −1.71 | −0.38 | 1 / 5 |
| Qwen3-8B | −2.77 | +1.01 | −1.30 | +1.16 | +0.53 | 0 / 5 |
| Granite | +3.23 | +1.17 | +0.77 | −0.05 | −1.04 | 0 / 5 |
| Nemotron | −0.69 | −0.63 | −1.52 | −2.81 | −1.30 | 0 / 5 |
| Gemma | −4.13 F | −1.02 F | +0.41 | −1.45 | −0.26 F | 0 / 2 |
| Phi | +0.33 | +0.86 | −0.41 | +0.17 | −0.52 F | 0 / 4 |
| Llama | −0.83 | +0.94 | −0.03 | 0.00 F | +0.26 | 0 / 4 |
| **Winning models / non-futile cells** | **0 / 6** | **1 / 6** | **0 / 7** | **0 / 6** | **0 / 6** | **1 / 31** |

Granite–OptiBench was the closest non-Qwen candidate for promotion. Its +3.23-point estimate had bounds of **[−0.93, +8.54]**, so the sign was inside the noise. Conversely, Phi–BWOR narrowly escaped futility with an upper bound of +1.02. None of the 20 THINK-fallback cells won, and six met the registered futility rule. The full cell bounds and the arm-level accuracy and token charges are in the [results table](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0246/calls/audit_1/experiments/E-0246/results/table_e0246.md:965).

The winning cell illustrates why the cost constraint matters. On Qwen3-4B–MAMO, FRESH+FB scored 42.1% at 1,494 tokens against a 37.5% hull at that budget. FB-1 reached 49.6% at 1,992 tokens and fixed 40.8% of triggered attempts versus 30.1% for FRESH+FB. The win supports the registered budget-specific claim.

The informative-fact contrast had a positive lower bound in five cells: Granite–OptiBench (+7.1 points), and Qwen3-4B (+17.5), Qwen3-8B (+11.4), Nemotron (+2.8) and Llama (+2.7) on MAMO. BWOR, LogiOR and optc supplied no positive fact-use result. The two registered mechanisms also separated on Phi–MAMO. Adding code reduced correctness by **29.3 points [−31.8, −26.8]**, while the informative-fact contrast was **−4.3 [−8.6, +0.3]**. On Qwen3-4B–OptiBench, adding code instead helped by **6.9 [+2.0, +11.7]**. The failure categories help explain why a fresh-arm gain alone cannot establish fact use: on Phi–MAMO, FRESH+FB fixed 37% of 978 output-contract failures. [Triggered contrasts and failure categories](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0246/calls/audit_1/experiments/E-0246/results/table_e0246.md:1039)

The output records support these distinctions. On Phi’s `mamo_complex-100`, seed 2, FRESH+FB printed the gold value `96.0` in 1,108 output tokens. FRESH+SYM had a syntax error. The code arm called `Solve` on an `Objective` and crashed after 1,071 tokens despite a mean sampled-token log probability of −0.004, compared with −0.115 for the correct program. On Qwen3-4B’s `mamo_complex-142`, seed 2, all three programs ran. FRESH+FB printed the correct `394338.00000000006`, FRESH+SYM printed `No Best Solution`, and the code arm printed `378586.83`. That row was flagged *uninformative* and supplies no evidence for the informative-fact claim. The records contain sampled-token log-probability summaries. Full alternative-token logits and margins were unavailable. [Output examples](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0246/calls/audit_1/experiments/E-0246/results/examples.md)

## Validity

- **PASS — Coverage.** Each model contributed 202 OptiBench, 656 MAMO, 82 BWOR, 92 LogiOR and 128 optc problems, with three seeds averaged per unit. The 20,792 triggered attempts produced 62,376 new outputs across the three arms. The final completeness check reports zero missing model-task-seed-arm groups.
- **PASS — Production scorer.** Generation and replay use the strict last-nonempty-line parser. It accepts a full numeric line or the exact infeasibility string after successful execution. Numeric grading uses tolerance `max(0.01, 0.001 × |gold|)`. The policy charges input and output tokens for every reached call. I found no exported correct row with an execution-failure status.
- **PASS — Fit/evaluation separation.** The policies have no fitted component. Prompts use the question and the same attempt’s failure information. Gold enters grading and retrospective failure classification. Reuse of problem IDs across arms preserves the registered pairing.
- **PASS — Matched baseline and registered rivals.** The fresh arms share the CHEAP prompt, trigger and RESAMPLE-1 seed. The primary hull includes the registered repair and resampling controls, plus THINK and the charged fallback/agreement policies for Qwen and Nemotron. The code-content qualification appears below.
- **FAIL — Run records.** Of 80 launch records, 77 have matching START/EXIT evidence when the separate gs11 manifest is included. Four Gemma smoke exits appear only in that side manifest. The other three launches were Gemma Slurm jobs recorded as cancelled before start. Their submission IDs are present, but I could not verify their terminal scheduler states from the supplied records.
- **PASS — Preregistration lock.** The SHA-256 of `prereg.md` matches `prereg.lock`: `c860ec13b40dd69d0db03cef37b35c5837e23ab68dc622d5b5d9d056af370b6e`.
- **PASS — Sanity and production smoke.** The sanity artifacts record agreement for all 40 source cells, 40 sampled prompt-prefix checks, 20,792 fact-line and symbol-label checks, and 15 Qwen replay cells. Final smoke covered eight models, two tasks, five problems and all three fresh arms, yielding 621 rows. The prompt-prefix test does not establish that the appended program is complete.
- **FAIL — Exact smoked revision throughout.** Final smoke used `74c7b7a96d30`. Four recovery launches used `23c08f3efa5a`. The recovery script documents a change to server packing and resume behavior. I could not verify byte identity of the generation and scoring files across those two revisions.
- **FAIL — Exact treatment definitions.** The code control caps the earlier program at 12,000 characters. The informative selector also admits zero-argument signatures. Both discrepancies occur in recorded attempts.
- **PASS — Aggregate and figure agreement.** The decision counts, all 40 stored gains and the rounded primary table agree. There is no separate result figure.
- **PASS — Citations.** I checked the titled preregistrations for E-0231 (CHEAP failure analysis), E-0233 (up-front model errata), E-0239 (small-model repair comparisons), E-0242 and E-0244 (non-Qwen repair comparisons), E-0243 (THINK fallback) and E-0245 (fact informativeness). Each exists and covers the cited subject. The preregistration cites no external paper by title.

## Findings

There is no blocking verdict flip. Three qualifications affect what can be claimed from individual cells.

```audit
pass: true
verdict: hold
interval: "Reference rows: models_winning 1 [1, 1], cells_not_futile 31 [31, 31]. Both intervals follow from duplicated counts. Sole winning cell: Qwen3-4B–MAMO +4.53 points, simultaneous lower/upper bounds [+1.92, +7.86]."
blocking: []
nonblocking:
  - class: V
    flip: "hold -> hold"
    bound: "On Qwen3-4B, OptiBench-378, seed 1, the stored CHEAP program exceeded 40,000 characters. The code arm received at most 12,000 and crashed."
    finding: "The anchoring contrast measures exposure to a program prefix on long attempts. The registered intervention specified the failed program verbatim. The sanity test checks that the code arm extends the fact prompt, so it passes a truncated program."
    fix: "Qualify the current result as a capped-code contrast. To recover the registered contrast, replace the affected code-arm attempts with full-program prompts and rebuild their cells’ contrasts and hulls."
  - class: V
    flip: "hold -> hold"
    bound: "Llama–LogiOR had one correct seed out of 276, zero repairs by every fresh arm on 248 triggers, and a hull gain of 0 [0, 0]. With 92 problems, a true 1% class of fresh-only successes would be missed with probability 0.99^92, about 40%."
    finding: "The one shared success disables the all-zero safeguard. Every observed bootstrap draw ties, so the registered calculation calls this cell futile without resolving a one-point population gain."
    fix: "Keep the registered tally and qualify this cell’s futility. Treating its zero-variance tie as unresolved gives 32 non-futile cells and the same HOLD."
  - class: V
    flip: "hold -> hold"
    bound: "Eleven attempts passed the informative selector solely through a no-argument signature. Gemma’s OptiBench-0, seed 1, delivered Constraint._chain_constraints(self). Seven of the eleven were in Gemma–OptiBench."
    finding: "The locked definition requires named parameters or explicit non-existence with real names. The implementation also accepts signatures with no parameter beyond self, changing the informative-stratum denominator."
    fix: "Exclude the eleven attempts from the informative stratum and recompute its paired intervals in the affected cells. The primary hull and all-trigger contrasts use the same attempts as before."
```