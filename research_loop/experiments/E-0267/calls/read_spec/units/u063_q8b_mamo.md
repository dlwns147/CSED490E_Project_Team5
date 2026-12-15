# q8b mamo mamo_easy-234 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 25000 | CHEAP answer 55000.0 | SPEC answer NBS (status ok) | THINK right: True

## Problem
A farmer has a piece of land where he can grow Corn, Wheat, and Soybean. He must decide how many acres to dedicate to each crop in the upcoming season. Each acre of Corn, Wheat, and Soybean yields a profit of $3$, $4$, and $5$ respectively. The farmer must adhere to certain constraints due to the characteristics of the land and market conditions: - The combined acreage for Corn (multiplied by 2) and Wheat (multiplied by 3) cannot exceed 15000 acres, reflecting soil quality or irrigation limitations.- To ensure diversity in his crops, the total acreage across all three crops must be at least 8000 acres.- Additionally, the difference in acreage between Wheat and Soybean should not exceed 2000 acres as part of a risk management strategy.\nGiven these constraints and that the acreages for Corn, Wheat, and Soybean are integers due to the indivisible nature of an acre. What is the minimum total profit that he can expect from this season's harvest if he optimally allocates his land among these three crops? Provide your answer rounded to the nearest whole dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    corn = solver.IntVar(0, solver.infinity(), 'corn')
    wheat = solver.IntVar(0, solver.infinity(), 'wheat')
    soybean = solver.IntVar(0, solver.infinity(), 'soybean')

    # Objective function: maximize profit = 3*corn + 4*wheat + 5*soybean
    profit = 3 * corn + 4 * wheat + 5 * soybean
    solver.Maximize(profit)

    # Constraints
    # 1. 2*corn + 3*wheat <= 15000
    solver.Add(2 * corn + 3 * wheat <= 15000)

    # 2. corn + wheat + soybean >= 8000
    solver.Add(corn + wheat + soybean >= 8000)

    # 3. |wheat - soybean| <= 2000
    # This is equivalent to wheat - soybean <= 2000 and soybean - wheat <= 2000
    solver.Add(wheat - soybean <= 2000)
    solver.Add(soybean - wheat <= 2000)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Print the optimal profit
    print(round(solver.Objective().Value()))

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  - $ x_1 \in \mathbb{Z}^+ $: Acres of Corn  
  - $ x_2 \in \mathbb{Z}^+ $: Acres of Wheat  
  - $ x_3 \in \mathbb{Z}^+ $: Acres of Soybean  

- **Objective and direction:**  
  - Maximize profit: $ 3x_1 + 4x_2 + 5x_3 $  

- **Constraints:**  
  - $ 2x_1 + 3x_2 \leq 15000 $: Soil quality/irrigation constraint  
  - $ x_1 + x_2 + x_3 \geq 8000 $: Diversity requirement  
  - $ |x_2 - x_3| \leq 2000 $: Risk management constraint  

- **Reported value:**  
  - Maximum total profit (rounded to the nearest whole dollar)  



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x1 = solver.IntVar(0, solver.infinity(), 'Corn')
    x2 = solver.IntVar(0, solver.infinity(), 'Wheat')
    x3 = solver.IntVar(0, solver.infinity(), 'Soybean')

    # Objective: Maximize profit
    profit = 3 * x1 + 4 * x2 + 5 * x3
    solver.Maximize(profit)

    # Constraints
    # 2x1 + 3x2 <= 15000
    solver.Constraint(0, 15000).SetCoefficient(x1, 2)
    solver.Constraint(0, 15000).SetCoefficient(x2, 3)

    # x1 + x2 + x3 >= 8000
    solver.Constraint(8000, solver.infinity()).SetCoefficient(x1, 1)
    solver.Constraint(8000, solver.infinity()).SetCoefficient(x2, 1)
    solver.Constraint(8000, solver.infinity()).SetCoefficient(x3, 1)

    # |x2 - x3| <= 2000
    # This is equivalent to x2 - x3 <= 2000 and x3 - x2 <= 2000
    solver.Constraint(-solver.infinity(), 2000).SetCoefficient(x2, 1)
    solver.Constraint(-solver.infinity(), 2000).SetCoefficient(x3, -1)

    solver.Constraint(-solver.infinity(), 2000).SetCoefficient(x3, 1)
    solver.Constraint(-solver.infinity(), 2000).SetCoefficient(x2, -1)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Optimal profit: ${profit.Value():.0f}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
No Best Solution


