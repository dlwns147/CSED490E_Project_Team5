"""EUL-AGENT (PREREG_DIFF, 2026-11-30): a recent-research baseline on Project Euler: the "Euler Agent" of MathArena's Agentic Euler study (2025),
scaled down and made label-free. MathArena: initial attempt -> explorer (small cases, exploration report, six strategies) -> one solver per strategy
(+ a brute-force optimiser) -> retries -> final synthesis; its stop rule and its check use the official Project Euler answer page (an oracle we do not have).
Here (one problem):
  1. explorer: native-tool session (tir_native.solve, 60 s cells), told not to answer but to compute small cases, reproduce the stated examples and
     write a report with exactly three strategies (STRATEGY 1..3);
  2. three solvers: the S0 arm of tir_submit (answer submitted from the session), each given the report and told to follow strategy i;
  3. synthesis without labels: a value submitted by at least two solvers is the answer; otherwise a final S0 session gets the report and the three
     solvers' results (value or "did not finish", last code) and decides; if it submits nothing, the first submitted value stands.
Every generated token of every stage is charged. Rows: results/x44/agent/eulagent_s<seed>_shard<k>.jsonl (one per problem).
usage: TIR_ENV=1 POC_BASE_URL=... python eul_agent.py <seed> <shard 0|1> <nshards>
Temporary files: each stage's sandbox is removed by Tool.close() inside tir_native.solve / tir_submit.solve."""
import json, os, sys, zlib, re
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import tir_submit as TS
import ma_effort as M
import run_compute as RC
OUT = os.path.join(T.R, "agent"); os.makedirs(OUT, exist_ok=True)
EXPLORE = ("\n\nDo not try to produce the final answer yet. Use the python tool to explore the problem: compute small cases by brute force, reproduce the example values "
           "given in the statement, and look for structure that a fast method could use. Then, in your final message, write an exploration report with (1) the facts you "
           "verified, with the small values you computed, and (2) exactly three distinct solution strategies for the size the problem asks, each with its key idea and its "
           "expected running time, headed STRATEGY 1, STRATEGY 2 and STRATEGY 3.")
BRANCH = ("\n\nAn earlier exploration session wrote the report below (its values were computed in another session; its variables do not exist in yours).\n"
          "----- REPORT -----\n{r}\n----- END OF REPORT -----\nSolve the problem following STRATEGY {i} of the report.")
FINAL = ("\n\nAn earlier exploration session wrote the report below, and three sessions then followed its three strategies (their variables do not exist in yours).\n"
         "----- REPORT -----\n{r}\n----- END OF REPORT -----\n{res}\nDetermine the correct answer. You may recompute anything.")
RCAP = 6000


def ans(final):
    a = M.ans(final or "") or ""
    return RC.norm(a) if a else ""


def strip(z):
    z = dict(z); z["codes"] = [c[:3000] for c in z.get("codes", [])]; z["outs"] = [o[:300] for o in z.get("outs", [])]; z["final"] = (z.get("final") or "")[-4000:]
    return z


def run_one(st, p, seed, prompt, gold):
    sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997; q = prompt(p); row = {"set": st, "id": p["id"], "seed": seed}
    ex = T.solve(q + EXPLORE, "medium", sd + 300)
    rep = ex["final"].strip() or "(the exploration session wrote no report)"
    row["explorer"] = {"out_tokens": ex["out_tokens"], "calls": ex["calls"], "finish": ex["finish"], "report": rep[:RCAP], "outs": [o[:300] for o in ex["outs"]], "codes": [c[:1500] for c in ex["codes"]]}
    with ThreadPoolExecutor(3) as pool:
        bs = list(pool.map(lambda i: TS.solve(q + BRANCH.format(r=rep[:RCAP], i=i), "medium", sd + 600 + 300 * i, "S0", None), (1, 2, 3)))
    for b in bs:
        b["pred"] = ans(b["final"]) if b["finish"] == "submitted" else ""; b["correct"] = bool(b["pred"]) and b["pred"] == gold
    row["branches"] = [strip(b) for b in bs]
    vals = [b["pred"] for b in bs if b["pred"]]; top = max(set(vals), key=lambda v: (vals.count(v), -vals.index(v))) if vals else ""
    row["final_stage"] = None
    if vals and vals.count(top) >= 2:
        a, how = top, "agree"
    else:
        res = "\n".join(f"Session {i} (STRATEGY {i}): " + (f"submitted {b['pred']}" if b["pred"] else "did not submit a value") +
                        ("; its last code:\n```python\n" + b["codes"][-1][:1500] + "\n```" if b.get("codes") else "") for i, b in enumerate(bs, 1))
        f = TS.solve(q + FINAL.format(r=rep[:RCAP], res=res), "medium", sd + 1800, "S0", None)
        f["pred"] = ans(f["final"]) if f["finish"] == "submitted" else ""; f["correct"] = bool(f["pred"]) and f["pred"] == gold
        row["final_stage"] = strip(f)
        a, how = (f["pred"], "final") if f["pred"] else (vals[0] if vals else "", "first" if vals else "none")
    row.update(answer=a, how=how, correct=bool(a) and a == gold,
               out_tokens=ex["out_tokens"] + sum(b["out_tokens"] for b in bs) + (row["final_stage"]["out_tokens"] if row["final_stage"] else 0))
    return row


def main(seed, shard, nsh):
    jobs = []
    for st in ("euler", "eulert"):
        P, prompt, _ = T.task(st)
        jobs += [(st, p, prompt) for p in P]
    jobs = jobs[shard::nsh]
    path = f"{OUT}/eulagent_s{seed}_shard{shard}.jsonl"; done = {(json.loads(l)["set"], json.loads(l)["id"]) for l in open(path)} if os.path.exists(path) else set()

    def one(j):
        st, p, prompt = j; gold = RC.norm(p["answer"])
        for k in range(2):
            try:
                return run_one(st, p, seed, prompt, gold)
            except Exception as e:
                err = repr(e)[:300]
        return {"set": st, "id": p["id"], "seed": seed, "answer": "", "how": "error " + err, "correct": False, "out_tokens": 0}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 12))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, j) for j in jobs if (j[0], j[1]["id"]) not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"EUL-AGENT s{seed} shard {shard}: {100*sum(z['correct'] for z in Z)/len(Z):.1f}% of {len(Z)} @ {sum(z['out_tokens'] for z in Z)/len(Z)/1000:.2f}k; how {dict((h, sum(z['how']==h for z in Z)) for h in set(z['how'] for z in Z))}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
