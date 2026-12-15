# Start packet — E-0189 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: diagnostic
- Target claims: C-0332
- Code change: new
- Depends on: none
- Actions: win → use the verified panel supply to plan a separately gated evaluator comparison on development pairs; kill → stop developing this panel and retain human-labelled text-judge calibration.
- Retry because: E-0166 joined unrelated proof and formal-statement sources. The authors of RobustPABench release both texts and a Lean header within the same benchmark, so the new contrast is between released candidate rows and independently eligible theorem families. The executor builds the join, and later evaluators can generate fresh verdicts. [OBS:experiment/exec_report.md] [FACT:arXiv:2606.14867]
- Rival mechanism: Edited text can retain an adequate argument, and a released Lean header can encode a different statement. Under that explanation, candidate counts overstate eligible supply. Under the usable-panel explanation, the independent audit puts at least 88 evaluation families within reach. [INFER]
- Threshold basis: The planning target of 88 evaluation families comes from an explicitly optimistic future comparison. At a preserving-arm valid-closure rate of 45%, 15 percentage points above the owner’s 30% floor, the standard deviation of one binary outcome is at most 0.50. The minimum detectable effect formula gives \(n=\lceil(2.80\times0.50/0.15)^2\rceil=88\). This is a sizing assumption for the supply decision. A future comparison must estimate paired spreads for all margins on disjoint development families and verify joint power at matched tokens. [OBS:process/directives.md] [INFER]
- Size: Reserve 12 distinct development families before sampling up to 32 evaluation families uniformly without replacement. The published 129 candidates give an evaluation-frame ceiling of 117 after reservation. At that ceiling, the planning minimum detectable effect for eligibility is about 18 percentage points, using \(2.80\sqrt{p(1-p)(1-32/117)/32}\) at \(p=88/117\). Exact one-sided 95% hypergeometric tests give a sufficient-supply decision with at least 28 eligible sampled families and an insufficient-supply decision with at most 20. The design probabilities of reaching those decisions are about 98% if 110 families are eligible and 89% if 64 are eligible. These are planning scenarios. Recompute the exact rule for the frozen frame before labels are opened. [FACT:arXiv:2606.14867] [INFER]
- Inputs: `https://github.com/ucr-rai/robust-proof-autoformalization/blob/main/data/minif2f.jsonl` and `https://huggingface.co/datasets/ucr-rai/RobustPABench/blob/56f5728ccd4faa115cd502e6742d2fd9ff434db9/local_step_delete/miniF2F-00000-of-00001.parquet` (public source files to stage inside the run; record immutable revisions and hashes before joining); `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0163/code/e0163.py` (existing strict-judge rubric, checked locally). The run builds the manifest and adjudication packet. [OBS:experiment/exec_report.md] [FACT:arXiv:2606.14867]
- Start from: none. Reuse the strict text-judge rubric for proof completeness and perform independent adjudication. [INFER]
- One-item command: none. The executor records the exact new smoke command before scaling. [INFER]
- Expected fields: Canonical theorem and family IDs, split, source revision, original and variant hashes, Lean header hash, join status, blinded validity labels, gap rationale, statement-faithfulness label, exclusion reason, reviewer minutes, and exact supply bounds. [INFER]
```predictions
- claim: C-0332
  metric: eligible_family_lower_95
  group: evaluation
  direction: above
  threshold: 87
  why: "The integer lower confidence bound reaches 88 eligible evaluation theorem families."
- claim: C-0332
  metric: eligible_family_upper_95
  group: evaluation
  direction: below
  threshold: 88
  why: "The integer upper confidence bound rules out 88 eligible evaluation theorem families."
```

## Code the prereg names (outline)

- `experiments/E-0163/code/e0163.py` (375 lines)
  54: def sha(b):
  58: def seed_of(pid, tag):
  62: def uid(pid):
  67: def norm(s):
  71: def prep(res):
  96: def post(path, body, timeout=7200):
  102: def tokenize(s):
  106: def model_info():
  111: def prov():
  125: def ckpt_digest(d="/SSD/huggingface/openai/gpt-oss-120b"):
  137: class Store:
  139: def __init__(self, raw, shard):
  143: def rows(self, pid):
  147: def get(self, pid, stage):
  153: def payload(self, pid, stage):
  157: def put(self, row, payload=None):
  165: def lp_clues(lps):
  172: def parse_final(text):
  177: def call(S, pid, stage, arm, prompt, cap, seed, effort, logprobs=False, split="eval", extra=None):
  213: def parse_judge(text):
  220: def parse_ver(text):
  226: def strict_ok(v, s):
  230: def judge_proof(S, pid, problem, proof, split, kind):
  257: def run_unit(S, pid, problem, split, ctl=False, effort_aux=CRIT_EFFORT):
  269: def J(kind, row, pay):
  301: def gen_checks(S, pids):
  320: def sanity_judge(S):
  322: def one(x):
  337: def gpu(mode, shard):

## Jobs so far

- `20261205-115740_6ac32c_build` rc=0 9s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-115740_6ac32c_build.log`
- `20261205-115948_6ca64a_build2` rc=0 5s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-115948_6ca64a_build2.log`
- `20261205-120003_93031b_build3` rc=0 4s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-120003_93031b_build3.log`
- `20261205-120103_e8aabb_build4` rc=0 4s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-120103_e8aabb_build4.log`
