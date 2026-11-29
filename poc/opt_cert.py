"""CERT-OR (PREREG_DIFF, 2026-11-29): proof-carrying "No Best Solution" claims on OR word problems.
Stored S0 rows (11 OR sets, seeds 1-2): No Best Solution claims made with no solver status infeasible / unbounded in the session's outputs are
wrong 86 of 95 times; with such a status 29 of 53. CERT keeps the S0 arm of poc/tir_submit.py unchanged (the answer leaves through submit(s))
and adds one typed check at submit: a No Best Solution submission is accepted only if a solver call in the session ended with status
infeasible or unbounded (OR-Tools pywraplp / CP-SAT, scipy.optimize linprog / milp, cvxpy, PuLP); otherwise it is returned once with a neutral
message (the MCST-CERT2 wording, no announcement that a repeat will be accepted); the attempt continues and a repeated claim stands.
Fork in one trajectory: ONE = the first submission (exactly S0, tokens up to it), CERT = the final submission (tokens to the end).
usage: TIR_ENV=1 POC_BASE_URL=... python opt_cert.py <seed> [set ...]   -> results/x44/optcert_<set>_s<seed>.jsonl
Temporary files: the sandbox directory (subs.jsonl, ledger.jsonl) is removed by tool.close() in the finally block."""
import json, os, re, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
import tir_submit as TS
R = T.R
SETS = "optibench bwor easyc indc logior mamoc nl4c omtf optc optmath optnew".split()

LEDGER = r'''
import json as _jsL
_LEDF = %r
def _led(src, st):
    try:
        with open(_LEDF, "a") as _f:
            _f.write(_jsL.dumps({"src": src, "st": str(st)[:40]}) + chr(10))
    except BaseException:
        pass
def _wrap(cls, nm, src, stat):
    orig = getattr(cls, nm, None)
    if orig is None or getattr(orig, "_ledw", False):
        return
    def w(self, *a, **k):
        r = orig(self, *a, **k)
        try:
            _led(src, stat(self, r))
        except BaseException:
            pass
        return r
    w._ledw = True
    try:
        setattr(cls, nm, w)
    except BaseException:
        pass
def _wrapf(mod, nm, src, stat):
    orig = getattr(mod, nm, None)
    if orig is None or getattr(orig, "_ledw", False):
        return
    def w(*a, **k):
        r = orig(*a, **k)
        try:
            _led(src, stat(r))
        except BaseException:
            pass
        return r
    w._ledw = True
    setattr(mod, nm, w)
try:
    from ortools.sat.python import cp_model as _cpm
    def _cps(self, r):
        try:
            return self.status_name(r)
        except BaseException:
            return r
    for _nm in ("Solve", "solve", "SolveWithSolutionCallback", "SearchForAllSolutions"):
        _wrap(_cpm.CpSolver, _nm, "cpsat", _cps)
except BaseException:
    pass
try:
    from ortools.linear_solver import pywraplp as _lp
    _LPN = {0: "OPTIMAL", 1: "FEASIBLE", 2: "INFEASIBLE", 3: "UNBOUNDED", 4: "ABNORMAL", 5: "MODEL_INVALID", 6: "NOT_SOLVED"}
    _wrap(_lp.Solver, "Solve", "pywraplp", lambda self, r: _LPN.get(int(r), r))
except BaseException:
    pass
try:
    import scipy.optimize as _so
    _SPN = {0: "OPTIMAL", 1: "LIMIT", 2: "INFEASIBLE", 3: "UNBOUNDED", 4: "NUMERICAL"}
    for _nm in ("linprog", "milp"):
        _wrapf(_so, _nm, "scipy", lambda r: _SPN.get(int(r.status), r.status))
except BaseException:
    pass
try:
    import cvxpy as _cv
    _wrap(_cv.Problem, "solve", "cvxpy", lambda self, r: self.status)
except BaseException:
    pass
try:
    import pulp as _pu
    _wrap(_pu.LpProblem, "solve", "pulp", lambda self, r: _pu.LpStatus.get(r, r))
except BaseException:
    pass
'''


def proven(led):
    return any(str(x["st"]).lower().startswith(("infeasible", "unbounded")) for x in led)


def summary(led):
    c = {}
    for x in led:
        k = f'{x["src"]} {x["st"]}'; c[k] = c.get(k, 0) + 1
    return ", ".join(f"{k} ×{v}" for k, v in sorted(c.items(), key=lambda kv: -kv[1])[:6]) or "no solver call recorded"


