```review
ok_to_lock: false
issues:
  - class: D
    flip: "KILL -> WIN if OURS-S enters its own hull"
    bound: "Suppose OURS-S scores 81% in each cell, the best baseline mixture at its cost scores 76%, and token_frac is 0.55. The baseline-only gain is +5 points, a WIN. Including OURS-S makes the gain zero. In the opposite direction, if the baseline scores 85% and OURS-S scores 81%, the deficit stays −4 points either way."
    issue: "The prereg says to include every arm and explicitly excludes OURS-M, OURS-N and DIFF, leaving OURS-S itself eligible. Self-inclusion caps positive cell gains at zero while preserving negative ones. Since E-0228 pooled gains after constructing each cell’s hull, that asymmetry can reverse the pooled verdict. For example, +4 points on MAMO (656/1,160 problems) and −7 points elsewhere yields −0.78 points with baseline-only hulls (WIN at token_frac 0.55), but −3.04 points with self-inclusion (KILL)."
    fix: "Enumerate the baseline arms eligible in each cell, explicitly exclude OURS-S, and lock the problem-weighted mean of cell-level gains. Use the mixed-sign example above as a scorer fixture."
    severity: blocking
  - class: D
    flip: "Apparent KILL of the self-built pool -> rerun with the registered examples"
    bound: "Even if all 40 pool programs pass execution, the supplied retrieval path can index 0/40. With OR_CLEAN=1, _rows drops the 20 MAMO IDs chosen specifically outside the audited set. Its question lookup uses problems('all'), which omits the 20 OptiBench IDs. The helper also opens a historical mip_s1 file rather than the new pool."
    issue: "The named BM25 path can return no example or draw from the historical pool. The registered smoke checks prediction values, which a model can produce under either condition. A measured S–N tie could therefore come from identical prompts."
    fix: "Build the BM25 index directly from the current model’s passing pool records, including their question text. Before bulk generation, verify that each eligible S prompt contains the code of its recorded donor from that index. If no donor exists, record that outcome explicitly."
    severity: blocking
  - class: V
    flip: "WIN and adopt the self-built pool -> select the no-example method"
    bound: "Suppose OURS-S scores 79.5%, its matched-cost hull scores 80.0%, and token_frac is 0.55. Both WIN rows pass even if OURS-N scores 81.0% at fewer tokens and the measured OURS-M scores 80.9%. S would lose 1.4 points to M, exceeding the prereg’s own rival margin."
    issue: "The decision rows judge the complete routing policy. The actions make a claim about the example. Both same-rule controls that could contradict that claim are reporting-only. A KILL likewise cannot attribute a deficit to donor authorship because M also changes pool size and benchmark coverage."
    fix: "Keep the hull verdict for the routing policy. Decide pool adoption from the paired S–M accuracy difference at the stated one-point margin and the charged S–N accuracy–token comparison. Select N when it dominates S. Limit any failed substitution claim to the two pool constructions actually compared."
    severity: blocking
```