"""VSIMPL-OR (PREREG_DIFF, 2026-11-29): VeriSimpl (simplification-based verification, ICML 2026, 2607.20474) as the recent selection baseline
on OR word problems, against the S*/GenSelect-style code-running judge, on the two stored S0 attempts per problem (CERT-OR ONE arm, seeds 3 / 4).
Only pairs whose answers differ are verified (others keep the shared answer).
VeriSimpl, as implemented here: each candidate's session is replayed in a fresh sandbox (its cells up to its first submission) with the
pywraplp / CP-SAT solve calls captured; the solved linear model (variables, bounds, integrality, linear constraints, objective) is read out.
Solver-derived simplified queries, each answered by the LLM from the problem statement and concrete values only (no code shown):
  F  the optimal plan x*: "does it satisfy every requirement?"            (expected YES)
  O  x* without the objective: "compute the optimized quantity"          (expected = the program's objective, rel. tol 1e-3)
  Cj for up to 5 constraints: the solver finds the plan nearest to x* (L1) that violates constraint j only (by delta) and keeps every other
     constraint and bound: "does it satisfy every requirement?"            (expected NO; skipped if no such plan exists)
Score = share of consistent queries; the candidate with the higher score is chosen; a tie, or no readable model, keeps seed 3.
JUDGE: a fresh native-tool session sees the statement and both candidates (final value and the last code cell holding the model) and picks one.
usage: TIR_ENV=1 POC_BASE_URL=... python vsimpl_or.py run vs|judge  |  python vsimpl_or.py score
Temporary files: replay sandboxes and judge sessions are removed by Tool.close() / Session.close() in finally blocks."""
import json, math, os, re, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
R = T.R; SETS = "optibench bwor easyc indc logior mamoc nl4c omtf optc optmath optnew".split(); SA, SB = 3, 4
OUT_VS, OUT_J = f"{R}/vsimpl_or_s{SA}_{SB}.jsonl", f"{R}/vsjudge_or_s{SA}_{SB}.jsonl"
MAXV, KC = 80, 5

STASH = r'''
_VS = []
def submit(*a, **k):
    print("submitted")
def _vsw(cls, nm, kind):
    orig = getattr(cls, nm, None)
    if orig is None or getattr(orig, "_vsw", False):
        return
    def w(self, *a, **k):
        r = orig(self, *a, **k)
        try:
            _VS.append((kind, self, a[0] if a else k.get("model"), r))
        except BaseException:
            pass
        return r
    w._vsw = True; setattr(cls, nm, w)
try:
    from ortools.linear_solver import pywraplp as _lp
    _vsw(_lp.Solver, "Solve", "lp")
except BaseException:
    pass
try:
    from ortools.sat.python import cp_model as _cpm
    for _nm in ("Solve", "solve"):
        _vsw(_cpm.CpSolver, _nm, "cp")
except BaseException:
    pass
'''
EXTRACT = r'''
import json as _j
def _vs_dump(path, target):
    out = None; cands = list(reversed(_VS))
    def _val(t):
        try:
            k, s, m, r = t
            return s.Objective().Value() if k == "lp" else s.ObjectiveValue()
        except BaseException:
            return None
    if target is not None:
        hit = [t for t in cands if _val(t) is not None and abs(_val(t) - target) <= max(1e-2, 1e-3 * abs(target))]
        cands = hit[:1] + [t for t in cands if t not in hit[:1]]
    for kind, s, m, r in cands:
        try:
            if kind == "lp" and r in (0, 1):
                V = s.variables(); C = s.constraints(); ob = s.Objective()
                out = {"kind": "lp", "status": int(r), "vars": [{"n": v.name(), "lb": v.lb(), "ub": v.ub(), "int": bool(v.integer()), "x": v.solution_value()} for v in V],
                       "cons": [{"n": c.name(), "lb": c.lb(), "ub": c.ub(), "a": {str(i): c.GetCoefficient(v) for i, v in enumerate(V) if c.GetCoefficient(v) != 0}} for c in C],
                       "obj": {"a": {str(i): ob.GetCoefficient(v) for i, v in enumerate(V) if ob.GetCoefficient(v) != 0}, "off": ob.offset(), "max": bool(ob.maximization())}, "val": ob.Value()}
                break
            if kind == "cp" and m is not None and int(r) in (2, 4):
                P = m.Proto() if hasattr(m, "Proto") else m.proto; sol = list(s.ResponseProto().solution); lin = True; cons = []
                for c in P.constraints:
                    if not (c.has_linear() if hasattr(c, "has_linear") else c.HasField("linear")) or len(c.enforcement_literal):
                        lin = False; continue
                    d = list(c.linear.domain); lo, hi = d[0], d[-1]
                    cons.append({"n": c.name, "lb": lo if lo > -2**62 else -1e30, "ub": hi if hi < 2**62 else 1e30, "a": {str(i): float(cf) for i, cf in zip(c.linear.vars, c.linear.coeffs)}, "holes": len(d) > 2})
                sf = P.objective.scaling_factor or 1.0
                out = {"kind": "cp", "status": int(r), "linear_only": lin,
                       "vars": [{"n": v.name or f"v{i}", "lb": list(v.domain)[0], "ub": list(v.domain)[-1], "int": True, "x": sol[i] if i < len(sol) else None} for i, v in enumerate(P.variables)],
                       "cons": cons, "obj": {"a": {str(i): float(cf) * sf for i, cf in zip(P.objective.vars, P.objective.coeffs)}, "off": P.objective.offset * sf, "max": sf < 0}, "val": s.ObjectiveValue()}
                break
        except BaseException as e:
            out = {"error": type(e).__name__ + ": " + str(e)[:200]}
    open(path, "w").write(_j.dumps(out))
_vs_dump("vs_model.json", _VS_TARGET)
'''


