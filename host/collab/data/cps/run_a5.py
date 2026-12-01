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
        rec.update(status="solved_valid" if ok else "solved_invalid", checker=str(g)[:200], answer_head=ans[:300])
    elif st == cp_model.INFEASIBLE:
        rec.update(status="infeasible", checker="not run")
    else:
        rec.update(status="timeout", checker="not run")
    emit(rec); return rec
FAM = "imo-shortlist-2023-a5"
for iid, n, M in [("imo-shortlist-2023-a5__g4", 675, 170), ("imo-shortlist-2023-a5__g5", 623, 157), ("imo-shortlist-2023-a5__g6", 367, 93)]:
    m = cp_model.CpModel()
    a = [m.NewIntVar(1, n, f"a{i}") for i in range(n)]
    d = [m.NewIntVar(1, n - 1, f"d{i}") for i in range(n - 1)]
    m.AddAllDifferent(a); m.AddAllDifferent(d)
    for i in range(n - 1):
        diff = m.NewIntVar(-(n - 1), n - 1, f"df{i}"); m.Add(diff == a[i] - a[i + 1]); m.AddAbsEquality(d[i], diff)
    m.Add(a[0] <= M); m.Add(a[n - 1] <= M)
    s = mk_solver(); t0 = time.time(); st = s.Solve(m); t = time.time() - t0
    finish(iid, FAM, s, st, t, lambda: ", ".join(str(s.Value(v)) for v in a),
           "a_i in 1..n AllDifferent; d_i=|a_i-a_{i+1}| via AbsEquality, AllDifferent over 1..n-1; endpoints <= bound.")
