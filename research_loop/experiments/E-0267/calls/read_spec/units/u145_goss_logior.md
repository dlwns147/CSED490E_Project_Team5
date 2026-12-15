# goss logior logior-prob_076 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 22933.33333 | CHEAP answer 22933.0 | SPEC answer None (status re) | THINK right: False

## Problem
# Problem Description:
A mining company operates three ore processing plants (P1, P2, P3) with monthly processing capacities of 8000, 10000, and 12000 tons respectively. The company sources ore from four different mines (M1, M2, M3, M4) with available quantities of 6000, 9000, 7000, and 5000 tons per month. 

Each ore type has different characteristics:
- Metal recovery rates: M1=85%, M2=92%, M3=78%, M4=88%
- Processing costs per ton: M1=$12, M2=$18, M3=$10, M4=$15
- Sulfur content (impurity): M1=1.2%, M2=0.8%, M3=2.1%, M4=1.5%
- Maximum allowed average sulfur content across all plants: 1.5%

Transportation costs per ton from mines to plants:
|       | P1  | P2  | P3  |
|-------|-----|-----|-----|
|   M1  | $4  | $6  | $5  |
|   M2  | $7  | $5  | $8  |
|   M3  | $3  | $4  | $6  |
|   M4  | $8  | $6  | $7  |

The company needs to determine the optimal ore allocation from mines to plants to maximize total metal recovery while keeping total costs under $500,000 and meeting all operational constraints.

## CHEAP code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Data
    plants = ['P1', 'P2', 'P3']
    mines = ['M1', 'M2', 'M3', 'M4']

    capacity = {'P1': 8000, 'P2': 10000, 'P3': 12000}
    supply   = {'M1': 6000, 'M2': 9000, 'M3': 7000, 'M4': 5000}

    recovery = {'M1': 0.85, 'M2': 0.92, 'M3': 0.78, 'M4': 0.88}
    cost_per_ton = {'M1': 12, 'M2': 18, 'M3': 10, 'M4': 15}
    sulfur = {'M1': 0.012, 'M2': 0.008, 'M3': 0.021, 'M4': 0.015}

    transport_cost = {
        'M1': {'P1':4, 'P2':6, 'P3':5},
        'M2': {'P1':7, 'P2':5, 'P3':8},
        'M3': {'P1':3, 'P2':4, 'P3':6},
        'M4': {'P1':8, 'P2':6, 'P3':7},
    }

    max_sulfur_avg = 0.015
    max_total_cost = 500000

    # Solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables x_{i,j} : tons from mine i to plant j
    x = {}
    for i in mines:
        for j in plants:
            x[(i, j)] = solver.NumVar(0.0, solver.infinity(), f'x_{i}_{j}')

    # Plant capacity constraints
    for j in plants:
        solver.Add(solver.Sum(x[(i, j)] for i in mines) <= capacity[j])

    # Mine supply constraints
    for i in mines:
        solver.Add(solver.Sum(x[(i, j)] for j in plants) <= supply[i])

    # Total sulfur average constraint
    total_sulfur = solver.Sum(x[(i, j)] * sulfur[i] for i in mines for j in plants)
    total_ore   = solver.Sum(x[(i, j)] for i in mines for j in plants)
    solver.Add(total_sulfur <= max_sulfur_avg * total_ore)

    # Total cost constraint
    total_cost = solver.Sum(
        x[(i, j)] * (cost_per_ton[i] + transport_cost[i][j])
        for i in mines for j in plants
    )
    solver.Add(total_cost <= max_total_cost)

    # Objective: maximize total metal recovered
    objective = solver.Sum(x[(i, j)] * recovery[i] for i in mines for j in plants)
    solver.Maximize(objective)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- Variables: \(x_{ij}\) ≥ 0 (tons of ore from mine \(i\) to plant \(j\)) for \(i\in\{M1,M2,M3,M4\}\), \(j\in\{P1,P2,P3\}\).  
- Objective: maximize \(\sum_{i,j} x_{ij}\cdot r_i\) where \(r_i\) is the recovery rate of mine \(i\).  
- Constraints:  
  1. Plant capacities: \(\sum_i x_{ij}\le C_j\) for each plant \(j\) (8000, 10000, 12000).  
  2. Mine availability: \(\sum_j x_{ij}\le A_i\) for each mine \(i\) (6000, 9000, 7000, 5000).  
  3. Average sulfur ≤ 1.5 %: \(\frac{\sum_{i,j} x_{ij}\cdot s_i}{\sum_{i,j} x_{ij}}\le 0.015\).  
  4. Total cost ≤ 500 000: \(\sum_{i,j} x_{ij}\cdot (c_i + t_{ij})\le 500000\).  
- Reported value: optimal maximum total metal recovery (tons).



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Data
    mines = ['M1','M2','M3','M4']
    plants = ['P1','P2','P3']
    avail = {'M1':6000,'M2':9000,'M3':7000,'M4':5000}
    recov = {'M1':0.85,'M2':0.92,'M3':0.78,'M4':0.88}
    cost  = {'M1':12,'M2':18,'M3':10,'M4':15}
    sulfur= {'M1':0.012,'M2':0.008,'M3':0.021,'M4':0.015}
    trans = {('M1','P1'):4,('M1','P2'):6,('M1','P3'):5,
             ('M2','P1'):7,('M2','P2'):5,('M2','P3'):8,
             ('M3','P1'):3,('M3','P2'):4,('M3','P3'):6,
             ('M4','P1'):8,('M4','P2'):6,('M4','P3'):7}
    cap   = {'P1':8000,'P2':10000,'P3':12000}
    max_sulfur = 0.015
    max_cost   = 500000

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    x = {}
    for i in mines:
        for j in plants:
            x[(i,j)] = solver.NumVar(0.0, solver.infinity(), f'x_{i}_{j}')

    # Plant capacity constraints
    for j in plants:
        solver.Add(solver.Sum(x[(i,j)] for i in mines) <= cap[j])

    # Mine availability constraints
    for i in mines:
        solver.Add(solver.Sum(x[(i,j)] for j in plants) <= avail[i])

    # Total cost constraint
    total_cost = solver.Sum(x[(i,j)] * (cost[i] + trans[(i,j)]) for i in mines for j in plants)
    solver.Add(total_cost <= max_cost)

    # Average sulfur constraint (linearized as cross-multiplication)
    total_ore = solver.Sum(x[(i,j)] for i in mines for j in plants)
    total_sul = solver.Sum(x[(i,j)] * sulfur[i] for i in mines for j in plants)
    solver.Add(total_sul <= max_sulfur * total_ore)

    # Objective: maximize metal recovery
    objective = solver.Sum(x[(i,j)] * recov[i] for i in mines for j in plants)
    solver.Maximize(objective)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(objective.Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_y1xf4y6s/main.py", line 60, in <module>
    main()
  File "/tmp/sbx_y1xf4y6s/main.py", line 55, in main
    print(int(objective.Value()))
              ^^^^^^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

