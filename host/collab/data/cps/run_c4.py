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
FAM = "imo-shortlist-2016-c4"
iid, n = "imo-shortlist-2016-c4__g4", 54
m = cp_model.CpModel(); L = "IMO"
x = [[[m.NewBoolVar(f"x{i}_{j}_{k}") for k in range(3)] for j in range(n)] for i in range(n)]
for i in range(n):
    for j in range(n): m.AddExactlyOne(x[i][j])
for k in range(3):
    for i in range(n):
        m.Add(sum(x[i][j][k] for j in range(n)) == n // 3)
        m.Add(sum(x[j][i][k] for j in range(n)) == n // 3)
    for d in range(-(n - 1), n):  # i-j = d
        cells = [(i, i - d) for i in range(n) if 0 <= i - d < n]
        if len(cells) % 3 == 0: m.Add(sum(x[i][j][k] for i, j in cells) == len(cells) // 3)
    for sm in range(0, 2 * n - 1):  # i+j = sm
        cells = [(i, sm - i) for i in range(n) if 0 <= sm - i < n]
        if len(cells) % 3 == 0: m.Add(sum(x[i][j][k] for i, j in cells) == len(cells) // 3)
s = mk_solver(); t0 = time.time(); st = s.Solve(m); t = time.time() - t0
def ans():
    rows = [" & ".join(L[[k for k in range(3) if s.Value(x[i][j][k])][0]] for j in range(n)) for i in range(n)]
    return "\\begin{array}{" + "c" * n + "}" + " \\\\ ".join(rows) + "\\end{array}"
finish(iid, FAM, s, st, t, ans, "One-hot cell letters; row/column counts n/3 each; every diagonal (both directions) of length divisible by 3 has balanced counts.")
