**KILL.** The veto’s mean success was 0.968750. At the same mean cost of 3,553.85 tokens, the registered seven-arm hull reached 0.970215. The paired gain was **−0.001465**, with a 95% theorem-bootstrap interval of **[−0.003766, 0.000000]**. The small observed disadvantage is within sampling noise. The kill decision clears both registered gates because the mean is below +0.01 and the interval excludes +0.04.

| Arm | Theorems | Mean success | Mean charged tokens |
|---|---:|---:|---:|
| Veto | 288 | 0.968750 | 3,553.85 |
| Guard-1 | 288 | 0.715278 | 2,529.26 |
| Guard-2 | 288 | 0.859375 | 3,019.85 |
| Guard-3 | 288 | 0.887153 | 3,124.61 |
| Guard-4 | 288 | 0.890625 | 3,148.34 |
| Majority-4 | 288 | 0.907986 | 10,081.59 |
| Long-1 | 288 | 0.873264 | 5,134.34 |
| Lean-first-4 | 288 | 0.972222 | 3,564.22 |

At the veto’s cost, the hull mixes 2.3596% Guard-3 with 97.6404% Lean-first-4. The per-theorem gain rows independently reproduce the margin: 242 zeros, 41 gains of 0.011798, three gains of 0.023596, and two losses of 0.488202. The recorded interval uses 5,000 paired theorem resamples and recomputes the hull in each. Against the original five-arm hull, the veto still gains **+0.077110** [0.054994, 0.100379]. Lean-first-4 accounts for the change in the decision.

**Validity gates.** All eight arms cover the frozen panel of 128 eval and 160 train-split theorems, above the registered minimum of 280. The final job selected 576 theorem-wordings and scored 2,880 draws. Panel construction excluded the pilot’s reference classes and retained one theorem per class. No selector was fitted on these outcomes. Selection received English and candidate draws, and the planted conflicting cache entry left the fresh-check choice intact. The arms shared draws and charged prompt plus completion tokens through their registered stopping points. All 11 submitted jobs have matching ledger entries, return code 0, and completion logs.

**Scorer check.** The production pipeline called E-0171’s typed grader and Lean prover. One implementation detail matters for reproducibility: offline scoring calls the grader only from candidate to reference, although its ambient-object reduction is directional. Inspection of the draw-level scores resolves the concern for this panel. Every accepted draw matched the typed normal form directly, which is symmetric. Requiring the reverse check would therefore preserve every success. The replay also matched all 256 stored wording-level outcomes.

```audit
pass: true
verdict: kill
interval: "95% paired theorem bootstrap with seven-arm hull recomputed per resample: [-0.003766, 0.000000]; mean gain -0.001465"
blocking: []
nonblocking:
  - "Offline scoring calls the grader in one direction. Every accepted evaluation draw matched the symmetric typed normal form."
  - "Smoke and evaluation scoring shared a statement-keyed Lean cache, limiting the freshness claim. Selection ran separately."
  - "The pre-generation power simulation held hull weights fixed. The decision bootstrap recomputed them."
  - "Lean-first prover CPU was not reported separately. The registered decision uses generation tokens."
```