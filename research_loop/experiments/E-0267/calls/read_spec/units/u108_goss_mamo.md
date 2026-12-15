# goss mamo mamo_complex-201 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 148.6 | CHEAP answer 149.0 | SPEC answer 149.0 (status ok) | THINK right: True

## Problem
International Wool Company operates a large farm on which sheep are raised. The farm manager determined that for the sheep to grow in the desired fashion, they need at least minimum amounts of four nutrients (the nutrients are nontoxic so the sheep can consume more than the minimum without harm). The manager is considering three different grains to feed the sheep. The nutrients listed are A, B, C, and D. For Grain 1: Nutrient A is present in the amount of 20 units per pound. Nutrient B is present in the amount of 10 units per pound. Nutrient C is present in the amount of 50 units per pound. Nutrient D is present in the amount of 6 units per pound. The cost of Grain 1 is 41 cents per pound. For Grain 2: Nutrient A is present in the amount of 30 units per pound. Nutrient B is present in the amount of 10 units per pound. Nutrient C is present in the amount of 30 units per pound. Nutrient D is present in the amount of 2.5 units per pound. The cost of Grain 2 is 36 cents per pound. For Grain 3: Nutrient A is present in the amount of 70 units per pound. Nutrient B is present in the amount of 0 units per pound. Nutrient C is present in the amount of 0 units per pound. Nutrient D is present in the amount of 10 units per pound. The cost of Grain 3 is 96 cents per pound. The minimum daily requirement for each nutrient is also listed: Nutrient A requires 110 units daily. Nutrient B requires 18 units daily. Nutrient C requires 90 units daily. Nutrient D requires 14 units daily. The manager believes that as long as a sheep receives the minimum daily amount of each nutrient, it will be healthy and produce a standard amount of wool. The manager wants to raise the sheep at minimum cost. Find the minimum cost in cents.

## CHEAP code
```python
#!/usr/bin/env python3
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: pounds of each grain (continuous, >=0)
    g1 = solver.NumVar(0, solver.infinity(), 'g1')
    g2 = solver.NumVar(0, solver.infinity(), 'g2')
    g3 = solver.NumVar(0, solver.infinity(), 'g3')

    # Nutrient constraints
    # A: 20 g1 + 30 g2 + 70 g3 >= 110
    solver.Add(20 * g1 + 30 * g2 + 70 * g3 >= 110)
    # B: 10 g1 + 10 g2 + 0  g3 >= 18
    solver.Add(10 * g1 + 10 * g2 >= 18)
    # C: 50 g1 + 30 g2 + 0  g3 >= 90
    solver.Add(50 * g1 + 30 * g2 >= 90)
    # D: 6  g1 + 2.5 g2 + 10 g3 >= 14
    solver.Add(6 * g1 + 2.5 * g2 + 10 * g3 >= 14)

    # Objective: minimize cost
    solver.Minimize(41 * g1 + 36 * g2 + 96 * g3)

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

Variables and domains  
- `x1, x2, x3` – pounds of Grain 1, 2, 3 (continuous, ≥ 0)  

Objective and direction  
- Minimize cost: `41 x1 + 36 x2 + 96 x3` (cents)  

Constraints  
- Nutrient A: `20 x1 + 30 x2 + 70 x3 ≥ 110`  
- Nutrient B: `10 x1 + 10 x2 + 0 x3 ≥ 18`  
- Nutrient C: `50 x1 + 30 x2 + 0 x3 ≥ 90`  
- Nutrient D: `6 x1 + 2.5 x2 + 10 x3 ≥ 14`  

Reported value  
- Optimal objective value in cents (or “No Best Solution” if infeasible/unbounded).  



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables
    x1 = solver.NumVar(0.0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0.0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0.0, solver.infinity(), 'x3')

    # Constraints
    solver.Add(20 * x1 + 30 * x2 + 70 * x3 >= 110)   # Nutrient A
    solver.Add(10 * x1 + 10 * x2 + 0 * x3 >= 18)     # Nutrient B
    solver.Add(50 * x1 + 30 * x2 + 0 * x3 >= 90)     # Nutrient C
    solver.Add(6 * x1 + 2.5 * x2 + 10 * x3 >= 14)    # Nutrient D

    # Objective
    solver.Minimize(41 * x1 + 36 * x2 + 96 * x3)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)
149


