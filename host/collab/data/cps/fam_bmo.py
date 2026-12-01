# bmo-shortlist-2019-c1: ordering of 2N people (N couples). Step = disjoint swaps of neighbours,
# so each person moves <=1 position per step; a couple at distance d needs >= ceil((d-1)/2) steps.
# Sound sufficient encoding of "regardless of steps": some couple needs > N-2 steps.
FAM = "bmo-shortlist-2019-c1"
for iid, N in [("bmo-shortlist-2019-c1__g4", 84), ("bmo-shortlist-2019-c1__g5", 78), ("bmo-shortlist-2019-c1__g6", 46)]:
    m = cp_model.CpModel(); L = 2 * N
    p = [[m.NewIntVar(0, L - 1, f"p{k}_{h}") for h in range(2)] for k in range(N)]
    m.AddAllDifferent([x for pr in p for x in pr])
    far = []
    for k in range(N):
        m.Add(p[k][0] < p[k][1])
        b = m.NewBoolVar(f"far{k}")
        # steps needed ceil((d-1)/2) > N-2  <=>  d-1 >= 2(N-2)+1
        m.Add(p[k][1] - p[k][0] - 1 >= 2 * (N - 2) + 1).OnlyEnforceIf(b)
        far.append(b)
    m.AddBoolOr(far)
    s = mk_solver(); t0 = time.time(); st = s.Solve(m); t = time.time() - t0
    def ans():
        seq = [0] * L
        for k in range(N):
            for h in range(2): seq[s.Value(p[k][h])] = k + 1
        return "(" + ",".join(map(str, seq)) + ")"
    finish(iid, FAM, s, st, t, ans, "Positions per person, AllDifferent; adversary relaxed soundly: each person moves <=1/step (neighbour swaps), so require a couple with ceil((d-1)/2) > N-2.")
