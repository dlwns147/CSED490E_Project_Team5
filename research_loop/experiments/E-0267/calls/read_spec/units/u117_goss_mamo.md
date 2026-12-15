# goss mamo mamo_easy-239 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 40200 | CHEAP answer 40200.0 | SPEC answer None (status re) | THINK right: True

## Problem
A construction company is planning to allocate resources across three types of projects: $X, Y$, and $Z$. These projects could represent investments in different construction technologies or infrastructure. The total investment across all three projects cannot exceed 1000 units due to budget constraints. The combined strength of 3 units of X and 2 units of Y must be at least 400, representing the minimum requirement for effective operation. The difference between project Z and project Y should not exceed 300 units, ensuring balanced distribution of resources. Additionally, the resource allocation for project X should always be greater than twice that for project Z.\n\nEach unit of investment in projects $X, Y$, and $Z$ incurs different costs, quantified as \$300 , \$500 , and \$200 respectively. The company aims to minimize the total cost while adhering to these constraints and ensuring that all allocations are integers due to the indivisible nature of the resources being allocated.\n\nCalculate the minimum total cost required for this scenario, rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (integer, non‑negative)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 1000)                 # Budget
    solver.Add(3 * x + 2 * y >= 400)              # Minimum strength
    solver.Add(z - y <= 300)                      # Balanced distribution
    solver.Add(x >= 2 * z + 1)                    # x > 2z

    # Objective: minimize total cost
    objective = solver.Objective()
    objective.SetCoefficient(x, 300)
    objective.SetCoefficient(y, 500)
    objective.SetCoefficient(z, 200)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(objective.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**  
Variables and domains:  
- \(X, Y, Z\) ∈ ℤ, \(X, Y, Z ≥ 0\).  

Objective and direction:  
- Minimize \(C = 300X + 500Y + 200Z\).  

Constraints:  
- Budget: \(X + Y + Z ≤ 1000\).  
- Strength: \(3X + 2Y ≥ 400\).  
- Balance: \(Z - Y ≤ 300\).  
- Relative size: \(X > 2Z\).  

Reported value:  
- Optimal cost \(C^*\).



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')
    Z = solver.IntVar(0, solver.infinity(), 'Z')

    # Objective: minimize cost
    cost = solver.Sum([300 * X, 500 * Y, 200 * Z])
    solver.Minimize(cost)

    # Constraints
    solver.Add(X + Y + Z <= 1000)          # Budget
    solver.Add(3 * X + 2 * Y >= 400)       # Strength
    solver.Add(Z - Y <= 300)               # Balance
    solver.Add(X > 2 * Z)                  # Relative size

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(cost.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

^^^^^^
  File "/SSD/sj_nlp/venvs/sbx/lib/python3.11/site-packages/ortools/linear_solver/python/linear_solver_natural_api.py", line 170, in __gt__
    raise ValueError('Operators "<" and ">" not supported with the linear solver')
ValueError: Operators "<" and ">" not supported with the linear solver

