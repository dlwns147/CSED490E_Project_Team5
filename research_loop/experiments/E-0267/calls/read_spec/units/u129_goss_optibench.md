# goss optibench optibench-408 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 0.05263157894736842 | CHEAP answer 0.052632 | SPEC answer None (status re) | THINK right: True

## Problem
Glueco has 5 different production lines for glue and needs to assign workers to each production line. The production rates for each type of glue on each production line are given in the following Table.

| Production Line | Glue 1 Units/Worker/Hour | Glue 2 Units/Worker/Hour | Glue 3 Units/Worker/Hour |
|-----------------|--------------------------|--------------------------|--------------------------|
| 1               | 20                       | 30                       | 40                       |
| 2               | 50                       | 35                       | 45                       |
| 3               | 30                       | 40                       | 50                       |
| 4               | 40                       | 45                       | 50                       |
| 5               | 25                       | 35                       | 45                       |

Glueco needs to produce at least 120 units of glue 1, at least 150 units of glue 2, and at least 200 units of glue 3. The five production lines can only be opened or closed at the same time. Please determine the minimum time to meet the weekly demand. The company has a total of 80 workers available and each line can be utilized by up to 20 workers at a time.

## CHEAP code
```python
import sys
import math
import numpy as np
from scipy.optimize import linprog

# Production rates (lines × glues)
rates = np.array([
    [20, 30, 40],
    [50, 35, 45],
    [30, 40, 50],
    [40, 45, 50],
    [25, 35, 45]
], dtype=float)

demand = np.array([120, 150, 200], dtype=float)
max_workers_per_line = 20
total_workers = 80
num_lines = rates.shape[0]
num_glues = rates.shape[1]

def feasible(T):
    # Constraints: sum_j rate_ij * workers_j >= demand_i / T  ->  -sum_j rate_ij * workers_j <= -demand_i / T
    A_ub = -rates.T  # shape (glues, lines)
    b_ub = -demand / T
    # sum workers_j <= total_workers
    A_ub = np.vstack([A_ub, np.ones((1, num_lines))])
    b_ub = np.append(b_ub, total_workers)
    bounds = [(0, max_workers_per_line)] * num_lines
    # objective is zero
    res = linprog(c=np.zeros(num_lines), A_ub=A_ub, b_ub=b_ub,
                  bounds=bounds, method='highs', options={'presolve': True})
    return res.success

# Check if any feasible solution exists
if not feasible(1e6):
    print("No Best Solution")
    sys.exit(0)

# Binary search for minimal T
low, high = 1e-6, 1e6
for _ in range(80):
    mid = (low + high) / 2
    if feasible(mid):
        high = mid
    else:
        low = mid

print(f"{high:.6f}")

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  - \(x_i \in \{0,1,\dots ,20\}\) – number of workers assigned to line \(i\)  
  - \(y_i \in \{0,1\}\) – 1 if line \(i\) is opened, 0 otherwise  
  - \(T \ge 0\) – time (hours) needed to meet the weekly demand  

- **Objective and direction**  
  - Minimize \(T\)  

- **Constraints**  
  1. Line capacity: \(x_i \le 20\,y_i \quad \forall i\)  
  2. Worker limit: \(\sum_i x_i \le 80\)  
  3. Glue‑1 demand: \(\displaystyle 120 \le T \sum_i r_{i1} x_i\)  
  4. Glue‑2 demand: \(\displaystyle 150 \le T \sum_i r_{i2} x_i\)  
  5. Glue‑3 demand: \(\displaystyle 200 \le T \sum_i r_{i3} x_i\)  
  where \(r_{ij}\) are the production rates from the table.  

- **Reported value**  
  - The optimal minimum time \(T\) (hours). If the model is infeasible, report “No Best Solution”.



## SPEC code
```python
# -*- coding: utf-8 -*-
from ortools.linear_solver import pywraplp

def main():
    # Production rates (units per worker per hour)
    rates = [
        [20, 30, 40],
        [50, 35, 45],
        [30, 40, 50],
        [40, 45, 50],
        [25, 35, 45],
    ]
    demands = [120, 150, 200]
    num_lines = len(rates)

    # Solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = [solver.IntVar(0, 20, f'x{i}') for i in range(num_lines)]
    y = [solver.IntVar(0, 1, f'y{i}') for i in range(num_lines)]
    T = solver.NumVar(0.0, solver.infinity(), 'T')

    # Constraints
    for i in range(num_lines):
        solver.Add(x[i] <= 20 * y[i])
    solver.Add(solver.Sum(x) <= 80)

    for j in range(3):  # each glue type
        solver.Add(demands[j] <= T * solver.Sum(rates[i][j] * x[i] for i in range(num_lines)))

    # Objective
    solver.Minimize(T)

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(T.solution_value())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ver/python/linear_solver_natural_api.py", line 134, in __mul__
    return ProductCst(self, cst)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/SSD/sj_nlp/venvs/sbx/lib/python3.11/site-packages/ortools/linear_solver/python/linear_solver_natural_api.py", line 197, in __init__
    raise TypeError
TypeError

