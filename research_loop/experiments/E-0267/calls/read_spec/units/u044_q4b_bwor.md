# q4b bwor bwor-BWOR-071 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 27.0 | CHEAP answer 28.500000000000004 | SPEC answer None (status re) | THINK right: True

## Problem
A machine tool has 5 hours of available working time per day. Producing one unit of Product A or Product B each requires 1 hour. The costs per unit are 4 yuan for A and 3 yuan for B. The selling prices of each product depend linearly on their respective output quantities, as follows: 

  $$
  \begin{array}{l}{p_{1}\,=\,12-x_{1}}\\ {p_{2}\,=\,13-2x_{2}}\end{array}
  $$  

 where $x_{1} and x_{2}$ represent the quantities produced of Product A and Product B, respectively. Question: If the machine must operate 5 hours per day, how many units of A and B should be produced to maximize total profit?

## CHEAP code
```python
import sys
import numpy as np
from scipy.optimize import minimize

# Define the problem parameters
hours_per_day = 5
cost_A = 4
cost_B = 3

# Define the price functions
def price_A(x1):
    return 12 - x1

def price_B(x2):
    return 13 - 2 * x2

# Objective function: total profit
def profit(x):
    x1, x2 = x
    revenue_A = price_A(x1) * x1
    revenue_B = price_B(x2) * x2
    cost_total = cost_A * x1 + cost_B * x2
    return revenue_A + revenue_B - cost_total

# Constraint: total hours used <= 5
def constraint_hours(x):
    return x[0] + x[1] - hours_per_day

# Set up optimization problem
# We use scipy.optimize.minimize with bounds and constraints
# Since we want to maximize profit, we minimize the negative of profit

# Bounds: x1 >= 0, x2 >= 0
bounds = [(0, None), (0, None)]

# Constraints: total hours used <= 5
constraints = [{'type': 'ineq', 'fun': constraint_hours}]

# Initial guess
x0 = [0, 0]

# Minimize negative profit
result = minimize(lambda x: -profit(x), x0, bounds=bounds, constraints=constraints)

# Check for success
if result.success:
    optimal_profit = -result.fun
    print(optimal_profit)
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  $ x_1 $: number of units of Product A produced (integer ≥ 0)  
  $ x_2 $: number of units of Product B produced (integer ≥ 0)  

- **Objective and direction:**  
  Maximize total profit:  
  $ \text{Profit} = (p_1 - 4)x_1 + (p_2 - 3)x_2 $  
  where $ p_1 = 12 - x_1 $, $ p_2 = 13 - 2x_2 $  
  Substituting:  
  $ \text{Profit} = (12 - x_1 - 4)x_1 + (13 - 2x_2 - 3)x_2 = (8 - x_1)x_1 + (10 - 2x_2)x_2 $  
  Simplifying:  
  $ \text{Profit} = 8x_1 - x_1^2 + 10x_2 - 2x_2^2 $  
  Maximize this expression.

- **Constraints:**  
  $ x_1 + x_2 \leq 5 $ (5 hours of machine time per day)  
  $ x_1 \geq 0 $, $ x_2 \geq 0 $ (non-negativity)

- **Reported value:**  
  The maximum total profit, in yuan.



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x1 = solver.NumVar(0, solver.infinity(), "x1")
    x2 = solver.NumVar(0, solver.infinity(), "x2")

    # Define the objective function
    # Profit = 8x1 - x1^2 + 10x2 - 2x2^2
    # Since this is a quadratic objective, we need to use a solver that supports quadratic programming
    # However, OR-Tools' SCIP solver does not support quadratic objectives directly.
    # Therefore, we will use CVXPY for this problem.

    # Switch to CVXPY for quadratic programming
    import cvxpy as cp

    # Define variables
    x1 = cp.Variable(integer=True, nonnegative=True)
    x2 = cp.Variable(integer=True, nonnegative=True)

    # Define the objective function
    profit = 8 * x1 - x1**2 + 10 * x2 - 2 * x2**2
    objective = cp.Maximize(profit)

    # Define the constraints
    constraints = [x1 + x2 <= 5]

    # Solve the problem
    problem = cp.Problem(objective, constraints)
    result = problem.solve()

    if result.status == cp.OPTIMAL:
        print(f"{result.objective.value()}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

=True)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/SSD/sj_nlp/venvs/sbx/lib/python3.11/site-packages/cvxpy/expressions/variable.py", line 65, in __init__
    super(Variable, self).__init__(shape, **kwargs)
TypeError: Leaf.__init__() got an unexpected keyword argument 'nonnegative'

