```review
ok_to_lock: false
issues:
  - class: D
    flip: "Routing-policy WIN -> KILL when THINK-N is included"
    bound: "Suppose token_frac is 0.55 and OURS-S ties the hull that omits THINK-N. On the three MAMO cells, suppose CHEAP-N scores 87% at 0.4k tokens and THINK-N scores 95% at 2.4k. At an OURS-S budget of 1.9k, a 75% THINK-N mixture scores 93%. If the existing hull there scores 87.5%, including THINK-N lowers pooled gain by 5.5 × 656/1,160 = 3.11 points, crossing KILL."
    issue: "The prereg lets the executor choose whether THINK-N enters each cell’s decision hull. Generating it only on OURS-N fallback cases leaves its accuracy on cheap-agreement cases unknown. Unconditional thinking without an example is a deployable rival, and the same routing results can receive opposite verdicts depending on that implementation choice."
    fix: "Lock THINK-N into every decision hull. If full coverage is too costly, run it on every fallback and on a prespecified random sample of cheap-agreement cases. Weight both groups by their observed frequencies to estimate unconditional accuracy and tokens."
    severity: blocking
  - class: V
    flip: "Adopt S as evidence for a transferable solver example -> adopt S for the measured workload only"
    bound: "OptiBench and MAMO supply all 40 donors and 858/1,160 evaluation problems. Suppose S matches M on those two tasks, loses 3 points on each of the three tasks absent from the pool, and N is worse than S. The pooled S–M difference is −3 × 302/1,160 = −0.78 points. S passes adoption even though its loss exceeds the one-point margin on every task requiring cross-benchmark transfer."
    issue: "BM25 can retrieve a same-benchmark formulation for most evaluation problems. Disjoint IDs allow close variants. The near-duplicate rival therefore predicts a pooled adoption under the registered design, even if reusable format or solver guidance provides no benefit across benchmarks."
    fix: "If transfer is the claim, exclude donors from the target benchmark before BM25 ranking. This uses the same 40 draws and preserves all 15 cells. If deployment on this workload is the claim, retain the design and explicitly limit a successful adoption to that claim, just as the prereg already limits a failure."
    severity: blocking
  - class: D
    flip: "Select N -> keep M"
    bound: "E-0228 measured M at 80.9% and 7.73k tokens. Suppose S scores 78.5% at 3.0k and N scores 78.6% at 2.9k. N dominates S, so the registered rule selects N despite its 2.3-point loss to M. The allowed replacement loss is one point."
    issue: "The adoption rule checks the accuracy floor against M only for S. Dominating a failed candidate qualifies N for selection even when N also fails the stated replacement criterion."
    fix: "Apply the same paired one-point accuracy floor against M to both candidates before testing N’s dominance over S. Keep M when neither qualifies."
    severity: blocking
```