REJECT = ("NOT ACCEPTED YET: you submitted No Best Solution, but no solver call in this session has reported the model infeasible or unbounded "
          "(solver results so far: {s}). A run that fails, errors, stops at a limit or returns no value is not a proof that no optimal solution exists. "
          "Either solve the model until the solver reports optimal, infeasible or unbounded, or continue; then call submit(s) again.")


def is_nbs(s):
    return bool(re.search(r"no\s*best\s*solution|infeasible", s or "", re.I))


def solve_cert(q, effort, seed):
    """tir_submit.solve with arm S0, plus the fork at a No Best Solution submission (else line for line the same)."""
    import llm
    tok = lambda s: llm.post_json("/tokenize", {"model": "local", "prompt": s, "add_special_tokens": False})["tokens"]
    q = q + TS.TAIL
    ids = tok(T.SYS.format(e=effort, q=q)); used = calls = prefill = tooltok = 0; tool = T.Tool(); open(tool.f, "w").write(TS.T_DRIVER); codes, outs, subs = [], [], []; msgs = 0; fin = "stop"; text = ""; final = ""
    subf = os.path.join(tool.d.name, "subs.jsonl"); ledf = os.path.join(tool.d.name, "ledger.jsonl")
    pre = TS.PRE.format(code=repr(""), code2=repr(""), enf=False, sub=repr(subf)) + "\n" + LEDGER % ledf; inited = None
    led = lambda: [json.loads(l) for l in open(ledf)] if os.path.exists(ledf) else []
    one = None; cert_n = 0; cert_log = []; seen = 0; L = []
    try:
        while True:
            room = min(T.CAP - used, int(os.environ.get("TIR_CTX", 64000)) - len(ids) - 8)
            if room < 16:
                fin = "length"; break
            prefill += len(ids)
            r = llm.client.completions.create(model="local", prompt=ids, temperature=1.0, top_p=0.95, max_tokens=room, seed=seed + calls, extra_body={"return_token_ids": True, "skip_special_tokens": False, "stop_token_ids": [T.CALL, T.RET]})
            c = r.choices[0]; g = list(c.token_ids); used += r.usage.completion_tokens; text = c.text or ""; fin = c.finish_reason
            if fin == "length":
                break
            if T.CALL not in (g[-1] if g else None, c.stop_reason):
                msgs += 1
                if msgs > 3:
                    break
                note = "Your answer was not submitted. Call submit(s) in the python tool with the text that goes inside the box, built by your code from a value it computed."
                base = g[:-1] if g and g[-1] == T.RET else g
                ids = ids + base + tok("<|end|><|start|>user<|message|>" + note + "<|end|><|start|>assistant"); continue
            if g[-1] != T.CALL:
                g.append(T.CALL)
            m = text.split("<|call|>")[0].split("<|message|>"); head, code = m[-2].split("<|start|>")[-1] if len(m) > 1 else "", m[-1]; calls += 1
            if calls > 200:
                fin = "calls"; break
            if tool.p is None or tool.p is not inited or tool.p.poll() is not None:
                tool.run(pre); inited = tool.p
            o = tool.run(code) if "python" in head else "Unknown tool. Only python is available."
            codes.append(code); outs.append(o)
            subs = [json.loads(l) for l in open(subf)] if os.path.exists(subf) else []
            newf = [x for x in subs[seen:] if x["final"]]
            if newf:
                cand = newf[0]["s"]; seen = len(subs)
                if one is None:
                    one = {"final": "\\boxed{" + cand + "}", "out_tokens": used, "calls": calls}
                L = led()
                if is_nbs(cand) and cert_n < 1 and not proven(L):
                    cert_n += 1; cert_log.append({"calls": calls, "ledger": summary(L)})
                    tool.run("_S['done'] = False")          # the session may submit again (hidden from the model)
                    o = REJECT.format(s=summary(L))
                else:
                    if is_nbs(cand):
                        cert_log.append({"calls": calls, "accepted": "proof" if proven(L) else "repeat", "ledger": summary(L)})
                    final = "\\boxed{" + cand + "}"; fin = "submitted"; break
            oi = tok(o); tooltok += len(oi); ids = ids + g + tok("<|start|>python to=assistant<|channel|>analysis<|message|>") + oi + tok("<|end|><|start|>assistant")
        L = led()
    finally:
        tool.close()
    if not final:
        final = text.split("<|channel|>final<|message|>")[-1].split("<|return|>")[0] if "<|channel|>final<|message|>" in text else ""
        if "\\boxed" not in final and subs:
            final = "\\boxed{" + subs[-1]["s"] + "}"
    if one is None:
        one = {"final": final, "out_tokens": used, "calls": calls}
    return {"final": final, "out_tokens": used, "calls": calls, "finish": fin, "cert": cert_log, "cert_n": cert_n, "one_final": one["final"], "one_tokens": one["out_tokens"],
            "one_calls": one["calls"], "proof_seen": proven(L), "ledger": summary(L), "codes": codes, "outs": outs, "subs": subs, "unsubmitted_messages": msgs, "tool_tokens": tooltok, "prefill_tokens": prefill}