def replay(z):
    """re-run the candidate's cells (up to its first submission) with solves captured; returns the read-out linear model or None"""
    tool = T.Tool()
    try:
        tool.run(STASH)
        for c in z["codes"][: z.get("one_calls") or len(z["codes"])]:
            tool.run(c)
        tg = z.get("one_pred"); tool.run(f"_VS_TARGET = {float(tg)!r}" if isinstance(tg, (int, float)) else "_VS_TARGET = None"); tool.run(EXTRACT)
        p = os.path.join(tool.d.name, "vs_model.json")
        return json.load(open(p)) if os.path.exists(p) else None
    finally:
        tool.close()


def _fmt(v):
    return str(int(round(v))) if abs(v - round(v)) < 1e-6 else f"{round(v, 6):.6f}".rstrip("0").rstrip(".")


def plan_text(M, x):
    return "\n".join(f"{v['n']} = {_fmt(xi)}" for v, xi in zip(M["vars"], x))


def violate(M, j):
    """plan nearest to x* (L1) that violates constraint j by delta and keeps every other constraint and bound; None if none exists"""
    from ortools.linear_solver import pywraplp
    s = pywraplp.Solver.CreateSolver("SCIP"); V = M["vars"]; xs = [v["x"] for v in V]
    X = [(s.IntVar if v["int"] else s.NumVar)(max(v["lb"], -1e9), min(v["ub"], 1e9), f"x{i}") for i, v in enumerate(V)]
    for k, c in enumerate(M["cons"]):
        e = sum(cf * X[int(i)] for i, cf in c["a"].items())
        if k != j:
            if c["lb"] > -1e29:
                s.Add(e >= c["lb"])
            if c["ub"] < 1e29:
                s.Add(e <= c["ub"])
    c = M["cons"][j]; e = sum(cf * X[int(i)] for i, cf in c["a"].items()); allint = all(V[int(i)]["int"] and float(cf).is_integer() for i, cf in c["a"].items())
    bound = c["ub"] if c["ub"] < 1e29 else c["lb"]
    dl = 1.0 if allint else max(1e-2, 1e-2 * abs(bound))
    if c["ub"] < 1e29:
        s.Add(e >= c["ub"] + dl)
    elif c["lb"] > -1e29:
        s.Add(e <= c["lb"] - dl)
    else:
        return None
    D = [s.NumVar(0, s.infinity(), f"d{i}") for i in range(len(V))]
    for i in range(len(V)):
        s.Add(D[i] >= X[i] - xs[i]); s.Add(D[i] >= xs[i] - X[i])
    s.Minimize(sum(D)); s.SetTimeLimit(20000)
    r = s.Solve()
    return [x.solution_value() for x in X] if r in (0, 1) else None


