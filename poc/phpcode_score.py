"""PHP-CODE scorer (PREREG_DIFF, 2026-12-01): PHP with the code behind the most recent answer added to the hint (PHP+code) vs plain PHP, on Project Euler
(170) and OR word problems (2,596). Decisive: the interaction (Euler effect − OR effect), bootstrap over problems within each family.
usage: python phpcode_score.py"""
import json, os, sys, glob, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S, tir_native as T, vsimpl_or as V
L = lambda files: {(z["set"], z["id"]): z for f in files for z in map(json.loads, open(f))}
E0, E1 = L(glob.glob(f"{T.R}/agg/php_eul_s73_*.jsonl")), L(glob.glob(f"{T.R}/agg/php_eul_s73c_*.jsonl"))
O0 = L([f"{T.R}/agg/php_or_{st}_s71.jsonl" for st in V.SETS if os.path.exists(f"{T.R}/agg/php_or_{st}_s71.jsonl")])
O1 = L([f"{T.R}/agg/php_or_{st}_s71_c.jsonl" for st in V.SETS if os.path.exists(f"{T.R}/agg/php_or_{st}_s71_c.jsonl")])
de = [100 * (float(E1[k]["correct"]) - float(E0[k]["correct"])) for k in E0 if k in E1]
do = [100 * (float(O1[k]["correct"]) - float(O0[k]["correct"])) for k in O0 if k in O1]
print(f"Euler ({len(de)}): PHP {100*sum(E0[k]['correct'] for k in E0 if k in E1)/len(de):.1f}% PHP+code {100*sum(E1[k]['correct'] for k in E0 if k in E1)/len(de):.1f}%  PHP+code − PHP {S.ci(de)}")
print(f"OR ({len(do)}): PHP {100*sum(O0[k]['correct'] for k in O0 if k in O1)/len(do):.2f}% PHP+code {100*sum(O1[k]['correct'] for k in O0 if k in O1)/len(do):.2f}%  PHP+code − PHP {S.ci(do)}")
rng = random.Random(1); B = sorted(sum(rng.choice(de) for _ in de) / len(de) - sum(rng.choice(do) for _ in do) / len(do) for _ in range(4000))
print(f"  DECISIVE interaction (Euler effect − OR effect): {sum(de)/len(de) - sum(do)/len(do):+.2f} [{B[100]:+.2f}, {B[3899]:+.2f}]")
te = lambda A, B_: sum(A[k]["tokens"] for k in A if k in B_) / max(1, sum(1 for k in A if k in B_)) / 1000
print(f"  tokens: Euler PHP {te(E0, E1):.1f}k PHP+code {te(E1, E0):.1f}k; OR PHP {te(O0, O1):.2f}k PHP+code {te(O1, O0):.2f}k")
