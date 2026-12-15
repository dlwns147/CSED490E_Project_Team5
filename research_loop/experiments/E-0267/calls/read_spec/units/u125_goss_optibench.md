# goss optibench optibench-282 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 375.0 | CHEAP answer 375.0 | SPEC answer None (status re) | THINK right: True

## Problem
A milk tea shop owner would like to sell two different milk teas: black milk tea and matcha milk tea. Each contains both milk and honey. A bottle of black milk tea contains 600 grams of milk and 10 grams of honey, whereas a bottle of matcha milk tea contains 525 grams of milk and 5 grams of honey. The profit from each bottle of black milk tea sold is $7.5 and the profit from each bottle of matcha milk tea sold is $5. If his total production must not exceed his available stock of 30000 grams of milk and 500 grams of honey, how many bottles of each type of milk tea should be made to maximize profits?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: number of bottles (continuous)
    x = solver.NumVar(0, solver.infinity(), 'black')   # black milk tea
    y = solver.NumVar(0, solver.infinity(), 'matcha')  # matcha milk tea

    # Constraints
    solver.Add(600 * x + 525 * y <= 30000)  # Milk constraint
    solver.Add(10 * x + 5 * y <= 500)       # Honey constraint

    # Objective: maximize profit
    solver.Maximize(7.5 * x + 5 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  - \(x\): number of black‑milk‑tea bottles, integer, \(x \ge 0\)  
  - \(y\): number of matcha‑milk‑tea bottles, integer, \(y \ge 0\)

- **Objective and direction**  
  - Maximize profit \(Z = 7.5x + 5y\)

- **Constraints**  
  - Milk: \(600x + 525y \le 30\,000\) grams  
  - Honey: \(10x + 5y \le 500\) grams  

- **Reported value**  
  - Optimal profit value (numeric)



## SPEC code
```python
import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Variables
    x = model.NewIntVar(0, 30000 // 600 + 1, 'x')  # upper bound generous
    y = model.NewIntVar(0, 30000 // 525 + 1, 'y')

    # Constraints
    model.Add(600 * x + 525 * y <= 30000)
    model.Add(10 * x + 5 * y <= 500)

    # Objective
    profit = 7.5 * x + 5 * y
    model.Maximize(profit)

    # Solver
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        # Profit is integer because coefficients are rational; cast to float
        optimal_profit = solver.Value(profit)
        # Since coefficients are fractional, convert to float
        print(float(optimal_profit))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ue
    return cmh.ResponseHelper.value(self._checked_response, expression)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: Failed to evaluate linear expression: SumArray(FloatAffine(expr=x(0..51), coeff=7.5, offset=0), IntAffine(expr=y(0..58), coeff=5, offset=0))