QF = ("{q}\n\nA candidate plan gives these values to the decision quantities (the names were chosen by a solver program):\n{plan}\n\n"
      "Question: does this plan satisfy every requirement stated in the problem? Reason from the problem statement only, checking each requirement "
      "with these concrete numbers. Answer \\boxed{{YES}} or \\boxed{{NO}}.")
QO = ("{q}\n\nA candidate plan gives these values to the decision quantities (the names were chosen by a solver program):\n{plan}\n\n"
      "Question: for this plan, what is the value of the quantity the problem asks to optimize? Compute it from the problem statement and these "
      "numbers only. Give the number alone in \\boxed{{}}.")


def ask(prompt, seed):
    from llm import chat
    z = chat(prompt, think=True, max_tokens=16000, temperature=1.0, effort="medium", seed=seed)
    t = z.get("text") or ""; m = re.findall(r"\\boxed\{([^{}]*)\}", t)
    return (m[-1].strip() if m else ""), int(z.get("out_tokens") or 0)


def verify(p, z):
    """VeriSimpl score of one candidate: consistent / total queries, and the log"""
    M = replay(z); log = {"model": None, "queries": [], "tokens": 0}
    if not M or "error" in M or not M.get("vars"):
        log["model"] = (M or {}).get("error", "no captured solve"); return None, log
    if M["kind"] == "cp" and not M.get("linear_only"):
        log["model"] = "cp with non-linear constraints"
    if len(M["vars"]) > MAXV or any(v["x"] is None for v in M["vars"]):
        log["model"] = f"too large ({len(M['vars'])} variables)" if len(M["vars"]) > MAXV else "no solution values"; return None, log
    log["model"] = log["model"] or f"{M['kind']} {len(M['vars'])} vars {len(M['cons'])} cons"
    ans = z["one_pred"]; log["val_matches_answer"] = isinstance(ans, float) and abs(M["val"] - ans) <= max(1e-2, 1e-3 * abs(ans))
    q = p["q"]; xs = [v["x"] for v in M["vars"]]; h = zlib.crc32(p["id"].encode()); ok = 0; n = 0
    a, t = ask(QF.format(q=q, plan=plan_text(M, xs)), 41000 + h % 997); log["tokens"] += t; good = a.upper().startswith("YES"); ok += good; n += 1
    log["queries"].append({"q": "F", "answer": a, "consistent": good})
    a, t = ask(QO.format(q=q, plan=plan_text(M, xs)), 42000 + h % 997); log["tokens"] += t
    try:
        v = float(re.sub(r"[^0-9eE.+-]", "", a.replace(",", ""))); good = abs(v - M["val"]) <= max(1e-2, 1e-3 * abs(M["val"]))
    except ValueError:
        good = False
    ok += good; n += 1; log["queries"].append({"q": "O", "answer": a, "program": M["val"], "consistent": good})
    if M["kind"] == "lp" or M.get("linear_only"):
        order = sorted(range(len(M["cons"])), key=lambda j: zlib.crc32(f"{p['id']}#{j}".encode()))
        k = 0
        for j in order:
            if k >= KC:
                break
            try:
                y = violate(M, j)
            except Exception:
                y = None
            if y is None:
                continue
            k += 1
            a, t = ask(QF.format(q=q, plan=plan_text(M, y)), 43000 + 31 * j + h % 997); log["tokens"] += t; good = a.upper().startswith("NO"); ok += good; n += 1
            log["queries"].append({"q": f"C{j}", "name": M["cons"][j]["n"], "answer": a, "consistent": good})
    return ok / n, log


