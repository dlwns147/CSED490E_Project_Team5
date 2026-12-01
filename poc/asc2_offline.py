# ASC-2 offline read (cycle 04): independent-attempt stop-at-agreement vs PHP, accuracy and utility, stored rows only. ORO / EUO env = seed order (first = attempt 1). Run in poc/ on gs15 (stored rows there). No temporary files.
# SUPERSEDED for OR by poc/or_regrade.py: the OR branch re-grades "\\boxed{" + str(last) + "}", which turns a stored "NBS" (no best solution) prediction into a wrong answer; or_regrade.py uses each attempt's own grade.
import json, os, sys, glob, collections
sys.path.insert(0, "/NAS/SJ/POSTECH/nlp/poc")
import tir_score as S, tir_native as T, run_compute as RC, ma_effort as M, vsimpl_or as V
U = S.U
ORO = tuple(int(x) for x in os.environ.get('ORO','1,2,5').split(','))
EUO = tuple(int(x) for x in os.environ.get('EUO','5,6,1').split(','))
print('orders', ORO, EUO)
ne = lambda v: v is not None and v != ""  # 0 is a valid OR answer
def asc(vals, toks, same):
    # attempt 1, attempt 2; stop if equal; else attempt 3; answer: last (PHP's rule) and plurality (ties -> first)
    if ne(vals[1]) and ne(vals[0]) and same(vals[0], vals[1]):
        return vals[1], vals[1], toks[0] + toks[1], 2
    used = toks[0] + toks[1] + toks[2]; c = collections.Counter(v for v in vals if ne(v))
    plur = next((v for v in vals if ne(v) and c[v] == max(c.values())), "") if c else ""
    last = next((v for v in reversed(vals) if ne(v)), "")  # PHP's rule: last NON-EMPTY answer
    return last, plur, used, 3
# OR: seeds 1 (PHP base), 2, 5
res = collections.defaultdict(list); key = []
for st in V.SETS:
    os.environ["NLOPT_SET"] = st; P, prompt, grade = T.task(st); PP = {p["id"]: p for p in P}
    A = {s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))} for s in ORO}
    PH = {z["id"]: z for z in map(json.loads, open(f"{T.R}/agg/php_or_{st}_s71.jsonl"))}
    for k in PH:
        if not all(k in A[s] for s in ORO): continue
        g = [grade(PP[k], A[s][k].get("final") or "") for s in ORO]; vals = [x["pred"] for x in g]; toks = [int(A[s][k].get("out_tokens") or 0) for s in ORO]
        same = lambda a, b: V.same({"one_pred": a}, {"one_pred": b})
        last, plur, used, r = asc(vals, toks, same)
        cl = float(bool(last is not None and grade(PP[k], "\\boxed{" + str(last) + "}")["correct"])) if last not in (None, "") else 0.0
        cp = float(bool(plur not in (None, "") and grade(PP[k], "\\boxed{" + str(plur) + "}")["correct"]))
        ph = PH[k]; res["one"].append((float(g[0]["correct"]), toks[0])); res["asc_last"].append((cl, used)); res["asc_plur"].append((cp, used)); res["php"].append((float(ph["correct"]), ph["tokens"])); res["stop2"].append(r == 2); key.append(st)
def show(fam, res, key):
    n = len(res["one"]); print(f"{fam}: {n} problems; ASC stops at 2 on {sum(res['stop2'])}")
    for a in ("one", "asc_last", "asc_plur", "php"):
        print(f"  {a:9s} acc {100*sum(x for x,_ in res[a])/n:.2f}%  tokens {sum(t for _,t in res[a])/n/1000:.2f}k  utility {sum(U(*x) for x in res[a])/n:.2f}")
    for a in ("asc_last", "asc_plur"):
        print(f"  {a} − PHP: accuracy {S.ci([100*(x[0]-y[0]) for x, y in zip(res[a], res['php'])], key)}  utility {S.ci([U(*x)-U(*y) for x, y in zip(res[a], res['php'])], key)}")
show("OR", res, key)
# Euler: seeds 5 (PHP base), 6, 1
gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
ans = lambda f: (lambda a: RC.norm(a) if a else "")(M.ans(f or "") or "")
A = collections.defaultdict(dict)
for st in ("euler", "eulert"):
    for s in EUO:
        for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
            z = json.loads(l); A[(st, z["id"])].setdefault(s, z)
PH = {(z["set"], z["id"]): z for f in glob.glob(f"{T.R}/agg/php_eul_s73_*.jsonl") for z in map(json.loads, open(f))}
res2 = collections.defaultdict(list); key2 = []
for k in PH:
    vals = [ans(A[k][s].get("final")) for s in EUO]; toks = [int(A[k][s].get("out_tokens") or 0) for s in EUO]
    last, plur, used, r = asc(vals, toks, lambda a, b: a == b)
    res2["one"].append((float(vals[0] == gold[k] and bool(vals[0])), toks[0])); res2["asc_last"].append((float(bool(last) and last == gold[k]), used))
    res2["asc_plur"].append((float(bool(plur) and plur == gold[k]), used)); res2["php"].append((float(PH[k]["correct"]), PH[k]["tokens"])); res2["stop2"].append(r == 2); key2.append(k[1])
show("Euler", res2, key2)
