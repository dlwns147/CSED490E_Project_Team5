# optibench-288 seed 3 (optibench) group NOT_FIXED_same_wrong
gold 0.0 | CHEAP answer 14.0 | THINK answer 14.0

## Problem
A candy company is making peach flavored candy and cherry flavored candy. Each pack of peach flavored candy requires 3 units of peach flavoring and 5 units of special syrup. Each pack of cherry flavored candy requires 5 units of cherry flavoring and 4 units of special syrup. The company has available 3000 units of peach flavoring and 4000 units of cherry flavoring. Peach candy is much more popular and thus the number of peach candy packs must be larger than the number of cherry candy packs. In addition, at least 30% of the pack must be cherry flavored. How many of each should be made to minimize the total amount of special syrup used?

## CHEAP code (no reasoning)
```python
# -*- coding: utf-8 -*-
"""
Solve the candy production problem with CP‑SAT (Google OR‑Tools).
"""

from ortools.sat.python import cp_model
import sys

def main():
    model = cp_model.CpModel()

    # Decision variables: number of peach and cherry packs (integers)
    x = model.NewIntVar(0, 3000 // 3, 'peach_packs')
    y = model.NewIntVar(0, 4000 // 5, 'cherry_packs')

    # Resource constraints
    model.Add(3 * x <= 3000)   # peach flavoring
    model.Add(5 * y <= 4000)   # cherry flavoring

    # Popularity constraint: peach packs must be more than cherry packs
    model.Add(x > y)

    # At least 30% of the packs must be cherry flavored
    # y / (x + y) >= 0.3  ->  10*y >= 3*(x + y)
    # Multiply both sides by 10 to avoid fractions
    model.Add(10 * y >= 3 * (x + y))

    # Objective: minimize total special syrup used
    # 5 units per peach pack, 4 units per cherry pack
    syrup = 5 * x + 4 * y
    model.Minimize(syrup)

    # Solve the model
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        # Print only the optimal objective value
        print(solver.Value(syrup))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (590 tokens)
We need to formulate LP. Variables: x=peach packs, y=cherry packs. Constraints:

peach flavor: 3x <= 3000 => x <= 1000

cherry flavor: 5y <= 4000 => y <= 800

x > y (strict). In LP, we can use x >= y+1? But integer? They didn't say integer. But packs presumably integer. Could be integer. Use integer programming. Also at least 30% of pack must be cherry flavored. Wait: "at least 30% of the pack must be cherry flavored." Does that refer to each pack? Maybe each pack is a mix? But they said peach candy and cherry candy separately. The constraint might mean that at least 30% of the total candy produced must be cherry flavored. So 0.3*(x+y) <= y? Actually at least 30% of the pack must be cherry flavored. This phrase ambiguous. Could be each pack must be at least 30% cherry. But each pack is either peach or cherry, not mix. So maybe they mean that at least 30% of the total packs must be cherry. So y/(x+y) >= 0.3 => y >= 0.3(x+y) => y >= 0.3x + 0.3y => 0.7y >= 0.3x => y >= (3/7)x ≈ 0.4286x. So y >= 0.4286 x. Alternatively, could mean at least 30% of the total packs must be cherry, same.

We'll implement constraint y >= 0.3*(x+y). Solve LP. Objective minimize total special syrup: 5x + 4y. Variables integer? Use CP-SAT or OR-Tools linear solver with integer. Use OR-Tools CP-SAT because easier. Use solver.Add(x >= 0). But need integer. Use solver.IntVar.

Constraints:

x <= 1000
y <= 800
x >= y + 1 (since must be larger)
y >= 3*x/7? Actually from 0.3. We'll use inequality: 10*y >= 3*(x+y) *? Wait 0.3 = 3/10. So y >= 0.3(x+y) -> y >= 0.3x + 0.3y -> 0.7y >= 0.3x -> 7y >= 3x. So constraint: 7*y >= 3*x. integer.

Objective: minimize 5*x + 4*y.

Now we need to print objective value. If no solution, print "No Best Solution".

Implement with cp-sat. We'll set integer variables. Solve. If solution found, print objective value. else print message.

Let's code.

## THINK code
```python
#!/usr/bin/env python3
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of peach and cherry packs (integers)
    x = model.NewIntVar(0, 1000, 'peach')
    y = model.NewIntVar(0, 800, 'cherry')

    # Constraints
    model.Add(x >= y + 1)          # peach packs must be larger than cherry packs
    model.Add(7 * y >= 3 * x)       # at least 30% of the total packs must be cherry

    # Objective: minimize total special syrup used
    total_syrup = model.NewIntVar(0, 5 * 1000 + 4 * 800, 'total_syrup')
    model.Add(total_syrup == 5 * x + 4 * y)
    model.Minimize(total_syrup)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.Value(total_syrup))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
