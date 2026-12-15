# goss mamo mamo_complex-81 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 199.0 | CHEAP answer NBS | SPEC answer 212.0 (status ok) | THINK right: False

## Problem
Consider a scenario where a delivery company needs to deliver packages to five different cities. These cities are labeled as E, F, G, H and I. The delivery van can start its route from any of these cities but must follow one rule: it must visit each city exactly once and then return to the starting city. The aim is to find the route that minimizes the total travel cost, which could be a function of fuel costs, labor costs, or road tolls.

Here's a rundown of the travel costs between these cities:

From City E (1), the cost to reach City F (2) is 35 units, to G (3) is 90 units, to H (4) is 23 units, and to I (5) is 62 units.

From City F (2), the cost to City E (1) is 35 units, to G (3) is 53 units, to H (4) is 58 units, and to I (5) is 46 units.

If we start from City G (3), the cost to reach City E (1) is 90 units, to F (2) is 53 units, to H (4) is 28 units, and to I (5) is 91 units.

From City H (4), the cost to City E (1) is 23 units, to F (2) is 58 units, to G (3) is 28 units, and to I (5) is 77 units.

Lastly, from City I (5), it costs 62 units to reach City E (1), 46 units to get to F (2), 91 units to reach G (3), and 77 units to reach H (4).

What is the minimum total travel cost for the delivery van to visit each city exactly once and return to the starting city?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Data
cities = [1, 2, 3, 4, 5]
cost = {
    (1, 2): 35, (1, 3): 90, (1, 4): 23, (1, 5): 62,
    (2, 1): 35, (2, 3): 53, (2, 4): 58, (2, 5): 46,
    (3, 1): 90, (3, 2): 53, (3, 4): 28, (3, 5): 91,
    (4, 1): 23, (4, 2): 58, (4, 3): 28, (4, 5): 77,
    (5, 1): 62, (5, 2): 46, (5, 3): 91, (5, 4): 77
}

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# Decision variables x[i][j] = 1 if edge i->j is used
x = {}
for i in cities:
    for j in cities:
        if i != j:
            x[i, j] = solver.IntVar(0, 1, f'x_{i}_{j}')

# Subtour elimination variables u[i] (Miller‑Tucker‑Zemlin)
u = {}
for i in cities:
    u[i] = solver.NumVar(1, len(cities), f'u_{i}')

# Each city has exactly one outgoing and one incoming edge
for i in cities:
    solver.Add(solver.Sum(x[i, j] for j in cities if j != i) == 1)
    solver.Add(solver.Sum(x[j, i] for j in cities if j != i) == 1)

# MTZ subtour elimination constraints
n = len(cities)
for i in cities:
    for j in cities:
        if i != j:
            solver.Add(u[i] - u[j] + (n - 1) * x[i, j] <= n - 2)

# Objective: minimize total travel cost
obj = solver.Sum(cost[i, j] * x[i, j] for i in cities for j in cities if i != j)
solver.Minimize(obj)

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(obj.Value()))
else:
    print('No Best Solution')

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_{ij}\in\{0,1\}\) for all ordered pairs \(i\neq j\) in \(\{E,F,G,H,I\}\).  
  \(u_i\in\{2,\dots,5\}\) for all cities \(i\neq E\) (auxiliary MTZ variables).

- **Objective and direction**  
  Minimize \(\displaystyle \sum_{i\neq j} c_{ij}\,x_{ij}\) where \(c_{ij}\) are the given travel costs.

- **Constraints**  
  1. **Out‑degree**: \(\displaystyle \sum_{j\neq i} x_{ij}=1\) for every city \(i\).  
  2. **In‑degree**: \(\displaystyle \sum_{j\neq i} x_{ji}=1\) for every city \(i\).  
  3. **Subtour elimination (MTZ)**: for all \(i\neq j,\; i,j\neq E\)  
     \(\displaystyle u_i - u_j + 5\,x_{ij} \le 4\).  
  4. **Auxiliary bounds**: \(2\le u_i\le 5\) for all \(i\neq E\).

- **Reported value**  
  The optimal tour cost (minimum total travel cost).

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

# Cost matrix
c = {
    ('E','F'):35, ('E','G'):90, ('E','H'):23, ('E','I'):62,
    ('F','E'):35, ('F','G'):53, ('F','H'):58, ('F','I'):46,
    ('G','E'):90, ('G','F'):53, ('G','H'):28, ('G','I'):91,
    ('H','E'):23, ('H','F'):58, ('H','G'):28, ('H','I'):77,
    ('I','E'):62, ('I','F'):46, ('I','G'):91, ('I','H'):77,
}
cities = ['E','F','G','H','I']
n = len(cities)

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# Decision variables
x = {}
for i in cities:
    for j in cities:
        if i != j:
            x[(i,j)] = solver.IntVar(0, 1, f'x_{i}_{j}')

# Auxiliary MTZ variables for all cities except 'E'
u = {}
for i in cities:
    if i != 'E':
        u[i] = solver.IntVar(2, n, f'u_{i}')

# Out-degree constraints
for i in cities:
    solver.Add(solver.Sum(x[(i,j)] for j in cities if j != i) == 1)

# In-degree constraints
for j in cities:
    solver.Add(solver.Sum(x[(i,j)] for i in cities if i != j) == 1)

# Subtour elimination (MTZ)
for i in cities:
    for j in cities:
        if i != j and i != 'E' and j != 'E':
            solver.Add(u[i] - u[j] + n * x[(i,j)] <= n - 1)

# Objective
solver.Minimize(solver.Sum(c[(i,j)] * x[(i,j)] for i in cities for j in cities if i != j))

# Solve
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(solver.Objective().Value()))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)
212


