FAM = "imo-shortlist-2022-c8"
for iid, n, K in [("imo-shortlist-2022-c8__g4", 18, 613), ("imo-shortlist-2022-c8__g5", 12, 265), ("imo-shortlist-2022-c8__g6", 20, 761)]:
    m = cp_model.CpModel(); N2 = n * n
    cell = lambda i, j: i * n + j
    r = [m.NewIntVar(1, N2, f"r{c}") for c in range(N2)]
    m.AddAllDifferent(r)
    nb = [[] for _ in range(N2)]
    for i in range(n):
        for j in range(n):
            for di, dj in ((0, 1), (1, 0)):
                if i + di < n and j + dj < n:
                    a, b = cell(i, j), cell(i + di, j + dj); nb[a].append(b); nb[b].append(a)
    lt = {}
    for a in range(N2):
        for b in nb[a]:
            if a < b:
                v = m.NewBoolVar(f"lt{a}_{b}"); lt[(a, b)] = v; lt[(b, a)] = v.Not()
                m.Add(r[a] < r[b]).OnlyEnforceIf(v); m.Add(r[a] > r[b]).OnlyEnforceIf(v.Not())
    p = [m.NewIntVar(1, K, f"p{c}") for c in range(N2)]  # #uphill paths ending at c; each >=1, total K
    for c in range(N2):
        val = m.NewBoolVar(f"val{c}")
        m.AddBoolAnd([lt[(c, d)] for d in nb[c]]).OnlyEnforceIf(val)
        m.AddBoolOr([lt[(c, d)].Not() for d in nb[c]]).OnlyEnforceIf(val.Not())
        qs = []
        for d in nb[c]:
            q = m.NewIntVar(0, K, f"q{d}_{c}")
            m.Add(q == p[d]).OnlyEnforceIf(lt[(d, c)]); m.Add(q == 0).OnlyEnforceIf(lt[(d, c)].Not())
            qs.append(q)
        m.Add(p[c] == val + sum(qs))
    m.Add(sum(p) == K)
    s = mk_solver(); t0 = time.time(); st = s.Solve(m); t = time.time() - t0
    def ans():
        rows = [" & ".join(str(s.Value(r[cell(i, j)])) for j in range(n)) for i in range(n)]
        return "\\begin{array}{" + "c" * n + "}" + " \\\\ ".join(rows) + "\\end{array}"
    finish(iid, FAM, s, st, t, ans, "Permutation ranks (AllDifferent), edge-order bools, valley bools; paths-ending-at-cell p[c]=valley+sum of smaller neighbours' p (conditional copies); sum p = target.")
