# E-0219 held-out decision panel (PI, sealed 2026-12-05 17:3x KST; not to be shown to the stage-1 executor)
Setting: E a finite set of edges in L x R (finite bipartite graph); a matching is a subset of E with injective endpoint
projections; a cover (CL, CR) contains an endpoint of every edge; nu(E) = maximum matching size; tau(E) = minimum cover size;
N(S) = right neighbours of S in E; L_E = left endpoints of E.

H01 Hall: if |N(S)| >= |S| for every S subset of L_E, then E has a matching of size |L_E|.
H02 Deficiency: nu(E) >= |L_E| - (|S| - |N(S)|) fails for no S; i.e. nu(E) + max_S (|S| - |N(S)|) >= |L_E| (S over subsets of L_E).
H03 Augmenting step: if M is a matching in E and P subset of E is an M-augmenting path, then M symmetric-difference P is a matching in E with |M| + 1 edges.
H04 Berge (bipartite): a matching in E with no M-augmenting path in E has size nu(E).
H05 Cover union: if (CL1, CR1) covers E1 and (CL2, CR2) covers E2 then (CL1 u CL2, CR1 u CR2) covers E1 u E2.
H06 Edge monotonicity: if E' subset of E then nu(E') <= nu(E).
H07 One added edge: nu(E u {e}) <= nu(E) + 1.
H08 One removed left vertex: nu(E) <= nu(E restricted to left vertices other than v) + 1.
H09 Cover after adding an edge: tau(E u {e}) <= tau(E) + 1.
H10 Tight pair: if M is a matching, (CL, CR) a cover and |M| = |CL| + |CR|, then every vertex of CL and of CR is an endpoint of exactly one edge of M.
H11 Neighbourhood monotonicity: S subset of T implies N(S) subset of N(T).
H12 Regular graphs: if every vertex of E has degree d >= 1 (on both sides), then E has a matching of size |L_E|.
H13 Maximal matchings: if M is a matching in E and no edge of E can be added to M keeping it a matching, then 2|M| >= nu(E).
H14 Vertex-disjoint union: if E1 and E2 share no left and no right vertex, nu(E1 u E2) = nu(E1) + nu(E2).
H15 Two matchings: if M1, M2 are matchings, every vertex has at most two incident edges in M1 symmetric-difference M2.
H16 Cover complement: if (CL, CR) covers E, no edge of E has its left end outside CL and its right end outside CR.
