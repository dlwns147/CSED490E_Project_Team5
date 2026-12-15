# goss optc optc-103 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 10.0 | CHEAP answer 10.0 | SPEC answer NBS (status ok) | THINK right: False

## Problem
The problem involves managing the distribution of a critical resource across seven interconnected cities to minimize the total transportation cost while meeting the demand or surplus of each city and respecting capacity constraints.

• Net demand / surplus of every city
– City 0 requires 3 additional units
– City 1 requires 1 additional unit
– City 2 has a surplus of 2 units
– City 3 is balanced (0)
– City 4 has a surplus of 2 units
– City 5 has a surplus of 1 unit
– City 6 requires 1 additional unit

• Maximum amount a city is allowed to receive
– City 0: 18 units
– City 1: 18 units
– City 2: 12 units
– City 3: 12 units
– City 4: 14 units
– City 5: 18 units
– City 6: 18 units

• Transportation links (all links are bidirectional; each direction has the same
cost and capacity).
For every ordered pair (i, j) listed below, the first number is the cost per
unit shipped, the second number is the maximum capacity of that link.

(0, 1): cost 1, capacity 9  (1, 0): cost 1, capacity 9
(0, 2): cost 2, capacity 8  (2, 0): cost 2, capacity 8
(0, 3): cost 2, capacity 10 (3, 0): cost 2, capacity 10
(0, 4): cost 3, capacity 10 (4, 0): cost 3, capacity 10
(0, 5): cost 3, capacity 12 (5, 0): cost 3, capacity 12
(0, 6): cost 2, capacity 10 (6, 0): cost 2, capacity 10

(1, 2): cost 1, capacity 9  (2, 1): cost 1, capacity 9
(1, 3): cost 2, capacity 9  (3, 1): cost 2, capacity 9
(1, 4): cost 3, capacity 10 (4, 1): cost 3, capacity 10
(1, 5): cost 2, capacity 11 (5, 1): cost 2, capacity 11
(1, 6): cost 2, capacity 10 (6, 1): cost 2, capacity 10

(2, 3): cost 1, capacity 8  (3, 2): cost 1, capacity 8
(2, 4): cost 1, capacity 7  (4, 2): cost 1, capacity 7
(2, 5): cost 2, capacity 8  (5, 2): cost 2, capacity 8
(2, 6): cost 3, capacity 9  (6, 2): cost 3, capacity 9

(3, 4): cost 2, capacity 8  (4, 3): cost 2, capacity 8
(3, 5): cost 1, capacity 9  (5, 3): cost 1, capacity 9
(3, 6): cost 2, capacity 9  (6, 3): cost 2, capacity 9

(4, 5): cost 1, capacity 7  (5, 4): cost 1, capacity 7
(4, 6): cost 1, capacity 8  (6, 4): cost 1, capacity 8

(5, 6): cost 2, capacity 12 (6, 5): cost 2, capacity 12

The objective is to determine the optimal quantities to transport over every link so that all city demands are satisfied, no link or city capacity is violated, and the total transportation cost is minimized. All shipment amounts must be non-negative.

