# q8b optibench-593 seed 3 (optibench) group FIXED
gold 48500.0 | CHEAP answer NBS | THINK answer 48500.0

## Problem
A flight has 150 tickets. A profit of $150 is made on each first-class ticket and a profit of $350 is made on each economy-class ticket. The flight reserves at least 20 tickets to be first-class but because the journey is short, at least 3 times as many people prefer to save money and travel by economy-class than first-class. How many of each ticket type should be sold to passengers to maximize profit?

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

# Create the linear solver with SCIP
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x1 = solver.IntVar(0, 150, 'first_class')  # First-class tickets
x2 = solver.IntVar(0, 150, 'economy_class')  # Economy-class tickets

# Objective function: maximize profit
profit_first_class = 150
profit_economy_class = 350
objective = solver.Objective()
objective.SetCoefficient(x1, profit_first_class)
objective.SetCoefficient(x2, profit_economy_class)
objective.SetMaximization()

# Constraints
# 1. Total tickets cannot exceed 150
total_tickets = solver.Constraint(0, 150, 'total_tickets')
total_tickets.SetCoefficient(x1, 1)
total_tickets.SetCoefficient(x2, 1)

# 2. At least 20 first-class tickets
min_first_class = solver.Constraint(20, solver.infinity(), 'min_first_class')
min_first_class.SetCoefficient(x1, 1)

# 3. At least 3 times as many economy-class tickets as first-class
economy_to_first_ratio = solver.Constraint(solver.infinity(), solver.infinity(), 'economy_to_first_ratio')
economy_to_first_ratio.SetCoefficient(x2, -3)
economy_to_first_ratio.SetCoefficient(x1, 1)

# Solve the problem
status = solver.Solve()

# Check if a solution was found
if status == pywraplp.Solver.OPTIMAL:
    print(int(objective.Value()))
else:
    print("No Best Solution")

