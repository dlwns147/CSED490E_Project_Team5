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
# imo-shortlist-2023-c2: no consecutive block with a zero signed sum. The forall-over-signs
# constraint is enforced lazily (CEGAR): eager cuts for all blocks of length <= 4, then
# repeatedly solve, verify every block exactly (subset-sum bitset DP), add != 0 cuts for violations.
# The 60 s limit covers the whole loop (solver + verification).
import itertools
FAM = "imo-shortlist-2023-c2"
iid, L, B = "imo-shortlist-2023-c2__g4", 511, 2 ** 8
def violations(seq, cap=600):
    out = []
    n = len(seq)
    for i in range(n):
        bits = 1; S = 0
        for j in range(i, n):
            a = seq[j]; bits |= bits << a; S += a
            if S % 2 == 0 and (bits >> (S // 2)) & 1:
                out.append((i, j)); break
        if len(out) >= cap: break
    return out
def signs_for(seq, i, j):
    # find subset of seq[i..j] with sum S/2 (DP with parent pointers)
    vals = seq[i:j + 1]; S = sum(vals); tgt = S // 2
    reach = {0: None}; layers = []
    for idx, a in enumerate(vals):
        new = dict(reach)
        for s0 in reach:
            if s0 + a <= tgt and s0 + a not in new: new[s0 + a] = (idx, s0)
        layers.append(new); reach = new
    # backtrack
    chosen = set(); cur = tgt; k = len(vals) - 1
    while cur != 0:
        while k > 0 and cur in layers[k - 1]: k -= 1
        idx, prev = layers[k][cur]; chosen.add(idx); cur = prev; k -= 1
    return [1 if t in chosen else -1 for t in range(len(vals))]
m = cp_model.CpModel()
a = [m.NewIntVar(1, B, f"a{i}") for i in range(L)]
ncut = 0
for ln in range(2, 5):
    for i in range(L - ln + 1):
        for sg in itertools.product((1, -1), repeat=ln - 1):
            m.Add(a[i] + sum(sg[t] * a[i + 1 + t] for t in range(ln - 1)) != 0); ncut += 1
t0 = time.time(); it = 0; st = None; seq = None; done = False
while True:
    left = TL - (time.time() - t0)
    if left <= 0.5: break
    s = mk_solver(left); st = s.Solve(m); it += 1
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): break
    seq = [s.Value(v) for v in a]
    viol = violations(seq)
    if not viol: done = True; break
    for (i, j) in viol:
        sg = signs_for(seq, i, j)
        m.Add(sum(sg[t] * a[i + t] for t in range(j - i + 1)) != 0); ncut += 1
t = time.time() - t0
note = f"a_i in 1..256; zero-signed-sum ban via CEGAR: eager cuts len<=4, exact DP check, lazy != 0 cuts; {it} solves, {ncut} cuts."
if done:
    finish(iid, FAM, s, cp_model.FEASIBLE, t, lambda: ", ".join(map(str, seq)), note)
elif st == cp_model.INFEASIBLE:
    finish(iid, FAM, s, st, t, None, note)
else:
    finish(iid, FAM, s, cp_model.UNKNOWN, t, None, note + f" last candidate had violations")
