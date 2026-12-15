# goss optibench optibench-486 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 949.163898708422 | CHEAP answer 949.16388 | SPEC answer 833.333333 (status ok) | THINK right: True

## Problem
A company has four different production facilities and needs to allocate resources (labor and machinery) to each facility to maximize production efficiency. The total number of laborers available across all facilities is 100. The total number of machinery units available across all facilities is 50. Each facility can have a maximum of 30 laborers. Each facility can have a maximum of 20 machinery units. Each facility must have at least 5 laborers and 3 machinery units. The company propose the production efficiency score. The production efficiency score of each facility is determined by a non-linear function that depends on the number of laborers and machinery. The efficiency score function is given by: Efficiency = (L^2 * M) / (L + M), where L is the number of laborers and M is the number of machinery units. The company aims to maximize the total efficiency score across all facilities.

## CHEAP code
```python
# -*- coding: utf-8 -*-
# Python 3 program that solves the resource allocation problem
# and prints only the optimal total efficiency score.

from ortools.sat.python import cp_model
import sys

def main():
    # Parameters
    num_facilities = 4
    total_labor = 100
    total_machinery = 50
    min_labor, max_labor = 5, 30
    min_mach, max_mach = 3, 20

    # Pre‑compute all feasible (L, M) pairs and their efficiency
    pairs = []
    for L in range(min_labor, max_labor + 1):
        for M in range(min_mach, max_mach + 1):
            eff = (L * L * M) / (L + M)
            pairs.append((L, M, eff))

    # Build CP‑SAT model
    model = cp_model.CpModel()

    # Decision variables: x[f][p] = 1 if facility f uses pair p
    x = {}
    for f in range(num_facilities):
        for p, (L, M, eff) in enumerate(pairs):
            x[f, p] = model.NewBoolVar(f'x_{f}_{p}')

    # Each facility must choose exactly one pair
    for f in range(num_facilities):
        model.Add(sum(x[f, p] for p in range(len(pairs))) == 1)

    # Total labor and machinery constraints
    model.Add(sum(pairs[p][0] * x[f, p] for f in range(num_facilities) for p in range(len(pairs))) == total_labor)
    model.Add(sum(pairs[p][1] * x[f, p] for f in range(num_facilities) for p in range(len(pairs))) == total_machinery)

    # Objective: maximize total efficiency
    model.Maximize(
        sum(pairs[p][2] * x[f, p] for f in range(num_facilities) for p in range(len(pairs)))
    )

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0  # optional time limit
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # Retrieve objective value
        objective_value = solver.ObjectiveValue()
        # Print only the optimal objective value
        print(f'{objective_value:.6f}')
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(L_i \in [5,30]\) (laborers at facility \(i\)), \(M_i \in [3,20]\) (machinery at facility \(i\)), for \(i=1,\dots,4\).  
- **Objective and direction**  
  Maximize \(\displaystyle \sum_{i=1}^{4} \frac{L_i^2\,M_i}{L_i+M_i}\).  
- **Constraints**  
  \(\displaystyle \sum_{i=1}^{4} L_i = 100\) (total laborers)  
  \(\displaystyle \sum_{i=1}^{4} M_i = 50\) (total machinery)  
  Bounds already stated in the variables.  
- **Reported value**  
  The optimal total efficiency score.



## SPEC code
```python
import numpy as np
from scipy.optimize import minimize

# Number of facilities
n = 4

# Bounds for laborers and machinery
lab_bounds = [(5, 30)] * n
mach_bounds = [(3, 20)] * n
bounds = lab_bounds + mach_bounds

# Initial guess (average allocation)
x0 = np.array([25]*n + [12.5]*n)

# Objective: negative efficiency (since we minimize)
def obj(x):
    L = x[:n]
    M = x[n:]
    # avoid division by zero (should not happen due to bounds)
    return -np.sum((L**2) * M / (L + M))

# Equality constraints: total laborers and machinery
cons = (
    {'type': 'eq', 'fun': lambda x: np.sum(x[:n]) - 100},
    {'type': 'eq', 'fun': lambda x: np.sum(x[n:]) - 50},
)

# Solve with SLSQP
res = minimize(obj, x0, method='SLSQP', bounds=bounds, constraints=cons, options={'ftol':1e-9, 'disp':False})

if res.success:
    optimal_value = -res.fun
    print(f"{optimal_value:.6f}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
833.333333