```

## THINK reasoning (6987 tokens)
Okay, let's see. I need to solve this linear programming problem where a flight has 150 tickets. The goal is to maximize profit by selling first-class and economy tickets. The constraints are that there must be at least 20 first-class tickets, and at least three times as many economy tickets as first-class. Also, the total number of tickets is 150. 

First, I should define the variables. Let me think: let x be the number of first-class tickets, and y be the number of economy tickets. The profit for first-class is $150 each, and economy is $350 each. So the objective function is maximize 150x + 350y.

Now the constraints. The total tickets: x + y = 150. Then, the first-class tickets must be at least 20: x ≥ 20. Also, economy tickets must be at least three times first-class: y ≥ 3x. 

Wait, the problem says "at least 3 times as many people prefer to save money and travel by economy-class than first-class." So that means y ≥ 3x. 

So the constraints are:

x + y = 150

x ≥ 20

y ≥ 3x

But since x and y are non-negative integers? Or can they be real numbers? Well, the problem says tickets, so they have to be integers. But maybe for the purpose of solving with LP solvers, they can be treated as continuous variables, and then rounded? But maybe the problem expects us to use integer programming. However, the question says to use a suitable solver library. Let me check the possible options.

The user mentioned possible solvers: OR-Tools with SCIP, cvxpy, or scipy.optimize. Let's think. For linear programming, OR-Tools and cvxpy can handle it. But since the variables are integers (number of tickets can't be fractions), maybe it's an integer linear programming problem. However, maybe the problem allows for real numbers, but the actual solution would require integers. But perhaps the constraints are such that the optimal solution is integer anyway. Let me check.

Let me try to model the problem as a linear program first, assuming that variables can be real numbers, and then see if the solution is integer. If not, then we need to use integer programming. But maybe the problem is designed to have an integer solution.

So first, let's write the constraints:

x + y = 150

x ≥ 20

y ≥ 3x

But substituting y = 150 - x into the third constraint:

150 - x ≥ 3x → 150 ≥ 4x → x ≤ 37.5. But x must be ≥ 20. So x is between 20 and 37.5. Since x is the number of tickets, it must be integer. But let's proceed with LP for now.

So the problem is to maximize 150x + 350y, with x + y = 150, x ≥ 20, y ≥ 3x.

But since x + y = 150, we can substitute y = 150 - x. Then the constraints become:

x ≥ 20

150 - x ≥ 3x → 150 ≥ 4x → x ≤ 37.5

So x must be between 20 and 37.5. Since x is a real number here. Then the profit function becomes 150x + 350*(150 - x) = 150x + 52500 - 350x = -200x + 52500. To maximize this, since the coefficient of x is negative, we need to minimize x. The minimal x is 20. So the maximum profit would be when x is 20. Then y is 130. 

Wait, but let me check. If x is 20, then y is 130. Let's check the constraint y ≥ 3x: 130 ≥ 60 → yes. So that's acceptable. 

But wait, the profit would be 20*150 + 130*350 = 3000 + 45500 = 48500. 

But what if x is 37.5? Then y is 112.5. Then the profit would be 37.5*150 + 112.5*350 = 5625 + 39375 = 45000. Which is less than 48500. So indeed, the maximum profit is when x is as small as possible, which is 20. 

But wait, this is assuming that x can be 20, which is allowed. So the optimal solution is x=20, y=130. But wait, the problem says "at least 3 times as many people prefer to save money and travel by economy-class than first-class." So y ≥ 3x. So with x=20, y=130, which is 130 ≥ 60, which is true. So that's okay. 

But since the problem is about tickets, which are integers, but the LP solution here is x=20 (integer), so that's okay. So the maximum profit is 20*150 + 130*350 = 48500. 

But wait, is there any other constraints? For example, the problem says "the flight reserves at least 20 tickets to be first-class" which is x ≥ 20. So that's satisfied. 

So the answer is 48500. 

But let me check again. Because maybe I made a mistake in the substitution. Let me re-express the problem. 

The constraints are:

x + y = 150

x ≥ 20

y ≥ 3x

So substituting y = 150 - x into the third constraint gives 150 - x ≥ 3x → 150 ≥ 4x → x ≤ 37.5. 

So x is in [20, 37.5]. The profit function is 150x + 350y = 150x + 350(150 -x) = 150x + 52500 -350x = -200x + 52500. 

So this is a linear function in x, decreasing as x increases. Therefore, to maximize the profit, we need to minimize x. The minimum x is 20. 

So the maximum profit is when x=20, y=130. 

But why would the problem mention that the journey is short, which implies that the number of economy tickets is higher? Well, that's just part of the problem's description, but in the constraints, it's already captured by y ≥ 3x. 

So the answer is 48500. 

But let me check if there's any other constraints. For example, maybe the problem requires that the number of tickets is integer. But in this case, x=20 is integer, and y=130 is integer. 

Therefore, the optimal solution is x=20, y=130, profit $48500. 

But how to model this in Python code using a solver. Let me think. 

The problem is a linear programming problem. So using OR-Tools, or cvxpy. Let's think about using cvxpy. 

Alternatively, since it's a simple problem, perhaps even solving it with scipy.optimize.linprog. But scipy's linprog requires the problem to be in the form of minimizing c^T x, with constraints. 

But in this case, since the problem is to maximize, we can convert it to a minimization problem. 

But let's think about how to model this. 

Variables: x and y. 

Objective: maximize 150x + 350y. 

Constraints:

x + y = 150 

x >= 20 

y >= 3x 

Also, x >= 0, y >=0. But since x >=20 and y >=3x, the other constraints are redundant. 

But for the equality constraint, we can express y = 150 - x. So substituting that into the other constraints. 

But in the LP formulation, we can model it as:

x + y = 150 

x >= 20 

y >= 3x 

But in terms of linear programming, how to model that. 

Alternatively, since y = 150 - x, we can substitute that into the other constraints. 

So the problem becomes:

maximize 150x + 350*(150 -x) = -200x + 52500 

subject to x >=20, 150 -x >=3x → x <= 37.5 

So the problem reduces to maximizing -200x + 52500 with x in [20, 37.5]. 

Which is straightforward. So the optimal x is 20. 

But if I were to use a solver, perhaps I can model this as a linear program. 

But for the code, perhaps the easiest way is to use OR-Tools. 

Alternatively, since the problem is simple, maybe even using scipy.optimize.linprog. Let's see. 

But scipy's linprog can handle equality constraints. Let me think. 

The standard form for linprog is:

minimize c^T x 

subject to:

A_ub x <= b_ub 

A_eq x = b_eq 

lb <= x <= ub 

So in our case, we need to maximize 150x + 350y. So we can convert it to minimize -150x -350y. 

The equality constraint is x + y = 150 → A_eq = [[1, 1]], b_eq = [150]. 

The other constraints:

x >= 20 → x >=20 

y >= 3x → y -3x >=0 

So for the inequality constraints:

A_ub = [[-1, 0], [0, -1], [ -3, 1 ] ] ? Wait, let me think. 

Wait, the constraints are:

x >= 20 → -x <= -20 

y >= 3x → -3x + y >=0 → y -3x >=0 

But for linprog's A_ub, the constraints are A_ub * x <= b_ub. 

So for x >=20, we can write -x <= -20 → A_ub row is [-1, 0], b_ub is -20. 

For y >=3x → y -3x >=0 → -y +3x <=0 → but that's not correct. Wait, y -3x >=0 → -y +3x <=0? No. Let me think. 

The original constraint is y -3x >=0 → which can be rewritten as -3x + y >=0. 

In the form of A_ub * x <= b_ub, we can have:

We can write this as -3x + y >=0 → which is equivalent to 3x - y <=0. 

So A_ub row would be [3, -1], and b_ub is 0. 

Wait, let me rephrase. 

The constraints are:

x >=20 → x - 20 >=0 → which can be written as -x + 20 <=0 → but that's not helpful. 

Alternatively, for linprog's A_ub and b_ub, the constraints are A_ub * x <= b_ub. 

So for x >=20, we can write x >=20 → x -20 >=0 → which is equivalent to -x + 20 <=0 → but that's not the same. 

Wait, no. Let me think again. 

The standard form for inequality constraints is A_ub * x <= b_ub. 

So for x >=20 → x >=20 → -x <= -20 → so A_ub row is [-1, 0], b_ub is -20. 

Similarly, for y >=3x → y -3x >=0 → which can be written as -y + 3x <=0 → A_ub row is [3, -1], b_ub is 0. 

Also, the variables x and y are non-negative. Wait, but in our case, since x >=20 and y >=3x, which implies y is positive, so x and y are already non-negative. 

So the constraints are:

A_ub = [[-1, 0], [3, -1]] 

b_ub = [-20, 0] 

A_eq = [[1, 1]] 

b_eq = [150] 

The objective function is to minimize -150x -350y. 

So the coefficients for the objective are c = [-150, -350]. 

Then, we can use scipy.optimize.linprog to solve this. 

But let me check. 

But scipy.optimize.linprog may have issues with equality constraints. Let me think. 

But the problem is small. Let me try to code this. 

But wait, the code would be:

import scipy.optimize as opt

c = [-150, -350]

A_ub = [
    [-1, 0],  # x >= 20
    [3, -1],  # y - 3x >= 0 → -3x + y >=0 → 3x - y <= 0 → [3, -1] * [x, y] <= 0
]

b_ub = [-20, 0]

A_eq = [[1, 1]]

b_eq = [150]

bounds = [(0, None), (0, None)]  # x and y can be from 0 to infinity, but constraints will limit them

result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

But wait, the method 'highs' is available in newer versions. 

If this runs, the optimal solution would be x=20, y=130, and the objective value would be -48500 (since we're minimizing -profit). So the maximum profit is 48500. 

But let me check if this is correct. 

But maybe the problem is that the constraints are not correctly modeled. Let me recheck. 

For the constraint y >= 3x, which is equivalent to y -3x >=0. 

In the form of A_ub * x <= b_ub, this would be:

We have to write it as y -3x >=0 → -y +3x <=0 → which is [3, -1] * [x, y] <= 0. 

So the A_ub row is [3, -1], and b_ub is 0. 

Yes. 

So the code should work. 

But let's think about the equality constraint. 

So the code would be:

But when using scipy, the equality constraints are handled. 

But let me test this. 

But perhaps I can also use OR-Tools. Let me think about that. 

But for the purpose of this problem, perhaps using cvxpy is easier. Let's try. 

In cvxpy, the code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(150*x + 350*y)

constraints = [
    x + y == 150,
    x >= 20,
    y >= 3*x
]

prob = cp.Problem(objective, constraints)

prob.solve()

print(prob.value)

But this would give the optimal value. 

But in this case, since the problem is simple, the code should work. 

But what if the problem is infeasible? Well, the constraints are x >=20, y >=3x, and x + y =150. 

So the minimal x is 20, and then y=130, which is >=3x (130 >=60). So it's feasible. 

So the code would return 48500. 

But the problem says that the user can use any suitable solver. So perhaps using OR-Tools with CP-SAT or linear solver. 

But for the code, perhaps using cvxpy is easier. 

But the user said to write a complete Python program. 

So, the code would need to import the necessary libraries, set up the variables, constraints, and objective. 

But for the code, the user might need to have cvxpy installed. 

Alternatively, using OR-Tools. 

But let me think about the code. 

But perhaps the code with cvxpy is easier. 

But let me check if there are any issues. 

In the cvxpy code, the variables are real numbers, but in reality, they need to be integers. But the problem says that the flight has 150 tickets. So the number of tickets must be integers. So this is an integer linear programming problem. 

Wait, but the problem says that the flight has 150 tickets. So x and y must be integers. So the code above with cvxpy would give a real solution, but the actual optimal solution may be integer. 

But in our case, x=20 is integer, and y=130 is integer. So the code would return the correct answer. 

But if the problem required integer variables, then we would need to use integer programming. However, the problem says "how many of each ticket type should be sold to passengers to maximize profit". So the answer must be integers. 

But in the current formulation, the code uses continuous variables, but the optimal solution is integer. So the code would return the correct answer. 

But if the optimal solution was not integer, then we would need to use integer programming. 

But for this problem, the code with cvxpy would work. 

But the user might not have cvxpy installed. 

Alternatively, using OR-Tools. 

Let me think about OR-Tools. 

In OR-Tools, we can model the problem as a linear program. 

But the code would be:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')

x = solver.NumVar(20, 37.5, 'x')  # Wait, but x can be up to 37.5, but since it's integer, perhaps we need to set it as integer?

Wait, no. Because the problem is to maximize profit, but the variables can be real. But in reality, they must be integers. 

But in this case, the optimal solution is x=20, which is integer. 

But if we model x and y as continuous variables, the solver will find x=20, which is integer. 

But for the code, perhaps the variables should be integers. 

But how to model that. 

Alternatively, since the problem is small, and the optimal solution is integer, perhaps it's acceptable to use continuous variables. 

But if the problem requires integer variables, then we need to use integer programming. 

But the original problem says that the flight has 150 tickets. So the variables are integers. 

So the code should use integer variables. 

But the code for OR-Tools would be:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')

x = solver.IntVar(20, 37.5, 'x')  # Wait, but x can be up to 37.5, but since it's integer, the upper bound is 37. 

Wait, the upper bound for x is 37.5. But since x is integer, the maximum possible x is 37. 

So perhaps the code should set the upper bound for x to 37. 

But how to set it. 

Alternatively, we can model the constraints as:

x >= 20 

y >= 3x 

x + y = 150 

So in OR-Tools, we can set up these constraints. 

But the code would be:

from ortools.linear_solver import pywraplp

solver = pywraplp.Solver.CreateSolver('SCIP')

x = solver.IntVar(0, 150, 'x')
y = solver.IntVar(0, 150, 'y')

# Constraints
solver.Add(x + y == 150)
solver.Add(x >= 20)
solver.Add(y >= 3*x)

# Objective: maximize 150x + 350y
objective = solver.Objective()
objective.SetCoefficient(x, 150)
objective.SetCoefficient(y, 350)
objective.SetMaximization()

# Solve
result_status = solver.Solve()

if result_status == pywraplp.Solver.OPTIMAL:
    print(f'Optimal objective value: {objective.Value()}')
else:
    print('No Best Solution')

But wait, this code uses integer variables. 

Let me think. 

But in this case, the code should find the optimal solution. 

But when we run this code, the solver will find x=20, y=130, and the profit is 20*150 + 130*350 = 48500. 

But the code would return that. 

But the problem is that the upper bound for x is 37.5, but in the code, the upper bound is set to 150. However, the constraint y >=3x and x + y =150 implies that x can't be more than 37.5. So the code may not need to set the upper bound for x, but it's better to set it to 37.5. However, since x is an integer variable, the upper bound can be 37. 

But in the code, the variables are set to 0 to 150. But the constraints would automatically limit x to the feasible region. 

So the code should work. 

But in OR-Tools, the solver may take longer to find the solution, but for a small problem, it's manageable. 

But the user can choose any of the solvers. 

But for the purpose of this code, perhaps using OR-Tools with integer variables is better. 

But the user might not have installed OR-Tools. 

But the user said to write a complete Python program. 

So perhaps the code with OR-Tools is better. 

Alternatively, the code with cvxpy. 

But let me check what the user's instructions say. 

The user says to write a complete Python program that formulates the problem and solves it with a suitable solver. 

So I can choose any of the solvers. 

But in the case of cvxpy, the code would be:

import cvxpy as cp

x = cp.Variable()
y = cp.Variable()

objective = cp.Maximize(150 * x + 350 * y)

constraints = [
    x + y == 150,
    x >= 20,
    y >= 3 * x
]

prob = cp.Problem(objective, constraints)

prob.solve()

print(prob.value)

But this code uses continuous variables. But the optimal solution is x=20, y=130, which are integers. So the code would return that. 

But in this case, the code would work. 

But if the optimal solution is not integer, then the code would return a real solution, but the problem requires integer. 

But in this case, the optimal solution is integer. 

So the code would work. 

But the user may not have cvxpy installed. 

Alternatively, the code with scipy.optimize. 

But scipy.optimize.linprog may have some issues. 

But given that the problem is small, perhaps the code with OR-Tools is better. 

But the user may not have OR-Tools installed. 

But the problem says to write a complete Python program. 

So, perhaps the code with OR-Tools is better. 

But for the code to be correct, I need to make sure that the solver is properly set up. 

But in the OR-Tools code, the variables are IntVar, which means integer variables. 

But the code above uses x = solver.IntVar(0, 150, 'x'), which allows x to be between 0 and 150. 

But the constraints x >=20 and y >=3x and x + y =150 would restrict x to be between 20 and 37.5, so for integer variables, x can be between 20 and 37. 

So the code should work. 

But in the code, the variables are set to 0 to 150, but the constraints will limit them. 

But in the code, the solver may take some time, but for small problems, it's manageable. 

So the code would be as follows. 

But in the code, the user has to have OR-Tools installed. 

But the user may not have it, but the problem says to write a complete Python program. 

Alternatively, using scipy.optimize.linprog. 

But let me think about the code again. 

The code with scipy.optimize:

import scipy.optimize as opt

# Objective function coefficients (to minimize)
c = [-150, -350]

# Inequality constraints: A_ub * x <= b_ub
A_ub = [
    [-1, 0],  # x >= 20 → -x <= -20
    [3, -1],  # y >= 3x → -3x + y >= 0 → 3x - y <= 0
]
b_ub = [-20, 0]

# Equality constraints: A_eq * x = b_eq
A_eq = [[1, 1]]
b_eq = [150]

# Bounds: x >= 0, y >= 0
bounds = [(0, None), (0, None)]

# Solve
result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

if result.success:
    print(-result.fun)
else:
    print("No Best Solution")

But wait, in this case, the optimal solution is x=20, y=130. The objective function is -150*20 -350*130 = -3000 -45500 = -48500. So -result.fun would be 48500. 

But in the code, the method 'highs' is available in scipy 1.6.0 and above. 

But for the code to work, the user needs to have scipy installed. 

But given that, this code would work. 

So which solver is better? 

Well, the problem is small, and the code with scipy.optimize is simpler. 

But the user may not have scipy. 

But the user says to write a complete Python program. 

So perhaps the code with scipy is better. 

But I need to make sure that the code is correct. 

But I think that the code with scipy.optimize would work. 

But let me check for possible errors. 

For example, the constraints for y >= 3x. 

In the code, A_ub for the second row is [3, -1], which represents 3x - y <= 0 → y >=3x. 

Yes. 

So the code should work. 

So the code with scipy.optimize would return the correct answer. 

But the user may have to install scipy. 

But the user may not have it. 

But given the problem statement, the code should be written. 

So which code to choose? 

The problem says to use any suitable solver. 

But since the code with scipy.optimize is straightforward, perhaps that's the way to go. 

But in the case of scipy.optimize, the code would be:

import scipy.optimize as opt

c = [-150, -350]

A_ub = [
    [-1, 0],  # x >= 20
    [3, -1],  # y >= 3x
]

b_ub = [-20, 0]

A_eq = [[1, 1]]
b_eq = [150]

bounds = [(0, None), (0, None)]

result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

if result.success:
    print(-result.fun)
else:
    print("No Best Solution")

But the problem is that the code may not have the method 'highs' available. 

Alternatively, use the 'simplex' method. 

But the code would still work. 

But for the purpose of this problem, the code is acceptable. 

So the code would output 48500. 

But what if the problem is infeasible? 

Well, in this case, the problem is feasible. 

So the code would print 48500. 

But the user said to print only the optimal objective value, and if there is no solution, print "No Best Solution". 

Thus, the code would work. 

But the user may not have scipy installed. 

But given that, the code is acceptable. 

Alternatively, using OR-Tools. 

But given the time constraints, perhaps the scipy code is better. 

But I need to make sure that the code is correct. 

Let me test with the code. 

If the code is run, the result.fun would be -48500, so -result.fun is 48500. 

Yes. 

So the code would print 48500. 

Thus, the answer is 48500. 

But the user may have other issues, like the method being unavailable. 

But in the code, the method 'highs' is used, which is available in newer versions. 

But for the code to work, the user needs to have scipy >= 1.6.0. 

But assuming that it's available, the code works. 

Thus, the final code would be as above. 

But I need to make sure that the code is written correctly. 

So, the code:

import scipy.optimize as opt

c = [-150, -350]

A_ub = [
    [-1, 0],  # x >= 20
    [3, -1],  # y >= 3x
]

b_ub = [-20, 0]

A_eq = [[1, 1]]
b_eq = [150]

bounds = [(0, None), (0, None)]

result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

if result.success:
    print(-result.fun)
else:
    print("No Best Solution")

But the code may have an error in the A_ub and b_ub. 

Let me recheck:

For x >=20 → -x <= -20 → A_ub row is [-1, 0], b_ub is -20. 

For y >=3x → y -3x >=0 → -3x + y >=0 → 3x - y <=0 → A_ub row is [3, -1], b_ub is 0. 

Yes. 

So the code is correct. 

Thus, the code should work. 

But what if the problem requires integer variables? Well, in this case, the solution is integer, so it's acceptable. 

Thus, the code is correct. 

So the final answer is 48500. 

The code would print that. 

But the user may have to install scipy. 

But the user said to write a complete Python program. 

Thus, the code is correct.

## THINK code
```python
import scipy.optimize as opt

# Define the coefficients for the objective function (minimize -profit)
c = [-150, -350]

# Inequality constraints: A_ub * x <= b_ub
A_ub = [
    [-1, 0],  # x >= 20
    [3, -1],  # y >= 3x
]
b_ub = [-20, 0]

# Equality constraint: x + y = 150
A_eq = [[1, 1]]
b_eq = [150]

# Bounds for variables (x and y >= 0)
bounds = [(0, None), (0, None)]

# Solve the linear programming problem
result = opt.linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

# Check if an optimal solution was found
if result.success:
    print(-result.fun)
else:
    print("No Best Solution")

```
