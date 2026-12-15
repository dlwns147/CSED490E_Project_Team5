# goss mamo mamo_easy-308 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 2000000 | CHEAP answer 2000000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A military operation requires the allocation of resources across three types of units: $X$, $Y$, and $Z$. The total number of units that can be deployed cannot exceed 10000 due to logistical constraints. To achieve a strategic objective, the combined effectiveness of these units, calculated as 5 times the number of X units plus 3 times the number of Y units plus 7 times the number of Z units, must be at least 20000. Additionally, there are two more tactical considerations in this planning process: firstly, the number of X units should not be less than that of Y; secondly, the number of Z units should not exceed that of Y.\n\nEach unit type incurs different costs: each unit from X costs \$500, from Y costs \$300 and from Z costs \$700. The objective is to minimize these total deployment costs while ensuring all other conditions are met and considering that only whole numbers of each unit can be deployed due to their indivisible nature.\n\nWhat is the minimum total cost for this military operation? Please provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: x, y, z (integer)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 10000)
    solver.Add(5 * x + 3 * y + 7 * z >= 20000)
    solver.Add(x >= y)
    solver.Add(z <= y)

    # Objective: minimize cost
    solver.Minimize(500 * x + 300 * y + 700 * z)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Objective value is already an integer (costs are integer)
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x, y, z \in \mathbb{Z}_{\ge 0}\) (number of X, Y, Z units)

- **Objective and direction**  
  Minimize \(C = 500x + 300y + 700z\) (total deployment cost)

- **Constraints**  
  1. \(x + y + z \le 10000\) (maximum units)  
  2. \(5x + 3y + 7z \ge 20000\) (required effectiveness)  
  3. \(x \ge y\) ( X units not less than Y )  
  4. \(z \le y\) ( Z units not more than Y )

- **Reported value**  
  Optimal objective value \(C^*\) (rounded to the nearest dollar)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Constraints
    solver.Add(x + y + z <= 10000)
    solver.Add(5 * x + 3 * y + 7 * z >= 20000)
    solver.Add(x >= y)
    solver.Add(z <= y)

    # Objective
    cost = 500 * x + 300 * y + 700 * z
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
  File "/tmp/sbx_74s81drs/main.py", line 30, in <module>
    main()
  File "/tmp/sbx_74s81drs/main.py", line 25, in main
    print(int(round(cost.Value())))
                    ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

