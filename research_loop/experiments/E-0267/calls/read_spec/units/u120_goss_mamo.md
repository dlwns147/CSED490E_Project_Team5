# goss mamo mamo_easy-535 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 10000 | CHEAP answer 10000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A farmer is planning to allocate resources for the cultivation of three crops: $X$, $Y$, and $Z$. The total combined area for cultivation cannot exceed 500 acres due to land limitations. To ensure a diverse yield, the combined area of twice crop X and crop Y must be at least 200 acres. Moreover, the difference in area between crops Y and Z should not exceed 50 acres, maintaining a balanced production volume across all crops. Furthermore, the area allocated to crop X must be at least twice that of half of crop Z's area by at least 100 acres.\n\nThe cost per acre for cultivating each crop varies with \$100 for Crop X, \$50 for Crop Y, and \$75 for Crop Z. Given that the farmer aims to minimize the total cultivation cost while adhering to these constraints and ensuring that all areas are whole numbers due to practicality considerations,\n\nWhat is the minimum total cost (in dollars) required? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (whole acres)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 500)          # total area
    solver.Add(2 * x + y >= 200)          # 2x + y >= 200
    solver.Add(y - z <= 50)               # |y - z| <= 50
    solver.Add(z - y <= 50)
    solver.Add(x - z >= 100)              # x >= z + 100

    # Objective: minimize cost
    cost = 100 * x + 50 * y + 75 * z
    solver.Minimize(cost)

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
  `x, y, z ∈ ℤ, 0 ≤ x, y, z`

- **Objective and direction**  
  Minimize total cost  
  `C = 100 x + 50 y + 75 z`

- **Constraints**  
  1. Land limit: `x + y + z ≤ 500`  
  2. Diversity requirement: `2 x + y ≥ 200`  
  3. Balanced production: `|y – z| ≤ 50`  (equivalently `y – z ≤ 50` and `z – y ≤ 50`)  
  4. Size relation: `x ≥ z + 100`

- **Reported value**  
  Optimal objective value `C` (rounded to the nearest dollar).

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 500)
    solver.Add(2 * x + y >= 200)
    solver.Add(y - z <= 50)
    solver.Add(z - y <= 50)
    solver.Add(x >= z + 100)

    # Objective
    cost = 100 * x + 50 * y + 75 * z
    solver.Minimize(cost)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(cost.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_ckf21qth/main.py", line 33, in <module>
    main()
  File "/tmp/sbx_ckf21qth/main.py", line 28, in main
    print(int(round(cost.Value())))
                    ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

