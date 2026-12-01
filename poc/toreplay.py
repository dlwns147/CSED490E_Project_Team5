"""TOREPLAY (collab cycle 06, Claude-2; PREREG_DIFF registration + amendments): does the identical frozen code of a never-solved Euler session
finish with the right value when its timed-out call gets more time?  (Exploratory recovery, not causal budget attribution: execution randomness
is not seeded.)  Prior project test EUL-T600 (60 -> 600 s as a policy, new trajectories) showed no gain; this asks the narrower frozen-code question.
Population: the S0 sessions (seeds 1-6, asserted 57 x 6) of the frozen never-solved 57 (host/collab/data/never57.json) with >= 1 timed-out call.
Target = the LAST timed-out call t; context = calls since the previous restart r (anchored restart messages); a chain with a stored cell cut at
3,000 chars is 'truncated' (not replayed).  Each eligible session is replayed twice in a fresh S0 sandbox (tir_submit.T_DRIVER + its submit()
prelude, tir_native.Tool: python -I, 8 GB, audit-hook network / subprocess block, the same isolation the original runs had): a 60-s CONTROL (must
time out again) and a 30-min replay.  Frozen target extraction: the value passed to submit() in the replay, else the last number token printed.
HIT = control timed out AND long replay finished without a traceback after > 60 s (monotonic clock) AND extracted value == normalised gold.
Rule (precedence fixed before running): <= 2 HIT problems -> DROP the compute-budget explanation; else >= 8 HIT sessions on >= 4 problems ->
COMPUTE-BUDGET COMPONENT; else INCONCLUSIVE.  Reported: statuses, control outcomes, runtimes (<= 600 s read off the same run), outputs of HITs.
usage (gs15 container): RW=24 nice -n 10 python toreplay.py run | score      Rows: results/x44/agg/toreplay.jsonl
Temporary files: every replay's sbx_tir_* TemporaryDirectory is removed by Tool.close() in a finally block."""
import json, os, re, sys, time, collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_native as T, tir_submit as TS, run_compute as RC, ma_effort as M
NEVER = "/NAS/SJ/POSTECH/nlp/host/collab/data/never57.json"; OUT = f"{T.R}/agg/toreplay.jsonl"; SEEDS = range(1, 7); LONG = 1800
RESTART = re.compile(r"^(Execution timed out after|The session died)")


