# E-0267 question (PI, baseline-type comparison; no value gate: PROCESS.md step 1 "A family or baseline without a measured
row gets the cheapest matched comparison first (a baseline-type prereg)"; step 3: baselines run from a brief without design review)

User request (2026-12-14, G-24, verbatim): "그니까 think 는 토큰을 쓰면 단순 오류로 틀리는 거 말고를 고치는데 이거를 어떻게 반영할 수 있냐니까?"
(= THINK spends tokens and fixes the non-simple (silent, formulation) errors; how can we carry that into a cheaper pipeline?)
User directions in force: one repair (D-054); same cost accounting for every arm, input + output tokens, never
redefined (memory rule); results per task x model, never pooled; drop "send hard problems to THINK from the start"
(D-110); Slurm allowed, no job cap (D-113, D-114); gs07 GPUs 4-7 (never 0-3).

## Measured facts (E-0266 probes p4-p9, not audited; files experiments/E-0266/results/probes/)
- THINK fixes CHEAP silent-wrong units: q4b MAMO 52/175, OptiBench 28/93; q8b MAMO 107/204, OptiBench 88/210; goss MAMO
  46/106, OptiBench 45/141; hard tasks goss BWOR 32/100, LogiOR 22/90, optc 59/112; q8b 10/28, 9/22, 8/37 (partial);
  q4b 7/23, 4/17, 1/21 (partial). Control damage 0-3/40.
- Reasoning length, phase shares and "wait/actually" cues do not separate fixed from not-fixed units.
- Codex reading of 198 reasoning texts (calls/read_p6, read_p7): the decisive step is a CORRECT FIRST statement of the
  formulation while restating the requirements (gpt-oss 31/40 MAMO, 28/40 OptiBench; Qwen 17/20, 17/20, 19/20),
  explicit self-correction 0-3 per 20-40, at a median 5-12% of the reasoning (Qwen 5-9%). Elements fixed: integer /
  binary domains, linking constraints (sum q_ij <= C_i x_i), one constraint per requirement (CHEAP splits joint
  constraints), ratio denominators, >= vs <= direction, objective sense / net vs gross / average vs total, give-ups
  ("No Best Solution") replaced by a model.
- Cutting THINK's reasoning right after that point and closing </think> kept the fix in only 8/27 Qwen units (p4).
- q4b THINK loses about half its fixes to non-existent OR-Tools calls (visible failures 46-93 per cell).
- Existing arms with stored rows (E-0239 Qwen, E-0258 gpt-oss): CHEAP (`free`), THINK (`freet`), FACT-1, SD-1
  (`repplain1`), FB-1>T (one tool-feedback repair, then THINK if still visibly failing; C-0384, audited).

## Question for the design
Does a no-thinking "write a compact formulation spec first, then the code, in one response" generation (the standard
plan-then-code / formulate-then-solve family, e.g. OptiMUS, Chain-of-Experts, structured modeling prompts), alone and
followed by one FACT repair on a visible failure, reach a better accuracy-token point than CHEAP, CHEAP+FACT-1 and
FB-1>T, and how much of THINK's accuracy does it reach at what share of THINK's tokens — per task x model?
Rival account: the spec adds tokens and rigidity without the model actually reading the text more carefully (an
unchecked intermediate formulation reduced code correctness in arXiv:2612.02965 Fig. 7): accuracy no higher than CHEAP.
Constraints for the design: smallest decisive slice first (cycle <= 4 h wall clock; parallel lanes gs07 4-7 + Slurm);
seed 1 on all five tasks and three models first, extension decided by the prereg; reuse stored CHEAP / THINK / FACT /
FB-1>T rows of the same seeds (same prompts, same graders: E-0239 / E-0258 code); grader = corrected OR_CLEAN keys.
