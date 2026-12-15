# q4b mamo mamo_easy-270 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 130000 | CHEAP answer 130000.0 | SPEC answer None (status re) | THINK right: False

## Problem
A human resources manager is planning the distribution of new hires across three different departments: $X$, $Y$, and $Z$. Each department corresponds to a specific function in the company, such as sales, marketing, or product development. The cost of hiring an employee for each department differs due to varying salary levels, training requirements, and recruitment expenses. Specifically, it costs \$5000 to hire an employee for department X, \$6000 for department Y, and \$7000 for department Z.\n\nThe total number of new hires cannot exceed 100 due to budget constraints. Moreover, there are strategic priorities that necessitate certain staffing ratios between the departments:\n- The number of employees in department X must be at least 10 more than twice the number of employees in department Y.- The number of employees in department Y must be at least 5 more than those in department Z.\n\nAdditionally, there are capacity limits on how many new hires each department can accommodate:- Department X can hire up to 50 employees.- Department Y can hire up to 30 employees.- Department Z can hire up to 20 employees.\n\nGiven these conditions and aiming for whole numbers of new hires due to practicalities related to individual employment contracts (employees cannot be hired fractionally), what is the minimum total cost required for this hiring plan? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Variables: number of employees in each department
    x = solver.NumVar(0, 50, "X")
    y = solver.NumVar(0, 30, "Y")
    z = solver.NumVar(0, 20, "Z")

    # Objective: minimize total cost
    cost_x = 5000
    cost_y = 6000
    cost_z = 7000
    objective = cost_x * x + cost_y * y + cost_z * z
    solver.Minimize(objective)

    # Constraints
    # 1. Total number of new hires cannot exceed 100
    solver.Add(x + y + z <= 100)

    # 2. X >= 2Y + 10
    solver.Add(x >= 2 * y + 10)

    # 3. Y >= Z + 5
    solver.Add(y >= z + 5)

    # 4. Capacity limits
    solver.Add(x <= 50)
    solver.Add(y <= 30)
    solver.Add(z <= 20)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of employees in department X (integer, $ 0 \leq x \leq 50 $)
  - $ y $: Number of employees in department Y (integer, $ 0 \leq y \leq 30 $)
  - $ z $: Number of employees in department Z (integer, $ 0 \leq z \leq 20 $)

- **Objective and direction:**
  - Minimize total cost: $ 5000x + 6000y + 7000z $
  - Direction: Minimize

- **Constraints:**
  - Total new hires: $ x + y + z \leq 100 $
  - X at least 10 more than twice Y: $ x \geq 2y + 10 $
  - Y at least 5 more than Z: $ y \geq z + 5 $
  - Capacity limits:
    - $ x \leq 50 $
    - $ y \leq 30 $
    - $ z \leq 20 $

- **Reported value:**
  - Minimum total cost in dollars



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Create variables
    x = solver.NumVar(0, 50, 'x')
    y = solver.NumVar(0, 30, 'y')
    z = solver.NumVar(0, 20, 'z')

    # Objective: minimize cost
    cost = 5000 * x + 6000 * y + 7000 * z
    solver.Minimize(cost)

    # Constraints
    # Total new hires <= 100
    solver.Add(x + y + z <= 100)

    # x >= 2y + 10
    solver.Add(x >= 2 * y + 10)

    # y >= z + 5
    solver.Add(y >= z + 5)

    # Solve
    status = solver.Solve()

    if status == solver.OPTIMAL:
        total_cost = int(round(cost.SolutionValue()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

l6020elf/main.py", line 39, in <module>
    main()
  File "/tmp/sbx_l6020elf/main.py", line 33, in main
    total_cost = int(round(cost.SolutionValue()))
                           ^^^^^^^^^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'SolutionValue'. Did you mean: 'solution_value'?

