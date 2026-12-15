# mamo_easy-471 seed 1 (mamo) group NOT_FIXED_same_wrong
gold 120 | CHEAP answer 140.0 | THINK answer 140.0

## Problem
A sports coach is planning the allocation of weekly training hours for two groups within the team: group $X$ focuses on strength conditioning, and group $Y$ on skill development. The objective is to optimize the team's performance by minimizing the total fatigue score, which is affected by the training intensity and duration for each group. The fatigue scores associated with each hour of training are 10 for group $X$, and 20 for group $Y$.\n\nThe team has the following constraints for their weekly training schedule:\n- The combined hours of three times strength conditioning (group $X$) and twice the skill development (group $Y$) cannot exceed 60 hours, considering the available facilities and trainers.\n- To achieve a balanced training program, at least 12 hours in total must be allocated to both groups.\n- Additionally, there should not be more than an eight-hour difference between skill development (group Y) and strength conditioning (group X).\n\nGiven these conditions and aiming for whole numbers of training hours due to scheduling practicalities, what would be the minimum total fatigue score given optimal allocation of weekly training hours among these two groups?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: integer hours for each group
    x = solver.IntVar(0, solver.infinity(), 'x')  # Strength conditioning
    y = solver.IntVar(0, solver.infinity(), 'y')  # Skill development

    # Constraints
    solver.Add(3 * x + 2 * y <= 60)
    solver.Add(x + y >= 12)
    solver.Add(y - x <= 8)
    solver.Add(x - y <= 8)

    # Objective: minimize fatigue
    objective = solver.Minimize(10 * x + 20 * y)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (1871 tokens)
We need to parse the problem: We have two variables: x (hours for group X), y (hours for group Y). Objective: minimize total fatigue score: 10x + 20y? Wait they say fatigue scores associated with each hour: 10 for group X, 20 for group Y. So objective is minimize 10x + 20y.

Constraints:

- combined hours of three times strength conditioning (group X) and twice the skill development (group Y) cannot exceed 60 hours: 3x + 2y <= 60.

- At least 12 hours in total must be allocated to both groups: x + y >= 12.

- difference between skill development and strength conditioning no more than 8 hours: |y - x| <= 8. That is y - x <= 8 and x - y <= 8.

Also variables integer (whole numbers). Also maybe non-negative? Usually training hours non-negative. Should add x >= 0, y >= 0.

Goal: minimize objective.

We need to produce a Python program that sets up an OR-Tools solver (SCIP). We need to print only the optimal objective value. If infeasible or unbounded, print exactly "No Best Solution".

Edge cases: It's a bounded integer linear program, so should have optimal solution.

We need to code using pywraplp. Use solver = pywraplp.Solver.CreateSolver('SCIP').

Add variables: x = solver.IntVar(0, solver.infinity(), 'x') etc.

Constraints: 3x + 2y <= 60, x + y >= 12, y - x <= 8, x - y <= 8.

Objective: minimize 10x + 20y.

Solve.

Check status: if status == pywraplp.Solver.OPTIMAL: print objective value (solver.Objective().Value()). But they want only the optimal objective value. So print as integer? The objective will be integer. But might be decimal due to solver. Use int(round(obj)) or int(obj). Use print(int(obj)). That prints integer.

If status is pywraplp.Solver.INFEASIBLE or UNBOUNDED, print "No Best Solution".

Also note: solver may return status 4 for OPTIMAL. Use solver.OPTIMAL constant.

We need to handle potential status: solver.StatusName? But we can just use status == solver.OPTIMAL.

Also we need to print only the number. No extra spaces or newlines? Usually print adds newline. That's fine.

Let's test manually: Solve constraints.

We can also solve analytically: Let's solve quickly.

Minimize 10x + 20y subject to constraints.

We can attempt to find optimum: Since y has higher coefficient, we want to minimize y. But constraints may force y. Let's analyze.

Constraints:

1) 3x + 2y <= 60
2) x + y >= 12
3) |y - x| <= 8 => -8 <= y - x <= 8 => y <= x + 8 and x <= y + 8.

Also x>=0, y>=0.

We want to minimize 10x + 20y.

Because y has higher cost, we want small y. But we also need x + y >= 12, so if y small, x must be at least 12 - y. Also need 3x + 2y <= 60.

We can try to set y minimal.

