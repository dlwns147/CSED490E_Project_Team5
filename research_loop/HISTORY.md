# rloop — research status

iteration 84 · GPU 0/300 h · API $226.36 · updated 2026-12-03 09:13

| Model usage | Claude | Codex |
|---|---|---|
| last 5 h | 137.20M tok · 139 calls · ≈$121.61 | 56.71M tok · 137 calls |
| last 7 days | 216.26M tok · 294 calls · ≈$225.88 | 98.59M tok · 293 calls |
| total | 216.26M tok · 294 calls · ≈$225.88 | 98.59M tok · 293 calls |

## In progress

### ▶ Correcting final scores does not identify the utility of a policy whose reader also changes hints, agreement or stopping; the OR comparison requires the existing corrected-policy evaluation.

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | Correcting final scores does not identify the utility of a policy whose reader also changes hints, agreement or stopping; the OR comparison requires the existing corrected-policy evaluation.<br><sub>C-0024 · From C-0001 E-0001 with E-0026's corrected OR replacement supplies the PHP computation calibration baseline for CHARTER section 4, while RECIPE superiority remains unshown on Euler and MathConstraint and its original OR comparison remains unvalidated. · source `candidates/A.md`, `reviews/R1.md`, `reviews/R2.md` · iter 1</sub> |
| **Key hypothesis** | **C-0163 Benchmark parser lowers alignment versus public reader** — not tested yet<br>On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 lower than the same reward computed with a coercing public-schema reader, while neither contrast is materially positive; explicit schema conflicts and parameter-induced schema changes are candidate attributions reported separately, not part of the prediction.<br><sub>other hypotheses: not tested yet 10, ⏸ parked 2 · why this one: Integer-set reference solutions make the benchmark parser reject multi-element answers, so whether Part B's rewards are biased against valid answers is the question to watch.</sub> |
| **Test** | **E-0105** P1: reader-validity comparison on E-0102's panel (T08) — not run yet · [PoC page](experiments/E-0105/poc.md) |
| **Running** | **T08** Correcting final scores does not identify the utility of a policy whose reader also changes hints, agreement or stopping; the OR comparison requires the existing corrected-policy evaluation. — P propose · E-0105 |
| **Model usage** | Claude 27.44M tok · 24 calls · ≈$21.99 | Codex 9.42M tok · 23 calls |
| **Latest change** | The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape was tightened again after review. The check no longer implies that the training thread should switch readers. Nothing has been measured yet.<br><sub>iter 84 · P propose</sub> |

