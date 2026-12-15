# E-0221 held-out decision panel (PI, sealed 2026-12-05 20:2x KST; never shown to a stage-1 executor)
Setting as in E-0219 / E-0220: E finite edges in L x R; matching; cover (CL, CR); nu, tau; L_E, R_E; N(S); degree.

Q01 If M is a matching in E and E' subset of E, then M intersect E' is a matching in E'.
Q02 tau(E) >= nu(E).
Q03 If (CL, CR) covers E and E' subset of E, then (CL, CR) covers E'.
Q04 If |L_E| = 1 then nu(E) = tau(E).
Q05 If nu(E) = |L_E| then |N(S)| >= |S| for every S subset of L_E.
Q06 If E is nonempty and |N(S)| >= |S| + 1 for every nonempty S subset of L_E, then nu(E) = |L_E|.
Q07 If E1 and E2 share no right vertex, then nu(E1 u E2) >= max(nu(E1), nu(E2)).
Q08 tau(E) = 0 if and only if E is empty.
Q09 For any matching M and any cover (CL, CR) of E, the number of edges of M with left end in CL is at most |CL|.
Q10 If k >= 1, every left vertex of E has degree >= k and every right vertex of E has degree <= k, then E has a matching of size |L_E|.
Q11 If (CL, CR) covers E1, then (CL, CR u R_{E2}) covers E1 u E2.
Q12 If M1 and M2 are matchings in E with |M1| < |M2|, then M1 symmetric-difference M2 contains an M1-augmenting path.
Q13 nu(E) <= |E|.
Q14 If M is a matching then |L_M| = |M| = |R_M|.
Q15 If (CL, CR) covers E then (CL u X, CR) covers E for every finite X.
Q16 If S subset of L_E and |N(S)| < |S|, then nu(E) < |L_E|.
