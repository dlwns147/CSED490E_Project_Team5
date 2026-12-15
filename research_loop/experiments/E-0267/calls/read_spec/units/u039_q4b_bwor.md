# q4b bwor bwor-BWOR-017 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 300.0 | CHEAP answer -450.0 | SPEC answer None (status re) | THINK right: False

## Problem
There are three types of resources used to produce three types of products. The available amount of each resource, the variable cost and selling price per unit of each product, the unit consumption of resources, and the fixed costs of organizing production for each product are shown in Table 5-6. A production plan is to be formulated to maximize total profit.

\begin{table}[h]
    \centering
    \caption{Table 5-6: Production Planning Data}
    \renewcommand{\arraystretch}{1.2}
    \begin{tabular}{c|ccc|c}
        \toprule
        Unit Consumption & \multicolumn{3}{c|}{Product} & Resource Amount \\
        \cmidrule(lr){2-4}
        Resource & I & II & III & \\
        \midrule
        A & 2 & 4 & 8 & 500 \\
        B & 2 & 3 & 4 & 300 \\
        C & 1 & 2 & 3 & 100 \\
        \midrule
        Variable cost per unit & 4 & 5 & 6 & \\
        Fixed cost & 100 & 150 & 200 & \\
        Selling price per unit & 8 & 10 & 12 & \\
        \bottomrule
    \end{tabular}
\end{table}

## CHEAP code
```python
import ortools.linear_solver.pywraplp as pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x1 = solver.NumVar(0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0, solver.infinity(), 'x3')

    # Objective function: maximize profit
    # Profit = (Selling price - Variable cost) * quantity - Fixed cost
    profit_per_unit = [
        (8 - 4) - 100,  # Product 1
        (10 - 5) - 150, # Product 2
        (12 - 6) - 200  # Product 3
    ]

    solver.Add(profit_per_unit[0] * x1 + profit_per_unit[1] * x2 + profit_per_unit[2] * x3 >= 0)

    # Resource constraints
    # Resource A: 2x1 + 2x2 + 1x3 <= 500
    solver.Add(2 * x1 + 2 * x2 + 1 * x3 <= 500)
    # Resource B: 4x1 + 3x2 + 2x3 <= 300
    solver.Add(4 * x1 + 3 * x2 + 2 * x3 <= 300)
    # Resource C: 8x1 + 4x2 + 3x3 <= 100
    solver.Add(8 * x1 + 4 * x2 + 3 * x3 <= 100)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_profit = (8 - 4) * x1.solution_value() + (10 - 5) * x2.solution_value() + (12 - 6) * x3.solution_value() - 100 - 150 - 200
        print(f"{total_profit:.2f}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  Let $ x_1, x_2, x_3 $ be the number of units produced of products I, II, and III respectively. All variables are non-negative real numbers ($ x_i \geq 0 $).

- **Objective and direction:**  
  Maximize total profit:  
  $$
  \text{Maximize } Z = (8 - 4 - 100)x_1 + (10 - 5 - 150)x_2 + (12 - 6 - 200)x_3
  $$
  Simplified:  
  $$
  Z = (0)x_1 + (-145)x_2 + (-194)x_3
  $$
  Direction: Maximize.

- **Constraints:**  
  Resource A: $ 2x_1 + 2x_2 + 1x_3 \leq 500 $  
  Resource B: $ 4x_1 + 3x_2 + 2x_3 \leq 300 $  
  Resource C: $ 8x_1 + 4x_2 + 3x_3 \leq 100 $  
  All variables $ x_1, x_2, x_3 \geq 0 $.

- **Reported value:**  
  The maximum total profit (objective value) is to be reported.



## SPEC code
```python
import google ortools
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x1 = solver.NumVar(0, solver.infinity(), 'x1')
x2 = solver.NumVar(0, solver.infinity(), 'x2')
x3 = solver.NumVar(0, solver.infinity(), 'x3')

# Define objective function
objective = solver.Objective()
objective.SetCoefficient(x1, 0)
objective.SetCoefficient(x2, -145)
objective.SetCoefficient(x3, -194)
objective.SetMaximization()

# Resource A constraint: 2x1 + 2x2 + 1x3 <= 500
constraint_A = solver.Constraint(0, 500)
constraint_A.SetCoefficient(x1, 2)
constraint_A.SetCoefficient(x2, 2)
constraint_A.SetCoefficient(x3, 1)

# Resource B constraint: 4x1 + 3x2 + 2x3 <= 300
constraint_B = solver.Constraint(0, 300)
constraint_B.SetCoefficient(x1, 4)
constraint_B.SetCoefficient(x2, 3)
constraint_B.SetCoefficient(x3, 2)

# Resource C constraint: 8x1 + 4x2 + 3x3 <= 100
constraint_C = solver.Constraint(0, 100)
constraint_C.SetCoefficient(x1, 8)
constraint_C.SetCoefficient(x2, 4)
constraint_C.SetCoefficient(x3, 3)

# Solve the problem
status = solver.Solve()

# Check for solution status
if status == solver.OPTIMAL:
    print(f"Optimal objective value: {objective.Value()}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

  File "/tmp/sbx_1_x21c6w/main.py", line 1
    import google ortools
                  ^^^^^^^
SyntaxError: invalid syntax

