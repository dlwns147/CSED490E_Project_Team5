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
