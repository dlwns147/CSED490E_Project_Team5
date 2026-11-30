"""MCST-AGGV scorer (PREREG_DIFF, 2026-11-30): values-only vs code aggregation on MathConstraint (seed 49, the 503 differing instances), and each vs the judge.
usage: python mcst_aggv_score.py [FIX=1]"""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
R = S.R; FIX = bool(os.environ.get("FIX")); PAIRS = ((1, 2), (3, 4), (5, 6))
G = lambda f: {g["id"]: g for g in map(json.loads, open(f"{R}/{f}.graded.jsonl"))}
cor = lambda g: bool(g.get("correct_fix", g["correct"]) if FIX else g["correct"])
dv, dj, dk, t = [], [], [], collections.Counter(); tok = collections.defaultdict(list)
for sa, sb in PAIRS:
    GA, GB, GC, GV = G(f"mcst_OWNEF_s{sa}"), G(f"mcst_OWNEF_s{sb}"), G(f"mcst_AGG{sa}{sb}_s49"), G(f"mcst_AGGV{sa}{sb}_s49")
    J = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_judge_s{sa}_{sb}.jsonl"))}
    ZV = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_AGGV{sa}{sb}_s49.jsonl"))}; ZC = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_AGG{sa}{sb}_s49.jsonl"))}
    for k in GV:
        ca, cb = cor(GA[k]), cor(GB[k]); pj = cb if J[k].get("chosen_seed") == sb else ca; pv, pc = cor(GV[k]), cor(GC[k])
        typ = "one-right" if ca != cb else ("both-right" if ca else "both-wrong")
        dv.append(100 * (pv - pc)); dj.append(100 * (pv - pj)); dk.append(k); t[(typ, "values", pv)] += 1; t[(typ, "code", pc)] += 1
        tok["values"].append(ZV[k]["out_tokens"]); tok["code"].append(ZC[k]["out_tokens"]); tok["calls_v"].append(ZV[k]["calls"]); tok["calls_c"].append(ZC[k]["calls"])
print(f"MCST-AGGV ({'fixed' if FIX else 'official'} grader): {len(dv)} instances")
print("  DECISIVE AGGV − AGG(code) accuracy:", S.ci(dv, dk), "; AGGV − JUDGE:", S.ci(dj, dk))
for typ in ("both-right", "one-right", "both-wrong"):
    print(f"  {typ}: values right {t[(typ, 'values', True)]}, code right {t[(typ, 'code', True)]} of {t[(typ, 'values', True)] + t[(typ, 'values', False)]}")
med = lambda v: sorted(v)[len(v) // 2]
print(f"  tokens median values {med(tok['values'])/1000:.1f}k code {med(tok['code'])/1000:.1f}k; calls median values {med(tok['calls_v'])} code {med(tok['calls_c'])}")
