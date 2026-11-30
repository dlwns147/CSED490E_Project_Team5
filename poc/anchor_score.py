"""ANCHOR scorer (PREREG_DIFF, 2026-11-30): creation g = P(right | no candidate right) and selection, values-only vs code candidates, with unconditioned
attempts as the fresh baseline. Euler: NE pool, K = 4, code = eulagg2_NE_k4_s43, values = eulagg2_NE_k4_v_s43, fresh = NE attempts 5 and 6 (mean).
OR: disagreeing pairs, code = oragg_s47, values = oraggv_s47, fresh = S0 attempts seeds 1 and 2 (tirsub3_S0_<set>_medium_s1/s2, mean).
Decisive: g(values) − g(code) pooled over Euler none-right problems and OR both-wrong pairs, paired by instance, bootstrap by problem.
usage: python anchor_score.py"""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S
import ma_effort as M
import run_compute as RC
import tir_native as T
R = S.R; OUT = f"{R}/agg"
L = lambda f: {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(f"{OUT}/{f}")}
inst = []          # (key, kind, family, code_right, values_right, fresh_right)
# Euler
gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
NE = collections.defaultdict(dict)
for st in ("euler", "eulert"):
    for s in (5, 6):
        for l in open(f"{T.R}/tir_{st}_mediumNE_s{s}.jsonl"):
            z = json.loads(l); a = M.ans(z.get("final") or "") or ""; NE[(st, z["id"])].setdefault(s, (RC.norm(a) if a else "") == gold[(st, z["id"])])
C, V = L("eulagg2_NE_k4_s43.jsonl"), L("eulagg2_NE_k4_v_s43.jsonl")
for k in sorted(set(C) & set(V)):
    c = C[k]; anyr = gold[k] in c["cand"]
    kind = "none-right" if not anyr else ("keep" if c["maj_correct"] else "select")
    inst.append((k, kind, "euler", float(c["correct"]), float(V[k]["correct"]), sum(NE[k].values()) / 2))
# OR
import vsimpl_or as VS
import or_agg as O
Co, Vo = L("oragg_s47.jsonl"), L("oraggv_s47.jsonl")
fresh = {}
for st, p, a, b, prompt, grade in O.jobs():
    k = (st, p["id"])
    if k not in Co or k not in Vo:
        continue
    fr = []
    for s in (1, 2):
        f = f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"
        if os.path.exists(f):
            if (st, s) not in fresh:
                fresh[(st, s)] = {z["id"]: z for z in map(json.loads, open(f))}
            z = fresh[(st, s)].get(p["id"])
            if z is not None:
                fr.append(float(bool(grade(p, z.get("final") or "")["correct"])))
    ca, cb = bool(a["one_correct"]), bool(b["one_correct"])
    kind = "none-right" if not (ca or cb) else ("keep" if ca and cb else "select")
    rc = lambda z: float(z["correct"]) if z["how"] == "agg" else float(ca)
    inst.append((k, kind, "or", rc(Co[k]), rc(Vo[k]), sum(fr) / len(fr) if fr else float("nan")))
print(f"ANCHOR: {len(inst)} instances")
for fam in ("euler", "or", "pooled"):
    for kind in ("none-right", "select", "keep"):
        X = [x for x in inst if x[1] == kind and (fam == "pooled" or x[2] == fam)]
        if not X:
            continue
        fr = [x[5] for x in X if x[5] == x[5]]
        print(f"  {fam:6s} {kind:10s} n {len(X):3d}  code {sum(x[3] for x in X)/len(X):.3f}  values {sum(x[4] for x in X)/len(X):.3f}  fresh {sum(fr)/max(1, len(fr)):.3f}"
              f"  values − code {S.ci([x[4] - x[3] for x in X], [str(x[0]) for x in X])}")
X = [x for x in inst if x[1] == "none-right"]
print("  DECISIVE g(values) − g(code), pooled none-right:", S.ci([x[4] - x[3] for x in X], [str(x[0]) for x in X]))
Y = [x for x in X if x[5] == x[5]]
print("  g(fresh) − g(code), pooled none-right:", S.ci([x[5] - x[3] for x in Y], [str(x[0]) for x in Y]), "; g(fresh) − g(values):", S.ci([x[5] - x[4] for x in Y], [str(x[0]) for x in Y]))
for nm, f in (("euler values", "eulagg2_NE_k4_v_s43.jsonl"), ("euler code", "eulagg2_NE_k4_s43.jsonl"), ("or values", "oraggv_s47.jsonl"), ("or code", "oragg_s47.jsonl")):
    Z = list(L(f).values()); t = sorted((z.get("agg_tokens") or z.get("out_tokens") or 0) if "agg_tokens" in z else z.get("out_tokens", 0) for z in Z)
    cl = sorted((z.get("agg") or z).get("calls", 0) for z in Z)
    print(f"  {nm:13s} aggregator median tokens {t[len(t)//2]/1000:.1f}k, calls {cl[len(cl)//2]}, no submission {sum(z['how'] != 'agg' for z in Z)}")
