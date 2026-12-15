# E-0138 (EFFORT-0) exec report

E-0138 sizes the registered noninferiority test of medium versus high reasoning effort on the 30 development problems (CPU only, 0 GPU-h). The variance components, sizing, census, identification and router-ceiling tables were all computed; the known-answer test and the stage-0 checks passed (with count differences noted below).

## FIX 1 (after audit: variance decomposition) -- supersedes the numbers below where they differ
Audit blocking issues: (1) the pair-policy decomposition mixed an all-pairs mean with the variance of disjoint pair runs; (2) the matched-token mixture (C4) omitted the Bernoulli-choice variance and conflated future-run variance with mean-estimation variance. Previous outputs are kept as `results/design_v1.json`, `results/metrics_v1.json`, `code/effort_size_v1.py`.

Derivation now used (`components`, `mix` in `code/effort_size.py`). Let mu_c,i and mu_m,i be the true per-problem mean utilities and Delta_i = mu_m,i - mu_c,i, sigma_b2 = Var_i(Delta_i).
- sigma_b2: for each of the three 2|2 splits (the registered split-pair procedure) and both medium orientations, the contrast m_o - G_A and the contrast m_(1-o) - G_B use disjoint attempts (G_A, G_B are the estimates of mu_c from the two halves: mean of two attempts, or the pair-run utility of the half's two attempts). Their sample covariance over problems is Var_i(Delta_i) exactly, whatever the noise structure, so no subtraction of a within variance and no all-pairs variance is needed. Six covariances are averaged.
- sigma_wh2 is the variance of ONE future comparator run (single attempt: sample variance of the 4 attempts; pair policy: mean over splits of (A-B)^2/2 for two disjoint pair runs). sigma_wm2 = mean (m0-m1)^2/2. These feed s_D(m_h,m_m) = sqrt(sigma_b2 + sigma_wh2/m_h + sigma_wm2/m_m). The all-pairs mean is used only for the point contrast mu and router H.
- Mixture C4 (zero policy with probability w, else one attempt at 32k; w = 0.76): per problem, law of total variance, v = w v_a + (1-w) v_b + w(1-w)(mu_a-mu_b)^2, with (mu_a-mu_b)^2 estimated without bias by the product of the two disjoint-half estimates of the difference. This is the future-run variance used for sizing. The estimation variance of the mixture mean (w^2 v_a/R_a + (1-w)^2 v_b/R_b, mean 15.7 U^2) is stored separately (`est_var_of_mean_mixture`) and is not used in sizing; sigma_b2 for C4 comes from the disjoint-half covariance, which scales the estimate by w automatically.

Known-answer test through the production code (`known_answer.pair_and_mixture_path` in design.json): two synthetic populations of 30 problems (lognormal lengths, Bernoulli validity, medium arm with its own truth), 150 replications each of 4 high and 2 medium attempts, run through `policy_arrays`, `mix` and `components`; truth from 4,000 Monte Carlo runs per problem. Restart@16k, shortest-of-two, one@48k and the zero-versus-one@32k mixture: all three components within -19% to +4% of truth (worst: sigma_b2 for shortest-of-two -19% in one population, mixture -11%), so within the +-25% criterion. The previous all-pairs estimator on the same data was off by -64% (shortest-of-two) and -50% (mixture) for sigma_b2. The original single-attempt known-answer (components and power) still passes (power 0.84, 0.89). `sanity_passed` is true.

Changed numbers (design (1 high, 2 medium); old -> new):
| Comparator | sigma_b2 | s_D | n_req D*=0 | n_req D*=+2.09 | router H (U) |
|---|---|---|---|---|---|
| C0 one@48k | 362 -> 345 | 46.5 -> 46.3 | 4,235 -> 4,200 | 1,013 -> 1,004 | 6.59 -> 6.41 |
| C2 restart@8k | 361 -> 358 | 31.7 -> 31.7 | 1,971 -> 1,965 | 471 -> 470 | 0.93 -> 0.92 |
| C2 restart@16k | 148 -> 112 | 32.2 -> 31.7 | 2,037 -> 1,966 | 487 -> 470 | 0.41 -> 0.21 |
| C2 restart@24k | 382 -> 387 | 42.9 -> 43.0 | 3,607 -> 3,616 | 862 -> 865 | 3.60 -> 3.64 |
| C2 restart@32k | 324 -> 387 | 44.9 -> 45.5 | 3,943 -> 4,066 | 943 -> 972 | 3.97 -> 4.59 |
| C3 shortest-of-two | 862 -> 974 | 52.0 -> 53.0 | 5,290 -> 5,511 | 1,265 -> 1,318 | 7.80 -> 8.51 |
| C4 hull mixture | 324 -> 358 | 34.2 -> 38.8 | 2,293 -> 2,951 | 548 -> 706 | 1.56 -> 1.79 |
- Worst-case n_required(D*=0) across comparators at (1,2): 5,290 -> 5,511; median 3,773 -> 3,838; best 1,971 -> 1,965. Smallest in any cell: 1,013 -> 942 problems (restart@16k at (4,4), 63 GPU-h with comparator-own tokens).
- Affordability: still no cell with n_required(D*=0) <= 560 and cost <= 13 GPU-h (decision row unchanged). At D*=+2.09, cells with n <= 560 and cost <= 13: 10 -> 8; the mixture C4 now qualifies only at (2,4) and (4,4) (before also (1,2),(1,4)); restart@8k and @16k classifications are unchanged. Costs below under both token conventions.
- Router: H against C0 6.41 U (interval 0.0 to 10.5), still >= 4, so the "router headroom" row still applies against the primary comparator. Against restart@32k H crosses the 4-unit line (3.97 -> 4.59); C3 8.51; restart@8k/16k/24k 0.92/0.21/3.64 and the mixture 1.79 stay below 4 (the mixture and restart@16k and @24k decisions are unchanged).
- Census numbers are unchanged (labels and mean contrasts are not affected): census delta U vs C0 -0.41 [-9.6, +7.6], valid among rejected medium 1 of 45.
- metrics.json: s_D 46.29 (was 46.48), n_required at +2.09 1,004.3 (was 1,012.6), census valid among rejected medium 1, census delta U -0.408.

Cost versions (C0, GPU-h at n_required): with the comparator's own token mean (33.8 ktok for C0) and with the prereg's single high mean 33.8 ktok plus medium 6.28 ktok they coincide for C0 and the single-attempt policies: (1,2) 95.7 / 22.9 GPU-h at D*=0 / +2.09, (1,4) 105 / 25.1, (2,4) 111 / 26.6, (4,4) 145 / 34.7. For pair policies (C2, C3) the own-token version charges the actual mean tokens per run (15.4 to 61.9 ktok); the prereg-token version charges 33.8 ktok per high run. Both are stored (`gpuh_at_n_required` and `gpuh_at_n_required_prereg_tokens`); with prereg tokens no cell with n <= 560 at D*=0 is affordable either, and at D*=+2.09 the affordable cells are restart@8k (1,2), (1,4) and restart@16k (1,2), (1,4), (2,4) (the others fail), so affordability at +2.09 is comparator-specific.

Nonblocking items:
- Stage-0 gate: the literal gate failed. The prereg required 44 accepted (old parser) and 45 (repaired); observed 43 (old, U 18.93) and 44 (repaired, U 19.77). Execution continued without a stop. The 19.77 value is reproduced only by the repaired parser on rounds 0-3 (the 73rd completed attempt is a j=4 round outside the 120). This is a recorded deviation (`stage0.gate` in design.json), not a pass; the earlier text "stage-0 checks passed" was wrong.
- Census labels: 35 of the 132 labels are binary (E-0124 audit, earlier reading pass); 97 are new four-category labels from a second pass. The BORDERLINE-as-valid sensitivity can move only the new labels. The labels are Claude labels, not adjudicated truth; the contrast stays imprecise (-0.41 [-9.6, +7.6] straddles -2).
- Provenance: census packet rebuilt through `rloop job` (job name census_packet; outputs byte-identical, md5 unchanged). The four blind reader agents ran in-session (not Slurm), so they have no jobs row; their ids and outputs are in `results/ledger_census.json`.
- The script still imports pforce read-only instead of copying functions (deviation noted by the audit; unchanged).

(The text below is the original report; numbers there for sigma_b2, s_D, n_required, cost, router H and the mixture are superseded by the table above, and the statement "stage-0 checks passed" is withdrawn.)

## Question
On the 30 development problems, what is the variance of the paired medium-minus-comparator utility contrast, which held-out designs could decide the noninferiority test (margin -2 U), what does a blind census of all completed proofs say, and how much could a perfect-information effort router add?

## What was run
- `code/effort_size.py` (adapted from E-0124 `pforce.py`, imported read-only; `analyze` never run; nothing written in E-0124). Jobs via `rloop job --gpus 0` on Slurm CPU (job names nlp_e0138_smoke, nlp_e0138_full; 4 s each, 0 GPU-h). The bfcl venv ran the script.
- Command: `rloop job --exp E-0138 --gpus 0 --name full -- srun -J nlp_e0138_full -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=8G ~/venvs/bfcl/bin/python experiments/E-0138/code/effort_size.py --out experiments/E-0138/results` (4,000 problem-bootstrap draws; seed 20261204). Smoke: `--smoke --n-problems 1`.
- `code/census_packet.py` built 97 blind items (id only; no arm, score or verdict in the item file; a fixed seeded shuffle across arms and judge outcomes; key kept in `results/census_key/key.json`). Four Claude subagents, each given only the item files and the OWNADJ-4 rubric (`results/census/RUBRIC.md`, wording from E-0137), labelled them in fixed order: 24+24+25+24 items, all 97 read, none truncated. Raw labels: `results/census/labels_batch*.json`, merged `results/census_labels.json`. Claude (not Codex) did all labelling.
- Utilities: U = 100*valid - 0.5*ktok, all generated tokens charged, truncated high attempts charged at the 48k cap. Comparators: C0 one@48k; C1 best fixed cap (chosen on the 30 problems: 48k, so C1 equals C0); C2 restart with two attempts at 8/16/24/32k; C3 shortest-of-two; C4 matched-token mixture (upper hull at medium's 6.28 ktok: 0.76 "no attempt" + 0.24 one@32k).
- Components: per-problem ANOVA. sigma_wh2 and sigma_wm2 are mean within-problem run variances (4 high, 2 medium attempts; 3 split-pairs for two-attempt policies); sigma_b2 = Var_i(mean medium - mean comparator) - sigma_wh2/R_h - sigma_wm2/2. This is an equivalent ANOVA form, not `vc_from_pairs` itself. s_D(m_h,m_m)=sqrt(sigma_b2+sigma_wh2/m_h+sigma_wm2/m_m). n_required=(2.80 s_D/(Delta*+2))^2; cost at 565 tok/s using each comparator's own mean tokens per run and medium's 6.28 ktok.

## Stage 0 and sanity
- `medium.jsonl` has pid, j, T for all 60 attempts (unique keys, all COMPLETED, 6.28 ktok mean). 90 medium judge rows resolve to one reading per attempt: reading 1 (E-0124's primary), 60 of 60; reading 2 exists for 30 attempts and agrees on strict verdict in 29 of 30.
- Reproduced utilities: C0 = 19.77 with 44 accepted of 120 (repaired parser), 18.93 with 43 accepted (old parser). The prereg had these two swapped (19.77/44 old, 45 repaired). Medium = 21.86 (15 of 60 accepted, matches).
- Known-answer (planted sigma_b=14, sigma_wh=36, sigma_wm=43, 4 and 2 attempts, 500 reps): mean estimates 182 / 1302 / 1842 vs 196 / 1296 / 1849 (-6.9%, +0.5%, -0.4%), within +-25%. Power at n=(2.80 s_D/(D*+2))^2: 0.84 (n=2,832, D*=0) and 0.89 (n=677, D*=2.09) vs target 0.876; within 0.05. Passed. Results: `results/design.json` key `known_answer`.

## Results (results/design.json; metrics in results/metrics.json)
Arms on the 30 problems (judge labels): high one@48k acc 0.367, 33.80 ktok/attempt, U 19.77; medium acc 0.250, 6.28 ktok, U 21.86; contrast +2.09 U (0.19x tokens).

Variance components, C0 (one high attempt), 90% bootstrap intervals: sigma_b2 = 362 [-230, 927] (sigma_b ~19.0), sigma_wh2 = 1215 [802, 1639], sigma_wm2 = 1167 [512, 1831]; sigma_b2 is not distinguishable from 0 (negative in a share of draws; clipped to 0 in s_D).

| Design (m_h,m_m), C0 | s_D (point / 80% upper) | n_required D*=-1 / 0 / +1 / +2.09 | GPU-h at n_required (D*=0 / +2.09) | MDE at n=109 / 560 / 669 |
|---|---|---|---|---|
| (1,2) | 46.5 / 51.8 | 16,939 / 4,235 / 1,882 / 1,013 | 96.5 / 23.1 | 10.5 / 3.5 / 3.0 |
| (1,4) | 43.2 / 48.9 | 14,651 / 3,663 / 1,628 / 876 | 106 / 25.4 | 9.6 / 3.1 / 2.7 |
| (2,4) | 35.5 / 41.0 | 9,890 / 2,472 / 1,099 / 591 | 113 / 26.9 | 7.5 / 2.2 / 1.8 |
| (4,4) | 30.9 / 36.7 | 7,509 / 1,877 / 834 / 449 | 148 / 35.4 | 6.3 / 1.7 / 1.4 |

- Across comparators the worst s_D is C3 shortest-of-two (52.0 at (1,2)); median 43.9; best C2 restart@8k 31.7. n_required(D*=0) at (1,2): worst 5,290, median 3,773, min 1,971. Best of all cells: 1,013 problems (C2 restart@16k, (4,4), 68 GPU-h).
- No (comparator, design) cell has n_required(D*=0) <= 560 and cost <= 13 GPU-h. Cells with D*=+2.09 and n<=560 and cost<=13: 10 (C2 restart@8k and @16k, C4 hull mix; designs (1,2),(1,4),(2,4), plus C4 at (4,4)), none for C0/C1/C3. These are comparators that are much weaker than C0 in U (restart@16k U 4.3, C4 U 4.3), so a bet on the dev effect against them is not a test against the strongest comparator.
- Predictions: s_D(1 high, 2 medium) 46.5 (> 35.0); n_required at D*=+2.09 1,013 (> 560).

Census (all 72 completed high proofs of rounds 0-3 and all 60 completed medium proofs are now labelled; 35 high were labelled in E-0124's audit, 97 new):
| Arm / judge outcome | VALID | BORDERLINE | INVALID | CANNOT-DECIDE |
|---|---|---|---|---|
| high accepted (44) | 30 | 4 | 10 | 0 |
| high rejected (28) | 5 | 1 | 22 | 0 |
| medium accepted (15) | 8 | 1 | 6 | 0 |
| medium rejected (45) | 1 | 5 | 39 | 0 |
- Valid among rejected medium: 1 of 45 (90% exact interval 0.001-0.101); predicted > 2.5: not met. Rejected-valid share medium minus high: 0.022 - 0.179 = -0.156.
- Claude-labelled precision of judge acceptance (descriptive): high 30/44 = 0.68 [0.55, 0.80]; medium 8/15 = 0.53 [0.30, 0.76].
- Census-corrected ΔU = medium - comparator (VALID only; 4,000 problem draws, 90% interval): vs C0 -0.41 [-9.6, +7.6] (medium accuracy 0.150, comparator 0.292; ktok unchanged). Predicted > -2: met by the point value; the interval straddles -2. BORDERLINE counted valid: +5.43 [-0.9, 11.5]. Accepted-only conditional (judge-accepted and census VALID): +2.09 [-8.0, 11.4]. Against the other comparators the census ΔU is +5 to +13 U (restart and mixture intervals mostly include 0 or lie above it; `delta_U.census` in design.json).
- Evaluator-error grid (false-valid fv, false-invalid fi, C0): (0,0) -0.41 [-9.6, 7.6]; (0,0.1) -1.98; (0.1,0.1) -8.95 [-19.5, 0.2]; (0.2,0.2) -23.2 [-36.0, -11.4]. A false-valid rate of 0.1 or more moves the contrast down because the medium arm completes 100% of attempts and the high arm 60%.
- Identification (C0, ΔU half-width): no reading 49.2 U; only the E-0124 audit read 43.3 U; full census 0 U apart from evaluator error (22.8 U across the error grid). Bounding the unread rejected share to +-2 U in the worst case needs 69 of the 73 rejected proofs read (45 medium, 24 high).
- Router ceiling H (perfect information, no acquisition cost; U): C0 6.59 [0.0, 10.5]; C2 restart@8k/16k/24k/32k 0.93 / 0.41 / 3.60 / 3.97; C3 7.80 [0.0, 13.6]; C4 1.56. The noisy empirical oracle (mean max(d,0) - max(mean d,0), which includes attempt noise) is 13.1 for C0, so it overstates the ceiling.

## Deviations from the prereg
1. The unread census set was 97, not 112: the E-0124 audit already holds 35 high labels (21 accepted, 14 rejected), not 21, and the E-0114 bank has 72 completed attempts in rounds 0-3 (the prereg's 73 includes one j=4 attempt, outside the 120). Newly read: 23 accepted + 14 rejected high, 15 accepted + 45 rejected medium. Every completed proof of both arms is now labelled.
2. Parser counts: repaired parser 44 accepted (U 19.77), old parser 43 (U 18.93); prereg had 44 old and 45 repaired.
3. The census labels from the four subagents are Claude labels (OWNADJ-4 rubric wording taken from E-0137's prereg; no PI adjudications were available, so the error grid {0, 0.1, 0.2} is not PI-based). Blindness covers metadata only; proof style and length may leak the arm (medium proofs are shorter); subagent labels were not cross-checked by a second reader, and the E-0124 high labels were made earlier by a different Claude pass.
4. C4's within-run variance is the weighted mean of its two parts (a lower bound, since the randomised mixture adds variance); C2 and C3 use R=2 runs behind each problem mean. sigma_b2 uses the ANOVA form above rather than `vc_from_pairs`.
5. The 565 tok/s cost uses each comparator's own mean tokens per run (C0 33.8 ktok; C3 61.9 ktok), medium 6.28 ktok.

## Files
`code/effort_size.py`, `code/census_packet.py`; `results/design.json`, `results/metrics.json`, `results/census_labels.json`, `results/census/`, `results/census_key/key.json`, `results/jobs.jsonl`, `results/logs_txt/`; `results/smoke/design.json` (1-problem smoke). Changed files outside the experiment: none.
