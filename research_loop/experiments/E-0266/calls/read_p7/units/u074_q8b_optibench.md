# q8b optibench-82 seed 3 (optibench) group NOT_FIXED_same_wrong
gold 2.0 | CHEAP answer 22.0 | THINK answer 22.0

## Problem
The number of employees needed in a post office varies depending on the day of the week, as listed as Monday 15, Tuesday 13, Wednesday 15, Thursday 18, Friday 14, Saturday 16 and Sunday 10. Employees work five consecutive days and have the next two days off. It becomes necessary to organize groups of employees to work in different shifts, so that the number of employees required is satisfied every day of the week. The objective is to employ the minimum number of workers.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    # Number of employees needed each day
    demand = [15, 13, 15, 18, 14, 16, 10]  # Monday to Sunday

    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Number of days in a week
    num_days = len(demand)

    # Variables: x[i] = number of workers starting on day i
    x = [solver.IntVar(0, solver.infinity(), f'x_{i}') for i in range(num_days)]

    # Constraints: For each day, the sum of workers working that day must be at least the demand
    for day in range(num_days):
        # Workers who start on day (day - 2) mod num_days, (day - 1) mod num_days, day, (day + 1) mod num_days, (day + 2) mod num_days
        # are working on day
        total_workers = 0
        for shift in range(5):
            start_day = (day - shift) % num_days
            total_workers += x[start_day]
        constraint = solver.Constraint(demand[day], solver.infinity())
        constraint.SetCoefficient(x[day], 1)
        for shift in range(1, 5):
            start_day = (day - shift) % num_days
            constraint.SetCoefficient(x[start_day], 1)

    # Objective: minimize total number of workers
    objective = solver.Objective()
    for i in range(num_days):
        objective.SetCoefficient(x[i], 1)
    objective.SetMinimization()

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(int(solver.Objective().Value()))

if __name__ == '__main__':
    main()

