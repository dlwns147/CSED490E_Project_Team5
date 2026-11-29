"""MCST-CERT (PREREG_DIFF, 2026-11-29): proof-carrying nonexistence claims on MathConstraint.
The residual OWN-EF errors are mostly UNSATISFIABLE claims on satisfiable instances made after a search that ended without a result
(time-limited CP-SAT UNKNOWN, a search function returning None). CERT keeps OWN-EF unchanged and adds one typed check at submit:
UNSATISFIABLE is accepted only if a solver call in the session ended with a proof of infeasibility (CP-SAT / pywraplp INFEASIBLE,
pysat solve()/solve_limited() False without assumptions, z3 unsat without assumptions, pycosat "UNSAT"); otherwise it is returned once
(CERT_TRIES) with a neutral message and the attempt continues; a repeated UNSATISFIABLE then stands.
Fork design: one trajectory gives both arms. ONE = the first accepted submission (exactly OWN-EF, tokens up to it); CERT = the final
submission after the check (tokens to the end). If the continuation ends without a new submission, CERT keeps the rejected UNSATISFIABLE.
The ledger is written by wrappers installed in the session prelude (no change to what the model sees unless an UNSAT claim is returned).
usage: TIR_ENV=1 POC_BASE_URL=... [MCST_SUB=oss20] python mcst_cert.py <seed>  -> results/x44/[oss20/]mcst_CERT_s<seed>.jsonl
Temporary files: the sandbox directory (with subs.jsonl and the ledger) is removed by tool.close() in the finally block."""
import json, os, re, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mcst_run as M
T, TS = M.T, M.TS
if os.environ.get("MCST_SUB"):
    M.R = os.path.join(M.R, os.environ["MCST_SUB"]); os.makedirs(M.R, exist_ok=True)
CERT_TRIES = int(os.environ.get("CERT_TRIES", 1))

LEDGER = r'''
import json as _jsL
_LEDF = %r
def _led(src, st, asm=False):
    try:
        with open(_LEDF, "a") as _f:
            _f.write(_jsL.dumps({"src": src, "st": str(st)[:40], "asm": bool(asm)}) + chr(10))
    except BaseException:
        pass
def _wrap(cls, nm, src, stat, asmf=lambda a, k: False):
    orig = getattr(cls, nm, None)
    if orig is None or getattr(orig, "_ledw", False):
        return
    def w(self, *a, **k):
        r = orig(self, *a, **k)
        try:
            _led(src, stat(self, r), asmf(a, k))
        except BaseException:
            pass
        return r
    w._ledw = True
    try:
        setattr(cls, nm, w)
    except BaseException:
        pass
try:
    from ortools.sat.python import cp_model as _cpm
    def _cps(self, r):
        try:
            return self.status_name(r)
        except BaseException:
            return r
    for _nm in ("Solve", "solve", "SolveWithSolutionCallback", "SearchForAllSolutions"):
        _wrap(_cpm.CpSolver, _nm, "cpsat", lambda self, r: _cps(self, r))
except BaseException:
    pass
try:
    from ortools.linear_solver import pywraplp as _lp
    _wrap(_lp.Solver, "Solve", "lp", lambda self, r: "INFEASIBLE" if r == _lp.Solver.INFEASIBLE else r)
except BaseException:
    pass
try:
    import pysat.solvers as _ps
    for _c in list(vars(_ps).values()):
        if isinstance(_c, type) and hasattr(_c, "solve"):
            _wrap(_c, "solve", "pysat", lambda self, r: r, lambda a, k: bool(a and a[0]) or bool(k.get("assumptions")))
            _wrap(_c, "solve_limited", "pysat", lambda self, r: r, lambda a, k: bool(a and a[0]) or bool(k.get("assumptions")))
except BaseException:
    pass
try:
    import z3 as _z3
    _wrap(_z3.Solver, "check", "z3", lambda self, r: r, lambda a, k: bool(a))
    _wrap(_z3.Optimize, "check", "z3", lambda self, r: r, lambda a, k: bool(a))
except BaseException:
    pass
try:
    import pycosat as _pc
    if not getattr(_pc.solve, "_ledw", False):
        _pcs = _pc.solve
        def _pcw(*a, **k):
            r = _pcs(*a, **k)
            _led("pycosat", r if isinstance(r, str) else "SAT")
            return r
        _pcw._ledw = True; _pc.solve = _pcw
except BaseException:
    pass
'''