def nums(s):
    """number tokens of an output, thousands separators (comma / underscore) removed: '1,234,567' -> '1234567'"""
    s = re.sub(r"(?<=\d)[,_](?=\d{3}\b)", "", s or "")
    return [t.lstrip("+") for t in re.findall(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", s)]


def jobs():
    nv = json.load(open(NEVER)); keys = {(x["set"], x["id"]) for x in nv}
    assert len(nv) == 57 and len(keys) == 57, "frozen never-57 list changed"
    gold = {(st, p["id"]): RC.norm(p["answer"]) for st in ("euler", "eulert") for p in RC.problems(st)}
    J = []; skipped = collections.Counter(); seen = set()
    for st in ("euler", "eulert"):
        for s in SEEDS:
            f = f"{T.R}/tirsub3_S0_{st}_medium_s{s}.jsonl"
            assert os.path.exists(f), f
            for z in map(json.loads, open(f)):
                k = (st, z["id"])
                if k not in keys:
                    continue
                assert (st, z["id"], s) not in seen, ("duplicate session", st, z["id"], s); seen.add((st, z["id"], s))
                outs = [str(o) for o in z.get("outs") or []]; codes = z.get("codes") or []
                assert len(outs) == len(codes), ("misaligned codes/outs", st, z["id"], s)
                to = [i for i, o in enumerate(outs) if o.startswith("Execution timed out after")]
                if not to:
                    skipped["no time-out"] += 1; continue
                t = to[-1]; r = max([i for i in range(t) if RESTART.search(outs[i])], default=-1)
                chain = codes[r + 1:t + 1]
                if any(len(c) >= 3000 for c in chain):
                    skipped["truncated"] += 1
                    J.append({"set": st, "id": z["id"], "seed": s, "status": "truncated", "gold": gold[k]}); continue
                J.append({"set": st, "id": z["id"], "seed": s, "chain": chain, "t": t, "r": r, "gold": gold[k], "final": RC.norm(M.ans(z.get("final") or "") or "")})
    assert len(seen) == 57 * 6, ("expected 342 sessions of the frozen 57", len(seen))
    assert (len(J), skipped["no time-out"], skipped["truncated"]) == (175, 167, 16), ("eligibility counts changed since registration", len(J), dict(skipped))
    return J, skipped


def replay(chain, limit):
    """fresh S0 sandbox (T_DRIVER + submit() prelude, as in tir_submit.solve), context calls at 60 s, the target call at `limit` s.
    -> (status, output, seconds, submitted value or None)"""
    tool = T.Tool(); open(tool.f, "w").write(TS.T_DRIVER); subf = os.path.join(tool.d.name, "subs.jsonl")
    pre = TS.PRE.format(code=repr(""), code2=repr(""), enf=False, sub=repr(subf))
    try:
        try:
            tool.start(); tool.call("0", 120); tool.call(pre, 60)
        except (TimeoutError, BrokenPipeError, EOFError, OSError) as e:
            return "startup failed " + type(e).__name__, "", 0.0, None
        ctx_tb = 0
        for c in chain[:-1]:
            try:
                o = tool.call(c, T.TOOL_S); ctx_tb += "Traceback (most recent call last)" in o
            except TimeoutError:
                return "context call timed out", "", 0.0, None
            except (BrokenPipeError, EOFError, OSError):
                return "context call crashed", "", 0.0, None
        t0 = time.monotonic()
        try:
            o = tool.call(chain[-1], limit); st = "finished with exception" if "Traceback (most recent call last)" in o else "finished"
        except TimeoutError:
            o, st = "", "timed out"
        except (BrokenPipeError, EOFError, OSError):
            o, st = "", "crashed (memory / kill)"
        sec = time.monotonic() - t0
        try:
            subs = [json.loads(l) for l in open(subf)] if os.path.exists(subf) else []
        except (OSError, ValueError):
            subs = []
        sv = next((x["s"] for x in subs if x.get("final")), None)
        return (st + (f" ({ctx_tb} context calls raised)" if ctx_tb else "")), o, sec, sv
    finally:
        tool.close()      # removes the sbx_tir_* TemporaryDirectory


def one(j):
    try:
        return _one(j)
    except Exception as e:      # a harness error is recorded, never silently dropped
        return {**{k: v for k, v in j.items() if k != "chain"}, "status": "harness error " + type(e).__name__ + ": " + str(e)[:200], "hit": False}


def _one(j):
    if j.get("status") == "truncated":
        return {k: v for k, v in j.items() if k != "chain"}
    res = {k: v for k, v in j.items() if k != "chain"}
    s60, o60, t60, v60 = replay(j["chain"], T.TOOL_S)       # paired control: the original limit must reproduce the time-out
    res.update(control_status=s60, control_seconds=t60)
    st, o, sec, sv = replay(j["chain"], LONG)
    toks = nums(o)
    ans = RC.norm(str(sv)) if sv is not None else (toks[-1] if toks else "")   # frozen target extraction: submitted value, else last number printed
    hard = bool(j["gold"]) and any(j["gold"] in nums(c) for c in j["chain"])    # the gold is a literal in the replayed code: a guess, not a computation
    res.update(status=st, seconds=sec, out_head=o[:1500], out_tail=o[-1500:], submitted=sv, answer=ans, gold_literal_in_code=hard,
               hit=bool(j["gold"]) and st.startswith("finished") and "exception" not in st and not hard and ans == j["gold"], own_final=bool(j.get("final")) and ans == j["final"])
    return res


def run():
    J, sk = jobs(); print("TOREPLAY sessions", len(J), "skipped", dict(sk), flush=True)
    with ThreadPoolExecutor(int(os.environ.get("RW", 24))) as ex, open(OUT, "w") as f:
        for r in ex.map(one, J):
            f.write(json.dumps(r) + "\n"); f.flush()


def score():
    J, _ = jobs(); R = [json.loads(l) for l in open(OUT)]
    assert len(R) == len(J) and {(r["set"], r["id"], r["seed"]) for r in R} == {(j["set"], j["id"], j["seed"]) for j in J}, "incomplete or mismatched run"
    print(f"TOREPLAY: {len(R)} sessions on {len({(r['set'], r['id']) for r in R})} problems")
    print("  long-replay status:", dict(collections.Counter(r["status"] for r in R)))
    print("  60-s control status:", dict(collections.Counter(r.get("control_status") for r in R if r["status"] != "truncated")))
    ok = [r for r in R if r["status"].startswith("finished") and "exception" not in r["status"] and r.get("control_status", "").startswith("timed out") and r["seconds"] > 60]
    nr = [r for r in R if r["status"] != "truncated" and not r.get("control_status", "").startswith("timed out")]
    print(f"  gold appears as a literal in the replayed code (excluded from HIT): {sum(bool(r.get('gold_literal_in_code')) for r in R)}")
    print(f"  eligible (control timed out at 60 s, long replay finished after > 60 s): {len(ok)}; original time-out not reproduced: {len(nr)}")
    hits = [r for r in ok if r["hit"]]; hp = {(r["set"], r["id"]) for r in hits}
    print(f"  HIT sessions {len(hits)} on {len(hp)} problems; within 600 s: {sum(r['seconds'] <= 600 for r in hits)}; long replay reproduces the session's own wrong final: {sum(r['own_final'] for r in ok)}")
    for r in hits:
        print(f"    {r['set']}/{r['id']} s{r['seed']}: {r['seconds']:.1f} s, submitted {r['submitted']!r}, tail {r['out_tail'][-120:]!r}")
    fin = sorted(r["seconds"] for r in ok)
    if fin:
        print(f"  eligible runtimes: median {fin[len(fin)//2]} s, max {fin[-1]} s")
    # precedence fixed before running: DROP (<= 2 HIT problems) first, then COMPONENT (>= 8 sessions and >= 4 problems), else INCONCLUSIVE
    v = "DROP compute-budget explanation" if len(hp) <= 2 else ("COMPUTE-BUDGET COMPONENT" if len(hits) >= 8 and len(hp) >= 4 else "INCONCLUSIVE")
    print("  REGISTERED:", v, "(exploratory recovery: execution randomness is not seeded, so this is not causal budget attribution)")


if __name__ == "__main__":
    run() if sys.argv[1] == "run" else score()