```

## THINK reasoning (6811 tokens)
Okay, let's see. I need to solve this problem where a post office has varying employee needs each day, and employees work five consecutive days with two days off. The goal is to find the minimum number of workers required. Hmm. 

So, the problem is about scheduling workers such that each day's required number of workers is met, and each worker works five consecutive days, then takes two days off. The challenge is to model this as an optimization problem and find the minimum total workers.

First, I need to think about how to model this. Let me think. Each worker has a 7-day work schedule. Since they work 5 consecutive days and then take two days off, their schedule repeats every 7 days. But since the problem is for a week, maybe we can model their shifts in a way that covers the entire week.

Wait, the key is that each worker's shift is 5 days, and their two days off are consecutive. For example, a worker could start on Monday and work Mon-Fri, then have Sat and Sun off. Or start on Tuesday, work Tue-Sat, then have Sun and Mon off. Wait, but the problem says that the two days off are consecutive. So the two days off are consecutive, but the five days worked are consecutive. So the worker's shift is 5 days, followed by two days off. So the possible shifts are determined by the starting day. For example, if a worker starts on day i, they work days i, i+1, i+2, i+3, i+4, then days i+5 and i+6 are off. Wait, but the days are cyclic. Wait, the days are Monday to Sunday, so if a worker starts on Saturday, their work days are Sat, Sun, Mon, Tue, Wed, then the two days off would be Thu and Fri? Wait, no. Wait, the five consecutive days, then the next two days off. So for example, if a worker starts on Monday, they work Mon-Fri (days 0-4?), then have Sat and Sun off. If they start on Tuesday, they work Tue-Sat (days 1-5?), then have Sun and Mon off. So each worker's shift is determined by their starting day. 

So there are seven possible shifts, each starting on a different day. For each day of the week, the number of workers required is given. The problem is to determine how many workers are assigned to each shift (i.e., how many start on each day) so that the total number of workers working on each day meets or exceeds the required number. And we want to minimize the total number of workers.

So, the variables here are the number of workers assigned to each shift. Let's denote x_i as the number of workers starting on day i (where i ranges from 0 to 6, representing Monday to Sunday). Then, for each day of the week, the total number of workers working that day is the sum of the x_j where j is such that the shift starting on day j covers that day.

For example, for Monday (day 0), the workers who start on day 0 (Mon) work Mon-Fri, so they cover Monday. Also, workers starting on day 6 (Sunday) would work Sun, Mon, Tue, Wed, Thu (since 6+4=10, mod 7 is 3, so days 6, 0, 1, 2, 3. Wait, maybe I need to model the days as 0-6 for Monday to Sunday. So for a worker starting on day i, their work days are i, i+1, i+2, i+3, i+4 (mod 7). So for each day d, the workers who are working on day d are those whose shift starts on day (d - k) mod 7, where k is 0 to 4. Wait, no. Let me think again. For each day d, which shifts include day d in their work schedule?

A worker starting on day s works days s, s+1, s+2, s+3, s+4. So for day d, any worker whose shift starts on s such that s ≤ d ≤ s+4. But since the days are cyclic, we need to consider modulo 7. So for example, if d is Monday (0), then shifts that include day 0 are shifts starting on days 0 (Mon-Fri), 6 (Sun, Mon, Tue, Wed, Thu), 5 (Fri, Sat, Sun, Mon, Tue), 4 (Thu, Fri, Sat, Sun, Mon), and 3 (Wed, Thu, Fri, Sat, Sun). Wait, no. Wait, for a worker starting on day s, their work days are s, s+1, s+2, s+3, s+4. So for each day d, the workers starting on day s such that s ≤ d ≤ s+4. But since it's cyclic, we need to check for all possible s where d is in that range. Alternatively, for each day d, the shifts that include d in their work days are the shifts that start on days (d - 4) mod 7, (d - 3) mod 7, (d - 2) mod 7, (d - 1) mod 7, and d mod 7. Because the worker's shift covers 5 days, so for day d, the possible starting days are the previous 4 days plus the current day. For example, for day 0 (Monday), the workers who start on day 0 (Mon), day 6 (Sun), day 5 (Fri), day 4 (Thu), and day 3 (Wed) would have their shifts covering Monday. Because:

- Starting on day 3 (Wed): work days are Wed, Thu, Fri, Sat, Sun. So Monday is not covered. Wait, no. Wait, if a worker starts on day 3 (Wednesday), their work days are Wed, Thu, Fri, Sat, Sun. So Monday is not part of their schedule. Wait, so how do we get shifts that cover day d?

Wait, perhaps I need to think differently. For each day d, the workers who are working on that day are those who have a shift that includes d in their 5 consecutive days. So, for a given d, the shifts that start on days (d - 4), (d - 3), (d - 2), (d - 1), d, but adjusted for modulo 7. For example, for day 0 (Monday):

- Starting on day (0 - 4) = -4 mod 7 is 3 (Wednesday). Wait, no. Wait, if a worker starts on day s, then their work days are s, s+1, s+2, s+3, s+4. So for day d to be covered, d must be in that range. So for each day d, the possible starting days are s where s ≤ d ≤ s +4. Since the days are modulo 7, this is equivalent to s being in the range [d -4, d], but adjusted for modulo 7.

Alternatively, for each day d, the shifts that cover it are those starting on days (d - 4), (d - 3), (d - 2), (d - 1), d, but taking modulo 7. Wait, but let's take an example. Suppose d is Monday (0). The shifts that cover Monday would be:

- Shifts starting on day 0 (Mon-Fri): covers Monday.
- Shifts starting on day 6 (Sun, Mon, Tue, Wed, Thu): covers Monday.
- Shifts starting on day 5 (Fri, Sat, Sun, Mon, Tue): covers Monday.
- Shifts starting on day 4 (Thu, Fri, Sat, Sun, Mon): covers Monday.
- Shifts starting on day 3 (Wed, Thu, Fri, Sat, Sun): does not cover Monday. Wait, no. Wait, if a worker starts on day 3 (Wednesday), their work days are Wed, Thu, Fri, Sat, Sun. So Monday is not covered. So that's not included. So why did I think that?

Wait, perhaps the correct way is that for day d, the shifts that include d in their work days are those shifts that start on days s where s ≤ d ≤ s + 4 (mod 7). But how to find these s values?

Alternatively, for each day d, the shifts that include d are those starting on days s where (s + 4) >= d and s <= d. Wait, but that's not correct for the cyclic case. Let me think of it as a circular arrangement.

Another approach: For each day d, the shifts that include d are those starting on days d - 4, d - 3, d - 2, d - 1, and d. But since the days are modulo 7, we can compute each of these.

Let me take d = 0 (Monday):

- d - 4 = 0 - 4 = -4 mod 7 = 3 (Wednesday)
- d - 3 = -3 mod 7 = 4 (Thursday)
- d - 2 = -2 mod 7 = 5 (Friday)
- d - 1 = -1 mod 7 = 6 (Saturday)
- d = 0 (Monday)

So for Monday, the shifts that include it are those starting on days 3, 4, 5, 6, and 0. Wait, but a worker starting on day 3 (Wednesday) works Wed, Thu, Fri, Sat, Sun. So Monday is not covered. Wait, this seems conflicting. What's wrong here?

Ah, here's the mistake. The calculation for s is supposed to be such that s ≤ d ≤ s +4. But when working modulo 7, this isn't straightforward. Let me think again.

Suppose the days are numbered 0 (Mon) to 6 (Sun). For a worker starting on day s, their work days are s, s+1, s+2, s+3, s+4. So for day d to be in this range, it must satisfy s ≤ d ≤ s+4, or s + 4 >= d and s <= d. But since days are modulo 7, the actual condition is that d is in the set {s, s+1, s+2, s+3, s+4} mod 7. 

So for day d, the shifts that cover it are the shifts that start on day s such that (d - s) mod 7 is between 0 and 4. Because if (d - s) is between 0 and 4, then d is in the worker's work days.

So for each day d, the shifts that include it are those starting on s where (d - s) mod 7 is in {0,1,2,3,4}. So for each d, the possible s values are d - 0, d - 1, d - 2, d - 3, d -4 mod 7. 

Wait, that makes sense. So for example, if d is Monday (0), then s can be:

s = 0: (0 - 0) mod 7 = 0 → included.
s = 0 - 1 = -1 mod 7 = 6 → (0 - 6) mod 7 = ( -6) mod7 = 1 → which is between 0 and 4. So yes, s=6 is included. Similarly, s=0-2= -2 mod7=5 → (0-5)= -5 mod7= 2 → included. s=0-3= -3 mod7=4 → (0-4)= -4 mod7=3 → included. s=0-4= -4 mod7=3 → (0-3)= -3 mod7=4 → included. 

So for day d=0, the s values are 0,6,5,4,3. 

So the workers starting on days 3,4,5,6,0 would be working on day 0. 

Let me check for s=3 (Wednesday). The work days are 3,4,5,6,0. So day 0 (Monday) is included. Yes. So that's correct. 

Similarly, for s=4 (Thursday), work days are 4,5,6,0,1 → includes day 0 (Monday). 

So for day 0, the shifts that include it are the ones starting on day 0, 3, 4,5,6. 

So for each day, the workers contributing to that day's requirement are the ones starting on those s values. 

So the problem becomes: find x_0, x_1, ..., x_6 (number of workers starting on each day) such that for each day d, the sum of x_s for s in the set of s that include d in their work days is >= required[d]. 

The objective is to minimize the total number of workers, which is sum(x_i for i in 0..6).

So now, the problem is a linear programming problem with variables x_0 to x_6, and constraints for each day.

So for example, for Monday (d=0), the constraint is x_0 + x_3 + x_4 + x_5 + x_6 >= required[0] (which is 15). Similarly for other days.

Let me list all the constraints:

For each day d (0-6), the sum of x_s for s in the set {d - 0, d -1, d -2, d -3, d -4} mod 7 is >= required[d].

So for each day, the constraint is sum( x_{ (d - k) mod 7 } for k in 0..4 ) >= required[d].

Alternatively, for each day d, the sum of x_{ (d - k) mod 7 } for k=0 to 4 >= required[d].

So how to model this in Python?

We can model this as a linear programming problem. The variables are x_0 to x_6, all non-negative integers (since you can't have a fraction of a worker). Wait, but the problem says to find the minimum number of workers, so the variables x_i must be integers. But since the problem allows for any number of workers, the variables are integers. However, for linear programming solvers, sometimes it's easier to model as continuous variables and then round, but since the problem is small, perhaps we can model it as an integer linear programming problem.

But for the purposes of solving, perhaps using a solver like OR-Tools with integer variables would be appropriate.

But given that the problem is small, maybe even a linear programming approach with continuous variables would work, but the solution might not be integer. However, since we need integer values, perhaps the problem is better modeled as an integer linear programming problem.

But for the purposes of solving, let's think about the constraints.

So the required numbers are:

Monday: 15

Tuesday: 13

Wednesday: 15

Thursday: 18

Friday: 14

Saturday: 16

Sunday: 10

So required = [15,13,15,18,14,16,10]

So for each day d, the constraints are:

d=0 (Monday):

x_0 + x_3 + x_4 + x_5 + x_6 >= 15

d=1 (Tuesday):

x_1 + x_4 + x_5 + x_6 + x_0 >= 13

d=2 (Wednesday):

x_2 + x_5 + x_6 + x_0 + x_1 >= 15

d=3 (Thursday):

x_3 + x_6 + x_0 + x_1 + x_2 >= 18

d=4 (Friday):

x_4 + x_0 + x_1 + x_2 + x_3 >= 14

d=5 (Saturday):

x_5 + x_1 + x_2 + x_3 + x_4 >= 16

d=6 (Sunday):

x_6 + x_2 + x_3 + x_4 + x_5 >= 10

Wait, let me check for d=0:

s can be d -0 = 0, d-1 = -1 mod7=6, d-2= -2 mod7=5, d-3= -3 mod7=4, d-4= -4 mod7=3. So the variables are x_0, x_6, x_5, x_4, x_3. So the sum is x_0 + x_3 + x_4 + x_5 + x_6 >= 15. Which is correct.

Similarly for d=1, the s values are 1, 0, 6, 5, 4. So x_1 + x_0 + x_6 + x_5 + x_4 >=13. Which is the same as the first constraint but with x_1 added and x_0 instead of x_3? Wait, no. Let me recheck:

Wait for d=1, the s values are:

d -0 = 1-0=1 mod7=1 → s=1

d-1= 1-1=0 → s=0

d-2= 1-2= -1 mod7=6 → s=6

d-3= 1-3= -2 mod7=5 → s=5

d-4= 1-4= -3 mod7=4 → s=4

So the variables are x_1, x_0, x_6, x_5, x_4. So the sum is x_1 + x_0 + x_6 + x_5 + x_4 >=13.

Yes. So the constraints for each day are as follows.

So the problem is to find x_0, x_1, ..., x_6 ≥ 0 integers, such that the constraints are satisfied, and the sum of x_i is minimized.

Now, how to model this in Python.

The approach would be to use an integer linear programming solver. Since the problem is small, even with 7 variables, it's manageable.

OR-Tools has a CP-SAT solver that can handle this. Alternatively, for an MIP problem, using the CP-SAT solver or the LP solver. But since variables are integers, perhaps CP-SAT is more appropriate.

Alternatively, using the PuLP library, which is a Python LP modeler. But the user said to use any of the mentioned libraries (OR-Tools, cvxpy, scipy.optimize). But since the problem requires integer variables, and the solution needs to be exact, perhaps OR-Tools with CP-SAT is the way to go.

But I need to write a complete Python program. Let's think about using OR-Tools.

First, install OR-Tools. But assuming that the user has it installed.

So steps:

1. Create variables x_0 to x_6 as integers ≥0.

2. Add constraints for each day.

3. Minimize the sum of x_i.

So code outline:

from ortools.sat.python import cp_model

model = cp_model.CpModel()

x = [model.NewIntVar(0, ... , f'x_{i}') for i in 0..6]

Wait, but the variables can have any upper bound. Since the problem is to minimize the sum, the upper bound can be set to some maximum possible value. However, in practice, for CP-SAT, it's better to set reasonable upper bounds. But since we don't know, perhaps we can set it to a high value, like 1000, but given that the required numbers are up to 18, and each worker contributes to 5 days, perhaps the maximum needed is (max required) * 7 / 5. But perhaps it's easier to not set an upper bound, but in OR-Tools, variables have a default lower bound of 0 and upper bound of infinity. Wait, no. Wait, in OR-Tools, when you create an integer variable with NewIntVar, you need to specify the domain. For example:

model.NewIntVar(0, ... , ... )

So for the variables, the upper bound can be set to a high number, but perhaps we can set it to something like the maximum required number, but perhaps even better, just leave it as a variable with no upper bound. However, in practice, for CP-SAT, the solver may need some bounds. Alternatively, perhaps we can use the variables as unbounded, but the solver will find the minimal solution.

But let's proceed.

So for each day d in 0-6, create a constraint that the sum of x_s for the s values that cover d is >= required[d].

So for example, for d=0:

s_values = [0, 3, 4, 5, 6]

sum_x = x[0] + x[3] + x[4] + x[5] + x[6]

model.Add(sum_x >= required[0])

Similarly for other days.

So code steps:

required = [15, 13, 15, 18, 14, 16, 10]

Then, for each d in 0..6:

compute the list of s values that are (d - k) mod 7 for k in 0..4.

Wait, for each d, the s values are (d - k) mod 7 for k in 0 to 4.

So for example, for d=0, k=0 → 0-0=0, k=1 → 0-1=-1 mod7=6, k=2 → -2 mod7=5, k=3 → -3 mod7=4, k=4 → -4 mod7=3.

So the list is [0,6,5,4,3].

So for each d, we can generate the list of s indices.

So code:

for d in range(7):
    s_list = [(d - k) % 7 for k in range(5)]
    # but wait, for k in 0 to 4, inclusive. So range(5) is 0,1,2,3,4. So yes.
    # then, the sum of x[s] for s in s_list >= required[d]

So for each d, create a constraint that sum( x[s] for s in s_list ) >= required[d]

Once all constraints are added, the model is to minimize the sum of x[i].

So the code would look like this:

model = cp_model.CpModel()

x = [model.NewIntVar(0, 1000, f'x_{i}') for i in range(7)]

required = [15, 13, 15, 18, 14, 16, 10]

for d in range(7):
    s_list = [(d - k) % 7 for k in range(5)]
    sum_vars = [x[s] for s in s_list]
    model.Add(sum(sum_vars) >= required[d])

model.Minimize(sum(x))

Then, solve the model.

But wait, in the code above, the variables are set with an upper bound of 1000. That's arbitrary. But the solver will find the minimal solution. However, the upper bound may affect the solving time. But for this small problem, it's acceptable.

Once solved, the minimal sum is the objective value.

But the problem says to print only the optimal objective value. If no solution exists, print 'No Best Solution'.

But since the problem is to find the minimal number of workers, and the constraints are that each day's requirement is met, there must be a solution. Because for example, if you assign enough workers to each shift, you can meet the required numbers. So the problem is feasible.

So the code would proceed to solve the model, and output the minimal sum.

But how to implement this in Python.

Now, the code would be:

import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Variables: x[i] is the number of workers starting on day i (0-6)
    x = [model.NewIntVar(0, 1000, f'x_{i}') for i in range(7)]

    required = [15, 13, 15, 18, 14, 16, 10]

    # Add constraints for each day
    for d in range(7):
        s_list = [(d - k) % 7 for k in range(5)]
        sum_vars = [x[s] for s in s_list]
        model.Add(sum(sum_vars) >= required[d])

    # Objective: minimize total workers
    model.Minimize(sum(x))

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

Wait, but in OR-Tools, the model may have multiple solutions, but the solver will return the optimal one. However, the code checks for OPTIMAL or FEASIBLE, but in this case, the problem is feasible, so it should return OPTIMAL. However, the code may have a problem if the solver cannot find a solution, but in this case, the problem is feasible.

Wait, but the required numbers are such that there's a solution. For example, if we assign enough workers to each shift, the constraints can be met. So the code should return a solution.

But let's test with some example. Let's say, for example, if all required numbers are zero, the minimal solution is zero. But for our case, the required numbers are positive.

But what about the code? Let me think. The code uses the CP-SAT solver, which is suitable for integer variables.

But when using the CP-SAT solver, the variables are integers by default. So the code is correct.

Now, the problem says to print only the optimal objective value. So the code would output the sum of x's.

But what about the variables being integers? Since the code uses CpModel and CpSolver, the variables are integers. So the code should find the minimal sum.

So this should solve the problem.

Wait, but the code uses the 'sum' of variables. Let me check for the required constraints.

But perhaps there's a mistake in the way the s_list is generated. Let me check for d=0, s_list is [(0 - 0) %7, (0-1) %7, (0-2)%7, (0-3)%7, (0-4)%7] → [0,6,5,4,3]. Which is correct.

Yes. So the code is correct.

Now, let's test this code. But since I can't run it here, I need to think about the possible solution.

Alternatively, perhaps there's a way to model this as a linear programming problem with integer variables, but the code above is correct.

Another approach is to use the PuLP library. Let's think about that.

But the user allows any of the mentioned libraries. However, the code using OR-Tools is correct.

But what if the code returns an infeasible solution? Well, the problem should be feasible. For example, if you assign 1 worker to each shift, the sum for each day would be 5 (since each worker contributes to 5 days), but the required numbers are higher. So we need to find a way to assign workers.

But the code should handle that.

So the code should work.

Now, the code uses the CpModel and CpSolver from OR-Tools. The user needs to have OR-Tools installed. But the code is written for that.

But the problem says to write a complete Python program. So the code should include all necessary imports and the main function.

So the code as written should work. However, perhaps the upper bound for variables is too low. For example, if the required numbers are high, but the code uses 1000 as upper bound. But since the required numbers are up to 18, and each worker contributes to 5 days, the minimal number of workers can be calculated as follows: for each day, the required is at least 10. The maximum required is 18. Since each worker covers 5 days, the minimal number of workers would be at least ceil(18 * 7 / 5) = ceil(25.2) = 26. But perhaps the actual minimal is higher. But the code uses an upper bound of 1000, which is more than enough.

So the code should work.

But in the code, the variables are set to 0 to 1000. However, in the code, the upper bound is set as 1000. But for the CP-SAT solver, it's better to have tighter bounds. However, given that the problem is small, the code should work.

Thus, the code should output the optimal value.

Now, what's the answer? Let's think of it as an example.

But perhaps the code is correct. So the final code is as above.

But the user said to print only the optimal objective value. So the code should print that.

So the code is written as follows:

import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Variables: x[i] is the number of workers starting on day i (0-6)
    x = [model.NewIntVar(0, 1000, f'x_{i}') for i in range(7)]

    required = [15, 13, 15, 18, 14, 16, 10]

    # Add constraints for each day
    for d in range(7):
        s_list = [(d - k) % 7 for k in range(5)]
        sum_vars = [x[s] for s in s_list]
        model.Add(sum(sum_vars) >= required[d])

    # Objective: minimize total workers
    model.Minimize(sum(x))

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

But wait, the code may have an error. For example, in the model.Add, the sum of the variables is added as a constraint. But in the code, for each day, the sum of the variables for the s_list is >= required[d].

Yes.

But when I run this code, what would be the output? Let's think about the minimal solution.

Alternatively, perhaps we can model this as a linear programming problem with variables as integers, but for the purpose of this problem, the code should work.

So the code is correct.

Now, the user wants the program to be in a single code block. So the code is as written above.

But the user may have to install OR-Tools. However, the code is correct.

Another thing to check is the import. The code uses 'from ortools.sat.python import cp_model' which is correct.

So this should be the correct code.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Variables: x[i] is the number of workers starting on day i (0-6)
    x = [model.NewIntVar(0, 1000, f'x_{i}') for i in range(7)]

    required = [15, 13, 15, 18, 14, 16, 10]

    # Add constraints for each day
    for d in range(7):
        s_list = [(d - k) % 7 for k in range(5)]
        sum_vars = [x[s] for s in s_list]
        model.Add(sum(sum_vars) >= required[d])

    # Objective: minimize total workers
    model.Minimize(sum(x))

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```
