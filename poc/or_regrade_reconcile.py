"""OR-REGRADE reconciliation (rloop import audit E-0005, 2026-12-02): Codex found the recorded numbers internally inconsistent
(27 seed-1 flips, "20 of PHP's 56 repairs are the artifact", and an imputation increment of only ~4 rows).  This prints the
exact cross-tab on the PHP-OR s71 population: base (seed-1) old grade x corrected grade x PHP's recorded grade, and the
repair decomposition, so every number in the record can be traced.  Read-only; run in poc/ on gs15.  No files written."""
import json, collections
import tir_native as T, vsimpl_or as V
from or_regrade import grader, symval
X = collections.Counter(); rep = collections.Counter(); n = 0; flip_hint = collections.Counter()
for st in V.SETS:
    P, PP, grade, g = grader(st)
    A1 = {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s1.jsonl"))}
    A = {s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))} for s in (2, 5)}
    for z in map(json.loads, open(f"{T.R}/agg/php_or_{st}_s71.jsonl")):
        k = z["id"]
        if k not in A1 or not all(k in A[s] for s in A):
            continue
        n += 1; f = A1[k].get("final"); old = bool(grade(PP[k], f or "")["correct"]); new = g(k, f)[0]; php = bool(z["correct"])
        X[(old, new, php)] += 1
        if not z["base_correct"] and php:                        # a PHP "repair" of a wrong base (old grader)
            rep["repairs"] += 1
            rep["repair & base symbolic-equal (artifact)" if new else "repair & base genuinely wrong"] += 1
        if (not old) and new:
            flip_hint["PHP right" if php else "PHP wrong"] += 1
print(f"population {n}")
print("base old / base corrected / PHP recorded -> count")
for k in sorted(X):
    print(f"  {k}: {X[k]}")
print("repairs:", dict(rep))
print("seed-1 flips (old wrong -> corrected right) by PHP's recorded grade:", dict(flip_hint))
print(f"imputation increment (rows added by 'PHP right OR base symbolic-equal'): {X[(False, True, False)]}  ->  {100*X[(False, True, False)]/n:.2f} points")