QJ = ("{q}\n\nTwo candidate solutions have been submitted for this problem; at most one optimal objective value is correct.\n\n"
      "Candidate A: optimal value {va}\nIts model (the last program cell):\n```python\n{ca}\n```\n\nCandidate B: optimal value {vb}\nIts model (the last program cell):\n```python\n{cb}\n```\n\n"
      "Determine which candidate models the problem correctly; you may use the python tool. Reply with the single letter of the correct candidate in \\boxed{{}}.")


def model_cell(z):
    cs = z["codes"][: z.get("one_calls") or len(z["codes"])]
    m = [c for c in cs if re.search(r"Solve\(|\.solve\(|linprog|milp\(", c)]
    return (m[-1] if m else (cs[-1] if cs else ""))[-3000:]


def pairs():
    out = []
    for st in SETS:
        os.environ["NLOPT_SET"] = st
        P, prompt, grade = T.task(st); PP = {p["id"]: p for p in P}
        L = lambda s: {z["id"]: z for z in map(json.loads, open(f"{R}/optcert_{st}_s{s}.jsonl"))}
        A, B = L(SA), L(SB)
        for k in sorted(set(A) & set(B) & set(PP)):
            out.append((st, PP[k], A[k], B[k]))
    return out


def same(a, b):
    x, y = a["one_pred"], b["one_pred"]
    return x == y or (isinstance(x, float) and isinstance(y, float) and abs(x - y) <= max(1e-2, 1e-3 * abs(y)))


def run(which):
    import llm
    X = [x for x in pairs() if not same(x[2], x[3])]; outf = OUT_VS if which == "vs" else OUT_J
    done = {json.loads(l)["id"] for l in open(outf)} if os.path.exists(outf) else set()
    tok = lambda s: llm.post_json("/tokenize", {"model": "local", "prompt": s, "add_special_tokens": False})["tokens"]

    def one(x):
        st, p, a, b = x
        if which == "vs":
            sa, la = verify(p, a); sb, lb = verify(p, b)
            return {"id": p["id"], "set": st, "score_a": sa, "score_b": sb, "log_a": la, "log_b": lb, "out_tokens": la["tokens"] + lb["tokens"]}
        from tir_dispute import Session
        h = zlib.crc32(p["id"].encode()); swap = h % 2 == 1; first, second = (b, a) if swap else (a, b)
        s = Session(QJ.format(q=p["q"], va=first["one_pred"], ca=model_cell(first), vb=second["one_pred"], cb=model_cell(second)), "medium", 47000 + h % 997, tok)
        try:
            f = s.gen(T.CAP)
        finally:
            s.close()
        m = re.findall(r"\\boxed\{\s*(?:\\text\{)?\s*\(?([AB])\)?", f or ""); letter = m[-1] if m else ""
        chosen = {"A": first, "B": second}.get(letter)
        return {"id": p["id"], "set": st, "swap": swap, "letter": letter, "chosen_seed": (SB if chosen is b else SA) if chosen else None, "out_tokens": s.used, "calls": s.calls, "finish": s.fin}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(outf, "a") as fo:
        for fu in as_completed([ex.submit(one, x) for x in X if x[1]["id"] not in done]):
            try:
                fo.write(json.dumps(fu.result()) + "\n"); fo.flush()
            except Exception as e:
                print("ERROR row", repr(e)[:200], flush=True)
    print(f"VSIMPL-OR {which}: rows {sum(1 for _ in open(outf))} of {len(X)} disagreeing pairs", flush=True)


