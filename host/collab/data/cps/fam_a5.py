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
