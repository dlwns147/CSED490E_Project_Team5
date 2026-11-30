"""EUL-RSA (PREREG_DIFF, 2026-11-30): Recursive Self-Aggregation (RSA, arXiv 2509.26626) at depth T = 2 with subsets of size k = 2, on the Project Euler
native-tool pool (tir_<set>_mediumNE seeds 1-4): stage 1 aggregates attempts (1, 2) and (3, 4) separately (eul_agg2's K = 2 step: same prompt and
candidate format); stage 2 aggregates the two stage-1 outputs (each shown with its submitted value, its last two code cells that are not only a
submit() call with their outputs, and the tail of its final message) with the same prompt. Stage-1 rows for (1, 2) are EUL-AGG-R's
eulagg2_NE_k2_s<seed>; (3, 4) is written here with the same seed. No submission at stage 1 -> plurality of that pair (its first attempt); at stage 2
-> the first stage-1 answer that exists, else MAJ4. Every generated token is charged: four attempts + three aggregators.
usage: TIR_ENV=1 POC_BASE_URL=... python eul_rsa.py <seed>   -> results/x44/agg/eulrsa34_s<seed>.jsonl (stage 1, pair 3-4), eulrsa_s<seed>.jsonl (stage 2)
       python eul_rsa.py score  (RSASEEDS=44,46; AGG4 seeds 43,45 from EUL-AGG-R / -C)
Temporary files: each session's sandbox is removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ["POOL"] = "NE"; os.environ["K"] = "2"
import tir_native as T
import tir_submit as TS
import run_compute as RC
import eul_agg as E
import eul_agg2 as E2
OUT = E.OUT


def pool():
    A = {}
    for st in ("euler", "eulert"):
        for s in (1, 2, 3, 4):
            for l in open(f"{T.R}/tir_{st}_mediumNE_s{s}.jsonl"):
                z = json.loads(l); A.setdefault((st, z["id"]), {}).setdefault(s, z)
    return A


def as_cand(r):
    """a stage-1 aggregator row -> a candidate in the shape cands() reads"""
    a = r.get("agg") or {}
    return {"final": a.get("final") or ("\\boxed{" + r["pred"] + "}" if r.get("pred") else ""), "codes": a.get("codes") or [], "outs": a.get("outs") or [], "finish": "stop"}


def stage(st, p, prompt, gold, att, seed, tag):
    """one K = 2 aggregation over att = {1: row, 2: row}; returns the eul_agg2-style row"""
    sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997
    vals = [E.ans(att[s].get("final")) for s in (1, 2)]; m, top = E.maj(vals)
    f = TS.solve(prompt(p) + E2.AGG.format(c=E2.cands(att)), "medium", sd + 4100 + (0 if tag == "s1" else 2900), "S0", None)
    pred = E.ans(f["final"]) if f["finish"] == "submitted" else ""
    z = {k: f.get(k) for k in ("out_tokens", "prefill_tokens", "tool_tokens", "calls", "finish", "subs", "unsubmitted_messages")}
    z.update(codes=[c[:3000] for c in f.get("codes", [])], outs=[o[:300] for o in f.get("outs", [])], final=(f.get("final") or "")[-4000:])
    a = pred or m
    return {"set": st, "id": p["id"], "seed": seed, "stage": tag, "cand": vals, "maj": m, "pred": pred, "answer": a, "how": "agg" if pred else "fallback",
            "correct": bool(a) and a == gold, "agg_tokens": f["out_tokens"], "agg": z}


def run(seed):
    A = pool(); J = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st); J += [(st, p, prompt) for p in P if len(A.get((st, p["id"]), {})) == 4]
    S12 = {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(f"{OUT}/eulagg2_NE_k2_s{seed}.jsonl")}
    p34, pf = f"{OUT}/eulrsa34_s{seed}.jsonl", f"{OUT}/eulrsa_s{seed}.jsonl"
    d34 = {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(p34)} if os.path.exists(p34) else {}
    df = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(pf)} if os.path.exists(pf) else set()

    def one(j):
        st, p, prompt = j; k = (st, p["id"]); gold = RC.norm(p["answer"]); err = ""
        for _ in range(2):
            try:
                r34 = d34.get(k) or stage(st, p, prompt, gold, {1: A[k][3], 2: A[k][4]}, seed, "s1")
                r12 = S12[k]
                c1, c2 = as_cand(r12), as_cand(r34)
                fin = stage(st, p, prompt, gold, {1: c1, 2: c2}, seed, "s2")
                vals = [r12.get("answer") or "", r34.get("answer") or ""]
                if not fin["pred"]:
                    a = next((v for v in vals if v), "")
                    if not a:
                        m4, _ = E.maj([E.ans(A[k][s].get("final")) for s in (1, 2, 3, 4)]); a = m4
                    fin.update(answer=a, how="fallback", correct=bool(a) and a == gold)
                fin.update(s1_answers=vals, s1_correct=[bool(r12.get("correct")), bool(r34.get("correct"))],
                           out_tokens=sum(int(A[k][s].get("out_tokens") or 0) for s in (1, 2, 3, 4)) + int(r12.get("agg_tokens") or 0) + r34["agg_tokens"] + fin["agg_tokens"])
                return r34, fin
            except Exception as e:
                err = repr(e)[:300]
        return None, {"set": st, "id": p["id"], "seed": seed, "how": "error " + err, "correct": False, "out_tokens": 0}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 12))) as ex, open(p34, "a") as f34, open(pf, "a") as ff:
        for fu in as_completed([ex.submit(one, j) for j in J if (j[0], j[1]["id"]) not in df]):
            r34, fin = fu.result()
            if r34 is not None and (r34["set"], r34["id"]) not in d34:
                f34.write(json.dumps(r34) + "\n"); f34.flush()
            ff.write(json.dumps(fin) + "\n"); ff.flush()
    Z = [json.loads(l) for l in open(pf)]
    print(f"EUL-RSA s{seed}: {100*sum(z['correct'] for z in Z)/len(Z):.1f}% of {len(Z)}; how {dict(collections.Counter(z['how'][:12] for z in Z))}", flush=True)


def score():
    import tir_score as S
    import ma_effort as M
    U = S.U; SEEDS = [int(x) for x in os.environ.get("RSASEEDS", "44,46").split(",")]; A4 = [int(x) for x in os.environ.get("AGG4SEEDS", "43,45").split(",")]
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    NE = collections.defaultdict(dict)
    for st in ("euler", "eulert"):
        for s in range(1, 7):
            for l in open(f"{T.R}/tir_{st}_mediumNE_s{s}.jsonl"):
                z = json.loads(l); k = (st, z["id"])
                if s not in NE[k]:
                    a = M.ans(z.get("final") or "") or ""; NE[k][s] = (RC.norm(a) if a else "", int(z.get("out_tokens") or 0))
    L = lambda f: {(json.loads(l)["set"], json.loads(l)["id"]): json.loads(l) for l in open(f"{OUT}/{f}")}
    RS = {s: L(f"eulrsa_s{s}.jsonl") for s in SEEDS}; AG = {s: L(f"eulagg2_NE_k4_s{s}.jsonl") for s in A4}
    ks = sorted(k for k in set.intersection(*[set(x) for x in list(RS.values()) + list(AG.values())]) if len(NE[k]) == 6)

    def maj(k, n):
        v = [NE[k][s][0] for s in range(1, n + 1)]; c = collections.Counter(x for x in v if x)
        a = next((x for x in v if x and c[x] == max(c.values())), "") if c else ""
        return float(bool(a) and a == gold[k]), sum(NE[k][s][1] for s in range(1, n + 1))
    arms = {"S0": {k: (sum(NE[k][s][0] == gold[k] for s in range(1, 7)) / 6, sum(NE[k][s][1] for s in range(1, 7)) / 6) for k in ks}}
    for n in (4, 5, 6):
        arms[f"MAJ{n}"] = {k: maj(k, n) for k in ks}
    arms["AGG4"] = {k: (sum(AG[s][k]["correct"] for s in A4) / len(A4), sum(AG[s][k]["out_tokens"] for s in A4) / len(A4)) for k in ks}
    arms["RSA"] = {k: (sum(RS[s][k]["correct"] for s in SEEDS) / len(SEEDS), sum(RS[s][k]["out_tokens"] for s in SEEDS) / len(SEEDS)) for k in ks}
    for s in SEEDS:
        arms[f"RSA_s{s}"] = {k: (float(RS[s][k]["correct"]), RS[s][k]["out_tokens"]) for k in ks}
    print(f"EUL-RSA seeds {SEEDS}: {len(ks)} problems, errors {sum(RS[s][k]['how'].startswith('error') for s in SEEDS for k in ks)}")
    for a, d in arms.items():
        print(f"  {a:8s} {100*sum(x for x, _ in d.values())/len(ks):5.1f}% @ {sum(t for _, t in d.values())/len(ks)/1000:6.2f}k utility {sum(U(*x) for x in d.values())/len(ks):7.2f}")
    for a in ["RSA"] + [f"RSA_s{s}" for s in SEEDS]:
        print(f"  {a} − AGG4 accuracy {S.ci([100 * (arms[a][k][0] - arms['AGG4'][k][0]) for k in ks])}; − MAJ6 {S.ci([100 * (arms[a][k][0] - arms['MAJ6'][k][0]) for k in ks])}; utility − AGG4 {S.ci([U(*arms[a][k]) - U(*arms['AGG4'][k]) for k in ks])}")
    for s in SEEDS:
        c = collections.Counter()
        for k in ks:
            z = RS[s][k]; s1 = z.get("s1_correct") or [False, False]
            c[(f"stage1 right {sum(s1)}/2", "right" if z["correct"] else "wrong")] += 1
        nv = sum(1 for k in ks if RS[s][k].get("pred") and RS[s][k]["pred"] not in (RS[s][k].get("s1_answers") or []))
        print(f"  seed {s}: final by stage-1 outcome {dict(sorted(c.items()))}; stage-2 new values {nv}; stage-2 median tokens {sorted(RS[s][k]['agg_tokens'] for k in ks)[len(ks)//2]/1000:.1f}k")


if __name__ == "__main__":
    score() if sys.argv[1] == "score" else run(int(sys.argv[1]))
