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
# FIX (after checker verdict on run 1): the statement says swaps are "not necessarily adjacent";
# run 1 wrongly assumed neighbour swaps. Fixed model: a step swaps two arbitrary people.
# All couples adjacent <=> line tiled by blocks {2t,2t+1}; with arbitrary transpositions the minimum
# number of swaps to reach such a state is N - (#components of the block multigraph whose edges are couples).
# "Not all adjacent after N-2 swaps" <=> exactly one component <=> blocks form one Hamiltonian cycle.
# Encoded as AddCircuit over blocks; couple on arc u->v sits in right seat of u and left seat of v.
FAM = "bmo-shortlist-2019-c1"
for iid, N in [("bmo-shortlist-2019-c1__g4", 84), ("bmo-shortlist-2019-c1__g5", 78), ("bmo-shortlist-2019-c1__g6", 46)]:
    m = cp_model.CpModel(); L = 2 * N
    c = [m.NewIntVar(1, N, f"c{i}") for i in range(L)]
    m.AddAllDifferent([c[2 * u + 1] for u in range(N)]); m.AddAllDifferent([c[2 * u] for u in range(N)])
    arcs = []
    for u in range(N):
        for v in range(N):
            if u != v:
                y = m.NewBoolVar(f"y{u}_{v}"); arcs.append((u, v, y))
                m.Add(c[2 * u + 1] == c[2 * v]).OnlyEnforceIf(y)
    m.AddCircuit(arcs)
    s = mk_solver(); t0 = time.time(); st = s.Solve(m); t = time.time() - t0
    finish(iid, FAM, s, st, t, lambda: "(" + ",".join(str(s.Value(v)) for v in c) + ")",
           "FIX after run1 (neighbour-swap misread): arbitrary swaps; min swaps = N - #cycles of block-couple graph; require single Hamiltonian cycle via AddCircuit.")