### ▶ Part A frontier: on Euler and MathConstruct (gpt-oss-120b, standard no-check setting), does RESTART or a successor (stop attempt 2 once it can no longer be the shorter one; RESTART with a PHP hint on the restart) sit above the accuracy–tokens frontier of measured baselines and their matched-cost mixtures? Baselines: PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2, GATE-SHORT, ASC / ESC.

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ◐ ─ Result ○`

| | |
|---|---|
| **Gap** | Part A frontier: on Euler and MathConstruct (gpt-oss-120b, standard no-check setting), does RESTART or a successor (stop attempt 2 once it can no longer be the shorter one; RESTART with a PHP hint on the restart) sit above the accuracy–tokens frontier of measured baselines and their matched-cost mixtures? Baselines: PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2, GATE-SHORT, ASC / ESC.<br><sub>C-0100 · iter 35</sub> |
| **Key hypothesis** | **C-0145 Early unsubmitted stops make cutoffs irrelevant** — not tested yet<br>On Euler with gpt-oss-120b in the standard no-check setting, most first attempts that fail to submit terminate before 16,000 generated tokens by stopping after the runner's unsubmitted-message nudges, by the 200-call limit or by an error, rather than by running to the 38,000-token cap, so moving the restart cutoff between 16,000 and 38,000 tokens changes neither accuracy nor tokens materially.<br><sub>other hypotheses: not tested yet 10, ⏸ parked 1 · why this one: Whether failed first attempts stop early (C-0145) decides if a cutoff restart (C-0146) can matter, and the instrument check is the one blocker before that comparison can be designed.</sub> |
| **Test** | **E-0103** T05 Stage 0 (rev. 79, final): hard-cap truncation replay and real-server prefix agreement (dry run) — not run yet · [PoC page](experiments/E-0103/poc.md) |
| **PoC** | **C-0146 Cross-fitted cutoff restart with answer fallback** — not tested yet<br>On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, a two-attempt policy that hard-caps the first attempt at a cutoff chosen by cross-fitting over problem folds from 8,000 to 38,000 generated tokens, or restarts immediately after an unsubmitted termination, and answers with attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's last non-empty answer, reaches higher accuracy at no more fully charged tokens than termination-triggered RESTART with the identical fallback and lies above the matched-cost mixture frontier of the frozen measured panel, while its increment over capped ONE at the same cutoff is reported as the value of buying the second attempt in accuracy, tokens and utility.<br><sub>E-0103 · not run yet · [PoC page](experiments/E-0103/poc.md)</sub> |
| **Running** | **T05** Part A frontier: on Euler and MathConstruct (gpt-oss-120b, standard no-check setting), does RESTART or a successor (stop attempt 2 once it can no longer be the shorter one; RESTART with a PHP hint on the restart) sit above the accuracy–tokens frontier of measured baselines and their matched-cost mixtures? Baselines: PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2, GATE-SHORT, ASC / ESC. — A analyze results · E-0103 |
| **Model usage** | Claude 27.07M tok · 24 calls · ≈$23.94 | Codex 10.09M tok · 27 calls |
| **Latest change** | The instrument check for the Euler/MathConstruct restart experiment is now purely descriptive. The unsupported audit bound and the power formula are dropped, and the cutoff rule is fixed as a hard token cap.<br><sub>iter 79 · P propose</sub> |

### ▶ Part B: with fresh Qwen3-4B LoRA rollouts on MathConstruct (families disjoint between train and test, bucket 0 kept untouched for confirmation), can label-free RL reduce tokens and active-parameter tokens at stable accuracy in the standard no-check setting? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model, all compared with a frozen policy class. A reward screen and small matched updates come first.

`Gap ✓ ─ Key hypothesis ◐ ─ Test ◐ ─ PoC ○ ─ Result ○`

| | |
|---|---|
| **Gap** | Part B: with fresh Qwen3-4B LoRA rollouts on MathConstruct (families disjoint between train and test, bucket 0 kept untouched for confirmation), can label-free RL reduce tokens and active-parameter tokens at stable accuracy in the standard no-check setting? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model, all compared with a frozen policy class. A reward screen and small matched updates come first.<br><sub>C-0101 · iter 35</sub> |
| **Key hypothesis** | **C-0127 Label-free RL stays inside frozen policy class** — not tested yet<br>For Qwen3-4B on diagnostic unseen MathConstruct families (hash bucket 1) in the standard no-check setting, a label-free efficiency-trained model's accuracy at its mean token cost and active-parameter token cost does not exceed the hull of a registered frozen policy class (non-thinking mode, thinking with a forced answer at 2k, 4k, 8k or 16k tokens, and problem-independent mixtures whose weights are frozen on development problems); this is a performance null and makes no mechanism claim.<br><sub>other hypotheses: not tested yet 6 · why this one: Whether label-free training beats the frozen model's own non-thinking and budget settings is the bar every Part B arm must clear, and it can be built without any training.</sub> |
| **Running** | **T06** Part B: with fresh Qwen3-8B LoRA rollouts on MathConstruct (families disjoint between train and test), can label-free RL reduce tokens at stable accuracy? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model. A reward screen and small matched updates come first. — A analyze results · E-0102 |
| **Model usage** | Claude 17.81M tok · 32 calls · ≈$16.79 | Codex 7.98M tok · 25 calls |
| **Latest change** | The two Part B pilot designs now rest on the real calibration data from the untrained-model screen, and we found that the key finishing-versus-forced-answering test may be too weak to run on 64 problems.<br><sub>iter 62 · D design experiment</sub> |

### ▶ Part P: for hard natural-language proofs in the standard NO-CHECK setting (no self-judging, grader or verifier at answer time), can a generation-side method raise valid-proof accuracy per token? Candidates: a budgeted continue / revise / restart policy trained offline from graded outcomes; generation-side stopping or restarting; RL toward shorter valid proofs. Accuracy is measured OFFLINE on human-graded sets (OPC, ProofBench / ProofGrader, IMO-GradingBench). Self-judged selection (SKO, GenSelect, DeepSeekMath-V2-style self-verification) is a with-check comparator only. A capability screen first establishes valid-proof yield.

`Gap ✓ ─ Key hypothesis ◐ ─ Test ○ ─ PoC ◐ ─ Result ○`

| | |
|---|---|
| **Gap** | Part P: for hard natural-language proofs in the standard NO-CHECK setting (no self-judging, grader or verifier at answer time), can a generation-side method raise valid-proof accuracy per token? Candidates: a budgeted continue / revise / restart policy trained offline from graded outcomes; generation-side stopping or restarting; RL toward shorter valid proofs. Accuracy is measured OFFLINE on human-graded sets (OPC, ProofBench / ProofGrader, IMO-GradingBench). Self-judged selection (SKO, GenSelect, DeepSeekMath-V2-style self-verification) is a with-check comparator only. A capability screen first establishes valid-proof yield.<br><sub>C-0102 · iter 35</sub> |
| **Key hypothesis** | **C-0107 Long thinking wastes tokens on proof attempts** — not tested yet<br>For hard natural-language proofs from long-thinking models in the no-check setting, valid proofs come mostly from attempts that settle early in their thinking: with T the thinking tokens of an attempt, V its proof validity, b a thinking cap and C the total incurred generation cost of a policy in thousands of tokens (thinking tokens plus submitted-proof tokens plus every discarded or restarted output), the valid-completion hazard h_V(t) falls with thinking length and capping at b raises valid-output yield per total cost, P(V=1,T<=b)/E[C_b] > P(V=1)/E[C], which by itself does not imply higher accuracy of the single submitted proof unless a submission policy is specified.<br><sub>other hypotheses: not tested yet 14 · why this one: Restarting at a token cutoff is the cheapest real no-check proof policy, and whether long thinking is wasted decides whether any cutoff policy can win; nothing can be tested until the budget-bounded preparation run shows the measuring instrument is sound.</sub> |
| **PoC** | **C-0138 Dev-selected restart cutoff for proof generation** — not tested yet<br>For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, the policy that runs fresh attempts sequentially, stops each at b generated tokens, submits the first attempt whose proof message completes and gives up after K attempts, with (b, K) frozen on a development half of problems by maximising replayed mean utility U = 100*accuracy - 0.5*thousands of charged tokens, achieves higher held-out utility than a single 48k-capped attempt and than the matched-cost interpolation of 16k-capped and 48k-capped single attempts, with accuracy reported separately against a noninferiority margin fixed at design. |
| **Running** | **T07** Part P (no check): a generation-side method for hard natural-language proofs, with accuracy measured offline; self-judged selection is a comparator only — P propose |
| **Model usage** | Claude 31.66M tok · 31 calls · ≈$30.43 | Codex 13.06M tok · 34 calls |
| **Latest change** | Nothing new was measured. The proof preparation run was repaired in three places: its GPU-hour limit now has a derived shutdown bound, an interrupted run is handled explicitly, and the "valid proofs per token" measure no longer assumes its own answer.<br><sub>iter 76 · P propose</sub> |

### Waiting

- **Part B (RL training, standard no-check setting): can reinforcement learning with a label-free reward improve math computation on the accuracy–tokens trade-off? Candidate rewards include agreement or consistency between samples, and signals measured in Part A such as the shorter-attempt rule (0.66 within pairs on MathConstruct). Comparisons: the untrained model, gold-answer RLVR, and TTRL-style majority-vote reward, measured on the same problems. Theory to test: the learning signal scales with p(1-p)(2r-1), where r is the reward's within-pair accuracy.** `Gap ✓ ─ Key hypothesis ◐ ─ Test ○ ─ PoC ○ ─ Result ○` — Key hypothesis: C-0071 Correctness-aligned reward transfer

## Experiment queue

First in, first out. Ideas keep developing while these run.

| # | Experiment | State | Thread | Tests |
|---|---|---|---|---|
| E-0102 | Fresh Qwen3-4B capability and reward screen | ▶ running | T06 | C-0101, C-0103 |
| E-0103 | T05 Stage 0 (rev. 79, final): hard-cap truncation replay and real-server prefix agreement (dry run) | ▶ running | T05 | C-0160, C-0146, C-0144, C-0145, C-0117, C-0118, C-0113, C-0114 |
| E-0104 | P0: preparation and dry run for the reader-validity check (T08) | waits for E-0102 | T08 | C-0155, C-0156, C-0157, C-0162, C-0163 |
| E-0105 | P1: reader-validity comparison on E-0102's panel (T08) | waits for E-0102 | T08 | C-0155, C-0156, C-0157, C-0162, C-0163, C-0154 |

## Next steps

- **main** → S2 find problems · C-0161 (Does cost accounting change frontier conclusions)<br><sub>claude: The cost metric charges only generated tokens while the tool-loop runner re-sends its context each call; consistent accounting should be built into the fresh restart (T05) and Qwen3 (T06) comparisons at about zero extra cost, while the construction-size question (C-0122) stays open at low priority until its detectable effect is measured in the Qwen3 reward screen.</sub>
- **T05 Part A frontier: on Euler and MathConstruct (gpt-oss-120b, standard no-check setting), does RESTART or a successor (stop attempt 2 once it can no longer be the shorter one; RESTART with a PHP hint on the restart) sit above the accuracy–tokens frontier of measured baselines and their matched-cost mixtures? Baselines: PHP, short-m@k (arXiv:2505.17813), online DeepConf, PROV2, GATE-SHORT, ASC / ESC.** → A analyze results · C-0113 (Within-problem submission hazard declines), C-0114 (Problem heterogeneity explains pooled hazard), C-0117 (Baseline mixtures explain apparent frontier gain), C-0118 (Evaluation artifacts explain apparent utility gain), C-0144 (Late Euler submissions less precise than restarts), C-0145 (Early unsubmitted stops make cutoffs irrelevant), C-0146 (Cross-fitted cutoff restart with answer fallback), C-0160 (Conditional replay of capped runs from long logs)<br><sub>claude: Analyse the at most 1.5 GPU-hour instrument check, which tests replay code under a hard token cap on a mock server and measures whether the real server repeats the same tokens for the same seed, before designing the 12-14 GPU-hour test of C-0146 (cross-fitted cutoff restart).</sub>
- **T06 Part B: with fresh Qwen3-8B LoRA rollouts on MathConstruct (families disjoint between train and test), can label-free RL reduce tokens at stable accuracy? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model. A reward screen and small matched updates come first.** → A analyze results · C-0101 (Part B: with fresh Qwen3-4B LoRA rollouts on MathConstruct (families disjoint between train and test, bucket 0 kept untouched for confirmation), can label-free RL reduce tokens and active-parameter tokens at stable accuracy in the standard no-check setting? Arms: termination-controlled shortness reward, gold-answer RLVR, length-RL (ShorterBetter / L1), majority-vote reward (TTRL, arXiv:2504.16084) and the untrained model, all compared with a frozen policy class. A reward screen and small matched updates come first.), C-0124 (Finish-only reward transfers mass at base precision), C-0125 (Efficiency RL learns premature forced answering), C-0126 (Shortness reward reorders precision among finished attempts), C-0129 (Capped frozen attempts rarely finish correct when continued)<br><sub>claude: Analyze the untrained Qwen3-4B screen (E-0102) when it lands, then the two queued pilots: a three-reward LoRA update (finish only, shortness, within-stratum shuffled shortness) gated by a simulated power check, and a frozen continuation check of capped attempts.</sub>
- **T07 Part P (no check): a generation-side method for hard natural-language proofs, with accuracy measured offline; self-judged selection is a comparator only** → P propose · C-0107 (Long thinking wastes tokens on proof attempts), C-0138 (Dev-selected restart cutoff for proof generation), C-0139 (Forced proof at a thinking cap (policy)), C-0140 (Medium reasoning effort matches cap policies), C-0141 (Completion-gated 20b-to-120b proof cascade), C-0142 (Proof valid-yield curve peaks at the cap)<br><sub>claude: Run the preparation ticket, now with a bounded live GPU-hour watchdog, explicit handling of budget-interrupted runs and a corrected valid-proof yield measure, and analyze its planning numbers before designing the main proof-policy screen.</sub>
- **T08 Correcting final scores does not identify the utility of a policy whose reader also changes hints, agreement or stopping; the OR comparison requires the existing corrected-policy evaluation.** → P propose · C-0155 (Reference parser steps add nothing beyond public schema), C-0156 (Reference shape raises reward alignment with valid answers), C-0157 (Reference shape merges majority-vote classes), C-0162 (Comparator sensitivity: validation versus coercion), C-0163 (Benchmark parser lowers alignment versus public reader)<br><sub>claude: Stay in Propose until the zero-GPU preparation run (an exact replay of E-0102's parser on 80 stored rows plus a public-schema field table) is admitted to the queue; analyse once results exist.</sub>

## How we got here

- [Chapter 12: Current chapter (no digest yet)](history/chapters.md#chapter-12) · iterations 81–84
- [Chapter 11: Making pilot experiments safe to run](history/chapters.md#chapter-11) · iterations 76–80
- [Chapter 10: Fixing measurement before testing methods](history/chapters.md#chapter-10) · iterations 71–75
- [Chapter 9: Proof, restart and reader pilots specified, none run](history/chapters.md#chapter-9) · iterations 66–70
- [Chapter 8: Fresh-data pilots sharpened; benefits remain unproven](history/chapters.md#chapter-8) · iterations 61–65
- _…and 7 earlier chapters_

## Where to look

| To see | Open |
|---|---|
| the whole flow: thread cards, idea graphs, both models' documents side by side | `python -m rloop report --open` → `process/report.html` (local file, not on GitHub) |
| the research so far, in plain language | [RESEARCH.md](RESEARCH.md) |
| how ideas connect, hypothesis board | [history/ideas.md](history/ideas.md) |
| iteration by iteration, with briefs | [history/chapters.md](history/chapters.md) |
| experiments, every claim, graveyard, escalations | [history/records.md](history/records.md) |
| the same in the terminal | `python -m rloop status` · `flow` · `history` · `show N` |
