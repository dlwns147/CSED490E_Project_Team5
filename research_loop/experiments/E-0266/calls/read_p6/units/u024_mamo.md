# mamo_easy-524 seed 1 (mamo) group FIXED
gold 26000 | CHEAP answer NBS | THINK answer 26000.0

## Problem
In a healthcare setting, a hospital administrator is planning the allocation of weekly work hours among three groups of staff: nurses (X), doctors (Y), and administrative personnel (Z). The objective is to optimize patient care by minimizing total staffing costs. The cost per hour for each group are $\$500$ for nurses, $\$300$ for doctors, and $\$700$ for administrative personnel.\n\nThe hospital has certain constraints for their weekly schedule:\n- The combined work hours across all groups cannot exceed 100 hours due to budgetary restrictions.\n- To maintain a balanced patient care ratio, the difference in work hours between nurses and doctors must be at least 10.\n- Additionally, the difference in work hours between administrative personnel and nurses should not exceed 20 to ensure efficient operations.\n- Furthermore, there must be at least 30 more hours allocated to administrative tasks than doctor's hours to manage hospital paperwork efficiently.\n\nGiven these conditions and aiming for whole numbers of working hours due to scheduling practicalities within specified bounds for each group:\n What is the minimum total staffing cost for the hospital given an optimal allocation of weekly working hours among the three groups (X, Y, Z)? Provide the answer rounded to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: hours for nurses (X), doctors (Y), admin (Z)
    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')
    Z = solver.IntVar(0, solver.infinity(), 'Z')

    # Constraints
    solver.Add(X + Y + Z <= 100)

    # |X - Y| >= 10  ->  X - Y >= 10  or  Y - X >= 10
    solver.Add(X - Y >= 10)
    solver.Add(Y - X >= 10)

    # |Z - X| <= 20 ->  Z - X <= 20  and  X - Z <= 20
    solver.Add(Z - X <= 20)
    solver.Add(X - Z <= 20)

    # Z - Y >= 30
    solver.Add(Z - Y >= 30)

    # Objective: minimize total cost
    cost = 500 * X + 300 * Y + 700 * Z
    solver.Minimize(cost)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (1263 tokens)
We need to parse problem: minimize total cost: 500X + 300Y + 700Z. Constraints: X+Y+Z <= 100. Difference between nurses and doctors at least 10: |X-Y| >= 10? They say difference must be at least 10. Usually implies |X - Y| >= 10. But typical linear constraints: X - Y >= 10 or Y - X >= 10. However, "difference in work hours between nurses and doctors must be at least 10." Could mean absolute difference at least 10. But we need to implement as two inequalities: X - Y >= 10 OR Y - X >= 10. Mixed integer? We can model with binary variable. Similarly, difference between administrative and nurses not exceed 20: |Z - X| <= 20. So -20 <= Z - X <= 20. Third: Z >= Y + 30. Also integer hours. Additionally bounds for each group? Not specified but "within specified bounds for each group"? Maybe implicit non-negativity. They didn't give upper bounds per group except total 100. We'll assume X, Y, Z >= 0.

Goal: minimize cost.

We need integer solution. Use SCIP solver.

If infeasible, print "No Best Solution". For unbounded, but with total <=100, bounded.

We must output only objective value (rounded to nearest dollar). Since costs are integer multiples, objective will be integer. So just print integer.

We need to handle absolute difference constraints. For |X - Y| >= 10, we can use binary variable b1: if b1=0 then X - Y >= 10; if b1=1 then Y - X >= 10. Add big-M constraints: X - Y >= 10 - M*b1; Y - X >= 10 - M*(1-b1). Where M large enough: 100. Since X, Y <= 100, difference max 100. Use M=200.

For |Z - X| <= 20: two inequalities: Z - X <= 20; X - Z <= 20.

Also Z >= Y + 30.

We also need integer bounds: X, Y, Z >=0 integer.

Let's write code.

Edge: solver may return infeasible; then print message.

Let's produce code.

