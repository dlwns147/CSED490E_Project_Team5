"""AGG-CONF (PREREG_DIFF, 2026-11-30): does the values-only OR aggregator's own token confidence tell when its pick is right? The OR-AGGV aggregator prompt
(or_agg.AGG with values-only candidates, unchanged) run as an LPSession (native tool, answer in \\boxed{}, log-probabilities recorded: DeepConf mean /
lowest-group / tail confidence, sampled log-probs of the final message), seeds 55 / 56 (LPSEEDS), on the 260 disagreeing OR pairs (CERT-OR seeds 3 / 4).
usage: TIR_ENV=1 POC_BASE_URL=... python or_agg_lp.py run   |   python or_agg_lp.py score
Temporary files: each session's sandbox is removed by Session.close() in a finally block."""
import json, os, sys, zlib, re, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ["CONTENT"] = "values"
import tir_native as T
import or_agg as O
import vsimpl_or as V
SEEDS = [int(x) for x in os.environ.get("LPSEEDS", "55").split(",")]; OUT = f"{O.OUT}/oragg_lp_s{SEEDS[0]}.jsonl"
BOX = "\n\nPut the final answer (the optimal value, or the words No Best Solution) alone in \\boxed{}."


def run():
    import llm
    from lp_session import LPSession
    tok = lambda s: llm.post_json("/tokenize", {"model": "local", "prompt": s, "add_special_tokens": False})["tokens"]
    X = [x for x in O.jobs() if not V.same(x[2], x[3])]; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(OUT)} if os.path.exists(OUT) else set()

    def one(x):
        st, p, a, b, prompt, grade = x; sd = SEEDS[0] * 1000 + zlib.crc32(p["id"].encode()) % 997
        s = LPSession(prompt(p) + O.AGG.format(c=O.cands(a, b)) + BOX, "medium", sd, tok)
        try:
            f = s.gen(T.CAP)
        finally:
            s.close()
        g = grade(p, f or "")
        return {"set": st, "id": p["id"], "pred": g["pred"], "correct": bool(g["correct"]), "a_pred": a["one_pred"], "b_pred": b["one_pred"],
                "a_correct": bool(a["one_correct"]), "b_correct": bool(b["one_correct"]), "out_tokens": s.used, "calls": s.calls, "finish": s.fin, **s.summary()}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 24))) as ex, open(OUT, "a") as fo:
        for fu in as_completed([ex.submit(one, x) for x in X if (x[0], x[1]["id"]) not in done]):
            try:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
            except Exception as e:
                print("ERROR row", repr(e)[:200], flush=True)
    print("AGG-CONF rows", sum(1 for _ in open(OUT)), flush=True)


def score():
    import tir_score as S
    Z = [dict(json.loads(l), seed=s_) for s_ in SEEDS for l in open(f"{O.OUT}/oragg_lp_s{s_}.jsonl")]; J = {z["id"]: z for z in map(json.loads, open(V.OUT_J))}
    one = [z for z in Z if z["a_correct"] != z["b_correct"]]
    def auroc(xs):
        pos = [v for v, y in xs if y]; neg = [v for v, y in xs if not y]
        return sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in pos for n in neg) / max(1, len(pos) * len(neg))
    print(f"AGG-CONF: {len(Z)} rows; within one-right {len(one)}: aggregator right {sum(z['correct'] for z in one)}; finish {dict(collections.Counter(z['finish'] for z in Z))}")
    feats = {"tail_conf": lambda z: z["tail_conf"], "lowest_group_conf": lambda z: z["lowest_group_conf"], "mean_conf": lambda z: z["mean_conf"],
             "final_lp_mean": lambda z: (sum(z["final_lp"]) / len(z["final_lp"])) if z["final_lp"] else None, "final_lp_min": lambda z: min(z["final_lp"]) if z["final_lp"] else None,
             "neg_tokens": lambda z: -z["out_tokens"]}
    for nm, f in feats.items():
        xs = [(f(z), z["correct"]) for z in one if f(z) is not None]
        print(f"  AUROC {nm:18s} {auroc(xs):.3f} (n {len(xs)})")
    # registered gate: tail confidence below its median over the 260 -> use the judge's pick; else the aggregator's
    tv = sorted(z["tail_conf"] for z in Z if z["tail_conf"] is not None); med = tv[len(tv) // 2]
    jr = lambda z: (z["b_correct"] if J[z["id"]].get("chosen_seed") == V.SB else z["a_correct"])
    gate = [float(jr(z) if (z["tail_conf"] is None or z["tail_conf"] < med) else z["correct"]) for z in Z]
    agg = [float(z["correct"]) for z in Z]; jd = [float(jr(z)) for z in Z]
    print(f"  on the 260: AGG {100*sum(agg)/len(Z):.1f}%  JUDGE {100*sum(jd)/len(Z):.1f}%  GATE (tail conf < median -> judge) {100*sum(gate)/len(Z):.1f}%")
    print("  GATE − max(AGG, JUDGE) accuracy:", S.ci([100 * (g - (a if sum(agg) >= sum(jd) else j)) for g, a, j in zip(gate, agg, jd)]))


if __name__ == "__main__":
    run() if sys.argv[1] == "run" else score()
