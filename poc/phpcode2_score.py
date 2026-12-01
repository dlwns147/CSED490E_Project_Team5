"""PHP-CODE2 scorer (PREREG_DIFF, 2026-12-01): PHP+code − PHP on Project Euler, seeds 73 and 74 pooled (problem-level mean), bootstrap by problem.
usage: python phpcode2_score.py"""
import json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S, tir_native as T
L = lambda pat: {(z["set"], z["id"]): z for f in glob.glob(pat) for z in map(json.loads, open(f))}
A = {s: (L(f"{T.R}/agg/php_eul_s{s}_*.jsonl"), L(f"{T.R}/agg/php_eul_s{s}c_*.jsonl")) for s in (73, 74)}
ks = sorted(set.intersection(*[set(a) & set(b) for a, b in A.values()]))
d = [100 * sum(float(A[s][1][k]["correct"]) - float(A[s][0][k]["correct"]) for s in A) / 2 for k in ks]
for s in A:
    print(f"seed {s}: PHP {100*sum(A[s][0][k]['correct'] for k in ks)/len(ks):.1f}%  PHP+code {100*sum(A[s][1][k]['correct'] for k in ks)/len(ks):.1f}%  diff {S.ci([100*(float(A[s][1][k]['correct'])-float(A[s][0][k]['correct'])) for k in ks])}")
print(f"DECISIVE pooled PHP+code − PHP on {len(ks)} Euler problems: {S.ci(d)}")