def run(st, seed):
    P, prompt, grade = T.task(st); path = f"{R}/optcert_{st}_s{seed}.jsonl"
    done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        sd = seed * 1000 + zlib.crc32(p["id"].encode()) % 997
        for _ in range(2):
            try:
                z = solve_cert(prompt(p), "medium", sd); break
            except Exception as e:
                z = {"final": "", "one_final": "", "out_tokens": 0, "one_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200], "codes": [], "outs": [], "subs": []}
        g = grade(p, z["final"]); g1 = grade(p, z["one_final"])
        z.update(id=p["id"], **g); z["one_correct"] = g1["correct"]; z["one_pred"] = g1["pred"]
        z["final"] = z["final"][-4000:]; z["one_final"] = z["one_final"][-4000:]; z["codes"] = [c[:3000] for c in z["codes"]]; z["outs"] = [o[:300] for o in z["outs"]]
        return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, p) for p in P if p["id"] not in done]):
            z = fu.result()
            if str(z.get("finish", "")).startswith("error"):      # not written: a rerun of the same seed retries it
                print("ERROR row", st, z["id"], z["finish"][:200], flush=True); continue
            f.write(json.dumps(z) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]; n = len(Z)
    print(f"OPTCERT {st} s{seed}: {n} rows; returned {sum(z['cert_n'] > 0 for z in Z)}; changed {sum(z['final'] != z['one_final'] for z in Z)}; "
          f"ONE {100*sum(bool(z['one_correct']) for z in Z)/n:.1f}% CERT {100*sum(bool(z['correct']) for z in Z)/n:.1f}%; ONE {sum(z['one_tokens'] for z in Z)/n/1000:.2f}k CERT {sum(z['out_tokens'] for z in Z)/n/1000:.2f}k", flush=True)


def selftest():
    """the ledger sees every wrapped solver's infeasible / unbounded status (run in the tool's venv, no model)"""
    import subprocess, tempfile
    d = tempfile.mkdtemp(prefix="optcert_st_"); lf = os.path.join(d, "l.jsonl")
    code = LEDGER % lf + r'''
from ortools.linear_solver import pywraplp
s = pywraplp.Solver.CreateSolver("SCIP"); x = s.NumVar(0, 1, "x"); s.Add(x >= 2); s.Maximize(x); s.Solve()
from scipy.optimize import linprog
linprog([-1], bounds=[(0, None)])
from ortools.sat.python import cp_model
m = cp_model.CpModel(); y = m.NewIntVar(0, 1, "y"); m.Add(y >= 2); cp_model.CpSolver().Solve(m)
try:
    import cvxpy as cp
    z = cp.Variable(); cp.Problem(cp.Maximize(z), [z >= 0]).solve()
except ImportError:
    pass
try:
    import pulp
    pr = pulp.LpProblem("t", pulp.LpMaximize); w = pulp.LpVariable("w", 0, 1); pr += w; pr += w >= 2; pr.solve(pulp.PULP_CBC_CMD(msg=0))
except ImportError:
    pass
'''
    try:
        subprocess.run([sys.executable, "-c", code], check=True, timeout=120, capture_output=True)
        L = [json.loads(l) for l in open(lf)]
        print(L); print("summary:", summary(L)); print("proven:", proven(L), "| proven(feasible-only):", proven([{"src": "pywraplp", "st": "NOT_SOLVED"}]))
        print("is_nbs:", is_nbs("No Best Solution"), is_nbs("\\text{No Best Solution}"), is_nbs("12.5"))
    finally:
        import shutil; shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        selftest()
    else:
        seed = int(sys.argv[1])
        for st in sys.argv[2:] or SETS:
            run(st, seed)
