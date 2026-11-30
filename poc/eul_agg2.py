"""EUL-AGG-R (PREREG_DIFF, 2026-11-30): EUL-AGG's aggregation step (poc/eul_agg.py, unchanged prompt and candidate format) on another pool and with K
candidates. POOL=NE: the native-tool attempts results/tir_<set>_mediumNE_s1..s6 (tir_native harness, no submit tool, so no "ended without
submitting" note); POOL=S0: the tirsub3 S0 attempts as in EUL-AGG. The aggregator reads attempts 1..K of the pool; tokens of those K attempts are
charged to every arm that reads them. Rows: results/x44/agg/eulagg2_<pool>_k<K>_s<seed>.jsonl.
usage: TIR_ENV=1 POC_BASE_URL=... POOL=NE K=4 python eul_agg2.py <seed>
Temporary files: the session's sandbox is removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import tir_submit as TS
import run_compute as RC
import eul_agg as E
POOL = os.environ.get("POOL", "NE"); K = int(os.environ.get("K", "4")); SEEDS = tuple(range(1, K + 1))
AGG = E.AGG.replace("four candidate solutions", {1: "one candidate solution", 2: "two candidate solutions", 3: "three candidate solutions", 4: "four candidate solutions"}[K])


def attempts(st):
    A = collections.defaultdict(dict)
    for s in SEEDS:
        fn = f"{T.R}/tir_{st}_mediumNE_s{s}.jsonl" if POOL == "NE" else f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"
        for l in open(fn):
            z = json.loads(l); A[z["id"]].setdefault(s, z)
    return A


CONTENT = os.environ.get("CONTENT", "code")      # ANCHOR (11-30): 'values' shows each candidate's value only (no code, no message)


def cands(att):
    out = []
    if CONTENT == "values":
        return "\n".join(f"----- CANDIDATE {i} -----\nAnswer: {E.ans(att[s].get('final')) or '(none)'}" for i, s in enumerate(SEEDS, 1)) + "\n----- END OF CANDIDATES -----"
    for i, s in enumerate(SEEDS, 1):
        z = att[s]; a = E.ans(z.get("final")); msg = (z.get("final") or "")[-E.MSGCAP:]
        cs, os_ = z.get("codes") or [], z.get("outs") or []
        sub = [j for j, c in enumerate(cs) if len(c) > 200 or "submit(" not in c][-2:]
        body = "".join(f"\nCode cell {j + 1} of {len(cs)}:\n```python\n{cs[j][:E.CODECAP]}\n```\nIts output: {(os_[j] if j < len(os_) else '')[:E.OUTCAP]}" for j in sub)
        note = "" if POOL == "NE" or z.get("finish") == "submitted" else " (the session ended without submitting)"
        out.append(f"----- CANDIDATE {i} -----\nAnswer: {a or '(none)'}{note}" + body + f"\nEnd of its final message:\n{msg}")
    return "\n".join(out) + "\n----- END OF CANDIDATES -----"


def run_one(st, p, seed, prompt, gold, att):
    sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997; q = prompt(p)
    vals = [E.ans(att[s].get("final")) for s in SEEDS]; m, top = E.maj(vals)
    f = TS.solve(q + AGG.format(c=cands(att)), "medium", sd + 4100, "S0", None)
    pred = E.ans(f["final"]) if f["finish"] == "submitted" else ""
    z = {k: f.get(k) for k in ("out_tokens", "prefill_tokens", "tool_tokens", "calls", "finish", "subs", "unsubmitted_messages")}
    z.update(codes=[c[:3000] for c in f.get("codes", [])], outs=[o[:300] for o in f.get("outs", [])], final=(f.get("final") or "")[-4000:])
    a = pred or m
    return {"set": st, "id": p["id"], "seed": seed, "pool": POOL, "K": K, "cand": vals, "maj": m, "top": top, "pred": pred, "answer": a,
            "how": "agg" if pred else "fallback-maj", "correct": bool(a) and a == gold, "maj_correct": bool(m) and m == gold,
            "agg_tokens": f["out_tokens"], "out_tokens": f["out_tokens"] + sum(int(att[s].get("out_tokens") or 0) for s in SEEDS), "agg": z}


def main(seed):
    jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st); A = attempts(st)
        jobs += [(st, p, prompt, A[p["id"]]) for p in P if len(A[p["id"]]) == K]
    path = f"{E.OUT}/eulagg2_{POOL}_k{K}{'_v' if CONTENT == 'values' else ''}_s{seed}.jsonl"; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()

    def one(j):
        st, p, prompt, att = j; gold = RC.norm(p["answer"]); err = ""
        for k in range(2):
            try:
                return run_one(st, p, seed, prompt, gold, att)
            except Exception as e:
                err = repr(e)[:300]
        return {"set": st, "id": p["id"], "seed": seed, "answer": "", "how": "error " + err, "correct": False, "out_tokens": 0}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 12))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"EUL-AGG-R {POOL} K={K} s{seed}: {100*sum(z['correct'] for z in Z)/len(Z):.1f}% of {len(Z)} (MAJ{K} {100*sum(z.get('maj_correct', 0) for z in Z)/len(Z):.1f}%) "
          f"@ agg {sum(z.get('agg_tokens', 0) for z in Z)/len(Z)/1000:.2f}k; how {dict(collections.Counter(z['how'][:14] for z in Z))}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
