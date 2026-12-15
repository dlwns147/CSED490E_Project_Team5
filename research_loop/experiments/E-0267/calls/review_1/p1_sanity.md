# E-0267 p1 sanity test

- PASS fixture correct_numeric: expected (34.0, False, True), actual (34.0, False, True), tolerance 0
- PASS fixture wrong_numeric: expected (33.0, False, False), actual (33.0, False, False), tolerance 0
- PASS fixture parsed_NBS: expected ('NBS', False, False), actual ('NBS', False, False), tolerance 0
- PASS fixture api_crash: expected (None, True, False), actual (None, True, False), tolerance 0
- PASS fixture missing_code: expected (None, True, False), actual (None, True, False), tolerance 0
- PASS fixture truncation: expected (None, True, False), actual (None, True, False), tolerance 0
- PASS gold changes score: expected (True, False), actual (True, False), tolerance 0
- PASS gold never routes: expected (False, False), actual (False, False), tolerance 0
- PASS ledger SPEC+FACT-1 in: expected 310, actual 310, tolerance 0
- PASS ledger SPEC+FACT-1 out: expected 41, actual 41, tolerance 0
- PASS ledger CHEAP in/out: expected (100, 7), actual (100, 7), tolerance 0
- PASS SPEC+FACT-1 correct: expected True, actual True, tolerance 0
- PASS FB-1>T charges all three stages (in): expected 330, actual 330, tolerance 0
- PASS FB-1>T charges all three stages (out): expected 77, actual 77, tolerance 0
- PASS CHEAP+FACT-1 charge: expected (220, 16), actual (220, 16), tolerance 0
- PASS frontier at x=0: expected 0.0, actual 0.0, tolerance 1e-10
- PASS frontier at x=50: expected 0.2, actual 0.2, tolerance 1e-10
- PASS frontier at x=100: expected 0.4, actual 0.4, tolerance 1e-10
- PASS frontier at x=150: expected 0.5, actual 0.5, tolerance 1e-10
- PASS frontier at x=200: expected 0.6000000000000001, actual 0.6000000000000001, tolerance 1e-10
- PASS frontier at x=250: expected 0.7, actual 0.7, tolerance 1e-10
- PASS frontier at x=300: expected 0.8, actual 0.8, tolerance 1e-10
- PASS frontier at x=500: expected 0.8, actual 0.8, tolerance 1e-10
- PASS vector == scalar frontier: expected 0.5, actual 0.5, tolerance 1e-12
- PASS above-range budget: expected 0.8, actual 0.8, tolerance 1e-12
- PASS equal cost keeps higher accuracy: expected 0.4, actual 0.4, tolerance 1e-12
- PASS decision (False, 0.01, 0.1, 0.05, 0.2): expected 'INVALID', actual 'INVALID', tolerance 0
- PASS decision (True, None, 0.1, 0.05, 0.2): expected 'ESTIMATE ONLY', actual 'ESTIMATE ONLY', tolerance 0
- PASS decision (True, 0.05, 0.1, 0.05, 0.2): expected 'ESTIMATE ONLY', actual 'ESTIMATE ONLY', tolerance 0
- PASS decision (True, 0.04, 0.06, 0.001, 0.1): expected 'WIN', actual 'WIN', tolerance 0
- PASS decision (True, 0.04, 0.06, 0.0, 0.1): expected 'HOLD', actual 'HOLD', tolerance 0
- PASS decision (True, 0.04, 0.04, 0.01, 0.1): expected 'HOLD', actual 'HOLD', tolerance 0
- PASS decision (True, 0.04, -0.1, -0.2, -0.01): expected 'KILL', actual 'KILL', tolerance 0
- PASS decision (True, 0.04, -0.1, -0.2, 0.0): expected 'HOLD', actual 'HOLD', tolerance 0
- PASS replay rows compared (q4b,q8b x MAMO,OptiBench dev, seed 1): expected 342, actual 342, tolerance 0
- PASS replay mismatching fields (grade, route, input, output tokens, FACT-1): expected 0, actual 0, tolerance 0

status: passed
