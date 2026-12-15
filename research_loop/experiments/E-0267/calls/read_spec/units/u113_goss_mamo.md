# goss mamo mamo_easy-132 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 68 | CHEAP answer 68.0 | SPEC answer None (status re) | THINK right: True

## Problem
An environmental conservation organization is planning to allocate resources between two projects: Project X and Project Y. These projects could involve restoring habitats, promoting sustainable practices, conducting research, or raising awareness about environmental issues. The objective is to minimize the total cost associated with these projects, with costs being 4 units for each resource allocated to project X and 5 units for each resource allocated to project Y.\n\nThe allocation must adhere to the following constraints due to budget limitations and strategic objectives:\n- The combined resource allocation for project X and twice the allocation for project Y cannot exceed 100 units.\n- The allocation for three times project X minus project Y must be at least 50 units, reflecting specific project requirements or strategic priorities.\n\nGiven these conditions and considering that the allocations for both projects must be whole numbers due to the indivisible nature of the resources,\nWhat is the minimum total cost in units for this scenario given an optimal allocation of resources between Project X and Project Y? Provide your answer rounded to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (non-negative integers)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(x + 2 * y <= 100)
    solver.Add(3 * x - y >= 50)

    # Objective: minimize cost 4x + 5y
    objective = solver.Objective()
    objective.SetCoefficient(x, 4)
    objective.SetCoefficient(y, 5)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(objective.Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**  
- Variables and domains: `x` (integer, ≥0) – resources to Project X; `y` (integer, ≥0) – resources to Project Y.  
- Objective and direction: minimize `4*x + 5*y`.  
- Constraints: `x + 2*y <= 100`; `3*x - y >= 50`.  
- Reported value: optimal objective value (total cost).  



## SPEC code
```python
from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# Variables
x = solver.IntVar(0, solver.infinity(), 'x')
y = solver.IntVar(0, solver.infinity(), 'y')

# Constraints
solver.Add(x + 2 * y <= 100)
solver.Add(3 * x - y >= 50)

# Objective: minimize total cost
objective = solver.Minimize(4 * x + 5 * y)

# Solve
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(objective.Value()))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_kfw27zmx/main.py", line 23, in <module>
    print(int(objective.Value()))
              ^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'Value'