Testing: Let's attempt to solve manually: We want minimize cost: nurses cost 500, doctors 300, admin 700. So doctors cheapest. But constraints require Z >= Y+30, and total <=100. Also |Z - X| <=20, |X - Y| >=10.

Given doctors cheap, we want as many doctors as possible, but Z must be at least Y+30, so admin > doctors. Admin expensive, so we want minimal admin. Since Z >= Y+30, admin cost high, so we might reduce Y to reduce Z. But Y also cheap relative to admin. But we also have |X - Y| >=10. And |Z - X| <=20. So we need to choose X, Y, Z integers.

Let's attempt to find optimum manually to confirm.

Let Y be some value. Then Z >= Y+30. Also X must satisfy |X - Y| >=10 and |Z - X| <=20.

We can attempt to minimize cost: cost = 500X + 300Y + 700Z.

Since Z high cost, we want Z minimal. Since Z >= Y+30, minimal Z = Y+30. Then we have X close to Z within 20: |Z - X| <=20 => X between Z-20 and Z+20. Also |X - Y| >=10.

Let's search small Y.

Let Y=0: Z>=30. Choose Z=30 minimal. Then X between 10 and 50 (since Z-20=10). Also |X - Y|>=10 => X>=10. So X can be 10 to 50. Choose X minimal cost: cost=500X+300*0+700*30 = 500X+21000. Minimizing X => X=10 => cost=5000+21000=26000.

Check total hours: X+Y+Z=10+0+30=40 <=100 OK.

Now Y=1: Z>=31. Choose Z=31. X between 11 and 51. |X - Y|>=10 => X>=11. So X=11. Cost=500*11+300*1+700*31=5500+300+21700=27700. More.

Y=2: Z=32, X between 12 and 52, X>=12 => X=12. Cost=6000+600+22400=29000.

So Y=0 seems best so far.

But we need |X - Y|>=10. For Y=0, X=10 satisfies. Good.

But maybe Y negative? No non-negative.

Thus optimum likely Y=0, X=10, Z=30. Check constraints: X+Y+Z=40 <=100. |X-Y|=10>=10. |Z-X|=20 <=20. Z>=Y+30 =>30>=30 OK.

Cost 26000.

But can we reduce cost further by increasing Y? But Y cheaper, but increases Z as well (since Z>=Y+30). Let's test Y=5: Z=35, X between 15 and 55, X>=15 => X=15. Cost=7500+1500+24500=33500 >26000.

So Y=0 seems best.

But is there possibility with Y=0 but different X? X=10 is minimal. X cannot be less due to |X-Y|>=10. So optimum 26000.

Thus output 26000.

Let's implement solver to verify.

Edge: big M for binary variable: M=200.

Let's code.

Note: we need to print objective value or "No Best Solution". For infeasible, solver status.

Let's produce final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: hours for nurses (X), doctors (Y), admin (Z)
    X = solver.IntVar(0.0, solver.infinity(), 'X')
    Y = solver.IntVar(0.0, solver.infinity(), 'Y')
    Z = solver.IntVar(0.0, solver.infinity(), 'Z')

    # Objective: minimize cost
    solver.Minimize(500.0 * X + 300.0 * Y + 700.0 * Z)

    # Constraint: total hours <= 100
    solver.Add(X + Y + Z <= 100)

    # Constraint: |Z - X| <= 20  ->  Z - X <= 20  and  X - Z <= 20
    solver.Add(Z - X <= 20)
    solver.Add(X - Z <= 20)

    # Constraint: Z >= Y + 30
    solver.Add(Z >= Y + 30)

    # Constraint: |X - Y| >= 10
    # Introduce binary variable to model the absolute value
    b = solver.IntVar(0, 1, 'b')  # 0 -> X - Y >= 10, 1 -> Y - X >= 10
    M = 200  # big enough upper bound
    solver.Add(X - Y >= 10 - M * b)
    solver.Add(Y - X >= 10 - M * (1 - b))

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value rounded to nearest dollar
        print(int(round(solver.Objective().Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```