def score():
    import tir_score as S
    U = S.U; X = pairs(); V = {z["id"]: z for z in map(json.loads, open(OUT_VS))} if os.path.exists(OUT_VS) else {}
    J = {z["id"]: z for z in map(json.loads, open(OUT_J))} if os.path.exists(OUT_J) else {}
    c = lambda z: float(bool(z["one_correct"])); arms = {k: {} for k in ("ONE", "PAIR_RANDOM", "VSIMPL", "JUDGE", "ORACLE2")}; key = []; within = {"VSIMPL": [], "JUDGE": []}
    for st, p, a, b in X:
        k = p["id"]; ta, tb = a["one_tokens"], b["one_tokens"]; key.append(st)
        arms["ONE"][k] = ((c(a) + c(b)) / 2, (ta + tb) / 2)
        arms["PAIR_RANDOM"][k] = ((c(a) + c(b)) / 2, ta + tb)
        arms["ORACLE2"][k] = (max(c(a), c(b)), ta + tb)
        if same(a, b):
            for n in ("VSIMPL", "JUDGE"):
                arms[n][k] = (c(a), ta + tb)
            continue
        v = V.get(k); j = J.get(k)
        if v is not None:
            sa, sb = v["score_a"], v["score_b"]; pick = b if (sb is not None and (sa is None or sb > sa)) else a
            arms["VSIMPL"][k] = (c(pick), ta + tb + v["out_tokens"])
            if c(a) != c(b):
                within["VSIMPL"].append(c(pick))
        if j is not None:
            pick = b if j.get("chosen_seed") == SB else a
            arms["JUDGE"][k] = (c(pick), ta + tb + j["out_tokens"])
            if c(a) != c(b):
                within["JUDGE"].append(c(pick))
    ks = [p["id"] for _, p, _, _ in X if all(p["id"] in arms[n] for n in arms)]; kk = {p["id"]: st for st, p, _, _ in X}; key = [kk[k] for k in ks]
    print(f"VSIMPL-OR: {len(ks)} problems ({len(X)} in all), seeds {SA}/{SB}")
    for n, d in arms.items():
        print(f"  {n:11s} {100*sum(d[k][0] for k in ks)/len(ks):6.2f}% @ {sum(d[k][1] for k in ks)/len(ks)/1000:.2f}k utility {sum(U(*d[k]) for k in ks)/len(ks):6.2f}")
    for x, y in (("VSIMPL", "ONE"), ("JUDGE", "ONE"), ("VSIMPL", "JUDGE"), ("VSIMPL", "PAIR_RANDOM"), ("JUDGE", "PAIR_RANDOM")):
        print(f"  {x} − {y}: accuracy {S.ci([100*(arms[x][k][0]-arms[y][k][0]) for k in ks], key)}  utility {S.ci([U(*arms[x][k]) - U(*arms[y][k]) for k in ks], key)}")
    for n, w in within.items():
        print(f"  {n} within one-right pairs: {sum(w):.0f} / {len(w)} = {sum(w)/max(1,len(w)):.2f}  CI {S.ci(w) if w else ''}")
    # beyond accuracy: coverage, model kinds, query consistency on right vs wrong candidates, answer/value match
    cov = {"scored": 0, "unscored": 0}; why = {}; qs = {}
    for v in V.values():
        for side, sc in (("a", v["score_a"]), ("b", v["score_b"])):
            L = v["log_" + side]; cov["scored" if sc is not None else "unscored"] += 1
            if sc is None:
                why[str(L["model"])[:40]] = why.get(str(L["model"])[:40], 0) + 1
    for st, p, a, b in X:
        v = V.get(p["id"])
        if not v:
            continue
        for side, z in (("a", a), ("b", b)):
            for qq in v["log_" + side]["queries"]:
                kq = (qq["q"][0], "right cand" if c(z) else "wrong cand"); t = qs.setdefault(kq, [0, 0]); t[0] += qq["consistent"]; t[1] += 1
    print("  coverage", cov, "unscored because", sorted(why.items(), key=lambda kv: -kv[1])[:6])
    for kq, (o, n) in sorted(qs.items()):
        print(f"  query {kq[0]} on {kq[1]}: consistent {o}/{n} = {o/max(1,n):.2f}")
    if J:
        print(f"  judge: picked A {sum(j.get('letter') == 'A' for j in J.values())} / {len(J)}, no letter {sum(not j.get('letter') for j in J.values())}, tokens {sum(j['out_tokens'] for j in J.values())/max(1,len(J))/1000:.2f}k")


if __name__ == "__main__":
    run(sys.argv[2]) if sys.argv[1] == "run" else score()
