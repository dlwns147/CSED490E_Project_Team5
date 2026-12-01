import sys, time, json
sys.path.insert(0, ".")
import tir_native as T
from ortools.sat.python import cp_model
P, _prompt, _grade = T.task("mcong"); PP = {p["id"]: p for p in P}
TL = 60.0
def grade(iid, ans):
    try:
        g = _grade(PP[iid], "\\boxed{" + ans + "}")
    except Exception as e:
        g = "EXC " + repr(e)[:200]
    return g
def emit(rec):
    print("RESULT " + json.dumps(rec), flush=True)
def mk_solver(tl=TL):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_search_workers = 8
    return s
def finish(iid, fam, solver, st, t, ans_fn, note):
    rec = dict(id=iid, family=fam, solve_seconds=round(t, 2), note=note)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        ans = ans_fn()
        g = grade(iid, ans)
        ok = (g is True) or (isinstance(g, (int, float)) and g == 1) or (isinstance(g, dict) and g.get("correct") in (True, 1))
        rec.update(status="solved_valid" if ok else "solved_invalid", checker=(str(g.get("detail"))[:300] if isinstance(g,dict) else str(g)[:300]), answer=ans)
    elif st == cp_model.INFEASIBLE:
        rec.update(status="infeasible", checker="not run")
    else:
        rec.update(status="timeout", checker="not run")
    emit(rec); return rec
