# goss optc optc-16 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 0.0 | CHEAP answer 0.0 | SPEC answer -2100.0 (status ok) | THINK right: True

## Problem
The problem involves scheduling the landing times of three aircraft (aircraft_0, aircraft_1, and aircraft_2) to minimize the total penalty costs associated with deviations from their target landing times. Each aircraft has specific time windows within which it must land: aircraft_0 must land between 19 and 79 minutes, aircraft_1 between 58 and 118 minutes, and aircraft_2 between 205 and 265 minutes. The target times are 49 for aircraft_0, 88 for aircraft_1, and 235 for aircraft_2. The penalties for landing early or late are as follows: aircraft_0 incurs a penalty of 58 units per minute early and 57 units per minute late, aircraft_1 incurs 25 units per minute early and 61 units per minute late, and aircraft_2 incurs 37 units per minute early and 70 units per minute late. 

The landing sequence between any two aircraft is determined by binary variables, where a value of 1 indicates that one aircraft lands before the other. The constraints ensure that the landing times respect the sequence and separation requirements. For example, if aircraft_0 lands before aircraft_1, there must be at least 4 minutes of separation, but if aircraft_1 lands before aircraft_0, the required separation is 21 minutes. Similarly, if aircraft_0 lands before aircraft_2, the separation must be at least 12 minutes, but if aircraft_2 lands before aircraft_0, the separation must be at least 126 minutes. For aircraft_1 and aircraft_2, the separation is at least 13 minutes if aircraft_1 lands first, and at least 87 minutes if aircraft_2 lands first.

The objective is to minimize the total penalty costs, which include the penalties for early and late landings for all three aircraft. The constraints ensure that each aircraft lands within its specified time window, the landing sequence respects the separation requirements, and the binary variables enforce the correct sequence between aircraft pairs. The penalties for early or late landings are calculated based on the deviation from the target landing times.

## CHEAP code
```python
#!/usr/bin/env python3
import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Aircraft data
    n = 3
    min_time = [19, 58, 205]
    max_time = [79, 118, 265]
    target =   [49, 88, 235]
    early_pen = [58, 25, 37]
    late_pen  = [57, 61, 70]

    # Separation times (i before j)
    sep = [[0, 4, 12],
           [21, 0, 13],
           [126, 87, 0]]

    # Variables
    t = [model.NewIntVar(min_time[i], max_time[i], f"t_{i}") for i in range(n)]
    early = [model.NewIntVar(0, 1000, f"early_{i}") for i in range(n)]
    late  = [model.NewIntVar(0, 1000, f"late_{i}")  for i in range(n)]
    flag = [model.NewBoolVar(f"flag_{i}") for i in range(n)]   # 1 if late, 0 if early

    # Penalty constraints
    M = 1000
    for i in range(n):
        model.Add(target[i] - t[i] <= early[i])
        model.Add(t[i] - target[i] <= late[i])
        # Link flag with early/late
        model.Add(early[i] <= M * (1 - flag[i]))
        model.Add(late[i]  <= M * flag[i])

    # Sequence variables
    before = {}
    for i in range(n):
        for j in range(i+1, n):
            b = model.NewBoolVar(f"before_{i}_{j}")
            before[(i, j)] = b
            before[(j, i)] = model.NewBoolVar(f"before_{j}_{i}")
            model.Add(before[(j, i)] == 1 - b)

    # Separation constraints
    for i in range(n):
        for j in range(i+1, n):
            b_ij = before[(i, j)]
            b_ji = before[(j, i)]
            # i before j
            model.Add(t[j] >= t[i] + sep[i][j] - M * (1 - b_ij))
            # j before i
            model.Add(t[i] >= t[j] + sep[j][i] - M * (1 - b_ji))

    # Objective
    penalty_expr = []
    for i in range(n):
        penalty_expr.append(early[i] * early_pen[i])
        penalty_expr.append(late[i]  * late_pen[i])
    model.Minimize(sum(penalty_expr))

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  - `t0, t1, t2` – landing times (continuous)  
    - `19 ≤ t0 ≤ 79`  
    - `58 ≤ t1 ≤ 118`  
    - `205 ≤ t2 ≤ 265`  
  - `b01, b02, b12` – binary sequencing variables  
    - `b01 = 1` if aircraft 0 lands before aircraft 1, else 0  
    - `b02 = 1` if aircraft 0 lands before aircraft 2, else 0  
    - `b12 = 1` if aircraft 1 lands before aircraft 2, else 0  

- **Objective (minimize)**  
  `58·(49–t0)+57·(t0–49) + 25·(88–t1)+61·(t1–88) + 37·(235–t2)+70·(t2–235)`  
  (penalties for early/late landings)

- **Constraints**  
  1. Time windows as above.  
  2. Sequencing consistency:  
     - `b01 + b10 = 1` (where `b10 = 1–b01`)  
     - `b02 + b20 = 1`  
     - `b12 + b21 = 1`  
  3. Separation based on sequence:  
     - If `b01 = 1`: `t1 – t0 ≥ 4`  
     - If `b01 = 0`: `t0 – t1 ≥ 21`  
     - If `b02 = 1`: `t2 – t0 ≥ 12`  
     - If `b02 = 0`: `t0 – t2 ≥ 126`  
     - If `b12 = 1`: `t2 – t1 ≥ 13`  
     - If `b12 = 0`: `t1 – t2 ≥ 87`  

- **Reported value** – optimal objective value (total penalty).

---



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    t0 = solver.NumVar(19, 79, 't0')
    t1 = solver.NumVar(58, 118, 't1')
    t2 = solver.NumVar(205, 265, 't2')

    b01 = solver.IntVar(0, 1, 'b01')
    b02 = solver.IntVar(0, 1, 'b02')
    b12 = solver.IntVar(0, 1, 'b12')

    # Big-M for sequencing constraints
    M = 1000

    # Separation constraints
    # 0 before 1
    solver.Add(t1 - t0 >= 4 - M * (1 - b01))
    solver.Add(t0 - t1 >= 21 - M * b01)

    # 0 before 2
    solver.Add(t2 - t0 >= 12 - M * (1 - b02))
    solver.Add(t0 - t2 >= 126 - M * b02)

    # 1 before 2
    solver.Add(t2 - t1 >= 13 - M * (1 - b12))
    solver.Add(t1 - t2 >= 87 - M * b12)

    # Objective: penalties
    penalty0 = solver.Sum([58 * (49 - t0), 57 * (t0 - 49)])
    penalty1 = solver.Sum([25 * (88 - t1), 61 * (t1 - 88)])
    penalty2 = solver.Sum([37 * (235 - t2), 70 * (t2 - 235)])
    solver.Minimize(penalty0 + penalty1 + penalty2)

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
-2100


