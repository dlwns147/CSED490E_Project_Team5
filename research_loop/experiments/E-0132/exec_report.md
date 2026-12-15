# E-0132 CONFFLOOR exec report

E-0132 measured final-message, lowest-group and floored DeepConf confidence signals within one-right-one-wrong Euler pairs on the 510-attempt E-0107 bank, using E-0129 corrected labels (261 of 510 correct, 51.18%; 1 label changed vs the recorded 260, 50.98%). CPU only, 0 GPU-h. All seven pre-run sanity tests passed. Three of the four primary endpoints failed their pre-run gate (P1, P2, P4), so they are descriptive only; P3 passed its gate.

## Commands
`rloop job --exp E-0132 --gpus 0 --name nlp_e0132_{one,full} -- srun -J nlp_e0132_{one,full} -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem={8G,12G} ~/venvs/bfcl/bin/python code/conffloor.py <E-0107 results> <out> [onecheck] --labels experiments/E-0129/results/attempts_final.jsonl` (code `code/conffloor.py`; tokenizer `~/SSD/huggingface/openai/gpt-oss-120b/tokenizer.json` for structural-token detection). Job times 9.5 s and 17.6 s (results/jobs.jsonl). The logged one-item job ran an earlier revision (a NaN in the short-list profile and a pass rule that needed 9 of 10 on a 3-attempt sample); both were fixed before the full run, and the full run also contains the one-item set.

## Sanity tests (results/sanity_prerun.json, analysis.json)
1. Recorded labels + variable-length mean reproduce E-0123: early 0.4194, terminal 0.7258 (targets 0.419 / 0.726): pass.
2. Floor fixtures (3, 4, 5, 6 entries; F1, F2; scalar and vector code): pass.
3. Planted beta 0.5 (true rate 0.638) coverage 0.98; beta 0 coverage 0.98 (200 sims, 10,000 resamples): pass.
4. Order-statistic fixture (blocks of 2 vs 4, iid): full 0.659 (predicted 0.667), equal-length 0.502: pass.
5. Planted within-cell rho 0.5 recovered as 0.598 (inside +-0.1, close to the edge); rho 0 gives 0.003 with the interval inside +-0.30 in 97.5% of 40 sims: pass.
6. Final-channel extraction: 10 of 10 random attempts equal the stored `final` (drawn from the 124 attempts whose last request holds a final message): pass.
7. Join: logprob lengths = out_tokens = token-id lengths for all 510; accuracy 51.18% corrected vs 50.98% recorded.

## Interpretation choices (executor)
- Final message: for the 385 submitted attempts the last request ends in a python tool call, so the prereg's "final channel marker of the last request" exists only for 124 unsubmitted attempts (all wrong, no pairs). I used the LAST `<|channel|>final<|message|>` message anywhere in the attempt (432 attempts; the 78 without it are stage-0 attempts), window = first <= 64 tokens after the marker including the terminator. Test 6 uses the 124 last-request cases.
- Content-only removes harmony special tokens and the `\boxed{` ... matching `}` wrapper tokens (422 attempts keep at least one content token).
- Set `all` = attempts with a final message and content tokens; P2 uses set `all`; P3 uses cells of those attempts with calls vs content-only final-message log-probability.
- Lowest group: n < 1024 uses the whole-trace mean; D = 1 if the right member has the higher lowest-group confidence (ties 0.5); equal-length cut = first n_min tokens; eligible pairs n_min >= 1024 and unequal counts.
- G1 MDE = 2.80 x mean bootstrap SD over 50 planted-null simulations on the actual pair structure; G2 MDE = 2.80 x bootstrap SD of the observed shift; G3 = bootstrap SD of rho_w.
- Bonferroni over the 4 primary endpoints (alpha 0.05/4); the terminal endpoint S1 uses the same level.
- metrics.json: no nulls. For an endpoint whose gate failed, the win/kill metrics hold an uninformative interval (rate lo 0, hi 1; shift lo -1, hi 1) so that neither a win nor a kill fires (the prereg's HOLD); real values are in analysis.json and the `raw_*` metrics, gate flags in `gate_pass_*`.

## Gates
| Gate | Value | Pass |
|---|---|---|
| G0 pairs / problems: all 54 / 29, landmark 60 / 30, submitted 34 / 19 | P1 needs 31 problems | no (29) |
| G1 P1 MDE (null-sim) | 0.215 (observed-bootstrap 0.157) | no (> 0.20) |
| G1 P4 MDE | 0.205 (observed 0.183) | no |
| G2 iid-block shift 0.042 vs MDE 0.083 | | no |
| G3 SE(rho_w) 0.023 | <= 0.15 | yes |

## Results (adjusted 95% intervals, problem-clustered, one bank, three non-independent seeds)
| Endpoint | Estimate | Adjusted interval | Problems | Gate | Prediction |
|---|---|---|---|---|---|
| P1 wrong-higher rate, content-only final log-prob | 0.517 | [0.379, 0.655] | 29 | failed | win lo > 0.5 and kill hi < 0.5: HOLD (neither would hold anyway) |
| P1 legacy (descriptive) | 0.724 | [0.552, 0.879] | 29 | | |
| P1 whole-trace (descriptive) | 0.431 | [0.259, 0.621] | 29 | | |
| P2 shift D_full - D_eq | -0.017 | [-0.086, 0.052] | 29 (54 eligible pairs) | failed | HOLD; D_full 0.621, D_eq 0.638, iid prediction +0.042 |
| P3 rho_w (calls vs content-only confidence) | 0.033 | [-0.044, 0.093] | 141 cells | passed | win hi(abs) < 0.30: met (0.093); kill lo(abs) > 0.30: not met |
| P4 early right-higher, F1 (F2 identical) | 0.433 | [0.267, 0.600] | 30 | failed | HOLD; win hi < 0.5 and kill lo > 0.5 not met |
| S1 terminal right-higher, F1 (F2 identical), landmark | 0.733 | [0.550, 0.883] | 30 | n/a | win lo > 0.60: not met; kill hi < 0.60: not met |
| S1 terminal, submitted pairs F1 | 0.658 | [0.421, 0.868] | 19 | | |
Secondary (analysis.json): early-minus-terminal difference -0.300 [-0.567, 0.000] (30 problems); equal-reminder pairs: terminal 0.667 [0.333, 0.917] (12 problems), early 0.542; length within 1.5: terminal 0.750 [0.525, 0.925], early 0.375; recorded labels: P1 0.517, early 0.419, terminal 0.726; reminder rule on submitted differing pairs 0.833 [0.500, 1.000] (12 problems); legacy-minus-content attempt mean 0.0003 (sd 0.093; legacy-minus-content rate difference 0.207); short lists: 11,031 of 5,252,168 tokens (0.21%), mean top-1 log-probability -4.05. F1 and F2 give identical rates at this resolution. The exact structural-share decomposition of the legacy shift was not computed (only attempt-level and rate differences).

Files: results/analysis.json, rows.jsonl, pairs.jsonl, sanity_prerun.json, metrics.json, logs_txt/, jobs.jsonl.
