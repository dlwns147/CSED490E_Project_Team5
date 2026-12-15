# goss mamo mamo_easy-234 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 25000 | CHEAP answer 25000.0 | SPEC answer 55000.0 (status ok) | THINK right: True

## Problem
A farmer has a piece of land where he can grow Corn, Wheat, and Soybean. He must decide how many acres to dedicate to each crop in the upcoming season. Each acre of Corn, Wheat, and Soybean yields a profit of $3$, $4$, and $5$ respectively. The farmer must adhere to certain constraints due to the characteristics of the land and market conditions: - The combined acreage for Corn (multiplied by 2) and Wheat (multiplied by 3) cannot exceed 15000 acres, reflecting soil quality or irrigation limitations.- To ensure diversity in his crops, the total acreage across all three crops must be at least 8000 acres.- Additionally, the difference in acreage between Wheat and Soybean should not exceed 2000 acres as part of a risk management strategy.\nGiven these constraints and that the acreages for Corn, Wheat, and Soybean are integers due to the indivisible nature of an acre. What is the minimum total profit that he can expect from this season's harvest if he optimally allocates his land among these three crops? Provide your answer rounded to the nearest whole dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: acres for Corn, Wheat, Soybean (integers)
    C = solver.IntVar(0, solver.infinity(), 'C')
    W = solver.IntVar(0, solver.infinity(), 'W')
    S = solver.IntVar(0, solver.infinity(), 'S')

    # Constraints
    solver.Add(2 * C + 3 * W <= 15000)
    solver.Add(C + W + S >= 8000)
    solver.Add(W - S <= 2000)
    solver.Add(S - W <= 2000)

    # Objective: minimize total profit (3C + 4W + 5S)
    profit = solver.Objective()
    profit.SetCoefficient(C, 3)
    profit.SetCoefficient(W, 4)
    profit.SetCoefficient(S, 5)
    profit.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(profit.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- Variables: \(c, w, s \in \mathbb{Z}_{\ge 0}\) – acres of Corn, Wheat, Soybean  
- Objective: maximize \(3c + 4w + 5s\) (profit in dollars)  
- Constraints:  
  - \(2c + 3w \le 15000\)  
  - \(c + w + s \ge 8000\)  
  - \(|w - s| \le 2000\)  
- Reported value: maximum total profit (rounded to the nearest whole dollar)



## SPEC code
```python
from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# Decision variables: acres for Corn (c), Wheat (w), Soybean (s)
c = solver.IntVar(0, solver.infinity(), 'c')
w = solver.IntVar(0, solver.infinity(), 'w')
s = solver.IntVar(0, solver.infinity(), 's')

# Constraints
solver.Add(2 * c + 3 * w <= 15000)
solver.Add(c + w + s >= 8000)
solver.Add(w - s <= 2000)
solver.Add(s - w <= 2000)

# Objective: maximize profit
profit = solver.Objective()
profit.SetCoefficient(c, 3)
profit.SetCoefficient(w, 4)
profit.SetCoefficient(s, 5)
profit.SetMaximization()

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(round(profit.Value())))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)
55000


