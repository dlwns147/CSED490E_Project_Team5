# E-0220 held-out decision panel (PI, sealed 2026-12-05 18:3x KST; never shown to a stage-1 executor)
Setting as in E-0219: E finite edges in L x R; matching = injective endpoint projections; cover (CL, CR); nu, tau;
L_E, R_E endpoint sets; N(S) right neighbours of S in E; deg = number of incident edges of E.

P01 Every matching M in E has |M| <= |L_E| and |M| <= |R_E|.
P02 If M is a maximum matching of E and M subset of E' subset of E, then M is a maximum matching of E'.
P03 If E' subset of E then tau(E') <= tau(E).
P04 tau(E) <= min(|L_E|, |R_E|).
P05 If E1 subset of E2 then L_{E1} subset of L_{E2} and R_{E1} subset of R_{E2}.
P06 Frobenius: if |L_E| = |R_E| and |N(S)| >= |S| for every S subset of L_E, then E has a matching of size |L_E|.
P07 If M is a matching, (CL, CR) a cover and |M| = |CL| + |CR|, every edge of M has exactly one endpoint in the cover.
P08 If (CL, CR) is a minimum cover of E, every vertex of CL is a left endpoint of some edge of E.
P09 The union of two matchings whose left endpoint sets are disjoint and whose right endpoint sets are disjoint is a matching.
P10 If M is a matching in E and every edge of E shares an endpoint with an edge of M, then tau(E) <= 2|M|.
P11 nu(E) >= 1 if and only if E is nonempty.
P12 For any cover (CL, CR) of E, |E| <= |CL| * |R_E| + |CR| * |L_E|.
P13 If M is a maximum matching of E and v in L_E is not an endpoint of M, every neighbour of v is an endpoint of M.
P14 nu(E1 u E2) <= nu(E1) + nu(E2).
P15 tau(E1 u E2) <= tau(E1) + tau(E2).
P16 If every vertex of E has degree at most 1, then E is a matching.
