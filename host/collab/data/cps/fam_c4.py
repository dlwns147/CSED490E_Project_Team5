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