def proven(led):
    for x in led:
        st = x["st"]
        if x["src"] in ("cpsat", "lp") and st == "INFEASIBLE":
            return True
        if x["src"] == "pysat" and st == "False" and not x["asm"]:
            return True
        if x["src"] == "z3" and st == "unsat" and not x["asm"]:
            return True
        if x["src"] == "pycosat" and st == "UNSAT":
            return True
    return False


def summary(led):
    c = {}
    for x in led:
        k = f'{x["src"]} {x["st"]}' + (" (assumptions)" if x["asm"] else "")
        c[k] = c.get(k, 0) + 1
    return ", ".join(f"{k} ×{v}" for k, v in sorted(c.items(), key=lambda kv: -kv[1])[:6]) or "no solver call recorded"


REJECT = ("NOT ACCEPTED YET: you submitted UNSATISFIABLE, but no solver call in this session has proved that no solution exists "
          "(solver results so far: {s}). A search that ends without finding a solution, for example at a time limit, is not a proof. "
          "Either run a complete search that ends with a proof of infeasibility, or continue looking for a solution; then call submit(s) again. "
          "If you submit UNSATISFIABLE again it will be accepted.")


def is_unsat(s):
    return bool(re.fullmatch(r"(?i)\W*unsatisfiable\W*", s.strip()))


