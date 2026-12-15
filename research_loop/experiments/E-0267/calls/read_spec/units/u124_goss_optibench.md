# goss optibench optibench-138 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 36.0 | CHEAP answer 36.0 | SPEC answer None (status re) | THINK right: True

## Problem
A bubble tea shop sells mango and lychee bubble tea. Each mango bubble tea requires 4 units of mango juice and 8 units of tea. Each lychee bubble tea requires 6 units of lychee juice and 6 units of tea. The shop has available 2000 units of mango juice and 3000 units of lychee juice. At least 40% of the bubble teas made must be lychee flavored. However, mango bubble tea sells better and thus the number of mango bubble teas made must be large than the number of lychee bubble teas made. How many of each bubble tea flavor should be made to minimize the total amount of tea needed?

## CHEAP code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Variables: number of mango (x) and lychee (y) bubble teas
    x = model.NewIntVar(0, 500, 'mango')
    y = model.NewIntVar(0, 500, 'lychee')

    # Constraints
    model.Add(4 * x <= 2000)          # mango juice limit
    model.Add(6 * y <= 3000)          # lychee juice limit
    model.Add(y * 10 >= 4 * (x + y))  # at least 40% lychee -> 10y >= 4(x+y)
    model.Add(x > y)                  # more mango than lychee

    # Objective: minimize total tea
    model.Minimize(8 * x + 6 * y)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x\) – number of mango bubble teas, integer \(\ge 0\)  
  \(y\) – number of lychee bubble teas, integer \(\ge 0\)

- **Objective and direction**  
  Minimize total tea used: \(\min \; 8x + 6y\)

- **Constraints**  
  1. Mango juice: \(4x \le 2000\)  
  2. Lychee juice: \(6y \le 3000\)  
  3. At least 40 % lychee: \(y \ge 0.4(x+y)\)  
  4. Mango > Lychee: \(x > y\)

- **Reported value**  
  Optimal value of the objective function (total tea units).



## SPEC code
```python
import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()
    x = model.NewIntVar(0, 500, 'mango')
    y = model.NewIntVar(0, 500, 'lychee')

    # Constraints
    model.Add(4 * x <= 2000)
    model.Add(6 * y <= 3000)
    model.Add(y >= 0.4 * (x + y))
    model.Add(x > y)

    # Objective: minimize total tea
    model.Minimize(8 * x + 6 * y)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

main()
  File "/tmp/sbx_ilvc20x0/main.py", line 12, in main
    model.Add(y >= 0.4 * (x + y))
              ^^^^^^^^^^^^^^^^^^
TypeError: Linear constraints only accept integer values and coefficients: lychee(0..500) and FloatAffine(expr=SumArray(mango(0..500), lychee(0..500)), coeff=0.4, offset=0)

