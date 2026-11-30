"""EUL-AGG (PREREG_DIFF, 2026-11-30): solution aggregation after independent attempts, the recent-research baseline for choosing when plurality
fails -- one step of Recursive Self-Aggregation (RSA, arXiv 2509.26626; population = aggregation set = the four stored attempts, T = 1) with the
off-the-shelf model, which is also AggLM's (2509.06870) untrained aggregation prompt. Contrast with EUL-AGENT (shared report BEFORE the attempts).
One problem: the four stored S0 attempts (results/tirsub3_S0_<set>_medium_s1..s4, never shown to anything before) are written out as
candidates (answer as the MAJ4 reader reads it, whether it was submitted, its last two code cells that are not only a submit() call, with their outputs, tail of the final message); one S0 session of tir_submit
(answer submitted from the session, medium, native tool) gets the problem plus the candidates and decides. Every generated token is charged;
the four attempts' tokens are charged to every arm that reads them.
Rows: results/x44/agg/eulagg_s<seed>.jsonl. usage: TIR_ENV=1 POC_BASE_URL=... python eul_agg.py <seed>
Temporary files: the session's sandbox is removed by Tool.close() inside tir_submit.solve."""
import json, os, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import tir_submit as TS
import ma_effort as M
import run_compute as RC
OUT = os.path.join(T.R, "agg"); os.makedirs(OUT, exist_ok=True)
AGG = ("\n\nBelow are four candidate solutions to this problem, produced independently by other sessions (their variables do not exist in yours). "
       "Some or all of them may be wrong, and agreement between them is not proof. Examine their approaches and code, find their errors, combine "
       "what is correct in them or correct their mistakes, and determine the correct answer. You may recompute anything.\n{c}")
CODECAP, MSGCAP, OUTCAP = 2500, 1500, 300


def ans(final):
    a = M.ans(final or "") or ""
    return RC.norm(a) if a else ""


def attempts(st):
    A = collections.defaultdict(dict)
    for s in (1, 2, 3, 4):
        for l in open(f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"):
            z = json.loads(l)
            A[z["id"]].setdefault(s, z)
    return A


def cands(att):
    out = []
    for i, s in enumerate((1, 2, 3, 4), 1):
        z = att[s]; a = ans(z.get("final")); msg = (z.get("final") or "")[-MSGCAP:]
        cs, os_ = z.get("codes") or [], z.get("outs") or []
        sub = [j for j, c in enumerate(cs) if len(c) > 200 or "submit(" not in c][-2:]
        body = "".join(f"\nCode cell {j + 1} of {len(cs)}:\n```python\n{cs[j][:CODECAP]}\n```\nIts output: {(os_[j] if j < len(os_) else '')[:OUTCAP]}" for j in sub)
        head = f"----- CANDIDATE {i} -----\nAnswer: {a or '(none)'}" + ("" if z.get("finish") == "submitted" else " (the session ended without submitting)")
        out.append(head + body + f"\nEnd of its final message:\n{msg}")
    return "\n".join(out) + "\n----- END OF CANDIDATES -----"


def maj(vals):
    c = collections.Counter(v for v in vals if v)
    if not c:
        return "", 0
    b = max(c.values())
    return next(v for v in vals if v and c[v] == b), b


def run_one(st, p, seed, prompt, gold, att):
    sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997; q = prompt(p)
    vals = [ans(att[s].get("final")) for s in (1, 2, 3, 4)]; m, top = maj(vals)
    f = TS.solve(q + AGG.format(c=cands(att)), "medium", sd + 4100, "S0", None)
    pred = ans(f["final"]) if f["finish"] == "submitted" else ""
    z = {k: f.get(k) for k in ("out_tokens", "prefill_tokens", "tool_tokens", "calls", "finish", "subs", "unsubmitted_messages")}
    z.update(codes=[c[:3000] for c in f.get("codes", [])], outs=[o[:300] for o in f.get("outs", [])], final=(f.get("final") or "")[-4000:])
    a = pred or m
    return {"set": st, "id": p["id"], "seed": seed, "cand": vals, "maj4": m, "top": top, "pred": pred, "answer": a, "how": "agg" if pred else "fallback-maj4",
            "correct": bool(a) and a == gold, "maj4_correct": bool(m) and m == gold, "copied": pred in vals if pred else None,
            "agg_tokens": f["out_tokens"], "out_tokens": f["out_tokens"] + sum(int(att[s].get("out_tokens") or 0) for s in (1, 2, 3, 4)), "agg": z}


def main(seed):
    jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st); A = attempts(st)
        jobs += [(st, p, prompt, A[p["id"]]) for p in P if len(A[p["id"]]) == 4]
    path = f"{OUT}/eulagg_s{seed}.jsonl"; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()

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
    print(f"EUL-AGG s{seed}: {100*sum(z['correct'] for z in Z)/len(Z):.1f}% of {len(Z)} (MAJ4 {100*sum(z.get('maj4_correct', 0) for z in Z)/len(Z):.1f}%) "
          f"@ agg {sum(z.get('agg_tokens', 0) for z in Z)/len(Z)/1000:.2f}k; how {dict(collections.Counter(z['how'][:14] for z in Z))}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