def solve_cert(q, effort, seed):
    """M.solve_own with the fork at an accepted UNSATISFIABLE (else line for line the same)."""
    import llm
    tok = lambda s: llm.post_json("/tokenize", {"model": "local", "prompt": s, "add_special_tokens": False})["tokens"]
    q = q + M.FMT + TS.TAIL + TS.OWN
    ids = tok(T.SYS.format(e=effort, q=q)); used = calls = 0; seen_subs = 0; fmt_log = []; tool = T.Tool(); open(tool.f, "w").write(TS.T_DRIVER); subs = []; msgs = 0; fin = "stop"; text = ""; final = ""; codes = []; outs = []
    subf = os.path.join(tool.d.name, "subs.jsonl"); ledf = os.path.join(tool.d.name, "ledger.jsonl")
    pre = TS.PRE.format(code=repr(""), code2=repr(""), enf=False, sub=repr(subf)) + "\n" + LEDGER % ledf; inited = None
    add = lambda xs: ids.extend(xs)
    one = None; cert_n = 0; cert_log = []
    led = lambda: [json.loads(l) for l in open(ledf)] if os.path.exists(ledf) else []
    try:
        while True:
            room = min(T.CAP - used, int(os.environ.get("TIR_CTX", 64000)) - len(ids) - 8)
            if room < 16:
                fin = "length"; break
            r = llm.client.completions.create(model="local", prompt=ids, temperature=1.0, top_p=0.95, max_tokens=room, seed=seed + calls, extra_body={"return_token_ids": True, "skip_special_tokens": False, "stop_token_ids": [T.CALL, T.RET]})
            c = r.choices[0]; g = list(c.token_ids); used += r.usage.completion_tokens; text = c.text or ""; fin = c.finish_reason
            if fin == "length":
                break
            if T.CALL not in (g[-1] if g else None, c.stop_reason):
                msgs += 1
                if msgs > 3:
                    add(g); break
                base = g[:-1] if g and g[-1] == T.RET else g
                add(base); add(tok("<|end|><|start|>user<|message|>Your answer was not submitted. Call submit(s) in the python tool with the text that goes inside the box, built by your code from a value it computed.<|end|><|start|>assistant")); continue
            if g[-1] != T.CALL:
                g.append(T.CALL)
            m = text.split("<|call|>")[0].split("<|message|>"); head, code = m[-2].split("<|start|>")[-1] if len(m) > 1 else "", m[-1]; calls += 1
            if calls > 200:
                fin = "calls"; break
            if tool.p is None or tool.p is not inited or tool.p.poll() is not None:
                tool.run(pre); inited = tool.p
            o = tool.run(code) if "python" in head else "Unknown tool. Only python is available."
            codes.append(code[:3000]); outs.append(o[:300]); add(g)
            subs = [json.loads(l) for l in open(subf)] if os.path.exists(subf) else []
            newf = [x for x in subs[seen_subs:] if x["final"]]
            if newf:
                cand = newf[0]["s"]; seen_subs = len(subs); err = M.fmt_error(cand)
                fmt_log.append({"s": cand[:300], "error": err})
                if err is None or len(fmt_log) > FMT_TRIES_():
                    if one is None:
                        one = {"final": cand, "out_tokens": used, "calls": calls}
                    L = led()
                    if is_unsat(cand) and cert_n < CERT_TRIES and not proven(L):
                        cert_n += 1; cert_log.append({"calls": calls, "ledger": summary(L)})
                        tool.run("_S['done'] = False")
                        o = REJECT.format(s=summary(L))
                    else:
                        if is_unsat(cand):
                            cert_log.append({"calls": calls, "accepted": "proof" if proven(L) else "repeat", "ledger": summary(L)})
                        final = cand; fin = "submitted"; break
                else:
                    tool.run("_S['done'] = False")          # let the session submit again (hidden from the model)
                    o = ("FORMAT ERROR: the answer parser could not read this submission (" + err[:300] + "). This says nothing about whether the object is correct. "
                         "Rebuild s in exactly the required format and call submit(s) again.")
            add(tok("<|start|>python to=assistant<|channel|>analysis<|message|>") + tok(o) + tok("<|end|><|start|>assistant"))
        L = led()
    finally:
        tool.close()
    if not final:
        t = text.split("<|channel|>final<|message|>")[-1].split("<|return|>")[0] if "<|channel|>final<|message|>" in text else ""
        b = re.findall(r"\\boxed\{(.*)\}", t, re.S)
        final = b[-1] if b else (subs[-1]["s"] if subs else "")
    if one is None:                                  # no accepted submission at all: both arms read the same fallback
        one = {"final": final, "out_tokens": used, "calls": calls}
    return {"final": final, "out_tokens": used, "calls": calls, "finish": fin, "fmt": fmt_log, "cert": cert_log, "cert_n": cert_n,
            "one_final": one["final"], "one_tokens": one["out_tokens"], "one_calls": one["calls"], "proof_seen": proven(L), "ledger": summary(L),
            "codes": codes, "outs": outs}


def FMT_TRIES_():
    return M.FMT_TRIES


def run(seed):
    path = f"{M.R}/mcst_CERT_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        try:
            z = solve_cert(p["prompt"], "medium", seed * 1000 + zlib.crc32(p["name"].encode()) % 997)
        except Exception as e:
            z = {"final": "", "one_final": "", "out_tokens": 0, "one_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200]}
        z["id"] = p["name"]; z["final"] = (z.get("final") or "")[-6000:]; z["one_final"] = (z.get("one_final") or "")[-6000:]
        z["codes"] = [c[:3000] for c in z.get("codes", [])]; z["outs"] = [o[:300] for o in z.get("outs", [])]
        return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, p) for p in M.problems()[:int(os.environ.get("MCST_N", 0)) or None] if p["name"] not in done]):
            z = fu.result()
            if str(z.get("finish", "")).startswith("error"):      # not written: a rerun of the same seed retries it
                print("ERROR row", z["id"], z["finish"][:200], flush=True); continue
            f.write(json.dumps(z) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"MCST CERT s{seed}: {len(Z)} rows; returned {sum(z.get('cert_n', 0) > 0 for z in Z)}; changed {sum(z['final'] != z['one_final'] for z in Z)}; "
          f"ONE {sum(z['one_tokens'] for z in Z)/len(Z)/1000:.2f}k CERT {sum(z['out_tokens'] for z in Z)/len(Z)/1000:.2f}k", flush=True)


if __name__ == "__main__":
    run(int(sys.argv[1]))
