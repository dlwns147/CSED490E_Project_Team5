"""RECIPE3 (PREREG_DIFF, 2026-11-30): one procedure on three families, held-out attempt pairs — two independent attempts; where their answers differ,
one aggregation session shown what the content rule says (Project Euler: code; OR word problems: values only; MathConstraint: code); else the shared
answer. Compared with one attempt (the mean of the two) in utility. Pools never read by an aggregator: Euler tirsub3 S0 seeds 5 / 6; OR tirsub3 S0
seeds 1 / 2 (all eleven sets); MathConstraint OWN-EF seeds 13 / 14 (new, mcst_run.py). Aggregator seeds: Euler 52, OR 51, MathConstraint 53.
usage: TIR_ENV=1 POC_BASE_URL=... python recipe3.py run euler|or   (MathConstraint: mcst_agg.py run 13 14 53)   |   python recipe3.py score
Temporary files: each session's sandbox is removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUTD = None


def run_euler():
    os.environ["POOL"] = "S0"; os.environ["K"] = "2"; os.environ["CONTENT"] = "code"
    import tir_native as T, tir_submit as TS, run_compute as RC, eul_agg as E, eul_agg2 as E2
    path = f"{E.OUT}/recipe3_euler_s52.jsonl"; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()
    jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st); A = collections.defaultdict(dict)
        for s in (5, 6):
            for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
                z = json.loads(l); A[z["id"]].setdefault(s, z)
        jobs += [(st, p, prompt, {1: A[p["id"]][5], 2: A[p["id"]][6]}) for p in P if len(A[p["id"]]) == 2]

    def one(j):
        st, p, prompt, att = j; gold = RC.norm(p["answer"]); vals = [E.ans(att[i].get("final")) for i in (1, 2)]
        row = {"set": st, "id": p["id"], "cand": vals, "cand_correct": [bool(v) and v == gold for v in vals], "att_tokens": [int(att[i].get("out_tokens") or 0) for i in (1, 2)]}
        if vals[0] == vals[1]:
            return {**row, "how": "agree", "answer": vals[0], "correct": bool(vals[0]) and vals[0] == gold, "agg_tokens": 0}
        sd = 52 * 1000 + zlib.crc32(p["id"].encode()) % 997
        f = TS.solve(prompt(p) + E2.AGG.format(c=E2.cands(att)), "medium", sd + 4100, "S0", None)
        pred = E.ans(f["final"]) if f["finish"] == "submitted" else ""; a = pred or vals[0] or vals[1]
        return {**row, "how": "agg" if pred else "fallback", "pred": pred, "answer": a, "correct": bool(a) and a == gold, "agg_tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    print("RECIPE3 euler rows", sum(1 for _ in open(path)), flush=True)


def run_or():
    os.environ["CONTENT"] = "values"
    import tir_native as T, tir_submit as TS, or_agg as O, vsimpl_or as V
    PA, PB = (int(x) for x in os.environ.get("R3POOL", "1,2").split(",")); AS = int(os.environ.get("R3SEED", 51))      # ORPOOL3 (11-30): pool 5 / 6, seed 57
    path = f"{O.OUT}/recipe3_or_s{AS}" + ("" if (PA, PB) == (1, 2) else f"_p{PA}{PB}") + ".jsonl"; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()
    jobs = []
    for st in V.SETS:
        os.environ["NLOPT_SET"] = st; P, prompt, grade = T.task(st)
        L = lambda s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"))}
        A, B = L(PA), L(PB)
        for p in P:
            if p["id"] in A and p["id"] in B:
                jobs.append((st, p, prompt, grade, A[p["id"]], B[p["id"]]))

    def one(j):
        st, p, prompt, grade, a, b = j; ga, gb = grade(p, a.get("final") or ""), grade(p, b.get("final") or "")
        row = {"set": st, "id": p["id"], "cand": [ga["pred"], gb["pred"]], "cand_correct": [bool(ga["correct"]), bool(gb["correct"])],
               "att_tokens": [int(a.get("out_tokens") or 0), int(b.get("out_tokens") or 0)]}
        if V.same({"one_pred": ga["pred"]}, {"one_pred": gb["pred"]}):
            return {**row, "how": "agree", "correct": bool(ga["correct"]), "agg_tokens": 0}
        sd = AS * 1000 + zlib.crc32(p["id"].encode()) % 997
        f = TS.solve(prompt(p) + O.AGG.format(c=O.cands({"one_pred": ga["pred"]}, {"one_pred": gb["pred"]})), "medium", sd + 4100, "S0", None)
        g = grade(p, f["final"]) if f["finish"] == "submitted" else None
        return {**row, "how": "agg" if g else "fallback", "pred": g["pred"] if g else None, "correct": bool(g["correct"]) if g else bool(ga["correct"]),
                "agg_tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
    print("RECIPE3 or rows", sum(1 for _ in open(path)), flush=True)


def score():
    import re
    import tir_score as S
    U = S.U; R = S.R; tests = []
    for fam, f in (("euler", "agg/recipe3_euler_s52.jsonl"), ("or", "agg/recipe3_or_s51.jsonl")):
        Z = [json.loads(l) for l in open(f"{R}/{f}")]
        d = [U(float(z["correct"]), sum(z["att_tokens"]) + z["agg_tokens"]) - sum(U(float(c), t) for c, t in zip(z["cand_correct"], z["att_tokens"])) / 2 for z in Z]
        acc = [100 * (float(z["correct"]) - sum(z["cand_correct"]) / 2) for z in Z]; key = [z["set"] if fam == "or" else z["id"] for z in Z]
        dis = [z for z in Z if z["how"] != "agree"]
        print(f"{fam}: {len(Z)} problems, disagreements {len(dis)}; RECIPE {100*sum(z['correct'] for z in Z)/len(Z):.2f}% vs ONE {100*sum(sum(z['cand_correct'])/2 for z in Z)/len(Z):.2f}%;"
              f" utility RECIPE − ONE {S.ci(d, key)}; accuracy {S.ci(acc, key)}; aggregator median tokens {sorted(z['agg_tokens'] for z in dis)[len(dis)//2]/1000 if dis else 0:.1f}k")
        tests.append((fam, d, key))
    G = lambda f: {g["id"]: g for g in map(json.loads, open(f"{R}/{f}.graded.jsonl"))}
    if os.path.exists(f"{R}/mcst_AGG1314_s53.graded.jsonl"):
        A, B = ({z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{s}.jsonl"))} for s in (13, 14)); GA, GB, GZ = G("mcst_OWNEF_s13"), G("mcst_OWNEF_s14"), G("mcst_AGG1314_s53")
        Zg = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_AGG1314_s53.jsonl"))}; d, acc, key = [], [], []
        for k in GA:
            if k not in GB:
                continue
            ca, cb = float(bool(GA[k]["correct"])), float(bool(GB[k]["correct"])); ta, tb = A[k]["out_tokens"], B[k]["out_tokens"]
            r, t = (float(bool(GZ[k]["correct"])), ta + tb + Zg[k]["out_tokens"]) if k in Zg else (ca, ta + tb)
            d.append(U(r, t) - (U(ca, ta) + U(cb, tb)) / 2); acc.append(100 * (r - (ca + cb) / 2)); key.append(k.rsplit("__", 1)[0])
        print(f"mcst: {len(d)} instances, disagreements {len(Zg)}; utility RECIPE − ONE {S.ci(d, key)}; accuracy {S.ci(acc, key)}")
        tests.append(("mcst", d, key))


if __name__ == "__main__":
    {"euler": run_euler, "or": run_or}[sys.argv[2]]() if sys.argv[1] == "run" else score()
