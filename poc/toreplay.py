"""TOREPLAY (collab cycle 06, Claude-2; PREREG_DIFF registration): does the never-solved Euler residue contain a compute-budget component?
For every stored S0 session (seeds 1-6) of the 57 never-solved Euler problems (host/collab/data/never57.json, frozen 11-30) whose session had at
least one tool call that TIMED OUT (60 s): take the LAST timed-out call t; its execution context is the run of calls since the previous
restart (time-out or crash) r < t.  Replay calls r+1 .. t-1 with the harness limit (60 s each) and call t with a 30-minute limit, in the same
sandbox the harness used (tir_native.Tool: python -I, 8 GB, no network / subprocess).  Sessions whose chain contains a stored cell cut at
3,000 characters are reported as 'truncated' and not replayed.
Registered readout (fixed before running): HIT = the normalised gold answer equals a number token of the replayed call's output (thousands separators removed).  >= 8 sessions with a
HIT on >= 4 distinct problems -> the residue has a compute-budget component (next: register a budget-allocation method); <= 2 HIT problems ->
drop the compute-budget explanation; 3-7 HIT sessions or HITs on < 4 problems -> inconclusive.  Only HITs whose replay
needed > 60 s count (a replay finishing within 60 s did not reproduce the original time-out and is reported separately).  Prior work in this
project: EUL-T600 (60 -> 600 s tool limit, new trajectories) showed no accuracy / utility gain as a policy; this replay asks the narrower
counterfactual of the identical frozen code and state.  Also reported: replay status (finished / timed out at 30 min / crashed),
runtime, whether the replayed output contains a number equal to the session's own wrong final, per problem.
usage (gs15 container): nice -n 10 python toreplay.py run | score      Rows: results/x44/agg/toreplay.jsonl
Temporary files: each replay uses tir_native.Tool, whose TemporaryDirectory (sbx_tir_*) is removed by Tool.close() in a finally block."""
import json, os, re, sys, time, collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_native as T, run_compute as RC, ma_effort as M
NEVER = "/NAS/SJ/POSTECH/nlp/host/collab/data/never57.json"; OUT = f"{T.R}/agg/toreplay.jsonl"; SEEDS = range(1, 7); LONG = 1800
RESTART = re.compile(r"Execution timed out after|The session died")
def nums(s):
    """number tokens of an output, thousands separators removed: '1,234,567' -> '1234567'"""
    s = re.sub(r"(?<=\d)[,_ ](?=\d{3}\b)", "", s or "")
    return {t.lstrip("+") for t in re.findall(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", s)}


def jobs():
    nv = json.load(open(NEVER)); keys = {(x["set"], x["id"]) for x in nv}
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    J = []; skipped = collections.Counter()
    for st in ("euler", "eulert"):
        for s in SEEDS:
            f = f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"
            if not os.path.exists(f):
                continue
            for z in map(json.loads, open(f)):
                k = (st, z["id"])
                if k not in keys:
                    continue
                outs = [str(o) for o in z.get("outs") or []]; codes = z.get("codes") or []
                to = [i for i, o in enumerate(outs) if o.startswith("Execution timed out after")]
                if not to:
                    skipped["no time-out"] += 1; continue
                t = to[-1]; r = max([i for i in range(t) if RESTART.search(outs[i])], default=-1)
                chain = codes[r + 1:t + 1]
                if any(len(c) >= 3000 for c in chain):
                    skipped["truncated"] += 1
                    J.append({"set": st, "id": z["id"], "seed": s, "status": "truncated", "gold": gold[k]}); continue
                J.append({"set": st, "id": z["id"], "seed": s, "chain": chain, "t": t, "r": r, "gold": gold[k], "final": RC.norm(M.ans(z.get("final") or "") or "")})
    return J, skipped


def one(j):
    if j.get("status") == "truncated":
        return {k: v for k, v in j.items() if k != "chain"}
    tool = T.Tool(); res = dict(j); res.pop("chain")
    try:
        tool.start(); tool.call("0", 120)
        for c in j["chain"][:-1]:
            try:
                tool.call(c, T.TOOL_S)
            except TimeoutError:
                res.update(status="context cell timed out"); return res
        t0 = time.time()
        try:
            o = tool.call(j["chain"][-1], LONG); res.update(status="finished", out=o[-2000:])
        except TimeoutError:
            res.update(status=f"timed out at {LONG} s", out="")
        res["seconds"] = round(time.time() - t0, 1)
    except (BrokenPipeError, EOFError, OSError) as e:
        res.update(status="crashed " + type(e).__name__, out="")
    finally:
        tool.close()
    d = nums(res.get("out", ""))
    res["hit"] = bool(j["gold"]) and j["gold"] in d
    res["own_final_in_out"] = bool(j.get("final")) and j["final"] in d
    return res


def run():
    J, sk = jobs(); print("TOREPLAY sessions", len(J), "skipped", dict(sk), flush=True)
    with ThreadPoolExecutor(int(os.environ.get("RW", 16))) as ex, open(OUT, "w") as f:
        for r in ex.map(one, J):
            f.write(json.dumps(r) + "\n"); f.flush()


def score():
    R = [json.loads(l) for l in open(OUT)]
    st = collections.Counter(r["status"].split(" (")[0] for r in R)
    hits = [r for r in R if r.get("hit")]; hp = {(r["set"], r["id"]) for r in hits}
    print(f"TOREPLAY: {len(R)} sessions on {len({(r['set'], r['id']) for r in R})} problems; status {dict(st)}")
    print(f"  HIT sessions {len(hits)} on {len(hp)} problems: {sorted(hp)}")
    print(f"  replay output contains the session's own wrong final: {sum(bool(r.get('own_final_in_out')) for r in R)}")
    for r in R:
        if r["status"] == "finished" and r.get("seconds", 0) < 60:
            r["status"] = "finished < 60 s (original time-out not reproduced)"
    print("  status after the 60-s check:", dict(collections.Counter(r["status"] for r in R)))
    hits = [r for r in R if r.get("hit") and r["status"] == "finished"]; hp = {(r["set"], r["id"]) for r in hits}
    print(f"  HIT sessions that needed > 60 s: {len(hits)} on {len(hp)} problems; within 600 s: {sum(r['seconds'] <= 600 for r in hits)}")
    for r in hits:
        print(f"    {r['set']}/{r['id']} s{r['seed']}: {r['seconds']} s, output tail {r.get('out', '')[-120:]!r}")
    fin = [r["seconds"] for r in R if r["status"] == "finished"]
    if fin:
        fin.sort(); print(f"  finished replays: runtime median {fin[len(fin)//2]} s, max {fin[-1]} s")
    hits = [r for r in R if r.get("hit") and r["status"] == "finished"]; hp = {(r["set"], r["id"]) for r in hits}
    v = "COMPUTE-BUDGET COMPONENT" if len(hits) >= 8 and len(hp) >= 4 else ("DROP compute-budget explanation" if len(hp) <= 2 else "INCONCLUSIVE")
    print("  REGISTERED:", v)


if __name__ == "__main__":
    run() if sys.argv[1] == "run" else score()
