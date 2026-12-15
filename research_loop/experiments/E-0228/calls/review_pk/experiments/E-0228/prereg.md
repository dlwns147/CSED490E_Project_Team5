# Idea 1 consolidated: one method, 3 models x 5 OR tasks, every baseline in every cell (count correct and cost)

- Id: E-0228
- Part / setting: Part A (computation), user directives D-028 / D-029: consolidate idea 1 into one table; measure only the missing cells. The method uses the free execution check (no labels at answer time; stated as such).
- Gap: idea-1 results are fragmented across models, tasks, fact variants, graders and seed counts (process/consolidate_idea1/inventory.md); difficulty-allocation, self-consistency and specialist baselines exist only in some cells; keys were corrected for some sets only; no single table shows ONE method against the same baselines on the same tasks with accuracy and cost.
- Estimand: per (model, task) cell and pooled over the 15 cells: OURS's exact accuracy minus the upper hull of the baselines' (mean output tokens, accuracy) points at OURS's mean output tokens; and OURS's tokens as a fraction of ALWAYS-THINK+F's.
- Model (theory): OURS's accuracy = P(pass) x P(right | pass) + P(fail) x acc(escalation | fail); it beats always-think at lower cost iff the check's false-pass mass P(pass and wrong) is small relative to thinking's gain on the passed items (the false-pass decomposition, FINDINGS 10-23).
- Hypothesis: pooled over the 15 cells, OURS is within 1 point of the baseline hull at its own tokens and uses <= 60% of ALWAYS-THINK+F's tokens.
- Rival mechanism: leaky models (Qwen3) pass wrong cheap programs often enough that OURS falls below the hull by more than 3 points.
- Code change: small
- Inputs: process/consolidate_idea1/inventory.md (cell map and sources); ~/SJ/POSTECH/nlp/poc/run_nlopt.py (formx / formxt / SB prompts, sandbox, correct(), OR_CLEAN=1 corrected keys), poc/or_clean.py, the stored rows named in the inventory (results/), the OptiMind-SFT and LLMOPT-14B harnesses used before (poc/), models Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ, OptiMind-SFT (/SSD/huggingface).
- THE METHOD (OURS, one fixed procedure): missing fact = the label-free library (formx: the model's own check-passing program for the most similar other problem) -> cheap non-thinking program -> free check (runs, prints a value, not "No Best Solution") -> on failure a 2k-token short think with the same fact (gpt-oss: medium effort cut at 2k) -> check -> on failure a full think with the same fact. (= SB->T->T with the fact; the project's no-label default minus the retry turn.)
- Units: problems. Tasks (5): OptiBench third (202; corrected keys where the audit covers it, else original), MAMO audited (EasyLP 545 + ComplexLP 111, OR_CLEAN), BWOR (82), LogiOR (92) (no published audit: original labels, stated), OptMATH OptiMind-cleaned (128). Models (3): Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ. Seeds 1-3 (as stored; new cells use the same 3).
- Units per arm: 82
- Arms (every cell, same fact pool, same reader and grader): CHEAP (formx), ALWAYS-THINK+F (formxt), T->T (check-matched: think only on check failure, no short think), OURS, SC-3 (majority of the 3 seeds' THINK+F answers; offline), DIFF (Snell-style: think where 2 cheap seeds disagree; offline), SPECIALIST (OptiMind-SFT, 3 seeds; LLMOPT-14B where stored). Stored rows are re-graded with OR_CLEAN=1; only missing cells are generated (inventory section 3 list).
- Scorer: run_nlopt.correct() against the corrected keys (OR_CLEAN=1) where available, else the original; missing value = wrong; output tokens of every stage charged; the formx pool's tokens reported separately.
- Sanity test (smoke): (0) re-grading 30 stored rows per task reproduces their stored correctness except where OR_CLEAN changes the key (listed); (1) one problem per new cell end to end with token ledgers; (2) the offline SC-3 / DIFF policies on a planted 3-seed fixture give the known answers.
- Metric: gain_vs_hull per cell (decision pooled over cells); token_frac = OURS tokens / ALWAYS-THINK+F tokens per cell. Reported: the full table (every arm: accuracy and mean output tokens per cell), pooled and per model.
- Decision rule (point rows over the 15 cells; per-cell values reported): WIN iff pooled gain_vs_hull >= -0.01 AND pooled token_frac <= 0.60; KILL iff pooled gain_vs_hull < -0.03; otherwise HOLD.
- Budget: 25 GPU-hours (~15-20k generations, think arms 2-15k tokens), Slurm -p RTX6000ADA,L40S,A6000,RTXPro6000 + gpu-server GPU 7 (D-030).
- Actions: win -> the consolidated table is idea 1's result in the report (one method, three models, five tasks, all baselines, accuracy and cost); kill -> report which models / tasks the check leaks on and stop presenting idea 1 as a general recipe.

```predictions
- {role: win, metric: gain_vs_hull, group: ours, direction: above, threshold: -0.0101, p: 0.5}
- {role: win, metric: token_frac, group: ours, direction: below, threshold: 0.6001, p: 0.6}
- {role: kill, metric: gain_vs_hull, group: ours, direction: below, threshold: -0.03, p: 0.2}
```