Case y=0: Then x >=12. Check 3x <= 60 => x <=20. So x can be 12 to 20. But also |y - x| <=8: x <=8? Wait y=0 => x <= y+8 => x <=8. But x>=12, impossible. So y cannot be 0.

Try y=1: x>=11, 3x + 2 <= 60 => x <= 19.666. So x in [11,19]. Also x <= y+8 => x <=9? Wait x <= y+8 => x <=9. So impossible.

Similarly y=2: x>=10, x <= 18.666. And x <=10? Wait y+8 =10 => x <=10. So x can be 10. Check 3*10+2*2=30+4=34 <=60. Also |y-x|=8, ok. So y=2, x=10 works.

Compute objective: 10*10 + 20*2 = 100 + 40 = 140.

Check if any better.

Try y=3: x>=9, x <= 18.333. And x <=11. So x can be 9 to 11. Let's try x=9: 3*9+2*3=27+6=33 <=60. |x-y|=6 <=8. Objective: 90+60=150 >140.

x=10: objective 100+60=160. x=11: 110+60=170.

So best at y=2, x=10 gives 140.

Try y=4: x>=8, x <= 17.5, and x <=12. So x can be 8 to 12. Check x=8: 3*8+2*4=24+8=32 <=60, objective 80+80=160. x=9: 90+80=170, etc.

Try y=5: x>=7, x <= 17, x <=13. x=7: 3*7+2*5=21+10=31 <=60, objective 70+100=170. x=8: 80+100=180.

Try y=6: x>=6, x <= 16.5, x <=14. So x=6: 3*6+2*6=18+12=30 <=60, objective 60+120=180.

Try y=7: x>=5, x <= 16, x <=15. x=5: 3*5+2*7=15+14=29 <=60, objective 50+140=190.

Try y=8: x>=4, x <= 15.5, x <=16. So x=4: 12+16=28 <=60, objective 40+160=200.

Try y=9: x>=3, x <=15, x <=17. So x=3: 9+18=27 <=60, objective 30+180=210.

Try y=10: x>=2, x <=14.5, x <=18. So x=2: 6+20=26 <=60, objective 20+200=220.

Try y=11: x>=1, x <=14, x <=19. So x=1: 3+22=25 <=60, objective 10+220=230.

Try y=12: x>=0, x <=13.5, x <=20. So x=0: 0+24=24 <=60, objective 0+240=240.

But also check x <= y+8: with y=12, x <=20. So x=0 works.

Thus best objective is 140 at x=10, y=2.

Check if any other combination yields lower objective? Let's consider y=1 gave impossible. y=2 gave 140. y=0 impossible. So optimum is 140.

Thus program should output 140.

Edge: Might be multiple solutions? But objective unique.

We must print only "140".

Also note that solver may give objective 140.0. We'll cast to int.

Implement code.

Make sure to import pywraplp.

Need to create solver with SCIP.

Set integer variables.

Add constraints.

Set objective.

Solve.

Check status.

Now print.

Edge: If status is solver.OPTIMAL, print int(solver.Objective().Value()). If status is solver.INFEASIBLE or solver.UNBOUNDED, print "No Best Solution".

Also might need to check if status is solver.OPTIMAL or solver.FEASIBLE? For integer programming, solver may return OPTIMAL. But if no integer solution but feasible rational? But we require integer. But solver will return OPTIMAL if found integer solution.

If solver returns FEASIBLE but not OPTIMAL? Might be due to time limit. But we can treat FEASIBLE as optimal? But better to check for solver.OPTIMAL only. If not, print "No Best Solution".

Edge: The solver might return status 4 (OPTIMAL). So that's fine.

Also need to handle potential unbounded? Not here.

Thus code.

Let's write.

We should also set solver parameters maybe to use MIP? But default is MIP.

Set solver.parameters.max_time_in_seconds? Not needed.

Ok.

Also we need to import pywraplp.

Thus final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: hours for group X and Y (non-negative integers)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(3 * x + 2 * y <= 60)          # 3x + 2y ≤ 60
    solver.Add(x + y >= 12)                  # x + y ≥ 12
    solver.Add(y - x <= 8)                   # y - x ≤ 8
    solver.Add(x - y <= 8)                   # x - y ≤ 8

    # Objective: minimize fatigue
    solver.Minimize(10 * x + 20 * y)

    status = solver.Solve()

    if status == solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