## CHEAP code
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Nodes 0..6
    n = 7
    # Demand: positive means need, negative means surplus
    demand = [3, 1, -2, 0, -2, -1, 1]
    # Max receive capacity for each city
    max_recv = [18, 18, 12, 12, 14, 18, 18]

    # Edge data: (i,j) -> (cost, capacity)
    edges = {
        (0,1): (1,9), (1,0): (1,9),
        (0,2): (2,8), (2,0): (2,8),
        (0,3): (2,10),(3,0): (2,10),
        (0,4): (3,10),(4,0): (3,10),
        (0,5): (3,12),(5,0): (3,12),
        (0,6): (2,10),(6,0): (2,10),

        (1,2): (1,9), (2,1): (1,9),
        (1,3): (2,9), (3,1): (2,9),
        (1,4): (3,10),(4,1): (3,10),
        (1,5): (2,11),(5,1): (2,11),
        (1,6): (2,10),(6,1): (2,10),

        (2,3): (1,8), (3,2): (1,8),
        (2,4): (1,7), (4,2): (1,7),
        (2,5): (2,8), (5,2): (2,8),
        (2,6): (3,9), (6,2): (3,9),

        (3,4): (2,8), (4,3): (2,8),
        (3,5): (1,9), (5,3): (1,9),
        (3,6): (2,9), (6,3): (2,9),

        (4,5): (1,7), (5,4): (1,7),
        (4,6): (1,8), (6,4): (1,8),

        (5,6): (2,12),(6,5): (2,12),
    }

    # Create variables for each directed edge
    var = {}
    for (i,j), (cost, cap) in edges.items():
        var[(i,j)] = solver.NumVar(0, cap, f'x_{i}_{j}')

    # Flow conservation constraints
    for i in range(n):
        inflow = solver.Sum(var[(k,i)] for k in range(n) if (k,i) in var)
        outflow = solver.Sum(var[(i,k)] for k in range(n) if (i,k) in var)
        solver.Add(inflow - outflow == demand[i], f'node_{i}')

    # Max receive constraints
    for i in range(n):
        recv = solver.Sum(var[(k,i)] for k in range(n) if (k,i) in var)
        solver.Add(recv <= max_recv[i], f'max_recv_{i}')

    # Objective: minimize total cost
    obj = solver.Sum(var[(i,j)] * edges[(i,j)][0] for (i,j) in var)
    solver.Minimize(obj)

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

- **Variables and domains**  
  `x[i][j] ≥ 0` – units shipped from city `i` to city `j` (continuous).  
  For every ordered pair `(i,j)` listed in the link table, a variable is created; otherwise `x[i][j] = 0`.

- **Objective and direction**  
  Minimize total cost  
  \[
  \sum_{(i,j)} \text{cost}_{ij}\,x_{ij}
  \]
  where `cost_{ij}` is the given cost per unit for each link.

- **Constraints**  
  1. **Demand/surplus balance** for each city `k`  
     \[
     \sum_{j}x_{kj} - \sum_{i}x_{ik} = b_k
     \]  
     where `b_k` is the net demand (+ve) or surplus (–ve):  
     `b = [3, 1, -2, 0, -2, -1, 1]`.  
  2. **City receive capacity** for each city `k`  
     \[
     \sum_{i}x_{ik} \leq \text{cap}_{\text{city},k}
     \]  
     with capacities `cap_city = [18,18,12,12,14,18,18]`.  
  3. **Link capacity** for each directed link `(i,j)`  
     \[
     x_{ij} \leq \text{cap}_{ij}
     \]  
     using the given capacities.

- **Reported value**  
  The optimal total transportation cost (a non‑negative real number). If the model is infeasible or unbounded, output `No Best Solution`.

---



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # data
    cities = list(range(7))
    # net demand (+ve) or surplus (-ve)
    b = [3, 1, -2, 0, -2, -1, 1]
    city_cap = [18, 18, 12, 12, 14, 18, 18]

    # link data: (i, j): (cost, capacity)
    links = {
        (0,1):(1,9),(0,2):(2,8),(0,3):(2,10),(0,4):(3,10),(0,5):(3,12),(0,6):(2,10),
        (1,2):(1,9),(1,3):(2,9),(1,4):(3,10),(1,5):(2,11),(1,6):(2,10),
        (2,3):(1,8),(2,4):(1,7),(2,5):(2,8),(2,6):(3,9),
        (3,4):(2,8),(3,5):(1,9),(3,6):(2,9),
        (4,5):(1,7),(4,6):(1,8),
        (5,6):(2,12)
    }

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # variables
    x = {}
    for (i,j), (cost, cap) in links.items():
        x[i,j] = solver.NumVar(0.0, cap, f'x_{i}_{j}')

    # objective
    obj = solver.Objective()
    for (i,j), (cost, cap) in links.items():
        obj.SetCoefficient(x[i,j], cost)
    obj.SetMinimization()

    # balance constraints
    for k in cities:
        inflow = solver.Sum([x[i,k] for i in cities if (i,k) in links])
        outflow = solver.Sum([x[k,j] for j in cities if (k,j) in links])
        solver.Add(outflow - inflow == b[k])

    # city receive capacity constraints
    for k in cities:
        inflow = solver.Sum([x[i,k] for i in cities if (i,k) in links])
        solver.Add(inflow <= city_cap[k])

    # solve
    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
No Best Solution


