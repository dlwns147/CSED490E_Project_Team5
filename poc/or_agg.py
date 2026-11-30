"""OR-AGG (PREREG_DIFF, 2026-11-30): EUL-AGG's aggregation step (RSA 2509.26626 / AggLM 2509.06870, untrained) on OR word problems, against the
code-running judge of VSIMPL-OR on the same pairs. Pool: the two stored S0 attempts per problem (CERT-OR ONE arm, seeds 3 / 4; vsimpl_or.pairs()).
Only the 260 disagreeing pairs get an aggregator; agreeing pairs keep the shared answer (as for JUDGE). The aggregator is the S0 arm of
tir_submit (answer submitted from the session, medium, native tool); it sees the problem and, per candidate, its submitted value, its model cell
(vsimpl_or.model_cell, as the judge saw), that cell's output, and the tail of its final message. It may submit a value that neither candidate has.
No submission -> seed 3's answer (the judge's tie rule).
usage: TIR_ENV=1 POC_BASE_URL=... python or_agg.py run <seed>  |  ORAGG_SEEDS=47,48 python or_agg.py score
Rows: results/x44/agg/oragg_s<seed>.jsonl. Temporary files: the session's sandbox is removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import tir_submit as TS
import vsimpl_or as V
OUT = os.path.join(T.R, "agg"); os.makedirs(OUT, exist_ok=True)
AGG = ("\n\nBelow are two candidate solutions to this problem, produced independently by other sessions (their variables do not exist in yours). "
       "They disagree, and either or both may be wrong. Examine how each one models the problem, find their errors, combine what is correct in them "
       "or correct their mistakes, and determine the correct answer. You may recompute anything.\n{c}")


CONTENT = os.environ.get("CONTENT", "code")      # ANCHOR (11-30): 'values' shows each candidate's submitted value only
SWAP = bool(os.environ.get("SWAP"))                # ORDER (11-30): show seed 4's candidate first


def cands(a, b):
    out = []
    if CONTENT == "values":
        return "\n".join(f"----- CANDIDATE {i} -----\nSubmitted answer: {z['one_pred']}" for i, z in enumerate((a, b), 1)) + "\n----- END OF CANDIDATES -----"
    for i, z in enumerate((a, b), 1):
        mc = V.model_cell(z); cs = z["codes"][: z.get("one_calls") or len(z["codes"])]
        j = max((n for n, c in enumerate(cs) if c[-3000:] == mc), default=None); o = (z.get("outs") or [])[j] if j is not None and j < len(z.get("outs") or []) else ""
        out.append(f"----- CANDIDATE {i} -----\nSubmitted answer: {z['one_pred']}\nIts model (a program cell):\n```python\n{mc}\n```\nIts output: {o[:300]}\n"
                   f"End of its final message:\n{(z.get('one_final') or '')[-1200:]}")
    return "\n".join(out) + "\n----- END OF CANDIDATES -----"


def jobs():
    out = []
    for st in V.SETS:
        os.environ["NLOPT_SET"] = st
        P, prompt, grade = T.task(st); PP = {p["id"]: p for p in P}
        L = lambda s: {z["id"]: z for z in map(json.loads, open(f"{T.R}/optcert_{st}_s{s}.jsonl"))}
        A, B = L(V.SA), L(V.SB)
        for k in sorted(set(A) & set(B) & set(PP)):
            out.append((st, PP[k], A[k], B[k], prompt, grade))
    return out


def run(seed):
    X = [x for x in jobs() if not V.same(x[2], x[3])]; path = f"{OUT}/oragg{'v' if CONTENT == 'values' else ''}{'x' if SWAP else ''}_s{seed}.jsonl"
    done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()

    def one(x):
        st, p, a, b, prompt, grade = x; sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997; err = ""
        for _ in range(2):
            try:
                f = TS.solve(prompt(p) + AGG.format(c=cands(*((b, a) if SWAP else (a, b)))), "medium", sd + 4100, "S0", None); break
            except Exception as e:
                f = None; err = repr(e)[:300]
        if f is None:
            return {"set": st, "id": p["id"], "seed": seed, "how": "error " + err}
        g = grade(p, f["final"]) if f["finish"] == "submitted" else {"pred": None, "correct": False}
        return {"set": st, "id": p["id"], "seed": seed, "how": "agg" if f["finish"] == "submitted" else "fallback-a", "pred": g["pred"], "correct": bool(g["correct"]),
                "a_pred": a["one_pred"], "b_pred": b["one_pred"], "a_correct": bool(a["one_correct"]), "b_correct": bool(b["one_correct"]),
                "out_tokens": f["out_tokens"], "calls": f["calls"], "finish": f["finish"], "codes": [c[:3000] for c in f.get("codes", [])],
                "outs": [o[:300] for o in f.get("outs", [])], "final": (f.get("final") or "")[-3000:], "subs": f.get("subs")}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(path, "a") as fo:
        for fu in as_completed([ex.submit(one, x) for x in X if (x[0], x[1]["id"]) not in done]):
            z = fu.result()
            if z["how"].startswith("error"):
                print("ERROR row", z["set"], z["id"], z["how"][:200], flush=True); continue
            fo.write(json.dumps(z) + "\n"); fo.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"OR-AGG s{seed}: {len(Z)} of {len(X)} disagreeing pairs; right {sum(z['correct'] for z in Z)}; how {dict(collections.Counter(z['how'] for z in Z))}", flush=True)


def score():
    import tir_score as S
    U = S.U; SEEDS = [int(x) for x in os.environ.get("ORAGG_SEEDS", "47,48").split(",")]
    G = {s: {(z["set"], z["id"]): z for z in map(json.loads, open(f"{OUT}/oragg{'v' if CONTENT == 'values' else ''}_s{s}.jsonl"))} for s in SEEDS}
    J = {z["id"]: z for z in map(json.loads, open(V.OUT_J))}
    c = lambda z: float(bool(z["one_correct"])); arms = collections.defaultdict(dict); key = []; ks = []
    within = collections.defaultdict(list); bw = collections.defaultdict(list); kinds = collections.Counter()
    for st, p, a, b, _, _ in jobs():
        k = (st, p["id"]); ta, tb = a["one_tokens"], b["one_tokens"]
        if V.same(a, b):
            for n in ["ONE", "JUDGE", "AGG"] + [f"AGG{s}" for s in SEEDS]:
                arms[n][k] = (c(a), ta + tb) if n != "ONE" else ((c(a) + c(b)) / 2, (ta + tb) / 2)
            arms["ORACLE2"][k] = (c(a), ta + tb); ks.append(k); key.append(st); continue
        j = J.get(p["id"])
        if j is None or any(k not in G[s] for s in SEEDS):
            continue
        ks.append(k); key.append(st)
        arms["ONE"][k] = ((c(a) + c(b)) / 2, (ta + tb) / 2); arms["ORACLE2"][k] = (max(c(a), c(b)), ta + tb)
        pick = b if j.get("chosen_seed") == V.SB else a; arms["JUDGE"][k] = (c(pick), ta + tb + j["out_tokens"])
        for s in SEEDS:
            z = G[s][k]; r = float(z["correct"]) if z["how"] == "agg" else c(a); arms[f"AGG{s}"][k] = (r, ta + tb + z["out_tokens"])
            pa, pb = V.same({"one_pred": z["pred"]}, a), V.same({"one_pred": z["pred"]}, b)
            kinds[("no submission" if z["how"] != "agg" else ("=A" if pa else "=B" if pb else "new"), "right" if r else "wrong", "one-right pair" if c(a) != c(b) else ("both-wrong pair" if not c(a) else "both-right?"))] += 1
            if c(a) != c(b):
                within[f"AGG{s}"].append(r)
            elif not c(a):
                bw[f"AGG{s}"].append(r)
        arms["AGG"][k] = (sum(arms[f"AGG{s}"][k][0] for s in SEEDS) / len(SEEDS), sum(arms[f"AGG{s}"][k][1] for s in SEEDS) / len(SEEDS))
        if c(a) != c(b):
            within["JUDGE"].append(c(pick)); within["AGG"].append(arms["AGG"][k][0])
        elif not c(a):
            bw["AGG"].append(arms["AGG"][k][0])
    print(f"OR-AGG seeds {SEEDS}: {len(ks)} problems (11 sets), disagreeing pairs scored {sum(1 for x in within['AGG']) + len(bw['AGG'])}")
    for n in ["ONE", "JUDGE", "ORACLE2", "AGG"] + [f"AGG{s}" for s in SEEDS]:
        d = arms[n]; print(f"  {n:8s} {100*sum(d[k][0] for k in ks)/len(ks):6.2f}% @ {sum(d[k][1] for k in ks)/len(ks)/1000:.2f}k utility {sum(U(*d[k]) for k in ks)/len(ks):6.2f}")
    for x in ["AGG"] + [f"AGG{s}" for s in SEEDS]:
        print(f"  {x} − JUDGE accuracy (by set) {S.ci([100*(arms[x][k][0]-arms['JUDGE'][k][0]) for k in ks], key)} (by problem) {S.ci([100*(arms[x][k][0]-arms['JUDGE'][k][0]) for k in ks])}; "
              f"utility {S.ci([U(*arms[x][k]) - U(*arms['JUDGE'][k]) for k in ks], key)}; − ONE utility {S.ci([U(*arms[x][k]) - U(*arms['ONE'][k]) for k in ks], key)}")
    for n, w in within.items():
        print(f"  within one-right pairs {n}: {sum(w):.1f} / {len(w)} = {sum(w)/max(1, len(w)):.2f} CI {S.ci(w)}")
    for n, w in bw.items():
        print(f"  both-wrong pairs {n}: right {sum(w):.1f} / {len(w)}")
    print("  value kinds (kind, outcome, pair type):", dict(sorted(kinds.items())))
    for s in SEEDS:
        Z = list(G[s].values()); t = sorted(z["out_tokens"] for z in Z); cl = sorted(z["calls"] for z in Z)
        print(f"  seed {s}: aggregator median tokens {t[len(t)//2]/1000:.1f}k, calls {cl[len(cl)//2]}, finish {dict(collections.Counter(z['finish'] for z in Z))}")


if __name__ == "__main__":
    run(int(sys.argv[2])) if sys.argv[1] == "run" else score()
