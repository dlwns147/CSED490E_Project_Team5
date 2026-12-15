# goss mamo mamo_easy-191 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1167 | CHEAP answer 1167.0 | SPEC answer None (status re) | THINK right: True

## Problem
A transportation manager is planning to allocate vehicles among three different routes: X, Y, and Z. The objective is to minimize the total operating cost associated with these routes, with costs being $5, $7$, and $3$ per vehicle for routes X, Y, and Z respectively.\n\nThe allocation must adhere to the following constraints due to budget limitations and traffic conditions:\n- The combined number of vehicles on routes X, Y, and Z cannot exceed 1000.\n- Twice the number of vehicles on route X plus thrice the number of vehicles on route Y should be at least 500. This might be due to heavier traffic or larger distances covered by these routes.\n- The sum of vehicles on routes X and Z minus those on route Y should not exceed 400. This could be a requirement based on specific demands or road conditions.\n- The number of vehicles running on route Y should be at least 100 more than those on route Z. This could reflect higher demand or capacity for route Y.\n\nGiven these constraints along with the requirement that all allocations must be in whole numbers due to practical reasons (you can't operate a fraction of a vehicle), what is the minimum total operating cost for the transportation manager? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: number of vehicles on routes X, Y, Z (integer)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 1000)          # total vehicles <= 1000
    solver.Add(2 * x + 3 * y >= 500)       # 2x + 3y >= 500
    solver.Add(x + z - y <= 400)           # x + z - y <= 400
    solver.Add(y >= z + 100)               # y >= z + 100

    # Objective: minimize total operating cost
    objective = solver.Minimize(5 * x + 7 * y + 3 * z)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x, y, z \in \mathbb{Z}_{\ge 0}\)  (vehicles on routes X, Y, Z)

- **Objective and direction**  
  Minimize \(5x + 7y + 3z\)

- **Constraints**  
  1. \(x + y + z \le 1000\)  
  2. \(2x + 3y \ge 500\)  
  3. \(x + z - y \le 400\)  
  4. \(y - z \ge 100\)

- **Reported value**  
  Optimal objective value (rounded to the nearest dollar)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    raise RuntimeError('SCIP solver not available')

# Variables
x = solver.IntVar(0, solver.infinity(), 'x')
y = solver.IntVar(0, solver.infinity(), 'y')
z = solver.IntVar(0, solver.infinity(), 'z')

# Constraints
solver.Add(x + y + z <= 1000)
solver.Add(2 * x + 3 * y >= 500)
solver.Add(x + z - y <= 400)
solver.Add(y - z >= 100)

# Objective
objective = solver.Minimize(5 * x + 7 * y + 3 * z)

# Solve
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(round(objective.Value())))
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_waf025q6/main.py", line 25, in <module>
    print(int(round(objective.Value())))
                    ^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'Value'

